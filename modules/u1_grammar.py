from modules.ui_helper import setup_ui
setup_ui()
import streamlit as st
import os
import spacy
from spacy import displacy
import streamlit.components.v1 as components

@st.cache_resource
def load_spacy_model():
    return spacy.load("en_core_web_sm")

nlp = load_spacy_model()

st.title("Concepts of POS and Formal Grammar")

st.markdown("""
### 📑 Index
* [1. Parts of Speech (POS)](#parts-of-speech-pos)
* [2. Formal Grammar of English](#formal-grammar-of-english)
* [💻 **Interactive Practical: Dependency Parsing & POS**](#interactive-practical)
""")

st.divider()

image_path = "assets/nlp_grammar.png"
if os.path.exists(image_path):
    st.image(image_path, use_container_width=True, caption="Deconstructing sentences into grammatical blocks and parsing trees")

st.markdown("In the context of Natural Language Processing (NLP), the concepts of parts of speech (POS) and formal grammar of English play crucial roles in understanding and processing language data.")

st.markdown('<a id="parts-of-speech-pos"></a>', unsafe_allow_html=True)
st.header("1. Parts of Speech (POS)")

# Card View for POS
with st.container(border=True):
    st.markdown("""
    **POS Tagging:** In NLP, POS tagging involves assigning a specific part of speech tag to each word in a sentence. These tags represent the grammatical category or function of each word, such as noun, verb, adjective, adverb, etc. 
    * POS tagging is a foundational task in NLP and is used in various downstream applications, including syntactic parsing, information extraction, and sentiment analysis. 
    
    **Word Sense Disambiguation:** POS information helps in disambiguating the meaning of words that have multiple senses. 
    * By considering the part of speech of a word in the context of a sentence, NLP systems can infer the correct sense of ambiguous words. 
    """)

st.markdown('<a id="formal-grammar-of-english"></a>', unsafe_allow_html=True)
st.header("2. Formal Grammar of English")

# Card View for Grammar
with st.container(border=True):
    st.markdown("""
    **Syntactic Parsing:** Formal grammar rules define the syntactic structure of sentences in English, specifying how words can be combined to form grammatically correct sentences. 
    * Syntactic parsing involves analyzing the syntactic structure of sentences based on these grammar rules. 
    * Techniques like constituency parsing and dependency parsing use formal grammar rules to parse sentences and extract their syntactic structure, which is useful for tasks like information extraction, question answering, and machine translation. 
    
    **Semantic Analysis:** While formal grammar primarily deals with syntax, it also influences semantic analysis in NLP. 
    * Semantic rules define how words and phrases combine to convey meaning in a sentence. 
    * Understanding the syntactic structure of sentences helps in interpreting their semantics, which is essential for tasks like sentiment analysis, named entity recognition, and text summarization.
    """)

st.info("💡 **Summary:** Parts of speech and formal grammar are foundational concepts in NLP that provide the structural and grammatical framework necessary for building robust systems capable of handling various linguistic tasks.")

st.divider()

st.markdown('<a id="interactive-practical"></a>', unsafe_allow_html=True)
st.header("💻 Interactive Practical: Syntactic Parsing Visualizer")
st.markdown("""
Let's apply **Formal Grammar** and **POS Tagging** in real-time. Enter a sentence below, and the AI will generate a **Dependency Parse Tree**, showing exactly how the words mathematically connect based on English grammar rules!
""")

with st.container(border=True):
    user_sentence = st.text_input("Enter a sentence to parse:", value="The quick brown fox jumps over the lazy dog.")

    if st.button("Generate Parse Tree"):
        if user_sentence:
            doc = nlp(user_sentence)
            
            # Create a nice layout
            col1, col2 = st.columns([1, 2])
            
            with col1:
                st.subheader("POS Tags")
                # Show POS in a small clean dataframe
                pos_data = [{"Word": t.text, "POS": t.pos_} for t in doc]
                st.dataframe(pos_data, use_container_width=True, hide_index=True)
                
            with col2:
                st.subheader("Grammar Dependency Tree")
                st.markdown("This tree represents the **Formal Grammar structure** (who acts on what).")
                # Generate HTML for the displacy tree
                html_tree = displacy.render(doc, style="dep", options={"distance": 100, "color": "#1E88E5", "bg": "#ffffff", "font": "Arial"})
                # Wrap it in a scrollable div
                html_code = f"<div style='overflow-x: auto; background-color: white; border-radius: 10px; padding: 10px; box-shadow: 0 4px 6px rgba(0,0,0,0.1);'>{html_tree}</div>"
                components.html(html_code, height=400, scrolling=True)
        else:
            st.warning("Please enter a valid sentence.")
