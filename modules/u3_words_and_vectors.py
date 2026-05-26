from modules.ui_helper import setup_ui
setup_ui()
import streamlit as st
import numpy as np
import pandas as pd

st.title("Words and Vectors")

st.markdown("""
In Natural Language Processing (NLP), words must be converted into a numerical format for machine learning models to process them. This is achieved through **vector representations**, where each word is mathematically mapped to a specific coordinate in a high-dimensional space.
""")

st.divider()

col1, col2 = st.columns(2)

with col1:
    st.header("1. One-Hot Encoding")
    st.markdown("""
    This is the simplest, traditional method of representing words. Each word in a vocabulary is represented as a unique binary vector where only its specific index position is marked as `1`, and all other positions are `0`.
    
    *Example for a vocabulary of [cat, dog, bird]:*
    * cat  = `[1, 0, 0]`
    * dog  = `[0, 1, 0]`
    * bird = `[0, 0, 1]`
    
    ### ❌ Limitations
    1. **High-dimensional & Sparse:** If your vocabulary has 50,000 words, every single word is represented by a vector of 50,000 numbers (mostly zeros), requiring immense storage and computation.
    2. **No Semantic Similarity:** Every word vector is completely orthogonal. The distance between "cat" and "dog" is exactly the same as the distance between "cat" and "refrigerator". Meaning is entirely lost.
    """)

with col2:
    st.header("2. Dense Vectors (Embeddings)")
    st.markdown("""
    To solve the issues of One-Hot encoding, modern NLP uses lower-dimensional, **dense numerical vectors** trained from large text corpora.
    
    Instead of 50,000 dimensions of mostly zeros, words are represented in a compact space (e.g., 100 to 300 dimensions) of continuous floating-point numbers.
    
    ### ✅ Advantages
    1. **Captures Meaning:** Similar words cluster together. Vectors capture mathematical relationships (e.g., *King - Man + Woman ≈ Queen*).
    2. **Compact & Efficient:** Much smaller memory footprint.
    
    ### Popular Techniques
    * **Word2Vec:** Predicts word relationships based on surrounding context.
    * **GloVe:** Captures global co-occurrence patterns in a corpus.
    * **FastText:** Extends embeddings to subword-level representations (n-grams), allowing it to guess vectors for unknown words.
    """)

st.info("By mapping words into a continuous high-dimensional vector space, similar concepts naturally cluster together based on meaning and context. This mathematical foundation is what allows modern AI models to perform complex text classification, translation, and generation.")

st.divider()

st.header("💻 Interactive Practical: One-Hot vs Dense Vectors")
st.markdown("Let's simulate the difference! Imagine a small vocabulary of 10 words. See how the computer represents a word using both techniques.")

with st.container(border=True):
    vocab = ["cat", "dog", "puppy", "kitten", "car", "bus", "truck", "apple", "banana", "orange"]
    
    # Mock dense embeddings (3D for simplicity)
    mock_dense = {
        "cat": [0.90, -0.21, 0.45],
        "dog": [0.85, -0.19, 0.50],
        "puppy": [0.88, -0.10, 0.55],
        "kitten": [0.92, -0.15, 0.48],
        "car": [-0.50, 0.80, 0.10],
        "bus": [-0.45, 0.85, 0.15],
        "truck": [-0.60, 0.90, 0.05],
        "apple": [0.10, 0.10, -0.90],
        "banana": [0.15, 0.12, -0.85],
        "orange": [0.12, 0.15, -0.88]
    }
    
    selected_word = st.selectbox("Select a word from the vocabulary:", vocab)
    
    if selected_word:
        word_idx = vocab.index(selected_word)
        
        # Build One Hot
        one_hot = [0] * len(vocab)
        one_hot[word_idx] = 1
        
        # Build Dense
        dense = mock_dense[selected_word]
        
        st.write("---")
        
        col3, col4 = st.columns(2)
        with col3:
            st.subheader("One-Hot Vector")
            st.code(str(one_hot), language="json")
            st.write(f"Size: `{len(vocab)}` dimensions")
            st.caption("Notice how it's just a single '1' and everything else is '0'. It knows nothing about the meaning of the word.")
            
        with col4:
            st.subheader("Dense Embedding Vector")
            st.code(str(dense), language="json")
            st.write(f"Size: `{len(dense)}` dimensions")
            st.caption("Notice how the numbers are continuous floats. If you click through 'cat', 'dog', and 'kitten', you'll see their dense vectors look mathematically very similar!")
