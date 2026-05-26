from modules.ui_helper import setup_ui
setup_ui()
import streamlit as st
import pandas as pd

st.title("Text Representation & Vocabulary Reduction")

st.markdown("""
To process natural language, computers require text to be converted into numbers. This module summarizes the overarching **approaches to represent text to numbers**, how we handle massive vocabularies through **vocabulary reduction**, and how we manage massive vectors through **dimensionality reduction**.
""")

st.divider()

st.header("1. Approaches to Represent Text to Numbers")
st.markdown("There is a clear evolution in how NLP models convert text into numerical formats:")

col1, col2 = st.columns(2)

with col1:
    st.subheader("Traditional (Sparse) Approaches")
    st.markdown("""
    * **Bag of Words (BoW):** Counts the frequency of each word in a document. Creates massive, sparse vectors (mostly zeros) where size = vocabulary size. Ignores word order completely.
    * **TF-IDF (Term Frequency-Inverse Document Frequency):** Improves upon BoW by weighing words. Words that appear frequently in one document but rarely across all documents get higher scores (e.g., highlighting keywords). Still sparse.
    """)

with col2:
    st.subheader("Modern (Dense) Approaches")
    st.markdown("""
    * **Word2Vec:** Uses predictive neural networks (CBOW/Skip-gram) to learn dense vectors that capture deep semantic meaning.
    * **GloVe (Global Vectors):** Uses global matrix factorization (co-occurrence matrices) rather than local prediction to generate dense word embeddings.
    * **Contextual Embeddings (BERT):** The state-of-the-art. Unlike Word2Vec/GloVe where "bank" always has the same vector, BERT dynamically calculates the vector based on the surrounding sentence context.
    """)

st.divider()

col3, col4 = st.columns(2)

with col3:
    st.header("2. Vocabulary Reduction")
    st.markdown("""
    When dealing with large text corpora, the unique vocabulary can easily exceed 1,000,000 words. This causes memory issues and sparse matrices. **Vocabulary reduction** is essential:
    
    * **Stop Word Removal:** Stripping out highly frequent, low-meaning words like "the", "is", "at", "which".
    * **Stemming & Lemmatization:** Converting variations of words (running, runs, ran) into a single base root (run).
    * **Min/Max Frequency Thresholds:** Discarding words that appear less than 5 times (likely typos/rare) or more than 10,000 times (likely grammar particles).
    * **Subword Tokenization (BPE):** Splitting rare words into pieces (e.g., "unhappiness" $\\rightarrow$ "un", "happi", "ness"). Used by modern LLMs to handle infinite vocabularies with a small fixed token list!
    """)

with col4:
    st.header("3. Dimensionality Reduction in NLP")
    st.markdown("""
    While vocabulary reduction reduces the *number of rows* in our dataset, **dimensionality reduction** reduces the *size of the vectors* themselves.
    
    * **SVD & LSA (Latent Semantic Analysis):** Mathematically factors a massive sparse TF-IDF matrix into smaller dense matrices, extracting "latent" topics.
    * **PCA (Principal Component Analysis):** Similar to SVD, it finds the axes of maximum variance to compress data into fewer dimensions.
    * **t-SNE / UMAP:** Advanced non-linear techniques used strictly for *visualization*. They compress 300-dimensional Word2Vec embeddings down to exactly 2 or 3 dimensions so humans can plot them on a scatter graph to see semantic clusters!
    """)

st.divider()

st.header("💻 Interactive Practical: Vocabulary Reduction Simulator")
st.markdown("Type a messy sentence below and see how classical NLP pipelines apply **Vocabulary Reduction** to shrink the required matrix size before converting the text to numbers!")

with st.container(border=True):
    raw_text = st.text_area("Enter raw text:", value="The incredibly fast foxes were quickly running and jumping over the very lazy dogs!")
    
    if st.button("Apply Vocabulary Reduction"):
        st.write("---")
        
        # Mock logic
        words = raw_text.lower().replace("!", "").replace(".", "").replace(",", "").split()
        original_vocab = list(set(words))
        
        # 1. Stop words
        stop_words = {"the", "and", "over", "very", "were"}
        no_stop = [w for w in original_vocab if w not in stop_words]
        
        # 2. Lemmatization (Mock)
        lemma_map = {"foxes": "fox", "running": "run", "jumping": "jump", "dogs": "dog", "quickly": "quick", "incredibly": "incredible"}
        lemmatized = list(set([lemma_map.get(w, w) for w in no_stop]))
        
        c5, c6 = st.columns(2)
        with c5:
            st.error(f"### Original Vocabulary (Size: {len(original_vocab)})")
            st.write(original_vocab)
            st.caption("If we used Bag of Words on this, our vector would have this many dimensions.")
            
        with c6:
            st.success(f"### Reduced Vocabulary (Size: {len(lemmatized)})")
            st.write(lemmatized)
            st.caption("By removing stop words and lemmatizing, we drastically shrank the vector size without losing the core semantic meaning of the sentence!")
