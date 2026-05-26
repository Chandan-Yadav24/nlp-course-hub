import streamlit as st

st.set_page_config(page_title="Unit 3: Semantics & Word Embedding", page_icon="🧠")

st.title("Unit 3: Semantics and Word Embedding")

st.header("1. Semantics")
st.markdown("""
**Semantics** is the study of meaning in language.

### Vector Semantics
The idea that the meaning of a word is defined by its context (the words that appear around it). "You shall know a word by the company it keeps" (J.R. Firth).
* **Words and Vectors**: Representing words as vectors in a multi-dimensional space.
* **Measuring Similarity**: Using metrics like **Cosine Similarity** to find how close two word vectors are to each other in the vector space.

### Semantics with Dense Vectors
Traditional methods (like TF-IDF) create sparse vectors (mostly zeros) which are very high-dimensional. Dense vectors are shorter and contain mostly non-zero continuous values, capturing more semantic information.

* **SVD and Latent Semantic Analysis (LSA)**: SVD (Singular Value Decomposition) is a dimensionality reduction technique. LSA applies SVD to a term-document matrix to find latent (hidden) concepts and relationships between words and documents.
""")

st.divider()

st.header("2. Word Embeddings")
st.markdown("""
Word embeddings are dense vector representations of words learned from data using neural networks.

### Embeddings from Prediction (Word2Vec)
Instead of counting co-occurrences, these models learn to predict words in context.
* **Continuous Bag of Words (CBOW)**: Predicts a target word based on its context words.
* **Skip-gram**: Predicts the context words given a target word.

### Concept of Word Sense
A **word sense** is one of the meanings of a word. For example, "mouse" can mean the animal or the computer device. Word embeddings typically conflate all senses into a single vector, though advanced contextual models (like BERT) handle this better.

### Introduction to WordNet
**WordNet** is a large lexical database of English.
* Nouns, verbs, adjectives, and adverbs are grouped into sets of cognitive synonyms (**synsets**), each expressing a distinct concept.
* Synsets are interlinked by means of conceptual-semantic and lexical relations (e.g., hypernyms, hyponyms, meronyms).
* It is widely used in NLP for word sense disambiguation, similarity calculations, and expanding queries.
""")
