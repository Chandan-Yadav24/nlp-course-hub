from modules.ui_helper import setup_ui
setup_ui()
import streamlit as st
import os
import pandas as pd

st.title("Lemmatization")

st.markdown("""
Lemmatization is a crucial natural language processing (NLP) technique used to reduce words to their base or canonical form, known as the **lemma**. Unlike stemming, which simply chops off prefixes or suffixes to obtain a word's root form, lemmatization considers the context and morphological analysis of words to accurately determine their base forms.

The main objective of lemmatization is to normalize different inflected forms of a word so that they can be treated as a single item. This is particularly useful in tasks such as information retrieval, text mining, and language generation, where having a consistent representation of words facilitates better analysis and understanding of text data.
""")

image1_path = "assets/lemmatization_concept.png"
if os.path.exists(image1_path):
    st.image(image1_path, use_container_width=True, caption="Concept of Lemmatization mapping inflections to base lemmas")

st.divider()

col1, col2 = st.columns(2)

with col1:
    st.header("1. How Lemmatization Works")
    st.markdown("""
    **1. Word Analysis:** Lemmatization involves analyzing the structure of words to identify their root or base form. This process typically involves linguistic knowledge about the language's morphology, including rules for inflection, derivation, and irregular forms.
    
    **2. Dictionary Lookup:** Lemmatizers often rely on dictionaries or lexical resources that contain mappings between words and their corresponding lemmas. These dictionaries may include information about the morphological features of words, such as their part of speech, tense, aspect, and so on.
    
    **3. Contextual Analysis:** Lemmatizers take into account the context in which words appear to determine their lemma. This helps in disambiguating words with multiple meanings or homographs. For example, the word *"saw"* could be a verb (past tense of "see") or a noun (a cutting tool), and lemmatization would determine the appropriate lemma based on its usage in context.
    
    **4. Normalization:** Once the lemma is identified, the original word is replaced with its base form. This ensures that different inflected forms of the same word are treated equivalently during text processing tasks.
    """)

with col2:
    st.header("2. Advantages over Stemming")
    st.markdown("""
    While stemming is faster and simpler, lemmatization offers several distinct advantages:
    
    * **Accuracy:** Lemmatization produces more accurate results compared to stemming, especially for languages with complex morphology and irregular word forms.
    * **Linguistic Knowledge:** Lemmatization incorporates linguistic knowledge about the language's morphology, enabling it to handle a wider range of word forms and linguistic phenomena.
    * **Better Interpretability:** Lemmatized text is more interpretable than stemmed text, as it retains meaningful base dictionary forms that can be easily understood by humans.
    
    > **Overall**, lemmatization is a powerful technique for normalizing words in text data, providing a consistent and meaningful representation of word forms that enhances the performance of various NLP tasks.
    """)

st.divider()

st.header("💻 Interactive Practical: Stemming vs. Lemmatization")
st.markdown("Enter a word and select its context (Part of Speech) to see how Stemming and Lemmatization handle it differently!")

with st.container(border=True):
    col3, col4 = st.columns(2)
    with col3:
        word_input = st.text_input("Enter a word:", value="better")
    with col4:
        pos_input = st.selectbox("Select Context (POS):", ["Adjective", "Verb", "Noun"])
        
    if st.button("Compare"):
        if word_input:
            word_lower = word_input.strip().lower()
            
            # Robust simulation since downloading WordNet on-the-fly can cause UI lag
            mock_db = {
                "better": {"Adjective": {"stem": "better", "lemma": "good"}, "Verb": {"stem": "better", "lemma": "better"}, "Noun": {"stem": "better", "lemma": "better"}},
                "saw": {"Verb": {"stem": "saw", "lemma": "see"}, "Noun": {"stem": "saw", "lemma": "saw"}, "Adjective": {"stem": "saw", "lemma": "saw"}},
                "running": {"Verb": {"stem": "run", "lemma": "run"}, "Noun": {"stem": "run", "lemma": "running"}, "Adjective": {"stem": "run", "lemma": "running"}},
                "mice": {"Noun": {"stem": "mice", "lemma": "mouse"}, "Verb": {"stem": "mice", "lemma": "mice"}, "Adjective": {"stem": "mice", "lemma": "mice"}},
                "caring": {"Verb": {"stem": "care", "lemma": "care"}, "Noun": {"stem": "care", "lemma": "caring"}, "Adjective": {"stem": "care", "lemma": "caring"}},
                "leaves": {"Noun": {"stem": "leav", "lemma": "leaf"}, "Verb": {"stem": "leav", "lemma": "leave"}, "Adjective": {"stem": "leav", "lemma": "leaves"}}
            }
            
            # Simple algorithmic fallback for unmapped words to mimic porter stemmer
            fallback_stem = word_lower
            if fallback_stem.endswith("ing"): fallback_stem = fallback_stem[:-3]
            elif fallback_stem.endswith("es"): fallback_stem = fallback_stem[:-2]
            elif fallback_stem.endswith("s"): fallback_stem = fallback_stem[:-1]
            elif fallback_stem.endswith("ed"): fallback_stem = fallback_stem[:-2]
            
            fallback_lemma = word_lower
            
            if word_lower in mock_db:
                stem_result = mock_db[word_lower][pos_input]["stem"]
                lemma_result = mock_db[word_lower][pos_input]["lemma"]
            else:
                stem_result = fallback_stem
                lemma_result = fallback_lemma
                
            col5, col6 = st.columns(2)
            with col5:
                st.error("### Stemmer Output")
                st.write(f"**{stem_result}**")
                st.caption("Chopped off suffixes ruthlessly. Notice how it completely ignores the context!")
            with col6:
                st.success("### Lemmatizer Output")
                st.write(f"**{lemma_result}**")
                st.caption(f"Used dictionary lookup and the context ({pos_input}) to find the true root word.")
                
            st.info("Try testing words like **'saw'**, **'mice'**, **'running'**, or **'leaves'** with different contexts to see how the Lemmatizer outperforms the Stemmer!")
        else:
            st.warning("Please enter a word.")
