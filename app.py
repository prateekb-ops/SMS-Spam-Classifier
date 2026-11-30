
import streamlit as st
import joblib
import re
import nltk
from nltk.corpus import stopwords

# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="Spam Zero | AI Detector",
    page_icon="🛡️",
    layout="centered"
)

# ---------------- LOAD MODEL ----------------

@st.cache_resource
def load_resources():
    nltk.download("stopwords", quiet=True)

    model = joblib.load("spam_classifier.pkl")
    stop_words = set(stopwords.words("english"))

    return model, stop_words


model, stop_words = load_resources()

# Initialize prediction history
if "history" not in st.session_state:
    st.session_state["history"] = []
# ---------------- TEXT CLEANING ----------------

def clean_text(text):
    text = text.lower()
    text = re.sub(r'[^a-zA-Z\s]', '', text)
    text = re.sub(r'\s+', ' ', text)

    words = text.split()
    words = [word for word in words if word not in stop_words]

    return ' '.join(words)


# ---------------- RESPONSIVE THEME TOGGLE ----------------


st.markdown(
    """
    <style>
    div[data-testid="stCheckbox"] {
        display: flex;
        justify-content: flex-end;
        width: 100%;
        margin-top: 20px;
    }

    div[data-testid="stCheckbox"] label {
        white-space: nowrap;
    }

    @media (max-width: 600px) {
        div[data-testid="stCheckbox"] {
            justify-content: flex-start;
        }
    }
    </style>
    """,
    unsafe_allow_html=True
)

dark_mode = st.toggle(
    "Dark mode",
    value=False,
    key="theme_toggle"
)


# ---------------- THEME COLORS ----------------

if dark_mode:
    bg = "#151516"
    card = "#242426"
    text = "#F5F5F7"
    muted = "#A1A1A6"
    border = "#3A3A3C"
    input_bg = "#242426"
else:
    bg = "#F5F5F7"
    card = "#FFFFFF"
    text = "#1D1D1F"
    muted = "#6E6E73"
    border = "#D2D2D7"
    input_bg = "#FFFFFF"


# ---------------- CUSTOM CSS ----------------

st.markdown(f"""
<style>

.stApp,
[data-testid="stAppViewContainer"] {{
    background-color: {bg} !important;
    color: {text} !important;
}}

[data-testid="stHeader"] {{
    background-color: {bg} !important;
}}

.block-container {{
    max-width: 760px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}}

h1, h2, h3, p, label,
[data-testid="stMarkdownContainer"] {{
    color: {text} !important;
}}

.hero-title {{
    text-align: center;
    font-size: 58px;
    font-weight: 750;
    letter-spacing: -2.5px;
    color: {text};
    margin-top: 35px;
}}

.hero-title span {{
    color: #0071E3;
}}

.subtitle {{
    text-align: center;
    color: {muted} !important;
    font-size: 19px;
    margin-top: 8px;
    margin-bottom: 55px;
}}

.section-title {{
    font-size: 23px;
    font-weight: 650;
    color: {text};
    margin-bottom: 15px;
}}

.stTextArea textarea {{
    background-color: {input_bg} !important;
    color: {text} !important;
    border: 1px solid {border} !important;
    border-radius: 18px !important;
    padding: 18px !important;
    font-size: 16px !important;
    caret-color: {text} !important;
}}

.stTextArea textarea::placeholder {{
    color: {muted} !important;
    opacity: 1 !important;
}}

[data-testid="stButton"] button {{
    width: 100%;
    height: 52px;
    border: none !important;
    border-radius: 30px !important;
    background: linear-gradient(90deg, #0071E3, #2997FF) !important;
    color: #FFFFFF !important;
    font-size: 16px !important;
    font-weight: 600 !important;
    transition: 0.2s ease;
}}

[data-testid="stButton"] button:hover {{
    transform: scale(1.01);
    background: #0077ED !important;
    color: #FFFFFF !important;
}}

.result-card {{
    background-color: {card};
    border: 1px solid {border};
    border-radius: 20px;
    padding: 28px;
    text-align: center;
    margin-top: 25px;
}}

.result-card h2 {{
    margin-bottom: 8px;
}}

.result-card p {{
    color: {muted} !important;
    margin-bottom: 0;
}}

.info-card {{
    background-color: {card};
    border: 1px solid {border};
    border-radius: 18px;
    padding: 18px;
    text-align: center;
    margin-top: 35px;
}}

.info-number {{
    color: #0071E3;
    font-size: 25px;
    font-weight: 700;
}}

.info-label {{
    color: {muted};
    font-size: 13px;
}}

.footer {{
    text-align: center;
    color: {muted};
    font-size: 13px;
    margin-top: 45px;
}}

</style>
""", unsafe_allow_html=True)


