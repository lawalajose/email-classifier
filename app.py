import streamlit as st
import joblib

# ==========================================
# PAGE CONFIG
# ==========================================
st.set_page_config(
    page_title="MailGuard AI | Spam Detection",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="collapsed",
)


# ==========================================
# LOAD MODEL
# ==========================================
@st.cache_resource
def load_model():
    model = joblib.load("spam_classifier.pkl")
    vectorizer = joblib.load("vectorizer.pkl")
    return model, vectorizer


model, vectorizer = load_model()

# ==========================================
# SESSION STATE
# ==========================================
if "prediction" not in st.session_state:
    st.session_state.prediction = None

if "analyzed_email" not in st.session_state:
    st.session_state.analyzed_email = ""

# ==========================================
# PROFESSIONAL DARK THEME
# ==========================================
st.markdown(
    """
<style>


@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

:root {
    color-scheme: dark;
    --background: #080D18;
    --surface: #111827;
    --surface-light: #182235;
    --primary: #3B82F6;
    --cyan: #22D3EE;
    --text: #F1F5F9;
    --muted: #CBD5E1;
}

/* Global styling */
html, body, .stApp,
[class*="css"] {
    font-family: 'Inter', sans-serif !important;
}

.stApp {
    background: #080D18 !important;
    color: #F1F5F9 !important;
}

/* Force readable text throughout Streamlit */
.stApp p,
.stApp span,
.stApp label,
.stApp li,
.stApp div {
    color: inherit;
}

/* Main headings */
.stApp h1,
.stApp h2,
.stApp h3,
.stApp h4,
.stApp h5,
.stApp h6 {
    color: #F8FAFC !important;
}

/* Markdown text */
.stMarkdown p,
.stMarkdown li,
.stMarkdown strong {
    color: #E2E8F0 !important;
}

/* Header */
header[data-testid="stHeader"] {
    background: #080D18 !important;
}

/* Main container */
.block-container {
    max-width: 1100px;
    padding-top: 2.5rem;
    padding-bottom: 3rem;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: #0D1422 !important;
    border-right: 1px solid #1E293B;
}

section[data-testid="stSidebar"] * {
    color: #E2E8F0 !important;
}

section[data-testid="stSidebar"] h1,
section[data-testid="stSidebar"] h2,
section[data-testid="stSidebar"] h3 {
    color: #F8FAFC !important;
}

/* Caption */
.stCaption,
[data-testid="stCaptionContainer"],
[data-testid="stCaptionContainer"] p {
    color: #CBD5E1 !important;
}

/* Brand */
.brand {
    display: flex;
    align-items: center;
    gap: 12px;
    margin-bottom: 45px;
}

.brand-icon {
    width: 46px;
    height: 46px;
    border-radius: 14px;
    background: linear-gradient(135deg, #2563EB, #06B6D4);
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 24px;
    box-shadow: 0 5px 25px rgba(37,99,235,0.3);
}

.brand-name {
    font-size: 20px;
    font-weight: 800;
    color: #F8FAFC !important;
}

.brand-sub {
    font-size: 11px;
    color: #CBD5E1 !important;
    letter-spacing: 1px;
}

/* Hero */
.hero {
    text-align: center;
    margin-bottom: 40px;
}

.hero-tag {
    display: inline-block;
    padding: 7px 14px;
    border-radius: 30px;
    background: rgba(59,130,246,0.10);
    border: 1px solid rgba(59,130,246,0.25);
    color: #93C5FD !important;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 1.5px;
    margin-bottom: 20px;
}

.hero h1 {
    color: #F8FAFC !important;
    font-size: clamp(32px, 5vw, 48px);
    font-weight: 800;
    letter-spacing: -2px;
    margin: 0;
}

.hero h1 span {
    background: linear-gradient(90deg, #60A5FA, #22D3EE);
    -webkit-background-clip: text;
    background-clip: text;
    -webkit-text-fill-color: transparent !important;
}

.hero p {
    color: #CBD5E1 !important;
    font-size: 15px;
    margin-top: 14px;
}

/* Panels */
.panel {
    background: linear-gradient(145deg, #111C2E, #0D1524);
    border: 1px solid #26354B;
    border-radius: 20px;
    padding: 30px;
    margin-bottom: 22px;
    box-shadow: 0 15px 40px rgba(0,0,0,0.15);
}

.panel-title {
    font-size: 19px;
    font-weight: 700;
    color: #F8FAFC !important;
    margin-bottom: 6px;
}

.panel-subtitle {
    color: #CBD5E1 !important;
    font-size: 13px;
    margin-bottom: 24px;
}

/* Text area */
.stTextArea label,
.stTextArea label p {
    color: #F1F5F9 !important;
    font-weight: 700 !important;
}

.stTextArea textarea,
textarea {
    background: #0B1322 !important;
    color: #F8FAFC !important;
    -webkit-text-fill-color: #F8FAFC !important;
    border: 1px solid #475569 !important;
    border-radius: 12px !important;
    font-size: 14px !important;
    padding: 15px !important;
    caret-color: #FFFFFF !important;
}

.stTextArea textarea::placeholder,
textarea::placeholder {
    color: #94A3B8 !important;
    -webkit-text-fill-color: #94A3B8 !important;
    opacity: 1 !important;
}

.stTextArea textarea:focus,
textarea:focus {
    border-color: #3B82F6 !important;
    box-shadow: 0 0 0 1px #3B82F6 !important;
}

/* Buttons */
.stButton > button {
    width: 100%;
    height: 52px;
    border: none !important;
    border-radius: 12px;
    background: linear-gradient(90deg, #2563EB, #0891B2) !important;
    color: #FFFFFF !important;
    font-weight: 700;
    font-size: 15px;
    transition: all 0.25s ease;
}

.stButton > button p,
.stButton > button span {
    color: #FFFFFF !important;
}

.stButton > button:hover {
    background: linear-gradient(90deg, #1D4ED8, #0E7490) !important;
    box-shadow: 0 5px 25px rgba(37,99,235,0.3);
    transform: translateY(-2px);
}

/* Alerts */
[data-testid="stAlert"] {
    background: #172338 !important;
    color: #F8FAFC !important;
    border: 1px solid #475569 !important;
}

[data-testid="stAlert"] p,
[data-testid="stAlert"] span {
    color: #F8FAFC !important;
}

/* Spinner */
[data-testid="stSpinner"] p {
    color: #E2E8F0 !important;
}

/* Results */
.result {
    padding: 28px;
    border-radius: 16px;
    text-align: center;
    margin-top: 20px;
}

.spam {
    background: rgba(239,68,68,0.10);
    border: 1px solid rgba(239,68,68,0.45);
}

.ham {
    background: rgba(34,197,94,0.10);
    border: 1px solid rgba(34,197,94,0.45);
}

.result-icon {
    font-size: 42px;
    margin-bottom: 12px;
}

.result-title {
    font-size: 25px;
    font-weight: 800;
    margin-bottom: 8px;
}

.spam .result-title {
    color: #FCA5A5 !important;
}

.ham .result-title {
    color: #86EFAC !important;
}

.result-text {
    color: #E2E8F0 !important;
    font-size: 13px;
    line-height: 1.7;
}

/* Info cards */
.info-card {
    background: #111C2E;
    border: 1px solid #26354B;
    border-radius: 15px;
    padding: 20px;
    text-align: center;
}

.info-icon {
    font-size: 25px;
    margin-bottom: 10px;
}

.info-title {
    color: #F8FAFC !important;
    font-size: 14px;
    font-weight: 700;
}

.info-text {
    color: #CBD5E1 !important;
    font-size: 12px;
    margin-top: 6px;
}

/* Footer */
.footer {
    border-top: 1px solid #334155;
    padding-top: 25px;
    margin-top: 50px;
    text-align: center;
    color: #CBD5E1 !important;
    font-size: 12px;
}

.footer p,
.footer b {
    color: #CBD5E1 !important;
}

/* Dividers */
.stDivider {
    border-color: #334155 !important;
}

/* Remove excessive spacing */
div[data-testid="stVerticalBlock"] {
    gap: 1rem;
}

/* Scrollbar */
::-webkit-scrollbar {
    width: 8px;
}

::-webkit-scrollbar-track {
    background: #080D18;
}

::-webkit-scrollbar-thumb {
    background: #334155;
    border-radius: 10px;
}


</style>
""",
    unsafe_allow_html=True,
)

