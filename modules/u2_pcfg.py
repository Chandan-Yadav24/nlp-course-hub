from modules.ui_helper import setup_ui
setup_ui()
import streamlit as st
import pandas as pd

st.title("Probabilistic Context-Free Grammar (PCFG)")

st.markdown("""
A **Probabilistic Context-Free Grammar (PCFG)** is an extension of a traditional context-free grammar (CFG) that associates probabilities with grammar rules. 

In PCFGs, each grammar rule is assigned a probability, representing the likelihood of generating a particular production rule given its parent non-terminal symbol. PCFGs are commonly used in NLP for tasks such as syntactic parsing, where they provide a probabilistic framework for modeling the syntactic structure of natural language sentences.
""")

st.divider()

st.header("Key Characteristics and Components")

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    **1. Production Rules**
    Like traditional CFGs, PCFGs consist of a set of production rules defining how non-terminal symbols expand into terminal symbols or other non-terminals. The key difference is that each rule has an associated probability.
    
    **2. Probabilities**
    Probabilities are assigned based on observed frequencies in a training corpus (Treebank). The probability of a rule (e.g. $NP \\rightarrow Det \\ N$) is estimated as its relative frequency compared to all other rules expanding from that same parent ($NP$). Therefore, all probabilities for rules expanding a specific non-terminal must sum to $1.0$.
    
    **3. Parsing**
    PCFGs are used in probabilistic parsing algorithms, such as the *Probabilistic CKY algorithm*, to determine the most likely parse tree. The probability of an entire parse tree is simply the product of the probabilities of all the production rules used in that tree.
    """)

with col2:
    st.markdown("""
    **4. Ambiguity**
    PCFGs provide a principled framework for handling ambiguity. Because each production rule is associated with a probability, the parser considers multiple possible parse trees and selects the most likely one based on the combined probabilities of its constituent rules.
    
    **5. Training**
    PCFGs are trained on annotated corpora (Treebanks). The probabilities of production rules are estimated from the frequencies of rule occurrences using techniques such as *Maximum Likelihood Estimation (MLE)*.
    
    **6. Evaluation**
    The performance of PCFG-based parsing is evaluated using standard metrics such as Parsing Accuracy, Precision, Recall, and F1 score against gold-standard annotations in test data.
    """)

st.info("PCFGs provide a flexible and expressive framework for capturing the syntactic structure of natural language sentences while incorporating probabilistic information to handle uncertainty and ambiguity.")

st.divider()

st.header("💻 Interactive Practical: PCFG Rule Probabilities")
st.markdown("In a PCFG, all rules expanding from the **same parent non-terminal** must have probabilities that sum exactly to **1.0**. Let's simulate adjusting probabilities for a Noun Phrase (NP) based on observed frequencies in a mock corpus.")

with st.container(border=True):
    st.write("### Grammar Rules for NP (Noun Phrase)")
    st.markdown("Adjust the frequency of how often these NP structures appeared in your training data. The PCFG probabilities will calculate automatically!")
    
    col3, col4 = st.columns(2)
    
    with col3:
        # Frequencies
        freq_1 = st.number_input("Count of [NP -> Determiner Noun] (e.g. 'the cat')", min_value=0, value=500, step=10)
        freq_2 = st.number_input("Count of [NP -> Pronoun] (e.g. 'she')", min_value=0, value=300, step=10)
        freq_3 = st.number_input("Count of [NP -> Proper Noun] (e.g. 'London')", min_value=0, value=200, step=10)
        
    with col4:
        total_freq = freq_1 + freq_2 + freq_3
        
        if total_freq == 0:
            st.error("Total frequency cannot be 0.")
        else:
            prob_1 = freq_1 / total_freq
            prob_2 = freq_2 / total_freq
            prob_3 = freq_3 / total_freq
            
            # Display resulting PCFG rules
            st.write("### Resulting PCFG Probabilities")
            df = pd.DataFrame({
                "Production Rule": ["NP -> Det N", "NP -> Pronoun", "NP -> Proper Noun"],
                "Probability P(rule | NP)": [f"{prob_1:.3f}", f"{prob_2:.3f}", f"{prob_3:.3f}"]
            })
            st.dataframe(df, use_container_width=True, hide_index=True)
            
            st.success(f"**Total Probability sum:** {prob_1 + prob_2 + prob_3:.1f}")
            st.caption("Notice how the relative frequency automatically enforces that the probabilities sum to 1.0. This is the core of Maximum Likelihood Estimation (MLE) in PCFGs!")
