from modules.ui_helper import setup_ui
setup_ui()
import streamlit as st

st.title("Semantics with Dense Vectors")

st.markdown("""
### Introduction to Dense Vectors
**Dense vectors** are compact numerical representations of words, where each word is mapped to a fixed-length vector in a high-dimensional space. Unlike sparse one-hot vectors, these embeddings capture relationships between words based on their context.
""")

st.divider()

st.header("Word Embedding Techniques")
st.markdown("Several popular techniques generate dense word embeddings by analyzing massive text datasets.")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    #### 1. Word2Vec
    Developed by Google, this technique represents words in a way that preserves their meaning by looking at local context windows.
    * **CBOW (Continuous Bag of Words):** Predicts a target word from its surrounding context words.
    * **Skip-gram:** Predicts surrounding context words given a single target word.
    
    *Captures relationships like "Paris" and "France" being closer than "Paris" and "apple".*
    """)

with col2:
    st.markdown("""
    #### 2. GloVe
    **Global Vectors for Word Representation**, developed by Stanford.
    * It focuses on capturing word relationships using global word co-occurrence statistics.
    * Unlike Word2Vec, it considers the entire corpus at once (building a massive matrix), rather than just stepping through local sentence windows.
    * Excels at word similarity and analogy completion.
    """)

with col3:
    st.markdown("""
    #### 3. FastText
    Developed by Facebook as an extension to Word2Vec.
    * Represents words as a combination of **character n-grams** (subword units).
    * Helps understand rare, out-of-vocabulary, or misspelled words by breaking them down (e.g., "running" $\\rightarrow$ "run" + "ning").
    * Highly useful for morphologically rich languages like German and Hindi.
    """)

st.divider()

st.header("Benefits in Semantic Analysis")
st.markdown("""
* **Better word understanding:** Captures similarities and relationships natively.
* **Lower dimensionality:** Uses vastly fewer dimensions (e.g., 300) compared to sparse one-hot vectors (e.g., 50,000+).
* **Improved performance:** Enhances downstream NLP applications like search engines, sentiment analysis, and text classification.
* **Handles context variations:** Adapts well for tasks like machine translation and information retrieval.
""")

st.divider()

st.header("💻 Interactive Practical: CBOW vs Skip-gram Simulator")
st.markdown("Word2Vec learns vectors by sliding a 'context window' over sentences. Let's see how CBOW and Skip-gram frame the machine learning problem differently!")

with st.container(border=True):
    sentence = "the quick brown fox jumps over the lazy dog"
    words = sentence.split()
    
    st.write(f"**Target Sentence:** `{sentence}`")
    
    col4, col5 = st.columns(2)
    
    with col4:
        target_idx = st.slider("Select Target Word Position (Index):", 2, len(words)-3, 3)
        target_word = words[target_idx]
        context_words = [words[target_idx-2], words[target_idx-1], words[target_idx+1], words[target_idx+2]]
    
    with col5:
        mode = st.radio("Select Word2Vec Architecture:", ["CBOW", "Skip-gram"])
        
    st.write("---")
    
    if mode == "CBOW":
        st.subheader("Continuous Bag of Words (CBOW)")
        st.write("The model tries to predict the central target word based on the surrounding context words.")
        st.info(f"**Input to Neural Network (Context):** `[{', '.join(context_words)}]`")
        st.success(f"**Target Output (Predict):** `{target_word}`")
    else:
        st.subheader("Skip-gram")
        st.write("The model tries to predict all the surrounding context words based on the single central target word.")
        st.info(f"**Input to Neural Network (Target):** `{target_word}`")
        st.success(f"**Target Output (Predict):** `[{', '.join(context_words)}]`")
        
    st.caption("By training a neural network to perform these prediction tasks millions of times, the internal weights of the network eventually become the beautiful, meaning-rich Dense Vectors we use in NLP!")
