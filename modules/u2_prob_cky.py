from modules.ui_helper import setup_ui
setup_ui()
import streamlit as st

st.title("Probabilistic CKY Parsing of PCFGs")

st.markdown("""
**Probabilistic CKY parsing** of Probabilistic Context-Free Grammars (PCFGs) is an extension of the classic CKY algorithm. It handles PCFGs where each grammar rule is associated with a probability indicating its likelihood of occurrence. 

This approach allows us to compute the probabilities of entire parse trees and select the single most likely parse tree for a given sentence.
""")

st.divider()

col1, col2 = st.columns(2)

with col1:
    st.header("How Probabilistic CKY Works")
    
    st.markdown("""
    ### 1. Initialization
    * **Chart Setup:** Initialize a 2D table where each cell corresponds to a substring of the input sentence. 
    * **Terminals:** For each word, find all grammar rules that produce that word and store them in the chart's diagonal cells **along with their probabilities**.
    
    ### 2. Filling the Chart
    * **Iterate:** Iterate over substrings of increasing length.
    * **Split & Combine:** For a substring of length *k*, try all possible splits into two smaller parts (*i* and *j*). Look for grammar rules like $A \\rightarrow BC$ that combine constituents from these two parts.
    * **Compute Probabilities:** If a rule is found, compute the probability of $A$ based on:
      `Probability(A) = Probability(B) * Probability(C) * Probability(A -> BC)`
    * **Store Max:** Store the *highest probability* and its corresponding constituent in the chart cell.
    
    ### 3. Backtracking
    * **Find Parse:** Once the chart is filled, the highest probability parse is found by backtracking.
    * **Root to Leaves:** Start from the top cell and recursively follow the pointers for the highest probability constituents until reaching the bottom cells.
    """)

with col2:
    st.header("Key Features & Properties")
    
    st.markdown("""
    #### 🎲 Probabilistic Parsing
    Probabilistic CKY parsing computes the total probabilities of parse trees strictly based on the probabilities of the production rules used in each parse.
    
    #### 🔀 Ambiguity Handling
    The algorithm handles ambiguity seamlessly by considering *all* possible parse trees in the 2D chart, ultimately selecting the most likely one based on the probabilities computed during parsing.
    
    #### ⏱️ Efficiency
    The time complexity of probabilistic CKY parsing remains $\\mathcal{O}(n^3 \\cdot |G|)$ — identical to traditional CKY parsing. This makes it efficient for parsing long sentences even with large PCFGs.
    """)

st.info("Overall, probabilistic CKY parsing is a powerful and efficient technique for syntactic parsing in NLP. It provides a principled framework for modeling syntactic structure while incorporating probabilistic information to handle uncertainty and ambiguity.")

st.divider()

st.header("💻 Interactive Practical: CKY Probability Math")
st.markdown("The core of Probabilistic CKY is calculating the combined probability when two constituents merge into a larger one. Use the sliders to simulate the math: `P(A) = P(A -> BC) * P(B) * P(C)`")

with st.container(border=True):
    st.write("### Simulating a Chart Cell Calculation")
    st.markdown("Imagine we are combining a Noun Phrase (**NP**) and a Verb Phrase (**VP**) to form a full Sentence (**S**).")
    
    col3, col4, col5 = st.columns(3)
    
    with col3:
        p_b = st.slider("Probability of NP (B)", 0.0, 1.0, 0.5, format="%.3f")
        st.caption("P(NP) from cell (0, 2)")
    with col4:
        p_c = st.slider("Probability of VP (C)", 0.0, 1.0, 0.4, format="%.3f")
        st.caption("P(VP) from cell (2, 5)")
    with col5:
        p_rule = st.slider("Probability of Rule (S -> NP VP)", 0.0, 1.0, 0.9, format="%.3f")
        st.caption("P(Rule) from PCFG Grammar")
        
    st.write("---")
    if st.button("Calculate Cell Probability"):
        p_a = p_b * p_c * p_rule
        
        st.success("### Calculation Result")
        st.markdown(f"**$P(S)$** = $P(NP)$ $\\times$ $P(VP)$ $\\times$ $P(S \\rightarrow NP\\ VP)$")
        st.markdown(f"**$P(S)$** = `{p_b:.3f}` $\\times$ `{p_c:.3f}` $\\times$ `{p_rule:.3f}`")
        st.markdown(f"### **Final Probability in Cell:** `{p_a:.5f}`")
        
        st.info("The algorithm performs this exact multiplication millions of times to fill the 2D chart, always saving the combination that yields the highest final number!")
