from modules.ui_helper import setup_ui
setup_ui()
import streamlit as st
import pandas as pd

st.title("Python Libraries for NLP")

st.markdown("""
Python offers a variety of powerful libraries and packages for Natural Language Processing (NLP), each with its own strengths and capabilities. Few of the popular libraries are described below:
""")

st.header("1. Natural Language Toolkit (NLTK)")

st.subheader("Description")
st.markdown("""
NLTK is one of the most widely used libraries for NLP tasks in Python. It provides a suite of libraries and programs for symbolic and statistical natural language processing.
""")

st.subheader("Key Features")
st.markdown("""
* Tokenization
* Stemming
* Lemmatization
* Part-of-speech tagging
* Named entity recognition
* Text classification
* Chunking and parsing
* WordNet integration
""")

st.subheader("Example")
st.code("""import nltk 
from nltk.tokenize import word_tokenize 

text = "NLTK is a leading platform for building Python programs to work with human language data." 
tokens = word_tokenize(text) 
print(tokens)
""", language="python")


st.header("2. spaCy")

st.subheader("Description")
st.markdown("""
spaCy is a fast and efficient NLP library designed for production use. It provides pre-trained models and pipelines for various NLP tasks.
""")

st.subheader("Key Features")
st.markdown("""
* Tokenization
* Part-of-speech tagging
* Named entity recognition
* Dependency parsing
* Lemmatization
* Sentence segmentation
* Built-in word vectors
""")

st.subheader("Example")
st.code("""import spacy 

nlp = spacy.load("en_core_web_sm") 
doc = nlp("spaCy is a powerful NLP library.") 

for token in doc: 
    print(token.text, token.pos_, token.dep_)
""", language="python")


st.header("3. Gensim")

st.subheader("Description")
st.markdown("""
Gensim is a Python library for topic modeling, document indexing, and similarity retrieval with large corpora. It is specifically designed for handling large text corpora efficiently.
""")

st.subheader("Key Features")
st.markdown("""
* Topic modeling (e.g., Latent Dirichlet Allocation)
* Word embedding models (e.g., Word2Vec, FastText)
* Document similarity
* Text summarization
* Document indexing
""")

st.subheader("Example")
st.code("""from gensim.models import Word2Vec 

# Example sentences 
sentences = [["I", "love", "natural", "language", "processing"], 
             ["Gensim", "is", "a", "powerful", "tool", "for", "NLP"]] 

# Train Word2Vec model 
model = Word2Vec(sentences, vector_size=100, window=5, min_count=1, workers=4) 

# Get word vectors 
vector = model.wv['NLP'] 
print(vector)
""", language="python")

st.info("These libraries provide a wide range of functionalities and tools for various NLP tasks, making them invaluable resources for NLP practitioners and researchers alike. Depending on the specific requirements of your project, you can choose the library that best fits your needs.")

st.divider()

st.header("💻 Interactive Practical: Library Simulator")
st.markdown("Let's see how these libraries tackle different NLP tasks! Select a library and type a sentence to simulate its functionality.")

with st.container(border=True):
    selected_lib = st.radio("Choose a Library to simulate:", ["NLTK (Tokenization)", "spaCy (POS Tagging)", "Gensim (Word Embeddings)"], horizontal=True)
    
    user_text = st.text_input("Enter a sentence to analyze:", value="Python is amazing for NLP!")
    
    if user_text:
        st.write("### Simulated Output")
        if selected_lib == "NLTK (Tokenization)":
            st.code("from nltk.tokenize import word_tokenize\\nprint(word_tokenize(text))", language="python")
            # Mock tokenization
            import re
            tokens = re.findall(r"[\w']+|[.,!?;]", user_text)
            st.success(f"Output: {tokens}")
            st.caption("NLTK excels at string processing and easily splitting text into tokens, including handling punctuation as separate tokens.")
            
        elif selected_lib == "spaCy (POS Tagging)":
            st.code("for token in nlp(text):\\n    print(token.text, token.pos_)", language="python")
            # Mock POS tagging
            tokens = user_text.split()
            pos_data = []
            for t in tokens:
                # Naive POS guesser for simulation
                pos = "NOUN"
                if t.lower() in ["is", "are", "am", "was", "were"]: pos = "AUX"
                elif t.lower() in ["for", "in", "on", "at", "to"]: pos = "ADP"
                elif t.lower() in ["amazing", "great", "good"]: pos = "ADJ"
                elif t.lower() in ["python", "nlp", "nlp!"]: pos = "PROPN"
                pos_data.append({"Token": t, "Part-of-Speech": pos})
            st.dataframe(pd.DataFrame(pos_data), hide_index=True)
            st.caption("spaCy is built for production pipelines and quickly tags words with their grammatical parts of speech (POS).")
            
        elif selected_lib == "Gensim (Word Embeddings)":
            st.code("model.wv['Word']", language="python")
            tokens = user_text.split()
            if tokens:
                target_word = tokens[0]
                import numpy as np
                np.random.seed(len(target_word))
                mock_vector = [round(np.random.uniform(-1, 1), 4) for _ in range(5)]
                st.write(f"**Vector representation for '{target_word}':**")
                st.success(f"Output: array({mock_vector} ... dtype=float32)")
                st.caption("Gensim is incredible for modeling words as dense numerical vectors (Word2Vec) allowing machines to calculate semantic similarity.")
