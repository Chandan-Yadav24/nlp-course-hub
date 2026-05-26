from modules.ui_helper import setup_ui
setup_ui()
import streamlit as st
import os
import pandas as pd

st.title("Tagset")

st.markdown("""
A **tagset** refers to a predefined set of part-of-speech tags used in natural language processing (NLP) tasks like parts-of-speech tagging. Tagsets provide a standardized way to represent different grammatical categories and syntactic features of words in a language.
""")

image1_path = "assets/tagset_concept.png"
if os.path.exists(image1_path):
    st.image(image1_path, use_container_width=True, caption="Concept of a POS Tagset mapping words to categories")

st.divider()

col1, col2 = st.columns(2)

with col1:
    st.header("1. Structure of a Tagset")
    st.markdown("""
    Tagsets vary across languages and NLP frameworks, but they generally include tags for common parts of speech such as:
    * Nouns
    * Verbs
    * Adjectives
    * Adverbs
    * Pronouns
    * Prepositions
    * Conjunctions
    * Determiners
    
    Additionally, tagsets may include tags for specific morphological features, **tense**, **aspect**, **mood**, **case**, **gender**, **number**, and other linguistic attributes depending on the language and the level of detail required for the task at hand.
    
    Different NLP tasks and applications may require different levels of granularity in tagsets. For example, some applications may only need basic part-of-speech tags, while others may require detailed morphological or syntactic information.
    """)

with col2:
    st.header("2. The Penn Treebank Tagset")
    st.markdown("""
    The **Penn Treebank tagset** is one of the most widely used tagsets in English language processing. It provides a detailed breakdown of word functions.
    
    For example, it distinguishes between base form verbs and past tense verbs, or singular vs plural nouns.
    
    **Common Examples:**
    * **NN:** Singular noun *(e.g., dog, computer)*
    * **NNS:** Plural noun *(e.g., dogs, computers)*
    * **VB:** Base form verb *(e.g., run, eat)*
    * **VBD:** Past tense verb *(e.g., ran, ate)*
    * **JJ:** Adjective *(e.g., happy, quick)*
    * **RB:** Adverb *(e.g., quickly, well)*
    * **PRP:** Personal pronoun *(e.g., I, you, she)*
    * **IN:** Preposition *(e.g., in, on, at)*
    * **CC:** Coordinating conjunction *(e.g., and, but, or)*
    * **DT:** Determiner *(e.g., the, a, an)*
    """)

st.info("Overall, tagsets serve as a standardized way to represent linguistic information in a computationally tractable format, enabling NLP systems to analyze and process text data effectively.")

st.divider()

st.header("💻 Interactive Practical: Tagset Explorer")
st.markdown("Select a tag from the Penn Treebank tagset to see its definition and common examples!")

with st.container(border=True):
    # Mock data for the explorer
    tagset_data = {
        "NN (Singular Noun)": {"desc": "A noun that refers to one person, place, thing, or idea.", "ex": "cat, tree, happiness, computer"},
        "NNS (Plural Noun)": {"desc": "A noun that refers to more than one person, place, thing, or idea.", "ex": "cats, trees, computers"},
        "VB (Verb, Base Form)": {"desc": "The uninflected form of a verb.", "ex": "eat, sleep, run, jump"},
        "VBD (Verb, Past Tense)": {"desc": "A verb indicating an action completed in the past.", "ex": "ate, slept, ran, jumped"},
        "JJ (Adjective)": {"desc": "A word that describes or modifies a noun.", "ex": "quick, brown, happy, tall"},
        "RB (Adverb)": {"desc": "A word that modifies a verb, adjective, or other adverb.", "ex": "quickly, very, gracefully, yesterday"},
        "PRP (Personal Pronoun)": {"desc": "A word that takes the place of a noun, referring to a specific person or thing.", "ex": "I, me, you, he, him, she, it, they"},
        "IN (Preposition)": {"desc": "A word governing, and usually preceding, a noun or pronoun and expressing a relation to another word.", "ex": "in, under, towards, before"},
        "CC (Coordinating Conjunction)": {"desc": "A word that connects words, phrases, or clauses of equal rank.", "ex": "and, but, or, nor, for, yet, so"},
        "DT (Determiner)": {"desc": "A modifying word that determines the kind of reference a noun or noun group has.", "ex": "the, a, an, this, that, these"}
    }
    
    selected_tag = st.selectbox("Select a POS Tag:", list(tagset_data.keys()))
    
    info = tagset_data[selected_tag]
    
    st.write("---")
    col3, col4 = st.columns([1, 2])
    with col3:
        tag_abbr = selected_tag.split(" ")[0]
        st.markdown(f"<h1 style='text-align: center; color: #ff4b4b; margin: 0;'>{tag_abbr}</h1>", unsafe_allow_html=True)
    with col4:
        st.subheader("Description")
        st.write(info["desc"])
        st.subheader("Examples")
        st.code(info["ex"])