# ==========================================
# SIDEBAR
# ==========================================
with st.sidebar:

    st.markdown(
        """
    <div class="brand">
        <div class="brand-icon">🛡️</div>
        <div>
            <div class="brand-name">MailGuard AI</div>
            <div class="brand-sub">EMAIL SECURITY</div>
        </div>
    </div>
    """,
        unsafe_allow_html=True,
    )

    st.markdown("### Navigation")
    st.markdown("📨 &nbsp; Email Scanner")
    st.markdown("🛡️ &nbsp; Spam Protection")
    st.markdown("🤖 &nbsp; AI Classification")

    st.divider()

    st.markdown("### About MailGuard")
    st.caption(
        "MailGuard AI uses machine learning to "
        "identify unwanted and suspicious email messages."
    )

    st.divider()

    st.markdown(
        "<span style='color:#64748B;font-size:11px;'>"
        "VERSION 1.0.0<br>POWERED BY PYTHON & STREAMLIT"
        "</span>",
        unsafe_allow_html=True,
    )

# ==========================================
# HERO SECTION
# ==========================================
st.markdown(
    """
<div class="hero">
    <div class="hero-tag">✦ INTELLIGENT EMAIL SECURITY</div>
    <h1>Protect Your Inbox with <span>AI</span></h1>
    <p>
        Analyze email messages instantly using machine learning.
        Detect spam before it reaches your inbox.
    </p>
</div>
""",
    unsafe_allow_html=True,
)

