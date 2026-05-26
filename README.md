<div align="center">
  <img src="assets/nlp_course_hub_hero.png" alt="NLP Course Hub Hero" width="100%" />

  # 📚 NLP Course Hub

  **An interactive, comprehensive, and hands-on learning environment for Natural Language Processing.**

  [![Python](https://img.shields.io/badge/Python-3.8%2B-blue?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
  [![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=Streamlit&logoColor=white)](https://streamlit.io/)
  [![spaCy](https://img.shields.io/badge/spaCy-09A3D5?style=for-the-badge&logo=spacy&logoColor=white)](https://spacy.io/)
  [![NLTK](https://img.shields.io/badge/NLTK-2C6288?style=for-the-badge&logo=python&logoColor=white)](https://www.nltk.org/)
  [![License](https://img.shields.io/badge/License-MIT-green.svg?style=for-the-badge)](https://opensource.org/licenses/MIT)

  [Features](#-features) • [Installation](#-how-to-run-locally) • [Deployment](#️-deploying-to-streamlit-community-cloud) • [Contributing](#-contributing)
</div>

---

## 🌟 Features

The application is broken down into a structured syllabus and a suite of real-world NLP playgrounds. Learn the theory, and immediately apply it!

### 📖 The Syllabus
* **Unit 1: Introduction to NLP**
  * Morphology, Syntax, Semantics, History & Evolution of NLP.
* **Unit 2: Word Level Analysis**
  * Tokenization, Regular Expressions, POS Tagging, N-Grams & Language Modeling.
* **Unit 3: Syntactic & Semantic Analysis**
  * Vector Semantics, Word Embeddings, LSA, Word2Vec, WordNet & Ontologies.
* **Unit 4: NLP Applications**
  * Machine Translation, Chatbots, Fraud Detection, Transformers (BERT) & LSTMs.

### 🛠️ NLP Playgrounds & Tools
Test real-world NLP architectures directly in your browser:
* **🔍 NER & POS Tagger:** Powered by `spaCy`, instantly extract named entities (people, places, organizations) and grammatical structures from any text.
* **😊 Sentiment & Emotion Analyzer:** Powered by `NLTK (VADER)`, analyze the emotional polarity of text, including emojis and punctuation!
* **📝 Text Summarizer:** Uses extractive NLP techniques to summarize long documents and identify key thematic phrases.
* **🎙️ Real Speech Recognition (ASR):** Speak into your microphone and watch Google's Web Speech API transcribe your voice into text in real-time!
* **🛡️ Fraud & SMS Detector:** A blazing-fast rule-based heuristic engine that flags phishing attempts, credential harvesting, and suspicious URLs.
* **🤖 Dialogue Systems (Bots):** Chat with an ELIZA-style Rogerian Psychotherapist bot or a rigid Task-Oriented Customer Support agent.

---

## 🚀 How to Run Locally

Get the application up and running on your local machine in just a few steps.

### 1. Clone the repository
```bash
git clone https://github.com/yourusername/nlp-course-hub.git
cd nlp-course-hub
```

### 2. Create a virtual environment *(Recommended)*
Isolating dependencies ensures a smooth execution environment.
```bash
python -m venv venv
# On macOS/Linux:
source venv/bin/activate
# On Windows:
venv\Scripts\activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```
> [!NOTE]
> The `requirements.txt` file is specifically configured to download the required `spaCy` `en_core_web_sm` model automatically upon installation.

### 4. Launch the application
```bash
streamlit run app.py
```
*Your browser will automatically open to `http://localhost:8501`.*

---

## ☁️ Deploying to Streamlit Community Cloud

This repository is optimized for deployment to [Streamlit Community Cloud](https://streamlit.io/cloud) with **zero additional configuration**!

1. Push this repository to your GitHub account.
2. Go to Streamlit Community Cloud and click **"New app"**.
3. Select your repository, branch, and set the Main file path to `app.py`.
4. Click **Deploy!**
5. 🎉 *Streamlit will automatically read the `requirements.txt` file, install all necessary NLP dependencies (including spaCy models and NLTK corpora), and launch your app.*

---

## 🤝 Contributing

We welcome contributions! Whether it's adding a new NLP playground, expanding the syllabus, or fixing a bug, your help is appreciated.

1. Fork the project.
2. Create your feature branch (`git checkout -b feature/AmazingFeature`).
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`).
4. Push to the branch (`git push origin feature/AmazingFeature`).
5. Open a Pull Request.

---

<div align="center">
  <i>Built with ❤️ for the NLP Community.</i>
</div>
