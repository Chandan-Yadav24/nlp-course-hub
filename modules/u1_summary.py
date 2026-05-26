from modules.ui_helper import setup_ui
setup_ui()
import streamlit as st
import os

st.title("Unit 1 Summary")

st.markdown("""
Congratulations on reaching the end of Unit 1! Let's recap the foundational concepts of Natural Language Processing and Language Modelling that we've covered.
""")

image1_path = "assets/unit1_nlp_summary.png"
if os.path.exists(image1_path):
    st.image(image1_path, use_container_width=True, caption="Natural Language Processing Overview")

st.divider()

col1, col2 = st.columns(2)

with col1:
    st.header("1. Core Concepts & Phases")
    st.info("""
    **Natural Language Processing (NLP)** is a field of artificial intelligence focused on enabling computers to understand, interpret, and generate human language. Its applications range from sentiment analysis and text summarization to machine translation and chatbots.
    
    NLP tasks typically involve several phases:
    * **Text Preprocessing:** Tokenization, stemming, lemmatization.
    * **Syntactic Analysis:** Parsing, part-of-speech tagging.
    * **Semantic Analysis:** Named entity recognition, word sense disambiguation.
    * **Pragmatic Analysis:** Coreference resolution, discourse analysis.
    
    NLP faces numerous challenges due to the inherent ambiguity of human language, including spelling errors, grammatical inconsistencies, and the Noisy Channel Model.
    """)
    
    st.header("3. Advanced Modeling")
    st.success("""
    **Smoothing techniques** address the issue of unseen N-grams by redistributing probability mass among observed and unseen events to prevent zero probabilities.
    
    Language models are evaluated based on metrics like **perplexity**, which measures how well a model predicts a sample of text.
    
    **Neural networks** are computational models inspired by the structure and function of the human brain. They consist of interconnected nodes organized into layers, and they are trained using algorithms like backpropagation and gradient descent.
    
    A **neural language model** uses neural networks to learn the conditional probability distribution of words in a sequence, allowing it to generate coherent and contextually relevant text.
    """)

with col2:
    st.header("2. Grammar & Language Modeling")
    st.warning("""
    **Parts of speech** categorize words based on their syntactic function within a sentence (nouns, verbs, adjectives). **Formal grammars** define the rules and structures of a language, such as context-free grammars used in syntax analysis.
    
    **Language modeling** involves predicting the probability of a sequence of words occurring in a given context. 
    
    * **N-gram models** predict the next word in a sequence based on the preceding N-1 words. 
    * **Neural language models** use neural networks to learn the underlying patterns in language data and generate more accurate predictions.
    """)
    
    st.header("4. Python Ecosystem")
    st.error("""
    Python offers several powerful libraries and packages specifically designed for NLP tasks, including:
    * **NLTK (Natural Language Toolkit)**
    * **spaCy**
    * **Gensim**
    
    These libraries provide essential tools and resources for text processing, linguistic analysis, and machine learning-based NLP tasks, making development significantly faster and more reliable.
    """)

st.divider()

st.header("🎯 Interactive Practical: Unit 1 Quick Review")
st.markdown("Test your knowledge of Unit 1! Click the tabs below to reveal the definitions of key terms.")

tab1, tab2, tab3, tab4 = st.tabs(["Tokenization", "N-Grams", "Perplexity", "Neural Language Models"])

with tab1:
    st.write("### Tokenization")
    st.markdown("The process of breaking down raw text into smaller, manageable pieces called **tokens** (which can be words, subwords, or characters). It is the fundamental first step in text preprocessing.")

with tab2:
    st.write("### N-Grams")
    st.markdown("A contiguous sequence of $n$ items from a given sample of text. N-gram language models predict the next word based purely on the exact counts of the preceding $N-1$ words in the training data.")

with tab3:
    st.write("### Perplexity")
    st.markdown("A common evaluation metric for language models. It measures how 'surprised' a model is by new data. A **lower** perplexity score indicates a better, more accurate model.")

with tab4:
    st.write("### Neural Language Models (NLMs)")
    st.markdown("Advanced language models that use deep neural networks (like RNNs or Transformers) and dense word embeddings to learn complex context and meaning, solving many limitations of traditional N-gram models.")
