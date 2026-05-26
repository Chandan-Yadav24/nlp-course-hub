from modules.ui_helper import setup_ui
setup_ui()
import streamlit as st

st.title("Introduction to Semantics")

st.markdown("""
**Semantics** refers to the study of meaning in language. It helps computers understand human language by analyzing the relationships between words and their context. 

Traditional methods of representing words relied on symbolic or rule-based approaches (e.g. treating every word as a distinct, isolated ID). However, recent advancements in NLP have introduced **vector-based representations** (often called word embeddings), which enable much more effective language modeling by capturing meaning and context mathematically.
""")

st.divider()

st.header("💻 Interactive Conceptualizer: Symbolic vs Vector Representation")
st.markdown("Let's compare how traditional symbolic NLP understands words versus modern vector-based NLP.")

with st.container(border=True):
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("1. Symbolic (Traditional)")
        st.write("Words are just isolated IDs or dictionary keys. They have no relationship to each other.")
        st.code('''
# The computer sees these as completely unrelated
word_id("king") = 1004
word_id("queen") = 9021

Similarity(1004, 9021) = 0
        ''', language="python")
        
    with col2:
        st.subheader("2. Vector-based (Modern)")
        st.write("Words are arrays of numbers (vectors) in a multi-dimensional space, capturing meaning.")
        st.code('''
# The computer sees related concepts grouped together
vector("king")  = [0.9, 0.1, 0.8]
vector("queen") = [0.9, 0.2, 0.9]

Similarity(king, queen) = High
        ''', language="python")

st.info("In the upcoming modules, we will dive deep into how these dense mathematical vectors are created and used!")
