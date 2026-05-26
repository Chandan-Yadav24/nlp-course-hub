from modules.ui_helper import setup_ui
setup_ui()
import streamlit as st
import pandas as pd

st.title("Syntactic Parsing: CKY Parsing")

st.markdown("""
The **CKY (Cocke-Kasami-Younger) algorithm** is a dynamic programming algorithm used for syntactic parsing in computational linguistics. Specifically, CKY parsing is commonly applied to parse context-free grammars (CFGs) and determine the most likely parse tree for a given sentence.
""")

st.divider()

col1, col2 = st.columns(2)

with col1:
    st.header("How CKY Parsing Works")
    
    st.markdown("""
    ### 1. Initialization
    * **Chart Data Structure:** Initialize a 2D table (chart) where each cell corresponds to a substring of the input sentence. Each cell will store partial parse information.
    * **Terminal Symbols:** For each word in the input, find all grammar rules that produce that word and store them in the corresponding diagonal cell of the chart.
    
    ### 2. Filling the Chart
    * **Iterate:** Iterate over substrings of increasing length, from shorter to longer.
    * **Split:** For each substring of length $k$, consider all possible ways to split it into two smaller substrings. 
    * **Combine:** For each division, look for grammar rules (like $A \\rightarrow BC$) that combine constituents from the two parts.
    * **Store Probabilities:** If a rule is found, compute its probability and store the constituent $A$ in the corresponding chart cell.
    
    ### 3. Backtracking
    * **Find Parse:** Once filled, the highest probability parse can be found by backtracking through the chart.
    * **Root to Leaves:** Starting from the top cell (representing the entire sentence), recursively select the highest probability constituent down to the bottom cells.
    * **Result:** This yields the optimal parse tree for the sentence!
    """)

with col2:
    st.header("Key Features & Properties")
    
    st.markdown("""
    #### ⏱️ Efficiency
    The CKY algorithm has a time complexity of $\\mathcal{O}(n^3 \\cdot |G|)$, where $n$ is the length of the input sentence and $|G|$ is the size of the grammar. This makes it highly efficient for parsing long sentences using large grammars compared to naive approaches.
    
    #### 🎲 Probabilistic Parsing
    CKY parsing naturally extends to *probabilistic* parsing (using Probabilistic Context-Free Grammars, or PCFGs). By assigning probabilities to rules, the algorithm dynamically computes and tracks the most probable constituent parts.
    
    #### 🔀 Ambiguity Handling
    Natural language is deeply ambiguous (e.g. "I saw the man with the telescope"). CKY handles this beautifully by evaluating *all* possible parse trees in its 2D chart, ultimately selecting the single most likely tree during the backtracking phase.
    """)

st.info("Overall, the CKY parsing algorithm is a powerful and efficient technique for syntactic parsing, widely used to extract structural meaning from text data.")

st.divider()

st.header("💻 Interactive Practical: CKY Chart Visualizer")
st.markdown("The core of CKY is its 2D dynamic programming chart. Enter a short sentence below to visualize how the **Initialization Phase** sets up the bottom diagonal of the CKY chart before it starts combining words upwards!")

with st.container(border=True):
    user_sent = st.text_input("Enter a short sentence (3-6 words):", value="the cat sat")
    
    if st.button("Initialize CKY Chart"):
        if user_sent:
            words = user_sent.strip().split()
            n = len(words)
            
            if n > 8:
                st.warning("Please keep the sentence short (under 8 words) so the chart fits on screen!")
            else:
                # Create a mock NxN chart
                chart = [["" for _ in range(n)] for _ in range(n)]
                
                # Mock dictionary for terminal POS initialization
                mock_lexicon = {
                    "the": "Det", "a": "Det", "an": "Det",
                    "cat": "N", "dog": "N", "telescope": "N", "man": "N",
                    "sat": "V", "saw": "V", "ate": "V",
                    "with": "P", "on": "P", "in": "P",
                    "quickly": "Adv"
                }
                
                # Fill the diagonal (Initialization phase)
                for i in range(n):
                    word = words[i].lower()
                    pos = mock_lexicon.get(word, "UNK") # Unknown word fallback
                    chart[i][i] = f"{pos} -> '{words[i]}'"
                
                # For UI display, it's customary to show CKY as an upper triangular matrix
                df = pd.DataFrame(chart, columns=[f"j={x+1}" for x in range(n)], index=[f"i={x}" for x in range(n)])
                
                # Replace empty strings with blanks for cleaner UI
                df = df.replace("", "-")
                
                st.write("---")
                st.write("### Initialized CKY Chart (Upper Triangular)")
                st.dataframe(df, use_container_width=True)
                
                st.markdown("""
                **What happens next?** 
                The algorithm will now loop through the empty cells above the diagonal. For example, to fill cell `(i=0, j=2)`, it will look at combinations of cell `(0,1)` and cell `(1,2)` to see if a grammar rule like `NP -> Det N` exists to combine them!
                """)
        else:
            st.warning("Please enter a sentence.")
