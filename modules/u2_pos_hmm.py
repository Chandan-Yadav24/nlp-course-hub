from modules.ui_helper import setup_ui
setup_ui()
import streamlit as st
import os
import pandas as pd

st.title("POS Tagging using HMM")

st.markdown("""
Part-of-speech (POS) tagging using **Hidden Markov Models (HMMs)** is a classic probabilistic approach in natural language processing. HMMs model sequences of observations (words) based on a sequence of hidden states (part-of-speech tags).
""")

image1_path = "assets/pos_hmm_concept.png"
if os.path.exists(image1_path):
    st.image(image1_path, use_container_width=True, caption="HMM for POS Tagging: Hidden States (Tags) emitting Observations (Words)")

st.divider()

st.header("How POS Tagging using HMMs Works")

st.markdown("""
### 1. Training Phase
* **Corpus Preparation:** A tagged corpus is prepared where each word in a sentence is tagged with its corresponding part-of-speech label.
* **Model Construction:** From the tagged corpus, we estimate two key probabilities:
    * **Transition Probabilities:** The probability of moving from one POS tag to another (e.g., how likely is a Noun to follow an Adjective).
    * **Emission Probabilities:** The probability of observing a specific word given a POS tag (e.g., how likely is the tag 'Noun' to emit the word 'cat').

### 2. Initialization
* **Initial State Probabilities:** The probability of starting a sentence with each POS tag, estimated based on the frequency of each tag appearing at the beginning of sentences in the training corpus.
""")

st.markdown("""
### 3. Decoding Phase (Viterbi Algorithm)
Given an input sentence, the goal is to find the most likely sequence of POS tags. We use the **Viterbi Algorithm** to do this efficiently.
* **Observations:** Take the input sentence as a sequence of visible observations.
* **Initialization:** Start by calculating probabilities for each possible tag at the first word, based on the emission and initial state probabilities.
* **Recursion:** For each subsequent word, compute the probability of transitioning from each possible previous tag to the current tag, factoring in both transition and emission probabilities. Keep track of the *most likely path* leading to each tag.
* **Termination:** After computing probabilities for the last word, find the sequence with the highest overall probability.
* **Backtracking:** Trace back through the most likely path found during recursion to determine the final sequence of POS tags.

### 4. Output
The sequence of POS tags determined during the decoding phase is output as the final result.

> **Limitations:** While HMM-based POS tagging provides a strong baseline, it has difficulties handling long-range dependencies and capturing semantic information compared to modern Neural Sequence models.
""")

st.divider()

st.header("💻 Interactive Practical: HMM Viterbi Decoder Simulator")
st.markdown("Let's simulate the math behind HMMs! Imagine we are trying to tag the word **'saw'** in a sentence. It could be a Noun (a tool) or a Verb (past tense of see).")

with st.container(border=True):
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Mock HMM Probabilities")
        st.write("**Previous Tag:** Pronoun (PRP)")
        st.write("**Current Word:** 'saw'")
        
        st.write("---")
        st.write("📈 **Transition Probabilities (from PRP):**")
        t_verb = st.slider("PRP -> Verb Transition Prob", 0.0, 1.0, 0.8)
        t_noun = st.slider("PRP -> Noun Transition Prob", 0.0, 1.0, 0.2)
        
    with col2:
        st.write("---")
        st.write("🗣️ **Emission Probabilities (for 'saw'):**")
        e_verb = st.slider("Verb emitting 'saw'", 0.0, 1.0, 0.4)
        e_noun = st.slider("Noun emitting 'saw'", 0.0, 1.0, 0.1)
        
    st.write("---")
    if st.button("Run Viterbi Path Calculation"):
        prob_verb_path = t_verb * e_verb
        prob_noun_path = t_noun * e_noun
        
        col3, col4 = st.columns(2)
        with col3:
            st.info("### Option A: It's a Verb")
            st.write(f"Transition * Emission = {t_verb} * {e_verb}")
            st.write(f"**Path Probability:** {prob_verb_path:.3f}")
        
        with col4:
            st.info("### Option B: It's a Noun")
            st.write(f"Transition * Emission = {t_noun} * {e_noun}")
            st.write(f"**Path Probability:** {prob_noun_path:.3f}")
            
        st.write("---")
        if prob_verb_path > prob_noun_path:
            st.success(f"**Conclusion:** The Viterbi algorithm chooses **Verb** because {prob_verb_path:.3f} > {prob_noun_path:.3f}!")
        elif prob_noun_path > prob_verb_path:
            st.success(f"**Conclusion:** The Viterbi algorithm chooses **Noun** because {prob_noun_path:.3f} > {prob_verb_path:.3f}!")
        else:
            st.warning("It's a tie! The model is confused.")
