from modules.ui_helper import setup_ui
setup_ui()
import streamlit as st
import time

st.title("Machine Translation")

st.markdown("""
For a long time, **Machine Translation (MT)** has been the "holy grail" of language understanding, ultimately seeking to provide high-quality, idiomatic translation between any pair of languages. 

Its roots go back to the early days of the Cold War, when the promise of automatic translation led to massive government sponsorship—which was essentially the genesis of NLP itself! Today, MT systems are everywhere (e.g., Google Translate), but they still face significant challenges.
""")

st.divider()

col1, col2 = st.columns(2)

with col1:
    st.header("Why is MT Difficult?")
    st.markdown("""
    Machine translation is notoriously difficult for two main reasons:
    1. **Polysemy:** A given word could have several possible translations depending entirely on its *contextual meaning*.
    2. **Syntax:** Word order must be dynamically changed to align with the distinct grammatical structure of the target language.
    
    ### Text Alignment
    Today, these difficulties are tackled by collecting massive quantities of **parallel texts** from news and government websites. By comparing a document in German with its exact counterpart in English, NLP engineers can perform **text alignment**. Once they have millions of sentence pairs, they train models to detect corresponding words and build statistical or neural models.
    """)

with col2:
    st.header("Types of Machine Translation")
    st.markdown("""
    1. 📜 **Rule-based MT (RBMT):** The earliest form. Relies on massive bilingual dictionaries and hard-coded grammar rules. Yields very low quality and requires intense human post-editing.
    2. 📈 **Statistical MT (SMT):** Builds statistical probability models of relationships between words and phrases based on massive aligned text data. A major improvement over RBMT, but still struggles with deep context.
    3. 🧠 **Neural MT (NMT):** The modern standard. Uses deep learning (Artificial Intelligence) to map entire sentences to vector spaces. It learns continuously, handles complex context beautifully, and is incredibly fast.
    """)
    
    st.info("""
    **Benefits of Modern MT:**
    * Automated translation assistance
    * High speed and massive volume
    * Huge language selection
    * Cost-effective
    """)

st.divider()

st.header("💻 Interactive Practical: The 'Babelizer' Loop Simulator")
st.markdown("""
A famous way to test MT limitations is the **Babelizer loop** (found in Python's NLTK library). If you translate a sentence from English to German, and then *back* to English, errors compound. 

*For example:* The system correctly translates the city "Alice Springs" to German. But on the way back to English, the German word for "springs" is misinterpreted as the verb, resulting in **"Alice jump"**!

**Let's simulate a Babelizer Loop translating back and forth 3 times!**
""")

with st.container(border=True):
    user_phrase = st.text_input("Enter a phrase (idioms or names work best):", value="The spirit is willing, but the flesh is weak")
    
    if st.button("Start Babelizer Loop", type="primary"):
        st.write("---")
        
        # Mocking the degradation of translation
        loops = [
            {"lang": "German", "text": "Der Geist ist willig, aber das Fleisch ist schwach"},
            {"lang": "English", "text": "The ghost is willing, but the meat is weak"},
            {"lang": "German", "text": "Der Geist ist bereit, aber das Fleisch ist schwach"},
            {"lang": "English", "text": "The mind is ready, but the meat is poor"},
            {"lang": "German", "text": "Der Verstand ist bereit, aber das Fleisch ist arm"},
            {"lang": "English", "text": "The brain is prepared, but the flesh is poor"}
        ]
        
        # Override mock if user typed something else just to show the UI effect
        if user_phrase.lower() != "the spirit is willing, but the flesh is weak":
            loops = [
                {"lang": "German", "text": "[Simulated German Translation]"},
                {"lang": "English", "text": f"The {user_phrase.split()[0] if user_phrase else 'word'} is somewhat different now"},
                {"lang": "German", "text": "[Simulated German Translation 2]"},
                {"lang": "English", "text": "The grammar is starting to break apart"},
                {"lang": "German", "text": "[Simulated German Translation 3]"},
                {"lang": "English", "text": "A completely nonsensical final result"}
            ]

        progress_bar = st.progress(0)
        
        for i, step in enumerate(loops):
            time.sleep(0.8) # Simulate translation delay
            progress_bar.progress((i + 1) / len(loops))
            
            if step["lang"] == "German":
                st.info(f"🔄 **Translated to {step['lang']}:** {step['text']}")
            else:
                st.warning(f"🔙 **Back to {step['lang']}:** {step['text']}")
                
        st.error(f"**Final Result after 3 loops:** `{loops[-1]['text']}`")
        st.caption("Notice how small contextual errors in Nouns or Verbs compound over time! This proves why deep **Neural Machine Translation** (which understands context better) is required over simple dictionary lookups.")