# ---------------- MAIN INTERFACE ----------------

st.markdown("""
<div class="hero-title">
    Spam Zero<span>.</span>
</div>

<div class="subtitle">
    A smarter way to protect your inbox.
</div>
""", unsafe_allow_html=True)


st.markdown(
    '<div class="section-title">Analyze a message</div>',
    unsafe_allow_html=True
)

def clear_input():
    st.session_state["sms_input"] = ""

message = st.text_area(
    "Message",
    placeholder="Paste your SMS message here...",
    height=150,
    label_visibility="collapsed",
    key="sms_input"
)

st.write("")

# ---------------- PREDICTION ----------------

# ---------------- PREDICTION ----------------

# ---------------- BUTTONS ----------------

col1, col2 = st.columns(2)

with col1:
    analyze = st.button("Analyze Message", use_container_width=True)

with col2:
    st.button(
        "Clear",
        use_container_width=True,
        on_click=clear_input
    )

# ---------------- PREDICTION ----------------

if analyze:

    message = st.session_state["sms_input"]

    if not message.strip():
        st.warning("Please enter a message.")

    else:
        cleaned_message = clean_text(message)

        if not cleaned_message:
            st.warning("Please enter a message containing usable words.")

        else:
            prediction = model.predict([cleaned_message])[0]

            probabilities = model.predict_proba([cleaned_message])[0]

            spam_index = list(model.classes_).index("spam")
            ham_index = list(model.classes_).index("ham")

            spam_probability = probabilities[spam_index] * 100
            ham_probability = probabilities[ham_index] * 100

            confidence = max(spam_probability, ham_probability)
            # Save prediction to history
            st.session_state["history"].insert(0, {
                "message": message,
                "prediction": prediction.upper(),
                "confidence": round(confidence, 2)
})
            if prediction == "spam":
                st.markdown("""
                <div class="result-card">
                    <h2 style="color:#FF453A !important;">
                        ⚠️ SPAM DETECTED
                    </h2>
                    <p>This message has been classified as spam.</p>
                </div>
                """, unsafe_allow_html=True)

            else:
                st.markdown("""
                <div class="result-card">
                    <h2 style="color:#30D158 !important;">
                        ✓ HAM MESSAGE
                    </h2>
                    <p>This message has been classified as legitimate.</p>
                </div>
                """, unsafe_allow_html=True)

            st.write("")
            st.markdown("### Prediction probabilities")

            col1, col2 = st.columns(2)

            with col1:
                st.metric("Spam", f"{spam_probability:.2f}%")
                st.progress(int(spam_probability))

            with col2:
                st.metric("Ham", f"{ham_probability:.2f}%")
                st.progress(int(ham_probability))

# ---------------- MODEL INFORMATION ----------------

st.markdown("""
<div class="info-card">
    <div class="info-number">97.39%</div>
    <div class="info-label">TEST ACCURACY</div>
</div>
""", unsafe_allow_html=True)


# ---------------- PREDICTION HISTORY ----------------

st.write("")
st.divider()

st.markdown("## Recent Predictions")

if st.session_state["history"]:

    for item in st.session_state["history"]:

        with st.container(border=True):

            st.write(f"**Message:** {item['message']}")

            if item["prediction"] == "SPAM":
                st.error("SPAM")
            else:
                st.success("HAM")

            st.caption(
                f"Confidence: {item['confidence']}%"
            )

    if st.button("Clear History"):
        st.session_state["history"] = []
        st.rerun()

else:
    st.caption("Your analyzed messages will appear here.")

# ---------------- FOOTER ----------------

st.markdown("""
<div class="footer">
    Powered by Machine Learning<br>
    CountVectorizer + Multinomial Naive Bayes<br><br>
    Spam Zero © 2026
</div>
""", unsafe_allow_html=True)