# ==========================================
# EMAIL INPUT PANEL
# ==========================================
st.markdown(
    """
<div class="panel">
    <div class="panel-title">📨 Email Analysis</div>
    <div class="panel-subtitle">
        Enter an email message to analyze its content and classification.
    </div>
</div>
""",
    unsafe_allow_html=True,
)

email = st.text_area(
    "EMAIL CONTENT",
    placeholder="Paste your email message here...\n\nExample: Congratulations! You have won a free prize. Click here to claim your reward.",
    height=220,
    label_visibility="visible",
    key="email_input",
)

st.caption(
    "🔒 Your message is processed using your locally loaded machine learning model."
)

# ==========================================
# ANALYZE BUTTON
# ==========================================
if st.button("🛡️  ANALYZE EMAIL", use_container_width=True):

    if not email.strip():
        st.warning("Please enter an email message before analyzing.")

    else:

        with st.spinner("AI is analyzing your email..."):

            email_vector = vectorizer.transform([email])
            prediction = model.predict(email_vector)[0]

            st.session_state.prediction = prediction
            st.session_state.analyzed_email = email

# ==========================================
# DISPLAY RESULTS
# ==========================================
if st.session_state.prediction is not None:

    st.markdown("---")
    st.markdown("### Analysis Results")

    if st.session_state.prediction == "spam":

        st.markdown(
            """
        <div class="result spam">
            <div class="result-icon">🚨</div>
            <div class="result-title">SPAM DETECTED</div>
            <div class="result-text">
                This email has been classified as spam.<br>
                Exercise caution and avoid suspicious links,
                attachments, or requests for personal information.
            </div>
        </div>
        """,
            unsafe_allow_html=True,
        )

    else:

        st.markdown(
            """
        <div class="result ham">
            <div class="result-icon">✓</div>
            <div class="result-title">HAM DETECTED</div>
            <div class="result-text">
                This email has been classified as legitimate (Not Spam).<br>
                However, this classification does not guarantee that
                the sender or message is trustworthy.
            </div>
        </div>
        """,
            unsafe_allow_html=True,
        )

# ==========================================
# FEATURES
# ==========================================
st.markdown("<br>", unsafe_allow_html=True)
st.markdown("### Why MailGuard AI?")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown(
        """
    <div class="info-card">
        <div class="info-icon">⚡</div>
        <div class="info-title">Fast Detection</div>
        <div class="info-text">
            Get email classifications in seconds.
        </div>
    </div>
    """,
        unsafe_allow_html=True,
    )

with col2:
    st.markdown(
        """
    <div class="info-card">
        <div class="info-icon">🤖</div>
        <div class="info-title">AI Powered</div>
        <div class="info-text">
            Machine learning-based email classification.
        </div>
    </div>
    """,
        unsafe_allow_html=True,
    )

with col3:
    st.markdown(
        """
    <div class="info-card">
        <div class="info-icon">🔐</div>
        <div class="info-title">Local Processing</div>
        <div class="info-text">
            Predictions run using your locally loaded model.
        </div>
    </div>
    """,
        unsafe_allow_html=True,
    )

# ==========================================
# FOOTER
# ==========================================
st.markdown(
    """
<div class="footer">
    <p>🛡️ <b>MailGuard AI</b> | Intelligent Email Security</p>
    <p>Built with Python, Streamlit & Machine Learning</p>
    <p>© 2026 MailGuard AI. All rights reserved.</p>
</div>
""",
    unsafe_allow_html=True,
)
