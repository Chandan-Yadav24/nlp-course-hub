from modules.ui_helper import setup_ui
setup_ui()
import streamlit as st
import os
import pandas as pd

st.title("Computational Morphology & POS Tagging")

st.markdown("""
Computational morphology and parts-of-speech tagging are two fundamental concepts in natural language processing (NLP) that play crucial roles in analyzing and understanding text data. Let's break down each concept.
""")

image1_path = "assets/morphology_pos.png"
if os.path.exists(image1_path):
    st.image(image1_path, use_container_width=True, caption="Morphological Analysis and POS Tagging")

st.divider()

col1, col2 = st.columns(2)

with col1:
    st.header("1. Computational Morphology")
    st.markdown("""
    Morphology deals with the internal structure of words and how they are formed from smaller meaningful units called **morphemes**. Computational morphology involves using algorithms and techniques to analyze and process the morphological aspects of words in digital text.
    
    **Key components include:**
    
    * **Tokenization:** Breaking text into individual words or tokens. This step is essential for further analysis because many NLP tasks operate on a word-level basis. 
    * **Stemming:** The process of reducing words to their base or root form. For example, *"running"* and *"ran"* would both be reduced to *"run"*. Stemming helps in normalizing words to their common form, improving retrieval and classification. 
    * **Lemmatization:** Similar to stemming, but instead of just chopping off prefixes or suffixes, lemmatization maps words to their true dictionary base form, or *lemma*. For example, *"am"*, *"are"*, and *"is"* all get mapped to *"be"*. It is preferred when accurate word forms are needed. 
    * **Morphological Analysis:** Identifying and categorizing the morphemes in a word, including prefixes, suffixes, roots, and inflections. Crucial for tasks like machine translation. 
    * **Compound Analysis:** Breaking down complex compound words (formed by combining multiple words) into their constituent parts for better understanding.
    """)

with col2:
    st.header("2. Parts-of-Speech (POS) Tagging")
    st.markdown("""
    Parts-of-speech tagging, also known as grammatical tagging, is the process of assigning a grammatical category (such as noun, verb, adjective, etc.) to each word in a sentence. It provides critical syntactic structure information.
    
    POS tagging involves using machine learning algorithms or rule-based approaches to analyze the context of each word and assign the appropriate tag.
    
    **Example:** 
    In the sentence *"The cat is sleeping"*, the word *"cat"* would be tagged as a noun (**NN**), *"is"* as a verb (**VB**), and *"sleeping"* as a verb (**VBG**).
    
    **Some common POS tags include:**
    * Noun (**NN**) 
    * Verb (**VB**) 
    * Adjective (**JJ**) 
    * Adverb (**RB**) 
    * Pronoun (**PRP**) 
    * Determiner (**DT**) 
    * Conjunction (**CC**) 
    * Preposition (**IN**)
    
    POS tagging is a foundational component used in tasks ranging from text analysis to machine translation and sentiment analysis.
    """)

st.info("Thus, computational morphology and parts-of-speech tagging are essential techniques in natural language processing, enabling machines to understand and process human language more effectively.")

st.divider()

st.header("💻 Interactive Practical: Morphology & POS Simulator")
st.markdown("Let's see these concepts in action! Type a sentence below to simulate tokenization, stemming, lemmatization, and POS tagging.")

with st.container(border=True):
    user_text = st.text_input("Enter a sentence:", value="The cats are running quickly!")
    
    if st.button("Analyze Pipeline"):
        if user_text:
            # Mock NLP Pipeline for simulation
            import re
            tokens = re.findall(r"[\w']+|[.,!?;]", user_text)
            
            # Simple mock dictionaries to simulate stem/lemma/POS
            mock_stem = {"cats": "cat", "are": "ar", "running": "run", "quickly": "quickli", "the": "the"}
            mock_lemma = {"cats": "cat", "are": "be", "running": "run", "quickly": "quickly", "the": "the"}
            mock_pos = {"the": "DT", "cats": "NNS", "cat": "NN", "are": "VBP", "is": "VBZ", "running": "VBG", "quickly": "RB", "!": ".", ".": "."}
            
            results = []
            for t in tokens:
                t_lower = t.lower()
                stem = mock_stem.get(t_lower, t_lower)
                lemma = mock_lemma.get(t_lower, t_lower)
                pos = mock_pos.get(t_lower, "NN") # default noun
                results.append({"Token": t, "Stem": stem, "Lemma": lemma, "POS Tag": pos})
                
            df = pd.DataFrame(results)
            
            st.write("### NLP Pipeline Results")
            st.dataframe(df, use_container_width=True, hide_index=True)
            
            st.write("### Observations")
            st.markdown("- Notice how **Stemming** can sometimes produce non-words (like *'quickli'* or *'ar'*), while **Lemmatization** maps to valid dictionary words (like *'be'*).")
            st.markdown("- The **POS Tag** column reveals the grammatical structure (*DT* for determiner, *NNS* for plural noun, etc.).")
            
        else:
            st.warning("Please enter a sentence.")
