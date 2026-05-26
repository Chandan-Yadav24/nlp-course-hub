from modules.ui_helper import setup_ui
setup_ui()
import streamlit as st
import re

st.title("🛡️ Real-World Fraud & SMS Detector")
st.markdown("In real enterprise environments (like banking firewalls), text messages are passed through blazing-fast **Rule-Based NLP Engines** before ever hitting heavy Machine Learning models. This tool uses a real-world scoring algorithm to calculate a **Fraud Score** based on linguistic anomalies, intent extraction, and structural text features.")

st.divider()

col1, col2 = st.columns(2)
with col1:
    st.markdown("### How the Scoring Engine Works:")
    st.markdown("""
    * **Urgency / Threat Analysis:** Phishing relies on panic. The engine looks for forced urgency (e.g., *locked, urgent, suspended*).
    * **Credential Harvesting:** Flags attempts to extract PII (e.g., *password, SSN, PIN, verify*).
    * **Link & URL Detection:** Fraudsters rarely use clean domains. The engine parses for raw `http` or short-links (e.g., *bit.ly*).
    * **Formatting Anomalies:** Excessive capitalization (shouting) or abnormal punctuation (`!!!`, `$`) increases the fraud score.
    """)
with col2:
    st.info("""
    **Threshold Logic:**
    * Score **< 30**: Safe / Legitimate
    * Score **30 - 60**: Suspicious (Flag for Review)
    * Score **> 60**: 🛑 Confirmed Fraud
    """)

st.divider()

st.header("💻 Test the Enterprise Filter")
user_sms = st.text_area(
    "Paste an SMS, Email, or Transaction description:", 
    value="URGENT: Your bank account has been locked due to suspicious activity. Click here to verify your identity immediately: http://bit.ly/bank-auth !!!",
    height=100
)

if st.button("Run Fraud Analysis Pipeline", type="primary"):
    if not user_sms.strip():
        st.warning("Please enter some text.")
        st.stop()
        
    st.write("---")
    
    # NLP Feature Extraction & Scoring Algorithm
    score = 0
    flags = []
    
    text_lower = user_sms.lower()
    
    # 1. Urgency / Threat Keywords
    urgency_words = ["urgent", "immediately", "locked", "suspended", "alert", "attention", "restricted", "blocked"]
    found_urgency = [w for w in urgency_words if w in text_lower]
    if found_urgency:
        score += 25
        flags.append(f"🔴 **Urgency/Panic Detected:** Used words like {', '.join(found_urgency)} (+25 pts)")
        
    # 2. Credential Harvesting / PII Requests
    cred_words = ["verify", "password", "ssn", "pin", "social security", "login", "identity", "confirm"]
    found_creds = [w for w in cred_words if w in text_lower]
    if found_creds:
        score += 30
        flags.append(f"🔴 **PII Harvesting Detected:** Attempting to extract credentials like {', '.join(found_creds)} (+30 pts)")
        
    # 3. URL / Link Analysis
    url_pattern = re.compile(r'(http|bit\.ly|tinyurl|click here|link)')
    found_urls = url_pattern.findall(text_lower)
    if found_urls:
        score += 20
        flags.append(f"🟠 **Suspicious Links Detected:** Message contains external routing {list(set(found_urls))} (+20 pts)")
        
    # 4. Formatting Anomalies (Capitalization)
    letters = [c for c in user_sms if c.isalpha()]
    if letters:
        cap_ratio = sum(1 for c in letters if c.isupper()) / len(letters)
        if cap_ratio > 0.4:
            score += 15
            flags.append(f"🟡 **Formatting Anomaly:** Abnormal capitalization ratio ({cap_ratio*100:.1f}%) indicating 'shouting' (+15 pts)")
            
    # 5. Punctuation Anomalies
    if "!!!" in user_sms or "$$" in user_sms:
        score += 10
        flags.append("🟡 **Formatting Anomaly:** Excessive punctuation/symbols (+10 pts)")
        
    # --- Rendering Results ---
    st.subheader(f"Total Fraud Score: {score}/100")
    
    # Progress bar visualization
    # Streamlit progress bar needs value between 0.0 and 1.0
    normalized_score = min(score / 100.0, 1.0)
    st.progress(normalized_score)
    
    if score > 60:
        st.error("### 🛑 CLASSIFICATION: CONFIRMED FRAUD")
        st.markdown("This message has been blocked by the firewall.")
    elif score >= 30:
        st.warning("### ⚠️ CLASSIFICATION: SUSPICIOUS")
        st.markdown("This message is being held for manual review.")
    else:
        st.success("### ✅ CLASSIFICATION: LEGITIMATE")
        st.markdown("No severe linguistic anomalies detected. Message routed to inbox.")
        if score == 0:
            st.write("No flags triggered.")
            
    if flags:
        st.write("---")
        st.markdown("#### Detailed Threat Breakdown:")
        for f in flags:
            st.write(f)
