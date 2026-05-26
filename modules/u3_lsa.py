from modules.ui_helper import setup_ui
setup_ui()
import streamlit as st
import pandas as pd

st.title("SVD and Latent Semantic Analysis (LSA)")

st.markdown("""
Before modern neural network embeddings like Word2Vec, NLP relied heavily on linear algebra to discover meaning. The core technique behind this is **Latent Semantic Analysis (LSA)**, which is powered by **Singular Value Decomposition (SVD)**.
""")

st.divider()

col1, col2 = st.columns(2)

with col1:
    st.header("1. Singular Value Decomposition (SVD)")
    st.markdown("""
    SVD is a mathematical technique used to reduce the dimensionality of data while preserving the most important information. It is a generalization of Eigen decomposition for rectangular matrices.
    
    It decomposes a large matrix $A$ (like a Term-Document matrix) into three smaller matrices:
    
    ### $$A = U \\Sigma V^T$$
    
    * **$U$ (Left Singular Vectors):** Represents the relationship between *Documents* and latent topics.
    * **$\\Sigma$ (Sigma):** A diagonal matrix with singular values, representing the *importance* (weight) of each dimension/topic.
    * **$V^T$ (Right Singular Vectors):** Represents the relationship between *Words* and latent topics.
    
    **Application:** It transforms the original sparse data space into a dense, reduced space where hidden patterns become clearer, removing noise and redundancy.
    """)

with col2:
    st.header("2. Latent Semantic Analysis (LSA)")
    st.markdown("""
    **LSA** is simply the application of SVD to a term-document matrix to extract hidden (latent) relationships between words and documents.
    
    ### Implementation Steps
    1. Construct a term-document matrix from a large corpus.
    2. Apply SVD to decompose the matrix.
    3. Truncate the matrices (keep only the top $k$ singular values in $\\Sigma$).
    4. Use the reduced, dense representation for document similarity and topic modeling.
    
    ### Pros and Cons
    ✅ **Advantages:**
    * Reduces noise and improves generalization.
    * Captures deeper semantic relationships (helps find synonyms).
    * Highly useful for document clustering and search algorithms.
    
    ❌ **Limitations:**
    * Computationally very expensive for massive datasets.
    * Lacks context awareness (cannot distinguish between "bank" of a river and "bank" for money).
    * Struggles with real-time, dynamic NLP tasks.
    """)

st.divider()

st.header("💻 Interactive Practical: SVD Dimensionality Visualizer")
st.markdown("Let's simulate how SVD breaks down a Term-Document matrix into $U$, $\\Sigma$, and $V^T$, and how 'Truncation' reduces dimensions!")

with st.container(border=True):
    # Inputs
    col3, col4, col5 = st.columns(3)
    with col3:
        m_docs = st.number_input("Number of Documents (Rows)", min_value=10, max_value=1000, value=100)
    with col4:
        n_words = st.number_input("Number of Words (Cols)", min_value=10, max_value=5000, value=500)
    with col5:
        max_k = min(m_docs, n_words)
        k_topics = st.slider("Select 'k' Latent Topics (Truncation)", 1, max_k, max_k // 2)

    st.write("---")
    if st.button("Simulate SVD Decomposition"):
        st.write(f"### Original Matrix $A$")
        st.info(f"**Shape:** `({m_docs} x {n_words})` $\\rightarrow$ Highly sparse, lots of noise.")
        
        st.write("### Decomposed Matrices (Truncated to $k$ topics)")
        
        c1, c2, c3 = st.columns(3)
        with c1:
            st.markdown("#### Matrix $U$")
            st.write("*(Document-Topic)*")
            st.success(f"**Shape:** `({m_docs} x {k_topics})`")
        with c2:
            st.markdown("#### Matrix $\\Sigma$")
            st.write("*(Topic Importance)*")
            st.success(f"**Shape:** `({k_topics} x {k_topics})`")
        with c3:
            st.markdown("#### Matrix $V^T$")
            st.write("*(Topic-Word)*")
            st.success(f"**Shape:** `({k_topics} x {n_words})`")
            
        st.write("---")
        st.markdown(f"**The Magic of LSA:** By keeping only the top **{k_topics}** topics, we throw away the mathematical 'noise'. The resulting dense matrices capture the *true* underlying semantic concepts linking the {n_words} words and {m_docs} documents together!")
