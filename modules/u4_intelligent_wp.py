from modules.ui_helper import setup_ui
setup_ui()
import streamlit as st
import time

st.title("Intelligent Work Processors")

st.markdown("""
Welcome to **Unit 4: Applications of NLP**! We will start by exploring how NLP has revolutionized daily office tasks through **Intelligent Work Processors**.

### What is an Intelligent Work Processor?
An intelligent work processor combines advanced Natural Language Processing capabilities with traditional word processing functionalities (like MS Word or Google Docs).

It streamlines document creation by acting as a "co-pilot", providing features such as:
* 📝 **Grammar and Spell Checking:** Moving beyond simple dictionary lookups to understand sentence context.
* ✨ **Language Enhancement:** Suggesting better vocabulary, adjusting tone (formal vs casual), and improving readability.
* 📊 **Content Optimization:** Helping users organize, edit, and collaborate on documents more efficiently through auto-summarization or smart formatting.
""")

st.divider()

st.header("💻 Interactive Practical: Smart Document Editor Simulator")
st.markdown("Try out our simulated Intelligent Work Processor! Type a messy, grammatically incorrect sentence into the text box and click the button to see how NLP acts as your personal editor.")

with st.container(border=True):
    user_input = st.text_area(
        "Draft your document here:", 
        value="their is many peoples who thinks that nlp are not very usefulness. but i is going to uses it for my works everyday!",
        height=100
    )
    
    if st.button("✨ Enhance with NLP", type="primary"):
        st.write("---")
        with st.spinner("Analyzing semantics, grammar, and tone..."):
            time.sleep(1) # Simulate NLP processing time
            
        col1, col2 = st.columns(2)
        
        with col1:
            st.error("**Identified NLP Issues:**")
            st.write("❌ `their is` $\\rightarrow$ Contextual spelling error (There are)")
            st.write("❌ `peoples who thinks` $\\rightarrow$ Subject-verb agreement (people who think)")
            st.write("❌ `are not very usefulness` $\\rightarrow$ Part-of-speech error (is not very useful)")
            st.write("❌ `i is going` $\\rightarrow$ Grammar error (I am going)")
            
        with col2:
            st.success("**NLP Optimized Output (Professional Tone):**")
            st.markdown("*\"There are many people who think that NLP is not very useful. However, I am going to use it for my work every day!\"*")
            
        st.info("Traditional word processors only check if a word is spelled correctly. Intelligent processors use **Vector Semantics** and **Word Embeddings** to understand the *context* and *grammar rules* of the entire sentence!")
