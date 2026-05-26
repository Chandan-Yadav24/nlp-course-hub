from modules.ui_helper import setup_ui
setup_ui()
import streamlit as st
import numpy as np
import pandas as pd

st.title("Introduction to Semantics & Vector Semantics")

col1, col2 = st.columns(2)

with col1:
    st.header("What is Semantics?")
    st.markdown("""
    **Semantics** is the branch of linguistics that studies the meaning of words, phrases, and sentences. It explores how words relate to each other and how meaning changes in different contexts.
    
    ### Importance in NLP
    Understanding semantics is crucial in Natural Language Processing because:
    * It enhances **machine translation** and **sentiment analysis**.
    * It improves **search engines** by understanding user intent, not just exact keywords.
    * It helps **chatbots** and **virtual assistants** interpret natural language queries fluidly.
    * It enables better text **summarization** and **question-answering** systems.
    """)

with col2:
    st.header("What is Vector Semantics?")
    st.markdown("""
    **Vector semantics** is a method of representing words as mathematical arrays of numbers (vectors). This allows algorithms to process meaning based on word relationships, rather than relying on strict predefined rules.
    
    ### Core Concept
    Vector semantics represents words in a multi-dimensional space, where **similar words are placed closer together**. These vectors are derived from analyzing massive text corpora and identifying statistical patterns in word usage (how often words appear near each other).
    """)

st.divider()

st.header("Advantages over Traditional Representations")
st.markdown("""
Traditional methods treated words as isolated dictionary entries. Vector representations revolutionize this by:

1. **Capturing Meaning and Context:** Unlike dictionary-based approaches, vector representations encode word meaning based on actual, dynamic usage in text.
2. **Handling Synonyms and Similarity:** Words with similar meanings (like 'happy' and 'joyful') have mathematically close vector representations, allowing for genuine semantic understanding.
3. **Supporting Deep Learning:** These dense, continuous representations are the crucial foundation for neural network models in NLP applications like translation (Transformers) and text generation (LLMs).
4. **Scalability:** Can process vast amounts of text data efficiently, seamlessly adapting to different languages and specialized domains.
""")

st.divider()

st.header("💻 Interactive Practical: Vector Similarity")
st.markdown("Let's look at a simplified 2D vector space. Traditional NLP treats 'King', 'Monarch', and 'Apple' as completely unrelated IDs. Vector semantics places them on a graph where meaning equals distance!")

with st.container(border=True):
    st.write("### 2D Word Vector Playground")
    
    # Mock 2D coordinates for some words
    mock_vectors = {
        "King": [0.8, 0.9],
        "Queen": [0.75, 0.85],
        "Monarch": [0.85, 0.8],
        "Apple": [0.1, 0.2],
        "Banana": [0.15, 0.1],
        "Car": [0.9, 0.1],
        "Bus": [0.85, 0.15]
    }
    
    # Calculate cosine similarity manually for the UI
    def cosine_sim(v1, v2):
        dot = np.dot(v1, v2)
        norm1 = np.linalg.norm(v1)
        norm2 = np.linalg.norm(v2)
        return dot / (norm1 * norm2)
        
    st.write("Select a target word to see how mathematically 'close' it is to other words in the vector space.")
    target = st.selectbox("Select Target Word:", list(mock_vectors.keys()))
    
    if target:
        target_vec = np.array(mock_vectors[target])
        
        results = []
        for word, vec in mock_vectors.items():
            if word != target:
                sim = cosine_sim(target_vec, np.array(vec))
                results.append({"Word": word, "Similarity Score (0 to 1)": round(sim, 4)})
                
        # Sort by most similar
        results = sorted(results, key=lambda x: x["Similarity Score (0 to 1)"], reverse=True)
        
        df = pd.DataFrame(results)
        
        col3, col4 = st.columns([1, 2])
        
        with col3:
            st.write(f"**Target: {target}**")
            st.write(f"Vector: `{mock_vectors[target]}`")
            
        with col4:
            st.dataframe(df, use_container_width=True, hide_index=True)
            
        top_match = df.iloc[0]["Word"]
        st.success(f"Notice how **{target}** has a very high similarity score with **{top_match}** because their vectors point in the same direction! Traditional symbolic NLP would have scored their similarity as 0.")
