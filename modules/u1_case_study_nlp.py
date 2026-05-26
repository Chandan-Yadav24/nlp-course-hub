from modules.ui_helper import setup_ui
setup_ui()
import streamlit as st
import time
import os

st.title("Case Study: Application of NLM in NLP")

st.markdown("""
Consider a case study where a **Neural Language Model (NLM)** is applied in the development of a Natural Language Processing (NLP) system for text generation.
""")

st.header("1. Problem Statement")
st.markdown("""
Imagine we want to build a chatbot that can engage in natural and coherent conversations with users. To achieve this, we need to develop a text generation system that can produce responses that are contextually relevant and grammatically correct.
""")

st.header("2. Solution Approach")

st.subheader("a. Data Collection and Preprocessing:")
st.markdown("""
* Collect a large dataset of conversational text data from sources like social media, online forums, or chat transcripts. 
* Preprocess the text data by tokenizing it into words, removing punctuation, and converting words to lowercase. 
""")

st.subheader("b. Building the Neural Language Model:")
st.markdown("""
* Choose a neural network architecture suitable for language modeling, such as a recurrent neural network (RNN) or a transformer-based model like GPT (Generative Pre-trained Transformer). 
* Train the neural language model on the preprocessed text data to learn the statistical properties of natural language. 
""")

image1_path = "assets/chatbot_architecture.png"
if os.path.exists(image1_path):
    st.image(image1_path, use_container_width=True, caption="Architecture of an NLP Chatbot System")

st.subheader("c. Fine-tuning (Optional):")
st.markdown("""
* Depending on the specific requirements of the chatbot application, fine-tune the pre-trained language model on domain-specific data or tasks using techniques like transfer learning. 
""")

st.subheader("d. Integration with the Chatbot System:")
st.markdown("""
* Integrate the trained neural language model into the chatbot system to generate responses. 
* When a user inputs a message, pass it through the neural language model to generate a response based on the learned context and language patterns. 
""")

st.subheader("e. Response Post-processing:")
st.markdown("""
* Post-process the generated response to ensure grammatical correctness and coherence. 
* Optionally, incorporate techniques like filtering out offensive language or ensuring the response aligns with the chatbot's persona. 
""")

st.header("3. Evaluation")

st.subheader("a. Perplexity:")
st.markdown("""
* Evaluate the perplexity of the trained neural language model on a held-out validation dataset to measure its ability to predict text data. 
""")

st.subheader("b. Human Evaluation:")
st.markdown("""
* Conduct human evaluation studies to assess the quality of the chatbot's responses in terms of fluency, coherence, relevance, and overall user satisfaction. 
""")

st.header("4. Iterative Improvement")

st.subheader("a. Feedback Collection:")
st.markdown("""
* Collect feedback from users interacting with the chatbot to identify areas for improvement and gather training data for future iterations. 
""")

st.subheader("b. Model Refinement:")
st.markdown("""
* Continuously refine the neural language model based on the collected feedback and evaluation results to improve the quality of the chatbot's responses. 
""")

st.header("5. Deployment and Monitoring")

st.subheader("a. Deployment:")
st.markdown("""
* Deploy the chatbot system integrated with the trained neural language model to production environments where users can interact with it. 
""")

st.subheader("b. Monitoring:")
st.markdown("""
* Monitor the performance of the chatbot system in real-time, including metrics like response time, user engagement, and user feedback sentiment. 
* Use monitoring data to detect and address any issues that arise and to guide further improvements to the system. 
""")

image2_path = "assets/chatbot_deployment.png"
if os.path.exists(image2_path):
    st.image(image2_path, use_container_width=True, caption="Model Deployment and Monitoring Dashboard")

st.info("Thus, in this case study, we demonstrated the application of a Neural Language Model (NLM) in the development of a Natural Language Processing (NLP) system for text generation, specifically for building a chatbot capable of engaging in natural and coherent conversations with users. By leveraging the power of neural networks and training on large datasets of conversational text, the NLM enables the chatbot to generate contextually relevant and grammatically correct responses, leading to an improved user experience and satisfaction.")

st.divider()

st.header("💻 Interactive Practical: Chatbot Mock Simulation")
st.markdown("Let's simulate the deployment phase mentioned in the case study! Interact with a mock NLM chatbot below and see how steps **(d)** and **(e)** happen in real-time.")

with st.container(border=True):
    # Initialize chat history in session state
    if "chatbot_history" not in st.session_state:
        st.session_state.chatbot_history = [
            {"role": "assistant", "content": "Hello! I am an AI chatbot built using a Neural Language Model. How can I help you today?"}
        ]

    # Display chat history
    for message in st.session_state.chatbot_history:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # Accept user input
    if prompt := st.chat_input("Say something to the chatbot..."):
        # Display user message
        st.session_state.chatbot_history.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        # Generate mock response
        with st.chat_message("assistant"):
            message_placeholder = st.empty()
            
            # Simulated thought process (Step d & e from Case Study)
            with st.spinner("NLM is generating response based on context..."):
                time.sleep(1)
            
            mock_response = f"That's interesting! As a neural network, when you say '{prompt}', I analyze the tokens and generate this coherent reply based on my training data."
            
            # Simulating typewriter effect
            full_response = ""
            for chunk in mock_response.split():
                full_response += chunk + " "
                time.sleep(0.05)
                message_placeholder.markdown(full_response + "▌")
            
            message_placeholder.markdown(full_response)
        
        # Save assistant response
        st.session_state.chatbot_history.append({"role": "assistant", "content": mock_response})
