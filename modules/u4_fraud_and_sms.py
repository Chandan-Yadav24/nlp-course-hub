from modules.ui_helper import setup_ui
setup_ui()
import streamlit as st
import time

st.title("Handling Frauds and SMS")

st.markdown("""
Handling frauds and SMS (Short Message Service) in Natural Language Processing (NLP) involves combining multiple techniques to detect fraudulent activities and process high-volume, noisy text messages effectively.
""")

st.divider()

col1, col2 = st.columns(2)

with col1:
    st.header("1. Fraud Detection with NLP")
    st.markdown("""
    To detect fraud, NLP systems analyze the actual *text* of transactions, emails, and account notes.
    
    * 📑 **Text Classification:** Uses models (SVM, Random Forests, RNNs) to classify interactions as *fraudulent* or *legitimate*.
    * 📉 **Anomaly Detection:** Identifies unusual textual patterns (unexpected language or descriptions).
    * 🏷️ **Named Entity Recognition (NER):** Extracts suspicious names, locations, and monetary amounts.
    * 🎭 **Sentiment Analysis:** Analyzes the emotional tone. Fraud often exhibits forced *aggression*, *desperation*, or *deception*.
    * 📂 **Topic Modeling:** Uncovers underlying themes to identify emerging fraud trends.
    """)
    
    with st.expander("🏦 Case Study: Banking Institution"):
        st.markdown("""
        **Goal:** Detect fraudulent transactions via descriptions.
        1. **Preprocessing:** Clean text, Tokenize, Normalize.
        2. **Feature Extraction:** TF-IDF, Word Embeddings.
        3. **Model Training:** Train Logistic Regression/Neural Nets.
        4. **Evaluation:** Assess Accuracy, Precision, Recall, F1.
        5. **Deployment:** Flag transactions in real-time.
        """)

with col2:
    st.header("2. SMS Processing with NLP")
    st.markdown("""
    SMS messages are notoriously noisy (slang, emojis, abbreviations). NLP is used to clean and route these messages efficiently.
    
    * 🧹 **Text Preprocessing:** Removes noise (emojis, special characters) and normalizes text via stemming/lemmatization.
    * 🏷️ **NER:** Extracts relevant dates, times, locations, and product names from the short text.
    * 🔀 **Intent Classification:** Routes messages to categories (e.g., Inquiries vs Complaints).
    * 🤖 **Response Generation (NLG):** Auto-generates appropriate replies based on the intent.
    * 🔑 **Keyword Extraction:** Triggers specific database actions based on found keywords.
    """)
    
    with st.expander("📱 Case Study: Telecommunications Company"):
        st.markdown("""
        **Goal:** Process SMS messages for customer support.
        1. **Preprocessing:** Noise removal, Tokenization, Lemmatization.
        2. **NER:** Extract entities (dates, locations, products).
        3. **Intent Classification:** Categorize into Complaints, Inquiries, etc.
        4. **Response Generation:** Auto-reply via NLG.
        5. **Keyword Extraction:** Trigger specific actions.
        """)

st.divider()

st.header("Pipeline Architecture Flowchart")
st.markdown("The diagram below illustrates the parallel processing steps involved in both Fraud Detection and standard SMS handling, from initial data input to final deployment.")

st.markdown("""
```mermaid
graph TD
    subgraph Fraud Detection Pipeline
        F1[Transaction Descriptions Text] --> F2[Preprocessing: Cleaning, Tokenization]
        F2 --> F3[Feature Extraction: TF-IDF, Embeddings]
        F3 --> F4[Model Training: Logistic Regression, NN]
        F4 --> F5[Model Evaluation]
        F5 --> F6((Real-Time Deployment))
    end

    subgraph SMS Processing Pipeline
        S1[Raw SMS Messages] --> S2[Preprocessing: Noise Removal, Lemmatization]
        S2 --> S3[Named Entity Recognition]
        S3 --> S4[Intent Classification]
        S4 --> S5[Response Generation NLG]
        S4 --> S6[Keyword Extraction]
    end
```
""")

st.divider()

st.header("💻 Interactive Practical: SMS Phishing & Fraud Detector")
st.markdown("Let's simulate a banking Fraud Detection model. Type in an SMS message below to see if the NLP model flags it as an anomaly!")

with st.container(border=True):
    user_sms = st.text_input(
        "Enter an SMS or Transaction description:", 
        value="URGENT: Your bank account has been locked. Click here to verify your identity immediately: http://bit.ly/bank-auth"
    )
    
    if st.button("Run Fraud Detection", type="primary"):
        st.write("---")
        with st.spinner("Running Preprocessing, Feature Extraction, and Classification..."):
            time.sleep(1.2)
            
        sms_lower = user_sms.lower()
        
        # Mock logic to detect fraud based on common phishing/fraud indicators
        is_fraud = False
        reasons = []
        
        if any(word in sms_lower for word in ["urgent", "immediately", "locked", "suspended"]):
            is_fraud = True
            reasons.append("🚨 **Sentiment Analysis:** Detected abnormal forced urgency/desperation.")
        if any(word in sms_lower for word in ["http", "bit.ly", "click here", "link"]):
            is_fraud = True
            reasons.append("🚨 **Anomaly Detection:** Suspicious external URL found in text payload.")
        if any(word in sms_lower for word in ["verify", "password", "ssn", "identity"]):
            is_fraud = True
            reasons.append("🚨 **Topic Modeling:** Message aligns with known 'Credential Harvesting' topics.")
            
        if is_fraud:
            st.error("### 🛑 FRAUD DETECTED")
            st.markdown("The NLP pipeline flagged this message as highly suspicious based on the following extracted features:")
            for r in reasons:
                st.write(r)
        else:
            st.success("### ✅ LEGITIMATE")
            st.markdown("No linguistic anomalies or aggressive semantic tones were detected. Transaction/SMS appears safe.")
