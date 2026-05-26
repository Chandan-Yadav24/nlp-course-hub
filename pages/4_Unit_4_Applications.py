import streamlit as st

st.set_page_config(page_title="Unit 4: NLP Applications", page_icon="📱")

st.title("Unit 4: NLP Applications and Case Studies")

st.header("1. Intelligent Work Processors")
st.markdown("""
* **Machine Translation (MT)**: Automatically translating text from one language to another. Modern MT systems use neural networks (Neural Machine Translation - NMT) like sequence-to-sequence models with attention.
* **User Interfaces & Man-Machine Interfaces**: Using natural language to interact with computers, moving away from rigid command lines or GUIs.
* **Natural Language Querying**: Allowing users to query databases using natural language instead of SQL.
* **Tutoring and Authoring Systems**: Intelligent tutoring systems that can understand student input and provide natural language feedback.
""")

st.divider()

st.header("2. Speech Recognition")
st.markdown("""
The process of converting spoken language into text (Speech-to-Text).
* Historically used Hidden Markov Models (HMMs) combined with acoustic and language models.
* Modern systems are heavily reliant on deep learning architectures.
""")

st.divider()

st.header("3. Commercial Use of NLP")
st.markdown("""
NLP is widely adopted across various industries.

* **NLP in Customer Service**: Automated email routing, ticket classification, and virtual agents.
* **Sentiment Analysis & Emotion Mining**: Analyzing text (tweets, reviews) to determine the sentiment (positive, negative, neutral) or specific emotions (anger, joy, sadness). Used extensively in market research and brand monitoring.
* **Handling Frauds**: Analyzing communication patterns and text to detect fraudulent activities or phishing attempts.
* **Handling SMS and Spam**: Text classification to filter out unwanted messages.
* **Bots (Chatbots)**: Automated conversational agents. Rule-based bots are limited, while AI-driven bots use NLP to understand intent and generate responses.
""")

st.divider()

st.header("4. Advanced Models: LSTM & BERT")
st.markdown("""
* **LSTM (Long Short-Term Memory)**: A type of Recurrent Neural Network (RNN) capable of learning long-term dependencies. Very effective for sequential data like text.
* **BERT (Bidirectional Encoder Representations from Transformers)**: A landmark model introduced by Google. It reads the entire sequence of words at once (bidirectional), allowing it to learn the context of a word based on all of its surroundings. It revolutionized NLP performance across many tasks.
* **Conversations**: Building conversational AI requires handling context over multiple turns, managing dialogue state, and generating natural responses (using architectures like Transformers).
""")
