from modules.ui_helper import setup_ui
setup_ui()
import streamlit as st

st.title("Concept of Word Sense")

st.markdown("""
### Definition and Importance of Word Sense
**Word sense** refers to the specific meaning of a word in a given context. 

Many words have multiple meanings—a phenomenon known as **polysemy**—which makes NLP tasks highly complex. Understanding word sense is critical for machine translation, search engines, and chatbots to function properly.

*For example, the word **"bank"** can mean:*
* 🏦 **Financial institution:** *"He deposited money in the bank."*
* 🏞️ **Riverbank:** *"She sat on the bank of the river."*
""")

st.divider()

col1, col2 = st.columns(2)

with col1:
    st.header("1. Word Sense Disambiguation (WSD)")
    st.markdown("""
    **WSD** is the algorithmic process of determining the correct meaning of a word based on its context.
    
    It is the core solution to polysemy in NLP applications.
    
    *Examples:*
    * *"I went to the **bank** to withdraw money."* $\\rightarrow$ Financial bank
    * *"The fish swam near the **bank**."* $\\rightarrow$ Riverbank
    """)
    
    st.header("2. Applications and Challenges")
    st.markdown("""
    ✅ **Applications:**
    * **Machine Translation:** Ensures accurate translations (e.g. translating 'bank' to the correct Spanish word 'banco' vs 'orilla').
    * **Information Retrieval:** Improves search results by distinguishing word meanings.
    * **Chatbots:** Enhances responses by interpreting context correctly.
    
    ❌ **Challenges:**
    * **Deep Ambiguity:** Some sentences have unclear meanings even for humans!
    * **Lack of Labeled Data:** Supervised WSD methods require massive, painstakingly annotated datasets.
    """)

with col2:
    st.header("3. Techniques for WSD")
    st.markdown("""
    #### 📖 Dictionary-Based Methods
    * Uses predefined word meanings from digital dictionaries like **WordNet**.
    * Matches the surrounding context words with the definitions in the dictionary (e.g. *Lesk Algorithm*).
    
    #### 🤖 Supervised Machine Learning
    * Uses labeled datasets where word meanings are predefined.
    * Highly effective but incredibly resource-intensive to gather the training data.
    
    #### 🌌 Unsupervised Methods
    * Clusters words based on context *without* predefined labels.
    * Uses algorithms like LSA and Word2Vec to group meanings purely based on statistical co-occurrence.
    
    #### 🧬 Hybrid Approaches
    * Combines multiple techniques for better accuracy, pairing dictionaries with machine learning models.
    """)

st.divider()

st.header("💻 Interactive Practical: WSD Context Analyzer")
st.markdown("Let's simulate a Word Sense Disambiguation algorithm! Choose an ambiguous word and a context sentence, and see how the algorithm uses contextual clues to determine the exact meaning.")

with st.container(border=True):
    # Mock data
    wsd_data = {
        "bank": {
            "sentences": [
                "I need to deposit this check at the bank.",
                "We set up a picnic on the grassy bank.",
                "You can bank on me to help you out!"
            ],
            "senses": [
                ("Financial Institution", "🏦", "Clues: 'deposit', 'check'"),
                ("Sloping land near water", "🏞️", "Clues: 'grassy', 'picnic'"),
                ("To rely on someone (Verb)", "🤝", "Clues: 'can', 'on me'")
            ]
        },
        "apple": {
            "sentences": [
                "I ate a crisp, delicious apple for a snack.",
                "Apple announced their new iPhone today."
            ],
            "senses": [
                ("A round fruit", "🍎", "Clues: 'ate', 'crisp', 'snack'"),
                ("A technology company", "💻", "Clues: 'announced', 'iPhone'")
            ]
        },
        "mouse": {
            "sentences": [
                "The cat chased the mouse across the floor.",
                "I bought a new wireless mouse for my laptop."
            ],
            "senses": [
                ("A small rodent", "🐁", "Clues: 'cat', 'chased', 'floor'"),
                ("A computer input device", "🖱️", "Clues: 'wireless', 'laptop'")
            ]
        }
    }
    
    col3, col4 = st.columns([1, 2])
    with col3:
        word = st.selectbox("Select an ambiguous word:", list(wsd_data.keys()))
    with col4:
        sentence = st.selectbox("Select a context sentence:", wsd_data[word]["sentences"])
        
    st.write("---")
    
    if st.button("Run WSD Algorithm", use_container_width=True):
        # Find index of sentence
        idx = wsd_data[word]["sentences"].index(sentence)
        sense, icon, clues = wsd_data[word]["senses"][idx]
        
        st.success(f"### Disambiguated Sense: {icon} **{sense}**")
        st.info(f"**Contextual Processing:** The WSD algorithm analyzed the surrounding words and found {clues}.")
