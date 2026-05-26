from modules.ui_helper import setup_ui
setup_ui()
import streamlit as st
import os

st.title("Unit 1: Introduction to Natural Language Processing")

# Display the generated banner image
image_path = "assets/nlp_intro_banner.png"
if os.path.exists(image_path):
    st.image(image_path, use_container_width=True)

st.header("What is NLP?")
st.markdown("""
**Natural Language Processing (NLP)** is a subfield of artificial intelligence (AI) and computational linguistics that enables computers to analyze, understand, interpret, and generate human language in both text and speech forms. The primary goal of NLP is to bridge the gap between human communication and computer understanding, allowing machines to communicate naturally, extract meaningful information, and automate language-related tasks. 

NLP generally consists of two major components:
*   **Natural Language Understanding (NLU):** Focuses on interpreting the meaning of language, such as extracting intent or identifying entities and relationships in a sentence.
*   **Natural Language Generation (NLG):** Focuses on turning a machine's knowledge into meaningful human language, such as generating text responses or automated reports.

A major difficulty in NLP is the inherent **ambiguity** of human language, as words and sentences can have multiple meanings depending on context, syntax, or cultural nuances.
""")

st.divider()

st.header("Key Applications of NLP")
st.markdown("""
NLP technology is the backbone of many modern digital systems and is applied across a vast range of industries. Some of the most prominent applications include:

*   **Machine Translation:** Automatically translating text or speech from one natural language to another. This has evolved from early rule-based approaches to sophisticated neural machine translation models used by platforms like Google Translate, serving billions of words daily.
*   **Conversational Agents and Chatbots:** Powering virtual assistants (like Alexa, Siri, and Google Assistant) and customer service bots. These systems use natural language understanding and dialogue management to answer queries, provide recommendations, and complete multi-step tasks.
*   **Sentiment Analysis and Emotion Mining:** Also known as opinion mining, this involves analyzing text (such as social media posts or product reviews) to determine if the tone is positive, negative, or neutral. Advanced emotion mining can even detect specific feelings like anger, joy, or distress, which is useful for brand monitoring and mental health applications.
*   **Text Classification and Fraud Detection:** Automatically categorizing documents, such as classifying emails as spam. NLP is also used to detect fraudulent intent, phishing URLs, and deception in insurance claims or SMS messages by analyzing linguistic patterns.
*   **Question Answering and Natural Language Querying (NLQ):** Allowing users to retrieve information or query databases using plain English instead of formal programming languages like SQL.
*   **Text Summarization:** Generating short, condensed versions of lengthy documents—such as news articles or research papers—while capturing the main points.
*   **Speech Recognition:** Converting spoken language into text, which powers voice assistants, dictation software, automated customer service routing, and accessibility tools like live captioning.
*   **Intelligent Word Processors and Authoring Systems:** Tools like Grammarly or Microsoft Copilot that go beyond basic spell-checking to offer context-aware grammar correction, style adaptation, and generative text completion.
*   **Intelligent Tutoring Systems (ITS):** Educational tools that use NLP to provide personalized instruction, grade short answers automatically, adapt to a student's reading level, and generate feedback simulating a human tutor. 
""")

st.divider()

# Practical Example Section
st.header("Interactive Practical: Take a Feel of NLP!")
st.markdown("Let's try a simple **Sentiment Analysis** mock-up to see how NLP might classify your intent and emotion.")

user_input = st.text_input("Enter a short sentence (e.g., 'I absolutely loved this amazing product!'):")

if st.button("Analyze Intent & Sentiment"):
    if user_input:
        import time
        with st.spinner("Processing through NLU module..."):
            time.sleep(1) # Simulating processing time
            
            # Simple rule-based mock for demonstration
            lower_input = user_input.lower()
            
            # Sentiment check
            positive_words = ["love", "amazing", "great", "excellent", "good", "happy", "best"]
            negative_words = ["hate", "bad", "terrible", "awful", "sad", "worst", "poor"]
            
            score = 0
            for w in positive_words:
                if w in lower_input: score += 1
            for w in negative_words:
                if w in lower_input: score -= 1
                
            sentiment = "Positive 😃" if score > 0 else ("Negative 😞" if score < 0 else "Neutral 😐")
            
            # Intent check
            intent = "Expressing Opinion"
            if "?" in user_input:
                intent = "Asking a Question"
            elif lower_input.startswith("how to") or lower_input.startswith("can you"):
                intent = "Seeking Information / Help"
            elif any(w in lower_input for w in ["buy", "purchase", "cost", "price"]):
                intent = "Purchase Intent"
                
            st.success("Analysis Complete!")
            col1, col2 = st.columns(2)
            with col1:
                st.metric(label="Detected Sentiment", value=sentiment)
            with col2:
                st.metric(label="Detected Intent (NLU)", value=intent)
                
            st.info("Notice how **NLU (Natural Language Understanding)** tries to extract the 'Intent' behind your text, while sentiment analysis extracts the emotional tone. Both are key applications of NLP!")
    else:
        st.warning("Please enter some text to analyze.")
