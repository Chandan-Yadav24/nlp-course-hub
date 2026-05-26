import streamlit as st
import os

def setup_ui():
    st.set_page_config(page_title="NLP Course Hub", layout="wide", initial_sidebar_state="expanded")
    
    st.sidebar.title("📚 NLP Course Hub")
    st.sidebar.markdown("Welcome to the interactive Natural Language Processing course application.")
    st.sidebar.divider()
    
    # Add PDF Download Button globally
    pdf_path = "Natural Language Processing notes.pdf"
    if os.path.exists(pdf_path):
        with open(pdf_path, "rb") as pdf_file:
            st.sidebar.download_button(
                label="📄 Download Course Notes (PDF)",
                data=pdf_file,
                file_name="Natural Language Processing notes.pdf",
                mime="application/pdf"
            )
            
    # Can add custom branding or static elements here
    st.markdown("""
    <style>
    /* Smooth fade-in animation for the entire app */
    @keyframes fadein {
        from { opacity: 0; transform: translateY(15px); }
        to   { opacity: 1; transform: translateY(0); }
    }
    
    /* Target the main content area */
    .block-container {
        animation: fadein 0.8s ease-out;
    }
    
    /* Make headers pop with vibrant colors and shadows */
    h1 {
        color: #1E88E5 !important;
        font-weight: 800 !important;
        text-shadow: 1px 1px 2px rgba(0,0,0,0.1);
    }
    h2 {
        color: #00ACC1 !important;
        border-bottom: 2px solid #E0E0E0;
        padding-bottom: 5px;
    }
    h3 {
        color: #43A047 !important;
    }
    
    /* Style for markdown lists and text */
    .stMarkdown p, .stMarkdown li {
        line-height: 1.6;
        font-size: 1.05rem;
    }
    
    /* Improve visual appeal of images and restrict height to 350px so they fit in one shot */
    img[data-testid="stImage"] {
        max-height: 350px !important;
        width: auto !important;
        margin: 0 auto;
        display: block;
        object-fit: contain !important;
        border-radius: 12px;
        box-shadow: 0 6px 12px rgba(0,0,0,0.15);
        transition: transform 0.3s ease;
    }
    
    /* Add a slight hover effect to images */
    img[data-testid="stImage"]:hover {
        transform: scale(1.02);
    }
    
    /* Style index links as attractive buttons */
    a[href^="#"] {
        text-decoration: none;
        color: #1E88E5;
        font-weight: 600;
        transition: color 0.2s;
    }
    a[href^="#"]:hover {
        color: #FF4081;
    }
    
    /* Soften the dividers */
    hr {
        margin-top: 2rem;
        margin-bottom: 2rem;
        border-top: 2px dashed #E0E0E0 !important;
    }
    </style>
    """, unsafe_allow_html=True)
