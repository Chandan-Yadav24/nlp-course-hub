from modules.ui_helper import setup_ui
setup_ui()
import streamlit as st
import speech_recognition as sr

st.title("🎙️ Real Speech Recognition (ASR)")
st.markdown("Automatic Speech Recognition (ASR) converts human speech into digital text. This tool uses **Google's Web Speech API** to perform *real-time* transcription of your voice!")

st.divider()

st.header("How it Works:")
col1, col2 = st.columns(2)
with col1:
    st.info("**1. Audio Capture**\nWhen you record your voice, the browser captures the analog sound waves and converts them into a digital `.wav` audio file buffer.")
with col2:
    st.success("**2. Transcription**\nThe digital audio is sent to an Acoustic and Language Model (Google Speech API), which translates the phonemes into English text.")

st.divider()

st.header("💻 Speak to the App")
st.markdown("Click the microphone button below to record a short message. Once you stop recording, the NLP engine will analyze the audio buffer and transcribe your speech into text.")

# The real audio input widget!
audio_value = st.audio_input("Record a voice message")

if audio_value:
    st.write("---")
    st.subheader("Transcription Results:")
    
    # Initialize the recognizer
    r = sr.Recognizer()
    
    try:
        # Load the audio buffer into SpeechRecognition
        with sr.AudioFile(audio_value) as source:
            audio_data = r.record(source)
            
        with st.spinner("Transcribing via Google Web Speech API..."):
            # Perform the actual transcription
            text = r.recognize_google(audio_data)
            
            st.success("✅ Audio Decoded Successfully!")
            st.markdown(f"> **\"{text}\"**")
            
    except sr.UnknownValueError:
        st.error("🛑 The NLP model could not understand the audio. Please try speaking clearer or reducing background noise.")
    except sr.RequestError as e:
        st.error(f"🛑 Could not request results from Google Speech Recognition service. Check your internet connection. (Error: {e})")
    except Exception as e:
        st.error(f"🛑 Error processing audio buffer: {e}")
