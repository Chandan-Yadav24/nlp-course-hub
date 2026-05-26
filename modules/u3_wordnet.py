from modules.ui_helper import setup_ui
setup_ui()
import streamlit as st

st.title("Introduction to WordNet")

st.markdown("""
**WordNet** is a massive lexical database for the English language developed at Princeton University. 

Instead of organizing words alphabetically like a standard dictionary, WordNet groups words into **synsets** (sets of synonyms that express the exact same concept). It is widely used in NLP because it provides incredibly rich semantic relationships between concepts.
""")

st.divider()

col1, col2 = st.columns(2)

with col1:
    st.header("1. Structure & Components")
    st.markdown("""
    WordNet specifically organizes words into four syntactic categories:
    * **Nouns:** Objects, entities, places (e.g., "dog", "city")
    * **Verbs:** Actions and processes (e.g., "run", "eat")
    * **Adjectives:** Properties and attributes (e.g., "happy", "large")
    * **Adverbs:** Modifications of actions (e.g., "quickly", "happily")
    
    Each word is linked to a **Synset** which contains:
    1. **Synonyms:** Words with identical/similar meanings.
    2. **Definitions:** Text explanation of meaning (a 'gloss').
    3. **Examples:** Sample sentences.
    """)
    
    st.header("3. Applications in NLP")
    st.markdown("""
    * **Information Retrieval:** Search for "automobile" returns "car" documents.
    * **Text Classification:** Helps distinguish concepts like "Apple" (fruit) vs "Apple" (company).
    * **Sentiment Analysis:** Analyzes positive/negative meaning directly from the dictionary.
    * **Word Sense Disambiguation:** Uses the *Lesk Algorithm* to compare definitions and find the correct context.
    """)

with col2:
    st.header("2. Semantic Relations")
    st.markdown("""
    WordNet connects synsets through a highly structured graph of relationships:
    
    * ✅ **Synonymy:** Same meaning (e.g., *big* $\\leftrightarrow$ *large*)
    * ✅ **Antonymy:** Opposite meaning (e.g., *hot* $\\leftrightarrow$ *cold*)
    * ✅ **Hypernymy (is-a):** Generalization (e.g., *dog* $\\rightarrow$ *animal*)
    * ✅ **Hyponymy (is-a):** Specialization (e.g., *sparrow* $\\rightarrow$ *bird*)
    * ✅ **Meronymy (part-of):** (e.g., *wheel* $\\rightarrow$ *car*)
    * ✅ **Holonymy (whole-of):** (e.g., *car* $\\rightarrow$ *engine*)
    * ✅ **Troponymy (manner-of):** For verbs (e.g., *whisper* is a type of *speak*)
    """)

st.divider()

st.header("💻 Interactive Practical: WordNet Graph Explorer")
st.markdown("Let's query a simulated WordNet database! Select a concept to see how it is deeply linked to other concepts via Semantic Relations.")

with st.container(border=True):
    mock_wordnet = {
        "Dog": {
            "Definition": "A member of the genus Canis (probably descended from the common wolf).",
            "Synonyms": "dog, domestic dog, Canis familiaris",
            "Hypernym (General)": "Canine $\\rightarrow$ Carnivore $\\rightarrow$ Mammal $\\rightarrow$ Animal",
            "Hyponym (Specific)": "German Shepherd, Bulldog, Poodle, Golden Retriever",
            "Meronym (Part-of)": "paw, tail, snout",
            "Antonym": "N/A"
        },
        "Car": {
            "Definition": "A motor vehicle with four wheels; usually propelled by an internal combustion engine.",
            "Synonyms": "car, auto, automobile, motorcar",
            "Hypernym (General)": "Motor vehicle $\\rightarrow$ Vehicle $\\rightarrow$ Transport",
            "Hyponym (Specific)": "SUV, Sedan, Convertible, Hatchback",
            "Meronym (Part-of)": "wheel, engine, steering wheel, bumper",
            "Antonym": "N/A"
        },
        "Happy": {
            "Definition": "Enjoying or showing or marked by joy or pleasure.",
            "Synonyms": "happy, joyful, contented, glad",
            "Hypernym (General)": "Emotion $\\rightarrow$ Feeling",
            "Hyponym (Specific)": "Euphoric, Ecstatic, Elated",
            "Meronym (Part-of)": "N/A",
            "Antonym": "Sad, Unhappy, Depressed"
        }
    }
    
    target = st.selectbox("Select a Word to explore:", list(mock_wordnet.keys()))
    
    if target:
        data = mock_wordnet[target]
        st.write("---")
        st.subheader(f"WordNet Entry: {target}")
        st.write(f"**Definition:** *{data['Definition']}*")
        
        c3, c4 = st.columns(2)
        with c3:
            st.success(f"**Synonyms (Synset):** {data['Synonyms']}")
            st.info(f"**Hypernyms (is-a):** {data['Hypernym (General)']}")
            st.warning(f"**Hyponyms (specifics):** {data['Hyponym (Specific)']}")
        with c4:
            st.error(f"**Meronyms (has-part):** {data['Meronym (Part-of)']}")
            st.error(f"**Antonyms:** {data['Antonym']}")
            
        st.caption("By structuring the English language like this, early NLP systems could 'reason' about the world. For example, if you ask for 'animals', the system knows to return 'dogs' because Dog is a Hyponym of Animal!")
