from modules.ui_helper import setup_ui
setup_ui()
import streamlit as st
import pandas as pd
import time

st.title("Speech Recognition & Customer Service")

st.markdown("""
### Commercial Use: Speech Recognition
Speech recognition involves converting spoken language directly into text (Speech-to-Text). As a commercial application of NLP, it transforms how businesses operate by powering:
* **Virtual Assistants:** Amazon Alexa, Apple Siri, and Google Assistant.
* **Call Centers:** Automated Interactive Voice Response (IVR) systems.
""")

st.divider()

col1, col2 = st.columns(2)

with col1:
    st.header("1. The Customer Service Evolution")
    st.markdown("""
    Customer service encompasses the help a company provides before, during, or after a purchase. Over the past decade, channels expanded from simple phone calls to emails, web portals, and social media (Twitter, Facebook).
    
    * **The Problem:** Research shows that nearly **75% of customers have experienced poor customer service**, often due to long wait times or unhelpful generic responses.
    * **The Solution:** Artificial Intelligence and NLP. They enable organizations to provide hyper-personalized offers and predictive, instant responses to resolve concerns automatically.
    """)

with col2:
    st.header("2. Business Advantages of NLP")
    st.markdown("""
    By integrating NLP into their customer relationship management (CRM) pipelines, businesses can:
    * Constantly analyze customer input to develop precise human-machine interactions.
    * Accelerate growth by handling infinite concurrent customer requests.
    * Increase customer retention by drastically lowering wait times.
    * Objectively measure customer satisfaction through bulk Sentiment Analysis.
    """)

st.divider()

st.header("3. Distribution of NLP in Customer Service")
st.markdown("NLP research and application in customer service spans widely across industries. The table below illustrates the diverse research papers and projects applying NLP chatbots and text analytics across different sectors.")

# Building the dataframe from the user's provided table
data = [
    ("Touch Your Heart: A Tone-aware Chatbot for Customer Care on Social Media", "Social Media (18%)"),
    ("How May I Help You? Modeling Twitter Customer Service Conversations", "Social Media (18%)"),
    ("WhatsApp Chatbot Customer Service Using Natural Language Processing", "Social Media (18%)"),
    ("Sentiment Analysis of E-commerce Customer Reviews Based on NLP", "E-commerce"),
    ("E-commerce Distributed Chatbot System", "E-commerce"),
    ("HHH: An Online Medical Chatbot System based on Knowledge Graph", "Medical"),
    ("Automatic Spoken Customer Query Identification for Arabic Language", "Telecommunications"),
    ("Ticketing Chatbot Service using Serverless NLP Technology", "Booking"),
    ("A building regulation question answering system: A deep learning methodology", "Construction"),
    ("BANK CHAT BOT – An Intelligent Assistant System Using NLP", "Banking"),
    ("Automatic update strategy for real-time discovery of hidden customer intents", "Energy Utility"),
    ("Chatbot e-service and customer satisfaction regarding luxury brands", "Marketing"),
    ("Towards Building an Intelligent Chatbot for Customer Service", "General Customer Service (41%)"),
    ("Evaluating Human-AI Hybrid Conversational Systems", "General Customer Service (41%)"),
    ("Understanding customer satisfaction via deep learning and NLP", "General Customer Service (41%)")
]

df = pd.DataFrame(data, columns=["Research Title / Application", "Industry Field"])
st.dataframe(df, use_container_width=True, hide_index=True)

st.divider()

st.header("💻 Interactive Practical: Customer Support Intent Router")
st.markdown("Imagine you are an automated NLP Call Center. A customer speaks a query into the phone. The system uses Speech-to-Text to transcribe it, and then uses NLU to route it to the correct industry department!")

with st.container(border=True):
    col3, col4 = st.columns([1, 2])
    
    with col3:
        query = st.selectbox("Select transcribed customer speech:", [
            "My wifi router is blinking red and I have no internet.",
            "I need to check the balance on my checking account.",
            "Can I return these shoes? They don't fit.",
            "I need to schedule an appointment with Dr. Smith.",
            "I want to book two seats for the movie tonight."
        ])
        
    with col4:
        if st.button("Route Query via NLP", type="primary"):
            st.write("---")
            with st.spinner("Analyzing intent..."):
                time.sleep(0.8)
                
            if "wifi" in query:
                st.success("**Routed To:** Telecommunications 📶")
                st.info("**Detected Intent:** Technical Support / Outage")
            elif "balance" in query:
                st.success("**Routed To:** Banking 🏦")
                st.info("**Detected Intent:** Account Inquiry")
            elif "shoes" in query:
                st.success("**Routed To:** E-Commerce 🛒")
                st.info("**Detected Intent:** Product Return")
            elif "Dr." in query:
                st.success("**Routed To:** Medical 🏥")
                st.info("**Detected Intent:** Appointment Scheduling")
            elif "seats" in query:
                st.success("**Routed To:** Booking 🎟️")
                st.info("**Detected Intent:** Reservation")
