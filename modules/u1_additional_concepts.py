from modules.ui_helper import setup_ui
setup_ui()
import streamlit as st
import os

st.title("Additional NLP Concepts")

st.markdown("""
In this section, we'll cover several important supplementary concepts that bridge traditional text analytics with modern deep learning NLP approaches.
""")

st.header("1. Concepts of Text Mining")

st.subheader("What is Text Mining?")
st.markdown("""
**Text Mining** (or Text Data Mining) is the process of deriving high-quality, actionable information from text. It involves discovering patterns and trends through statistical pattern learning and natural language processing. Unlike standard search (which just finds documents), text mining aims to extract previously unknown insights.
""")

st.subheader("Unstructured Data in Text Mining")
st.markdown("""
The majority of text data in the real world (emails, social media posts, reviews, articles) is **unstructured**. 
* **Structured Data:** Highly organized, typically residing in relational databases (rows and columns).
* **Unstructured Data:** Lacks a predefined data model. Text mining essentially acts as a bridge, transforming unstructured text into a structured format (like a matrix of token counts or word embeddings) so that machine learning algorithms can analyze it.
""")

image1_path = "assets/text_mining_concept.png"
if os.path.exists(image1_path):
    st.image(image1_path, use_container_width=True, caption="Transforming Unstructured Data into Insights")

st.divider()

st.header("2. Unidirectional and Bidirectional RNNs")
st.markdown("""
When processing sequences like text, the direction in which the network reads the data matters.
""")

st.subheader("Unidirectional RNNs")
st.markdown("""
* Processes the sequence strictly from left to right (or start to end).
* The hidden state at time step $t$ only contains information from the past (time steps $< t$) and the present.
* **Limitation:** It cannot use future context to understand a current word. (e.g., in "He said the bark of the tree...", the word "bark" is ambiguous until we read "tree").
""")

st.subheader("Bidirectional RNNs (BiRNNs)")
st.markdown("""
* Processes the sequence in both directions simultaneously: one layer reads left-to-right, and another reads right-to-left.
* The outputs of both layers are concatenated.
* **Advantage:** The representation of a word at time $t$ has full context from both the past (left) and the future (right) words in the sequence.
""")

image2_path = "assets/rnn_bidirectional.png"
if os.path.exists(image2_path):
    st.image(image2_path, use_container_width=True, caption="Comparison of Uni vs Bi-directional RNNs")

st.divider()

st.header("3. Why is Regularization important in Logistic Regression?")
st.markdown("""
Logistic regression is a fundamental algorithm often used in NLP for text classification (like spam detection or sentiment analysis). However, text data often results in very high-dimensional feature spaces (e.g., thousands of unique vocabulary words).

**Importance of Regularization (L1 / L2 Penalty):**
* **Prevents Overfitting:** In high-dimensional spaces, a model can easily memorize the training data, capturing noise instead of true patterns. Regularization shrinks the coefficients of less important words towards zero.
* **Handles Multicollinearity:** When features (words) are highly correlated, regularization stabilizes the model weights.
* **Feature Selection (L1):** L1 regularization (Lasso) can drive weights of irrelevant words exactly to zero, effectively performing feature selection and creating a simpler, more interpretable model.
""")

st.divider()

st.header("4. Named Entity Recognition (NER)")
st.markdown("""
**Named Entity Recognition (NER)** is an information extraction task that seeks to locate and classify named entities mentioned in unstructured text into pre-defined categories such as person names, organizations, locations, medical codes, time expressions, quantities, monetary values, percentages, etc.
""")

image3_path = "assets/ner_concept.png"
if os.path.exists(image3_path):
    st.image(image3_path, use_container_width=True, caption="Concept of Named Entity Recognition")

st.divider()

st.header("💻 Interactive Practical: NER Simulator")
st.markdown("Let's simulate how a Named Entity Recognition model works! Type a sentence containing names of people, cities, or organizations.")

with st.container(border=True):
    user_text = st.text_input("Enter a sentence to extract entities:", value="Sundar Pichai is the CEO of Google, located in California.")
    
    if user_text:
        # Mock NER logic for simulation purposes
        # A real system would use spaCy or a trained transformer model
        import re
        
        # Simple mock dictionary to simulate model knowledge
        mock_entities = {
            "sundar": "PERSON", "pichai": "PERSON", "elon": "PERSON", "musk": "PERSON",
            "google": "ORG", "apple": "ORG", "microsoft": "ORG", "openai": "ORG",
            "california": "LOC", "new york": "LOC", "paris": "LOC", "london": "LOC", "india": "LOC"
        }
        
        words = re.findall(r"[\w]+|[.,!?;]", user_text)
        
        st.write("### Recognized Entities:")
        
        found_any = False
        html_out = ""
        
        for w in words:
            clean_w = w.lower()
            if clean_w in mock_entities:
                found_any = True
                tag = mock_entities[clean_w]
                color = "#ff4b4b" if tag == "PERSON" else "#0068c9" if tag == "ORG" else "#29b09d"
                html_out += f'<span style="background-color: {color}; color: white; padding: 2px 6px; border-radius: 4px; margin: 0 2px;">{w} <span style="font-size: 0.7em; font-weight: bold;">{tag}</span></span> '
            else:
                html_out += f'{w} '
                
        if found_any:
            st.markdown(f'<div style="line-height: 2.5; padding: 10px; background-color: rgba(255,255,255,0.05); border-radius: 5px;">{html_out}</div>', unsafe_allow_html=True)
            st.caption("Note: This is a simplified simulation using a predefined list. Real NER models use context (like bidirectional RNNs!) to determine entity types dynamically.")
        else:
            st.info("No entities recognized from the mock database. Try adding names like 'Google', 'Elon Musk', or 'Paris'!")
