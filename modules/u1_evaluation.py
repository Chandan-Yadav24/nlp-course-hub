from modules.ui_helper import setup_ui
setup_ui()
import streamlit as st
import os

st.title("Evaluating Language Models")

st.markdown("""
Evaluating language models is crucial to assess their performance and effectiveness in various natural language processing (NLP) tasks. Several metrics and techniques are used to evaluate language models, depending on the specific task and requirements. 
""")

image1_path = "assets/eval_perplexity.png"
if os.path.exists(image1_path):
    st.image(image1_path, use_container_width=True, caption="Perplexity: Probability Distribution and Model Performance")

st.markdown("""
Here's a detailed description of evaluating language models:

### 1. Perplexity
Perplexity is one of the most common metrics used to evaluate language models. It measures how well a language model predicts a sample of text. **A lower perplexity value indicates better performance.**

**Working of Perplexity:**
Perplexity is calculated as the inverse probability of the test set, normalized by the number of words:
$$PP(W) = \\sqrt[N]{\\frac{1}{P(w_1, w_2, ..., w_N)}}$$

Here, $P(w_1, w_2, ..., w_N)$ is the probability assigned by the language model to the test set, and $N$ is the number of words in the test set.

### 2. Word Error Rate (WER)
Word Error Rate is commonly used in speech recognition tasks to evaluate the accuracy of transcribed text compared to the reference (ground truth) text.

**Working of WER:**
* WER measures the proportion of errors (substitutions, insertions, and deletions) made by the system compared to the reference text.
* WER is calculated as:
  $$WER = \\frac{S + D + I}{N}$$

Where:
* $S$ is the number of substitutions,
* $D$ is the number of deletions,
* $I$ is the number of insertions, and
* $N$ is the total number of words in the reference text.
""")

image2_path = "assets/eval_wer_bleu.png"
if os.path.exists(image2_path):
    st.image(image2_path, use_container_width=True, caption="Visualizing Insertions, Deletions, and Substitutions")

st.markdown("""
### 3. BLEU (Bilingual Evaluation Understudy)
BLEU is commonly used to evaluate the quality of machine-translated text by comparing it to one or more reference translations.

**Working of BLEU:**
* BLEU compares n-grams (substrings of $n$ words) in the machine-generated translation to those in the reference translations.
* It calculates precision scores for each n-gram size (usually up to 4-grams) and combines them using a geometric mean.
* BLEU penalizes translations that are too short or too long compared to the reference translations.

### 4. ROUGE (Recall-Oriented Understudy for Gisting Evaluation)
ROUGE is used to evaluate the quality of text summarization by comparing the summary to one or more reference summaries.

**Working of ROUGE:**
* ROUGE calculates various metrics, including ROUGE-N (measuring overlap of n-grams), ROUGE-L (measuring longest common subsequence), and ROUGE-W (measuring weighted LCS).
* Like BLEU, ROUGE penalizes summaries that are too short or too long compared to the reference summaries.

### 5. Human Evaluation
Human evaluation involves having human judges assess the quality of generated text or translations based on criteria such as fluency, coherence, and relevance.

**Working of Human Evaluation:**
* Human judges score the generated text or translations based on predefined criteria or provide qualitative feedback.
* Human evaluation is subjective and can be time-consuming and costly but provides valuable insights into the quality of the language model's output.

> **Conclusion**: Evaluating language models involves using a combination of quantitative metrics like perplexity, WER, BLEU, and ROUGE, as well as qualitative human evaluation. Different tasks and applications may require different evaluation techniques, and a comprehensive evaluation approach should consider both automated metrics and human judgment.
""")

st.divider()

st.header("💻 Interactive Practical: Word Error Rate (WER) Calculator")
st.markdown("Try calculating the Word Error Rate by comparing a Reference (Ground Truth) text with a generated Hypothesis text. Identify the number of Substitutions, Deletions, and Insertions!")

with st.container(border=True):
    col1, col2 = st.columns(2)
    with col1:
        ref_text = st.text_input("Reference Text (Ground Truth):", "the cat sat on the mat")
    with col2:
        hyp_text = st.text_input("Hypothesis Text (Generated):", "the cat sat on mat")
        
    st.write("---")
    
    col3, col4, col5 = st.columns(3)
    with col3:
        substitutions = st.number_input("Substitutions (S):", min_value=0, value=0)
    with col4:
        deletions = st.number_input("Deletions (D):", min_value=0, value=1)
    with col5:
        insertions = st.number_input("Insertions (I):", min_value=0, value=0)
        
    if st.button("Calculate WER"):
        words = ref_text.split()
        N = len(words)
        if N == 0:
            st.warning("Reference text cannot be empty.")
        else:
            wer = (substitutions + deletions + insertions) / N
            st.success("WER Calculated!")
            
            st.metric(label="Word Error Rate (WER)", value=f"{wer:.2%} ({wer:.4f})")
            
            st.info(f"**Formula Breakdown:** `({substitutions} + {deletions} + {insertions}) / {N} = {wer:.4f}`")
            if wer == 0:
                st.balloons()
                st.write("Perfect match!")
