from fpdf import FPDF
import os

pdf = FPDF()
pdf.add_page()
pdf.set_font("Arial", size=15)
pdf.cell(200, 10, txt="Natural Language Processing (NLP) - Complete Course Notes", ln=1, align='C')

pdf.set_font("Arial", size=11)
content = """
UNIT 1: INTRODUCTION
- Morphology, Syntax, Semantics, Pragmatics
- NLP vs NLU vs NLG
- Early approaches vs Modern neural approaches

UNIT 2: WORD LEVEL ANALYSIS
- Regular Expressions
- Tokenization & Stemming vs Lemmatization
- Part-of-Speech Tagging (HMMs vs Neural)
- N-gram models & Smoothing

UNIT 3: SYNTACTIC ANALYSIS
- Parsing (Top-Down, Bottom-Up)
- Vector Semantics & Word Embeddings (Word2Vec, GloVe)
- TF-IDF & Latent Semantic Analysis (LSA)
- Word Sense Disambiguation

UNIT 4: APPLICATIONS
- Machine Translation
- Intelligent Work Processors & User Interfaces
- Sentiment Analysis & Emotion Mining
- Speech Recognition & Chatbots (ELIZA, BlenderBot)
- Fraud Detection & SMS Processing
- Advanced Models: LSTM & BERT

Note: These are high-level notes. For detailed interactive simulations,
please refer to the Streamlit Application Hub.
"""
pdf.multi_cell(0, 10, txt=content)
pdf.output("NLP_Course_Notes.pdf")
print("PDF generated successfully.")
