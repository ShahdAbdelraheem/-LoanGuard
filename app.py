import streamlit as st
import pandas as pd
import joblib


# =========================================================
# PAGE CONFIG
# =========================================================

st.set_page_config(
    page_title="LoanGuard | Loan Prediction",
    page_icon="💳",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =========================================================
# CUSTOM CSS
# =========================================================

st.markdown("""
<style>

/* =======================
   GLOBAL
======================= */

.stApp {
    background:
        radial-gradient(
            circle at 10% 10%,
            rgba(212, 175, 55, 0.08),
            transparent 30%
        ),
        radial-gradient(
            circle at 90% 20%,
            rgba(59, 130, 246, 0.08),
            transparent 30%
        ),
        #07111f;
    color: #e5e7eb;
}

.block-container {
    max-width: 1250px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}


/* =======================
   SIDEBAR
======================= */

section[data-testid="stSidebar"] {
    background: #050b14;
    border-right: 1px solid rgba(255,255,255,0.08);
}

section[data-testid="stSidebar"] h1 {
    color: #d4af37;
}

.sidebar-title {
    font-size: 28px;
    font-weight: 800;
    color: #d4af37;
}

.sidebar-text {
    color: #94a3b8;
    font-size: 14px;
    line-height: 1.7;
}


/* =======================
   HERO
======================= */

.hero {
    padding: 42px 45px;
    border-radius: 28px;
    background:
        linear-gradient(
            135deg,
            rgba(15, 23, 42, 0.98),
            rgba(20, 35, 65, 0.95)
        );
    border: 1px solid rgba(212,175,55,0.25);
    box-shadow:
        0 20px 60px rgba(0,0,0,0.35);
    margin-bottom: 30px;
}

.hero-badge {
    display: inline-block;
    padding: 7px 14px;
    border-radius: 30px;
    background: rgba(212,175,55,0.12);
    border: 1px solid rgba(212,175,55,0.30);
    color: #f1d675;
    font-size: 13px;
    font-weight: 700;
    margin-bottom: 15px;
}

.hero-title {
    font-size: 50px;
    font-weight: 900;
    color: #ffffff;
    letter-spacing: -1.5px;
    margin-bottom: 8px;
}

.hero-title span {
    color: #d4af37;
}

.hero-subtitle {
    font-size: 21px;
    color: #cbd5e1;
    margin-bottom: 20px;
}

.hero-description {
    color: #94a3b8;
    font-size: 16px;
    line-height: 1.8;
    max-width: 850px;
}


/* =======================
   SECTION TITLES
======================= */

.section-title {
    font-size: 30px;
    font-weight: 850;
    color: #ffffff;
    margin-top: 35px;
    margin-bottom: 18px;
}

.section-line {
    height: 3px;
    width: 65px;
    background: #d4af37;
    margin-top: -10px;
    margin-bottom: 22px;
    border-radius: 10px;
}


/* =======================
   STAT CARDS
======================= */

.stat-card {
    background: linear-gradient(
        145deg,
        #101d30,
        #0b1625
    );
    border: 1px solid rgba(255,255,255,0.07);
    border-radius: 20px;
    padding: 23px;
    min-height: 125px;
    box-shadow: 0 12px 30px rgba(0,0,0,0.20);
}

.stat-icon {
    font-size: 25px;
    margin-bottom: 8px;
}

.stat-label {
    color: #94a3b8;
    font-size: 13px;
    text-transform: uppercase;
    letter-spacing: 1px;
}

.stat-value {
    color: #ffffff;
    font-size: 27px;
    font-weight: 800;
    margin-top: 5px;
}


/* =======================
   INFO CARDS
======================= */

.info-card {
    background: #0c1929;
    border: 1px solid rgba(255,255,255,0.07);
    border-radius: 20px;
    padding: 25px;
    height: 100%;
}

.info-card h3 {
    color: #d4af37;
    font-size: 20px;
}

.info-card p {
    color: #94a3b8;
    line-height: 1.7;
}


/* =======================
   PREDICTION AREA
======================= */

.prediction-box {
    background:
        linear-gradient(
            145deg,
            #0e1c2e,
            #0a1524
        );
    border: 1px solid rgba(212,175,55,0.18);
    border-radius: 25px;
    padding: 30px;
    box-shadow: 0 15px 45px rgba(0,0,0,0.25);
}


/* =======================
   INPUTS
======================= */

label {
    color: #cbd5e1 !important;
    font-weight: 600 !important;
}

div[data-baseweb="select"] > div {
    background-color: #111f32;
    border-color: #26364d;
}

input {
    background-color: #111f32 !important;
    color: white !important;
}


/* =======================
   BUTTON
======================= */

.stButton > button {
    width: 100%;
    height: 55px;
    border-radius: 15px;
    border: none;
    background: linear-gradient(
        90deg,
        #b8942f,
        #e0bd55
    );
    color: #07111f;
    font-size: 17px;
    font-weight: 800;
    transition: 0.2s;
}

.stButton > button:hover {
    transform: translateY(-2px);
    box-shadow: 0 8px 25px rgba(212,175,55,0.25);
}


/* =======================
   RESULT
======================= */

.approved {
    margin-top: 25px;
    padding: 30px;
    border-radius: 22px;
    background: rgba(34,197,94,0.10);
    border: 1px solid rgba(34,197,94,0.35);
    text-align: center;
}

.approved h2 {
    color: #4ade80;
    font-size: 32px;
}

.rejected {
    margin-top: 25px;
    padding: 30px;
    border-radius: 22px;
    background: rgba(239,68,68,0.10);
    border: 1px solid rgba(239,68,68,0.35);
    text-align: center;
}

.rejected h2 {
    color: #f87171;
    font-size: 32px;
}


/* =======================
   FOOTER
======================= */

.footer {
    margin-top: 60px;
    padding: 25px;
    border-top: 1px solid rgba(255,255,255,0.08);
    text-align: center;
    color: #64748b;
}

.footer span {
    color: #d4af37;
}

</style>
""", unsafe_allow_html=True)


# =========================================================
# LOAD MODEL
# =========================================================

@st.cache_resource
def load_model():

    model = joblib.load("models/feature_columns.pkl")
    features = joblib.load("models/feature_columns.pkl")

    return model, features


model, feature_columns = load_model()


# =========================================================
# SIDEBAR
# =========================================================

with st.sidebar:

    st.markdown(
        '<div class="sidebar-title">💳 LoanGuard</div>',
        unsafe_allow_html=True
    )

    st.markdown("---")

    st.markdown(
        '<div class="sidebar-text">'
        '<b>Loan Approval Intelligence</b><br><br>'
        'An ML-powered system designed to analyze '
        'applicant financial characteristics and '
        'predict loan approval status.'
        '</div>',
        unsafe_allow_html=True
    )

    st.markdown("---")

    st.markdown("### 🤖 Machine Learning")

    st.markdown(
        '<div class="sidebar-text">'
        '• Data preprocessing<br>'
        '• Feature engineering<br>'
        '• Model comparison<br>'
        '• Model evaluation<br>'
        '• Final prediction'
        '</div>',
        unsafe_allow_html=True
    )

    st.markdown("---")

    st.caption("Built with Python • Scikit-learn • Streamlit")


# =========================================================
# HERO
# =========================================================

st.markdown("""
<div class="hero">

<div class="hero-badge">
🤖 MACHINE LEARNING PROJECT
</div>

<div class="hero-title">
💳 Loan<span>Guard</span>
</div>

<div class="hero-subtitle">
Loan Approval Analysis & Prediction
</div>

<div class="hero-description">
An intelligent Machine Learning system that analyzes
applicant financial and credit characteristics and
predicts whether a loan application is likely to be
approved or rejected.
</div>

</div>
""", unsafe_allow_html=True)


# =========================================================
# PROJECT OVERVIEW
# =========================================================

st.markdown(
    '<div class="section-title">📊 Project Overview</div>'
    '<div class="section-line"></div>',
    unsafe_allow_html=True
)

c1, c2, c3, c4 = st.columns(4)

with c1:
    st.markdown("""
    <div class="stat-card">
    <div class="stat-icon">🤖</div>
    <div class="stat-label">Final Model</div>
    <div class="stat-value">ML Model</div>
    </div>
    """, unsafe_allow_html=True)

with c2:
    st.markdown(f"""
    <div class="stat-card">
    <div class="stat-icon">📊</div>
    <div class="stat-label">Features</div>
    <div class="stat-value">{len(feature_columns)}</div>
    </div>
    """, unsafe_allow_html=True)

with c3:
    st.markdown("""
    <div class="stat-card">
    <div class="stat-icon">🎯</div>
    <div class="stat-label">Problem Type</div>
    <div class="stat-value">Binary</div>
    </div>
    """, unsafe_allow_html=True)

with c4:
    st.markdown("""
    <div class="stat-card">
    <div class="stat-icon">💳</div>
    <div class="stat-label">Target</div>
    <div class="stat-value">Loan Status</div>
    </div>
    """, unsafe_allow_html=True)


# =========================================================
# ABOUT
# =========================================================

st.markdown(
    '<div class="section-title">💳 About LoanGuard</div>'
    '<div class="section-line"></div>',
    unsafe_allow_html=True
)

a1, a2 = st.columns(2)

with a1:

    st.markdown("""
    <div class="info-card">

    <h3>💡 Smarter Loan Decisions</h3>

    <p>
    Loan approval is an important financial decision.
    LoanGuard applies Machine Learning techniques to
    analyze applicant information and identify patterns
    associated with loan approval.
    </p>

    </div>
    """, unsafe_allow_html=True)

with a2:

    st.markdown("""
    <div class="info-card">

    <h3>🎯 Project Goal</h3>

    <p>
    Build a reliable binary classification system that
    predicts loan approval status using financial,
    employment and credit-related characteristics.
    </p>

    </div>
    """, unsafe_allow_html=True)


# =========================================================
# MACHINE LEARNING PIPELINE
# =========================================================

st.markdown(
    '<div class="section-title">⚙️ Machine Learning Pipeline</div>'
    '<div class="section-line"></div>',
    unsafe_allow_html=True
)

p1, p2, p3, p4, p5 = st.columns(5)

pipeline = [
    ("🧹", "Data Cleaning"),
    ("📊", "EDA"),
    ("⚙️", "Preprocessing"),
    ("🤖", "Model Training"),
    ("🏆", "Model Selection")
]

for col, (icon, title) in zip(
    [p1, p2, p3, p4, p5],
    pipeline
):

    with col:

        st.markdown(
            f"""
            <div class="info-card" style="text-align:center;">
            <div style="font-size:30px;">{icon}</div>
            <h3>{title}</h3>
            </div>
            """,
            unsafe_allow_html=True
        )


# =========================================================
# PREDICTION
# =========================================================

st.markdown(
    '<div class="section-title">🔮 Loan Approval Prediction</div>'
    '<div class="section-line"></div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="prediction-box">',
    unsafe_allow_html=True
)

st.write(
    "Enter applicant information to generate a prediction."
)

col1, col2, col3 = st.columns(3)


# =========================================================
# INPUT 1
# =========================================================

with col1:

    person_age = st.number_input(
        "👤 Person Age",
        min_value=18,
        max_value=100,
        value=30
    )

    person_income = st.number_input(
        "💵 Person Income",
        min_value=1.0,
        value=50000.0
    )

    person_home_ownership = st.selectbox(
        "🏠 Home Ownership",
        [
            "RENT",
            "OWN",
            "MORTGAGE",
            "OTHER"
        ]
    )

    person_emp_length = st.number_input(
        "💼 Employment Length",
        min_value=0.0,
        max_value=100.0,
        value=5.0
    )


# =========================================================
# INPUT 2
# =========================================================

with col2:

    loan_intent = st.selectbox(
        "🎯 Loan Intent",
        [
            "PERSONAL",
            "EDUCATION",
            "MEDICAL",
            "VENTURE",
            "HOMEIMPROVEMENT",
            "DEBTCONSOLIDATION"
        ]
    )

    loan_grade = st.selectbox(
        "⭐ Loan Grade",
        [
            "A",
            "B",
            "C",
            "D",
            "E",
            "F",
            "G"
        ]
    )

    loan_amnt = st.number_input(
        "💰 Loan Amount",
        min_value=0.0,
        value=10000.0
    )

    loan_int_rate = st.number_input(
        "📈 Interest Rate",
        min_value=0.0,
        max_value=100.0,
        value=10.0
    )


# =========================================================
# INPUT 3
# =========================================================

with col3:

    loan_percent_income = st.number_input(
        "📊 Loan % of Income",
        min_value=0.0,
        max_value=1.0,
        value=0.20
    )

    cb_person_default_on_file = st.selectbox(
        "⚠️ Previous Default",
        [
            "N",
            "Y"
        ]
    )

    cb_person_cred_hist_length = st.number_input(
        "💳 Credit History Length",
        min_value=0.0,
        max_value=100.0,
        value=5.0
    )


st.markdown("</div>", unsafe_allow_html=True)

st.write("")


# =========================================================
# PREDICT
# =========================================================

if st.button(
    "🔮 Analyze & Predict Loan Status",
    use_container_width=True
):

    loan_income_ratio = (
        loan_amnt / person_income
    )

    input_data = pd.DataFrame({

        "person_age": [person_age],

        "person_income": [person_income],

        "person_home_ownership":
            [person_home_ownership],

        "person_emp_length":
            [person_emp_length],

        "loan_intent":
            [loan_intent],

        "loan_grade":
            [loan_grade],

        "loan_amnt":
            [loan_amnt],

        "loan_int_rate":
            [loan_int_rate],

        "loan_percent_income":
            [loan_percent_income],

        "cb_person_default_on_file":
            [cb_person_default_on_file],

        "cb_person_cred_hist_length":
            [cb_person_cred_hist_length],

        "loan_income_ratio":
            [loan_income_ratio]
    })

    input_data = input_data[feature_columns]

    prediction = model.predict(input_data)[0]


    # =====================================================
    # PROBABILITY
    # =====================================================

    confidence = None

    if hasattr(model, "predict_proba"):

        probabilities = model.predict_proba(
            input_data
        )[0]

        confidence = max(probabilities) * 100


    # =====================================================
    # RESULT
    # =====================================================

    if prediction == 1:

        st.markdown("""
        <div class="approved">

        <h2>✅ Loan Approved</h2>

        <p>
        The model predicts that this application
        belongs to the approved loan class.
        </p>

        </div>
        """, unsafe_allow_html=True)

    else:

        st.markdown("""
        <div class="rejected">

        <h2>❌ Loan Rejected</h2>

        <p>
        The model predicts that this application
        belongs to the rejected loan class.
        </p>

        </div>
        """, unsafe_allow_html=True)


    if confidence is not None:

        st.write("")

        m1, m2 = st.columns(2)

        with m1:

            st.metric(
                "🎯 Prediction Confidence",
                f"{confidence:.2f}%"
            )

        with m2:

            st.metric(
                "📊 Loan / Income Ratio",
                f"{loan_income_ratio:.2f}"
            )


# =========================================================
# FOOTER
# =========================================================

st.markdown("""
<div class="footer">

💳 <b>LoanGuard</b> — Loan Approval Analysis & Prediction

<br><br>

Built with <span>Python</span> •
<span>Scikit-learn</span> •
<span>Streamlit</span>

</div>
""", unsafe_allow_html=True)