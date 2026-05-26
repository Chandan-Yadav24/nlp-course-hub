from modules.ui_helper import setup_ui
setup_ui()
import streamlit as st
import time

st.title("User Interfaces in NLP")

st.markdown("""
User interfaces in Natural Language Processing (NLP) are crucial components that facilitate interaction between humans and AI systems. These interfaces serve a singular purpose: **to make complex, high-dimensional NLP technologies accessible and usable to a wide range of everyday users.**
""")

st.divider()

st.header("Types of NLP Interfaces")

col1, col2 = st.columns(2)

with col1:
    st.subheader("1. Text-Based Interfaces")
    st.markdown("""
    * **Chatbots:** Simulate conversation with human users. Found on messaging platforms and websites to provide automated customer support.
    * **Command-Line Interfaces (CLI):** Allow developers to interact with NLP systems through text commands (e.g., running scripts in a terminal).
    """)
    
    st.subheader("3. Graphical User Interfaces (GUIs)")
    st.markdown("""
    * **Text Analysis Tools:** Visual dashboards for tasks like sentiment analysis and topic modeling (just like this Streamlit app!).
    * **Language Translation Platforms:** E.g., Google Translate or Microsoft Translator, offering interactive text boxes with language detection.
    """)
    
    st.subheader("5. Mobile & Web Interfaces")
    st.markdown("""
    * **Mobile Apps:** Optimized for smartphones (e.g., Duolingo or speech recognition apps) with touch-based input.
    * **Web APIs:** Allow developers to seamlessly integrate NLP functionality (like sentiment analysis) into websites using RESTful JSON architecture.
    """)

with col2:
    st.subheader("2. Voice-Based Interfaces")
    st.markdown("""
    * **Virtual Assistants:** Amazon Alexa, Apple Siri, and Google Assistant. They use Speech-to-Text (ASR) to process spoken language.
    * **Interactive Voice Response (IVR):** Automated phone systems that navigate users through menus via spoken commands.
    """)
    
    st.subheader("4. Multimodal Interfaces")
    st.markdown("""
    * **Smart Home Devices:** Devices like Amazon Echo Show or Google Nest Hub that combine voice input with a touchscreen display.
    * **Gesture-Based:** Leverage hand movements (e.g., Sign Language recognition) processed alongside NLP context.
    """)
    
    st.subheader("6. VR and AR Interfaces")
    st.markdown("""
    * **Virtual Reality (VR):** Immersive environments where users interact with virtual objects using natural language commands.
    * **Augmented Reality (AR):** Overlaying digital information onto the physical world (e.g., real-time AR translation of street signs).
    """)

st.divider()

st.header("💻 Interactive Practical: Interface Routing Simulator")
st.markdown("Modern NLP systems often use a **Multimodal Router**. Select how you want to interact with the system, and see which Interface and NLP model handles your request!")

with st.container(border=True):
    col3, col4 = st.columns([1, 2])
    
    with col3:
        input_type = st.radio("Choose Input Modality:", ["Type a Message", "Speak a Command", "Upload an Image of Text", "Wave Hand (Gesture)"])
        
    with col4:
        st.write("---")
        if st.button("Submit to NLP System"):
            with st.spinner("Routing..."):
                time.sleep(0.6)
                
            if input_type == "Type a Message":
                st.success("**Interface Triggered:** Text-Based (Chatbot / GUI)")
                st.info("**NLP Task:** Intent Recognition & Text Generation (LLM)")
            elif input_type == "Speak a Command":
                st.success("**Interface Triggered:** Voice-Based (Virtual Assistant)")
                st.info("**NLP Task:** Automatic Speech Recognition (ASR) $\\rightarrow$ Intent Recognition")
            elif input_type == "Upload an Image of Text":
                st.success("**Interface Triggered:** Multimodal / AR Interface")
                st.info("**NLP Task:** Optical Character Recognition (OCR) $\\rightarrow$ Machine Translation")
            elif input_type == "Wave Hand (Gesture)":
                st.success("**Interface Triggered:** Multimodal (Gesture-Based)")
                st.info("**NLP Task:** Computer Vision $\\rightarrow$ Sign Language Translation (NLP)")
                
            st.caption("Notice how the *Interface* dictates what preprocessing steps the NLP model must take before it can actually understand the semantics!")
