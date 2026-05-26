from modules.ui_helper import setup_ui
setup_ui()
import streamlit as st
import os
import nltk
from nltk.metrics.distance import edit_distance

# Make sure words corpus is downloaded for the practical
@st.cache_resource
def init_nltk_spelling():
    nltk.download('words', quiet=True)
    from nltk.corpus import words
    # Load into a set for fast lookup
    return set(w.lower() for w in words.words())

english_vocab = init_nltk_spelling()

st.title("Spelling Errors & Noisy Channel Model")

st.markdown("""
### 📑 Index
* [1. Spelling Errors in NLP](#spelling-errors-in-nlp)
* [2. The Noisy Channel Model](#the-noisy-channel-model)
* [💻 **Interactive Practical: Candidate Generation (Error Model)**](#interactive-practical-candidate-generation)
""")

st.divider()

image_path = "assets/nlp_noisy_channel.png"
if os.path.exists(image_path):
    st.image(image_path, use_container_width=True, caption="Decoding noisy signals into correct language using probability")

st.markdown('<a id="spelling-errors-in-nlp"></a>', unsafe_allow_html=True)
st.header("Spelling Errors in NLP")
st.markdown("""
Spelling errors are a common challenge in Natural Language Processing (NLP) that can significantly impact the performance of systems like search engines, chatbots, and text editors. These mistakes typically arise from typing errors, lack of spelling knowledge, speech-to-text conversion errors, and informal communication styles often seen on social media. 

Spelling errors are generally categorized into two broad types:
*   **Non-word errors:** Mistakes that result in a string of letters that is not a valid English word (e.g., *graffe* instead of *giraffe*).
*   **Real-word errors:** Typographical errors that accidentally produce a valid word (e.g., typing *there* instead of *three*, or *dessert* instead of *desert*). Resolving these requires analyzing the surrounding context.

At the character level, spelling errors are typically broken down into four distinct transformations:
1.  **Insertion Errors:** An extra letter is added (e.g., *goverment* $\\rightarrow$ *government*).
2.  **Deletion Errors:** A letter is missing (e.g., *enviroment* $\\rightarrow$ *environment*).
3.  **Substitution Errors:** One letter is mistakenly replaced by another (e.g., *definately* $\\rightarrow$ *definitely*).
4.  **Transposition Errors:** Two adjacent letters are swapped (e.g., *hte* $\\rightarrow$ *the*).
""")

st.divider()

st.markdown('<a id="the-noisy-channel-model"></a>', unsafe_allow_html=True)
st.header("The Noisy Channel Model")
st.markdown("""
To detect and correct these spelling errors, NLP relies heavily on the **Noisy Channel Model**, a probabilistic framework originally inspired by information and communication theory. 

The core intuition of the noisy channel model is to treat the misspelled word as if the user intended to type a correctly-spelled word, but this original word was "distorted" by being passed through a noisy communication channel (the typing process). The system's goal is to recover the most probable original message by "decoding" the noisy observation.

Mathematically, the model uses Bayesian inference to find the intended word ($w$) given the observed, misspelled word ($O$). It does this by evaluating two main components to maximize the probability $P(w|O)$:

**1. The Language Model ($P(w)$):**
This component estimates the prior probability of the intended word or sequence of words occurring in the language. It helps the system understand context. For example, if the system sees "I want to eat food," the language model assigns it a high probability, whereas "Eat food I want to" would receive a lower probability. When correcting the typo *hte*, the language model will strongly prefer *the* over *hate* or *hit* because *the* is a much more common word.

**2. The Error Model / Channel Model ($P(O|w)$):**
This component calculates the probability that the noisy word ($O$) was generated from the intended word ($w$) due to noise. It models the likelihood of specific character transformations (insertions, deletions, substitutions, and transpositions) taking place. For instance, it evaluates how likely a user is to accidentally transpose *t* and *h* to type *hte* instead of *the*. This is often computed using confusion matrices based on historical training data of human typing mistakes.

### How the Model Operates in Practice:
1.  **Candidate Generation:** Given a misspelled word, the model applies possible transformations (like adding, removing, or swapping letters) to generate a set of candidate corrections that exist in the dictionary.
2.  **Candidate Ranking:** The model scores each candidate by multiplying the probability from the Language Model by the probability from the Error Model ($P(O|w) \\times P(w)$). The candidate with the highest score is chosen as the final correction.

### Applications and Limitations:
Beyond spell-checking, the noisy channel model is a fundamental architecture used in:
*   **Speech Recognition:** Recovering intended words from noisy acoustic audio signals.
*   **Machine Translation:** Determining the most probable target-language translation from a source-language text.
*   **Optical Character Recognition (OCR):** Correcting recognition errors in scanned documents, such as when a system misreads *modern* as *modem*.

While powerful, the traditional noisy channel model has limitations: it requires massive datasets to train accurate language models, error modeling can become highly complex, and understanding deep semantic context remains a hurdle. Consequently, modern NLP systems are increasingly substituting or augmenting traditional noisy channel models with deep learning and neural network architectures.
""")

st.divider()

st.markdown('<a id="interactive-practical-candidate-generation"></a>', unsafe_allow_html=True)
st.header("💻 Interactive Practical: Error Model Candidate Generation")
st.markdown("""
Let's simulate the **Error Model** part of the Noisy Channel process. When a user types a misspelled word, the system measures the "Edit Distance" (number of insertions, deletions, substitutions) to find the closest valid dictionary words.

Enter a misspelled word (a **Non-word error** like 'graffe' or 'hte') below:
""")

misspelled = st.text_input("Misspelled word:", value="graffe").lower().strip()

if st.button("Generate Correction Candidates"):
    if misspelled:
        if misspelled in english_vocab:
            st.info(f"'{misspelled}' is already a valid dictionary word! (This might be a Real-word error, which requires a Language Model to check context).")
        else:
            with st.spinner("Searching dictionary and calculating edit distances..."):
                # Find all words with an edit distance of 1 or 2
                candidates = []
                for valid_word in english_vocab:
                    # Quick length filter to speed up calculation
                    if abs(len(valid_word) - len(misspelled)) <= 2:
                        ed = edit_distance(misspelled, valid_word)
                        if ed <= 2:
                            candidates.append({"Word": valid_word, "Edit Distance": ed})
                
                if candidates:
                    # Sort by edit distance
                    candidates = sorted(candidates, key=lambda x: x["Edit Distance"])
                    
                    st.success(f"Found {len(candidates)} valid candidate(s)!")
                    st.write("**Top Candidates (Closest Match First):**")
                    st.dataframe(candidates[:10], use_container_width=True)
                    
                    st.info("In a full Noisy Channel Model, these candidates would now be passed to the **Language Model** ($P(w)$) to see which one makes the most sense in the context of the full sentence!")
                else:
                    st.warning("No close candidates found within an edit distance of 2.")
