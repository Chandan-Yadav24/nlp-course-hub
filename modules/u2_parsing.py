from modules.ui_helper import setup_ui
setup_ui()
import streamlit as st
import os
import time

st.title("Parsing Basic Concepts")

st.markdown("""
**Parsing** is the process of analyzing the syntactic structure of a sentence according to the rules of a formal grammar. It's a fundamental task in natural language processing (NLP) and computational linguistics. 

Two common parsing strategies are **Top-Down parsing** and **Bottom-Up parsing**.
""")

image1_path = "assets/parsing_strategies.png"
if os.path.exists(image1_path):
    st.image(image1_path, use_container_width=True, caption="Top-Down vs Bottom-Up Parsing Strategies")

st.divider()

col1, col2 = st.columns(2)

with col1:
    st.header("1. Top-Down Parsing")
    st.markdown("""
    In top-down parsing (also known as *predictive parsing*), the parser starts with the highest-level rule of the grammar (often the start symbol 'S') and recursively applies production rules to generate the input sentence. 
    
    The parser attempts to match the input sentence against the expected structure defined by the grammar rules, starting from the top and working down towards the leaves of the parse tree.
    
    ### Key Characteristics:
    1. **Predictive:** It predicts which production rules to apply based on the current input and expected structure.
    2. **Depth-first:** It typically follows a depth-first search strategy, exploring one branch at a time until a match is found or backtracking is required.
    3. **Leftmost Derivation:** It aims to construct a leftmost derivation, where the leftmost non-terminal symbol is always expanded first.
    
    **Common Algorithms:**
    * Recursive Descent Parsing
    * LL Parsing (Left-to-right, Leftmost derivation)
    """)

with col2:
    st.header("2. Bottom-Up Parsing")
    st.markdown("""
    In bottom-up parsing, the parser starts with the input sentence and attempts to build up the parse tree by repeatedly applying production rules in reverse. 
    
    It starts from the terminal symbols (leaves) and works upwards towards the root. The parser identifies substrings that match the right-hand side of grammar rules and replaces them with corresponding non-terminal symbols.
    
    ### Key Characteristics:
    1. **Shift-Reduce:** Typically uses a shift-reduce strategy, shifting input symbols onto a stack until a production rule can be reduced.
    2. **Rightmost Derivation:** Aims to construct a rightmost derivation in reverse, expanding the rightmost non-terminal first.
    3. **Efficiency:** Can be more efficient than top-down parsing for certain grammars, especially ambiguous ones or those containing left recursion.
    
    **Common Algorithms:**
    * Shift-Reduce Parsing
    * LR Parsing (Left-to-right, Rightmost derivation)
    """)

st.info("In summary, **top-down parsing** starts from the root and works downwards, while **bottom-up parsing** starts from the leaves and works upwards. The choice of parsing algorithm depends on the complexity of the grammar and efficiency requirements.")

st.divider()

st.header("💻 Interactive Practical: Parsing Strategy Visualizer")
st.markdown("Let's simulate the high-level steps a parser takes for the sentence: **'The cat sat'**.")

with st.container(border=True):
    strategy = st.radio("Choose a Parsing Strategy to Simulate:", ["Top-Down Parsing", "Bottom-Up Parsing"], horizontal=True)
    
    if st.button(f"Simulate {strategy}"):
        st.write("---")
        st.write(f"### Simulating: {strategy}")
        
        # Simple simulated steps
        if strategy == "Top-Down Parsing":
            steps = [
                "1. Start with Root Symbol: [S]",
                "2. Apply Rule (S -> NP VP): [NP, VP]",
                "3. Expand Leftmost NP (NP -> Det N): [Det, N, VP]",
                "4. Match 'The': ['The', N, VP]",
                "5. Match 'cat': ['The', 'cat', VP]",
                "6. Expand VP (VP -> V): ['The', 'cat', V]",
                "7. Match 'sat': ['The', 'cat', 'sat']",
                "✅ Goal Reached! Sentence matches expected structure."
            ]
        else:
            steps = [
                "1. Read Input Sequence: ['The', 'cat', 'sat']",
                "2. Shift 'The'. Reduce (Det -> 'The'): [Det, 'cat', 'sat']",
                "3. Shift 'cat'. Reduce (N -> 'cat'): [Det, N, 'sat']",
                "4. Reduce (NP -> Det N): [NP, 'sat']",
                "5. Shift 'sat'. Reduce (V -> 'sat'): [NP, V]",
                "6. Reduce (VP -> V): [NP, VP]",
                "7. Reduce (S -> NP VP): [S]",
                "✅ Goal Reached! Reached Root Symbol [S]."
            ]
            
        progress_bar = st.progress(0)
        status_text = st.empty()
        
        for i, step in enumerate(steps):
            time.sleep(0.5) # Simulate work
            progress_bar.progress((i + 1) / len(steps))
            status_text.markdown(f"**Step {i+1}:** {step}")
            
        st.success("Parsing Complete!")
