from modules.ui_helper import setup_ui
setup_ui()
import streamlit as st
import numpy as np

st.title("Measuring Similarity")

st.markdown("""
Since words are represented as vectors, we can measure their similarity using mathematical distance metrics. These metrics help NLP algorithms identify words with similar meanings.
""")

st.divider()

col1, col2 = st.columns(2)

with col1:
    st.header("1. Similarity Measures in Vector Spaces")
    st.markdown("""
    Similarity measures determine exactly how mathematically "close" two word vectors are to each other in the high-dimensional space.
    
    They are the backbone of NLP tasks like search engines, recommendation systems, and sentiment analysis.
    
    ### 📐 Cosine Similarity
    * **Measures the angle** between two vectors, ignoring their magnitude (length).
    * **Ranges from -1 to 1:**
      * `1` = Exactly similar (pointing in the same direction)
      * `0` = Orthogonal (unrelated)
      * `-1` = Opposite meaning
    * Highly preferred in NLP because word frequency (magnitude) doesn't distort the semantic similarity.
    """)

with col2:
    st.header("2. Distance Measures & Applications")
    st.markdown("""
    ### 📏 Euclidean Distance
    * **Measures the straight-line distance** between the tips of two word vectors.
    * Less effective for high-dimensional data (due to the *curse of dimensionality*), but useful for certain classification clustering tasks.
    
    ### 🚀 Applications of Similarity Measures
    * **Word Clustering:** Groups similar words together for topic modeling.
    * **Semantic Search:** Enhances search engines to return relevant conceptual results, not just exact keyword matches.
    * **Machine Translation:** Helps map words with similar meanings across different languages.
    * **Chatbots & Virtual Assistants:** Improves understanding of user queries by matching them to known intents.
    """)

st.divider()

st.header("💻 Interactive Practical: Cosine vs Euclidean Simulator")
st.markdown("Let's see how both metrics behave! Adjust the coordinates of two 2D vectors and see how the mathematical distance changes.")

with st.container(border=True):
    col3, col4 = st.columns(2)
    
    with col3:
        st.subheader("Vector A")
        a_x = st.slider("A: X Coordinate", -10.0, 10.0, 5.0)
        a_y = st.slider("A: Y Coordinate", -10.0, 10.0, 5.0)
        
    with col4:
        st.subheader("Vector B")
        b_x = st.slider("B: X Coordinate", -10.0, 10.0, 5.0)
        b_y = st.slider("B: Y Coordinate", -10.0, 10.0, 8.0)
        
    st.write("---")
    
    # Calculate
    vec_a = np.array([a_x, a_y])
    vec_b = np.array([b_x, b_y])
    
    # Euclidean
    euclidean_dist = np.linalg.norm(vec_a - vec_b)
    
    # Cosine
    norm_a = np.linalg.norm(vec_a)
    norm_b = np.linalg.norm(vec_b)
    
    if norm_a == 0 or norm_b == 0:
        cosine_sim = 0.0 # Handle zero vector
    else:
        cosine_sim = np.dot(vec_a, vec_b) / (norm_a * norm_b)
        
    col5, col6 = st.columns(2)
    
    with col5:
        st.metric(label="Euclidean Distance (Lower is closer)", value=f"{euclidean_dist:.3f}")
        st.caption("Straight line distance. Great for physical space, poor for high-dimensional text.")
        
    with col6:
        st.metric(label="Cosine Similarity (-1 to 1)", value=f"{cosine_sim:.3f}")
        st.caption("Angle between vectors. The absolute gold standard for measuring word meaning in NLP!")
