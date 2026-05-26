from modules.ui_helper import setup_ui
setup_ui()
import streamlit as st
import spacy
import pandas as pd

# Load spaCy model
@st.cache_resource
def load_spacy():
    try:
        return spacy.load("en_core_web_sm")
    except OSError:
        st.error("spaCy model 'en_core_web_sm' not found. Please install it.")
        return None

nlp = load_spacy()

st.title("Named Entity Recognition (NER) & POS Tagger")
st.markdown("Use this real NLP tool to instantly analyze any text. The underlying **spaCy** model will extract Named Entities (like People, Organizations, Dates) and break down the grammatical Part-of-Speech for every word!")

st.divider()

user_text = st.text_area(
    "Enter text to analyze:",
    value="Apple is looking at buying U.K. startup for $1 billion. Elon Musk tweeted about it on Monday.",
    height=150
)

if st.button("Run Text Analysis", type="primary"):
    if not nlp:
        st.stop()
        
    doc = nlp(user_text)
    
    st.write("---")
    st.header("1. Named Entity Recognition (NER)")
    
    if len(doc.ents) > 0:
        # Create a beautiful pill-like display for entities
        ent_html = ""
        for token in doc:
            if token.ent_type_:
                # Assign colors based on entity type
                color = "#4CAF50" if token.ent_type_ in ["ORG", "PRODUCT"] else "#2196F3" if token.ent_type_ == "PERSON" else "#FF9800" if token.ent_type_ in ["DATE", "TIME"] else "#9C27B0"
                ent_html += f'<span style="background-color: {color}; color: white; padding: 4px 8px; border-radius: 4px; margin: 2px; font-size: 14px; font-weight: bold;">{token.text} <span style="font-size: 10px; opacity: 0.8;">[{token.ent_type_}]</span></span> '
            else:
                ent_html += f"{token.text} "
                
        st.markdown(ent_html, unsafe_allow_html=True)
        
        # Entity table
        st.write("### Entity Details:")
        ent_data = [{"Entity": ent.text, "Label": ent.label_, "Description": spacy.explain(ent.label_)} for ent in doc.ents]
        st.dataframe(pd.DataFrame(ent_data), use_container_width=True, hide_index=True)
    else:
        st.info("No named entities found in the text.")
        
    st.divider()
    
    st.header("2. Part-of-Speech (POS) Tagging")
    st.markdown("Here is the grammatical breakdown of your text:")
    
    pos_data = []
    for token in doc:
        pos_data.append({
            "Word": token.text,
            "Lemma (Base Form)": token.lemma_,
            "POS": token.pos_,
            "Tag Description": spacy.explain(token.pos_),
            "Is Stop Word?": token.is_stop
        })
        
    st.dataframe(pd.DataFrame(pos_data), use_container_width=True, hide_index=True)
