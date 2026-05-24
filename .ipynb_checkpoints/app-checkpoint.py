import streamlit as st
import pandas as pd
import joblib
import random
import time

# =========================
# PAGE CONFIG
# =========================
st.set_page_config(
    page_title="CreditWise AI",
    page_icon="🏦",
    layout="centered"
)

# =========================
# BACKGROUND + STYLE
# =========================
st.markdown("""
<style>


/* ✨ LABEL TEXT */
[data-testid="stNumberInput"] label p,
[data-testid="stSelectbox"] label p {
    display: inline-flex !important;
    align-items: center !important;
    justify-content: center !important;
    gap: 10px;
    width: 100%;
    color: white !important;
    font-size: 18px !important;
    font-weight: bold !important;
}

/* 🌈 LEFT ARROW */
[data-testid="stNumberInput"] label p::before,
[data-testid="stSelectbox"] label p::before {
    content: "<<━━";
    
    background: linear-gradient(
        90deg,
        red,
        orange,
        yellow,
        lime,
        cyan,
        blue,
        violet
    );

    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;

    font-size: 22px !important;
    font-weight: bold !important;
}

/* 🌈 RIGHT ARROW */
[data-testid="stNumberInput"] label p::after,
[data-testid="stSelectbox"] label p::after {
    content: "━━>>";

    background: linear-gradient(
        90deg,
        violet,
        blue,
        cyan,
        lime,
        yellow,
        orange,
        red
    );

    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;

    font-size: 22px !important;
    font-weight: bold !important;
}


/* 💖 LABEL FULL WIDTH */
[data-testid="stNumberInput"] label,
[data-testid="stSelectbox"] label {
    display: flex !important;
    justify-content: space-between !important;
    align-items: center;
    width: 100%;
}

/* 💖 HEART */
[data-testid="stNumberInput"] label::after,
[data-testid="stSelectbox"] label::after {
    content: "💖";
    animation: heartbeat 1s infinite;
}

/* ❤️ ANIMATION */
@keyframes heartbeat {
    0% { transform: scale(1); }
    25% { transform: scale(1.2); }
    50% { transform: scale(1); }
    75% { transform: scale(1.2); }
    100% { transform: scale(1); }
}




/* 💖 ANIMATED HEART */
[data-testid="stNumberInput"] label::before,
[data-testid="stSelectbox"] label::before {
    content: "💖 ";
    display: inline-block;
    animation: heartbeat 1s infinite;
    margin-right: 5px;
}

@keyframes heartbeat {
    0% { transform: scale(1); }
    25% { transform: scale(1.2); }
    50% { transform: scale(1); }
    75% { transform: scale(1.2); }
    100% { transform: scale(1); }
}



div[data-testid="stForm"] {
    position: relative;
    padding: 20px;
    border-radius: 18px;
    background: transparent;
    overflow: visible;   /* ⭐ IMPORTANT FIX */
}

/* 🌈 RAINBOW BORDER LAYER */
div[data-testid="stForm"]::before {
    content: "";
    position: absolute;
    inset: 0;   /* replaces top/left/right/bottom */
    border-radius: 18px;
    padding: 3px;  /* border thickness */

    background: linear-gradient(
        270deg,
        #ff0000,
        #ff7300,
        #fffb00,
        #48ff00,
        #00ffd5,
        #002bff,
        #7a00ff,
        #ff00c8,
        #ff0000
    );

    background-size: 400% 400%;
    animation: borderMove 4s linear infinite;

    /* show only border (cut middle) */
    -webkit-mask: 
        linear-gradient(#000 0 0) content-box,
        linear-gradient(#000 0 0);
    -webkit-mask-composite: xor;
    mask-composite: exclude;

    z-index: 0;
}

/* keep form content above border */
div[data-testid="stForm"] > div {
    position: relative;
    z-index: 1;
}

/* ✨ animation */
@keyframes borderMove {
    0% { background-position: 0% 50%; }
    100% { background-position: 100% 50%; }
}




/* 📝 Placeholder text black */
input::placeholder {
    color: black !important;
    opacity: 1;
}

/* Streamlit input text styling */
input, textarea {
    color: white !important;   /* typed text */
}

/* dropdown text */
div[data-baseweb="select"] {
    color: white !important;
}





/* TEXT INPUT PLACEHOLDER */
input::placeholder {
    color: black !important;
    opacity: 1 !important;
}

/* TEXT INPUT BOX TEXT */
div[data-testid="stTextInput"] input {
    color: black !important;
}

/* NUMBER INPUT TEXT */
div[data-testid="stNumberInput"] input {
    color: black !important;
}

/* BASEWEB SELECTBOX TEXT (NOT REAL PLACEHOLDER BUT UI TEXT) */
div[data-baseweb="select"] * {
    color: black !important;
}

/* DROPDOWN OPTIONS */
div[role="listbox"] * {
    color: black !important;
}








/* NORMAL TEXT */
label, p, h1, h2, h3, h4, h5, h6, span {
    color: white !important;
}

/* INPUT TEXT */
input, textarea {
    color: black !important;
}

/* PLACEHOLDER */
input::placeholder {
    color: gray !important;
}

/* SELECTBOX SELECTED VALUE */
div[data-baseweb="select"] > div {
    color: black !important;
    background-color: white !important;
}

/* SELECTBOX INNER TEXT */
div[data-baseweb="select"] span {
    color: black !important;
}

/* DROPDOWN MENU */
div[role="listbox"] {
    background-color: white !important;
}

/* DROPDOWN OPTIONS */
div[role="option"] {
    color: black !important;
    background-color: white !important;
}

/* HOVER OPTION */
div[role="option"]:hover {
    background-color: #f1f1f1 !important;
    color: black !important;
}







.stApp {
    background: linear-gradient(-45deg, #0f172a, #1e293b, #0ea5e9, #9333ea);
    background-size: 400% 400%;
    animation: gradientBG 12s ease infinite;
}

@keyframes gradientBG {
    0% {background-position:0% 50%}
    50% {background-position:100% 50%}
    100% {background-position:0% 50%}
}

h1 {
    color: white;
    text-align: center;
    font-size: 40px;
    font-weight: 800;
    text-shadow: 0px 0px 10px #000;
}

.result-box {
    padding: 20px;
    border-radius: 15px;
    text-align: center;
    font-size: 22px;
    font-weight: bold;
    margin-top: 20px;
    backdrop-filter: blur(10px);
}

.approved {
    background: rgba(34, 197, 94, 0.2);
    color: #4ade80;
    border: 1px solid #22c55e;
}

.rejected {
    background: rgba(239, 68, 68, 0.2);
    color: #f87171;
    border: 1px solid #ef4444;
}

.stButton button {
    background: linear-gradient(90deg, #22c55e, #0ea5e9);
    color: white;
    border-radius: 12px;
    font-size: 18px;
}



.heart {
    position: fixed;
    top: -10px;
    font-size: 45px;   /* ⭐ LARGE HEART SIZE */
    color: rgba(255, 105, 180, 0.9);
    animation: fall linear infinite;
    z-index: 9999;
    pointer-events: none;
}

@keyframes fall {
    0% {
        transform: translateY(-10vh);
        opacity: 1;
    }
    100% {
        transform: translateY(110vh);
        opacity: 0;
    }
}


.result-box {
    padding: 25px;
    border-radius: 18px;
    text-align: center;
    font-size: 24px;
    font-weight: bold;
    margin-top: 20px;

    width: 90%;              /* ⭐ LARGE WIDTH */
    margin-left: auto;
    margin-right: auto;

    color: white;
    backdrop-filter: blur(12px);

    background: linear-gradient(
        270deg,
        #ff0000,
        #ff7300,
        #fffb00,
        #48ff00,
        #00ffd5,
        #002bff,
        #7a00ff,
        #ff00c8,
        #ff0000
    );

    background-size: 200% 200%;
    animation: rainbowBG 5s linear infinite;

    box-shadow: 0px 0px 25px rgba(0,0,0,0.4);
}

/* 🌈 RAINBOW ANIMATION */
@keyframes rainbowBG {
    0% {
        background-position: 0% 50%;
    }
    100% {
        background-position: 100% 50%;
    }
}


</style>
""", unsafe_allow_html=True)

# =========================
# HEART RAIN
# =========================
def heart_rain():
    hearts = ["💖", "💙", "💜", "💚", "💛"]

    html = ""
    for i in range(50):  # more hearts = more continuous rain
        html += f"""
        <div class='heart'
             style='left:{random.randint(0,100)}vw;
                    animation-duration:{random.uniform(2,4)}s;
                    animation-delay:{random.uniform(0,3)}s;'>
            {random.choice(hearts)}
        </div>
        """

    st.markdown(html, unsafe_allow_html=True)
# =========================
# LOAD MODEL
# =========================
model = joblib.load("loan_model.pkl")
scaler = joblib.load("scaler.pkl")

# =========================
# FEATURE ORDER
# =========================
feature_order = [
    'Applicant_Income','Coapplicant_Income','Age','Dependents',
    'Credit_Score','Existing_Loans','DTI_Ratio','Savings',
    'Collateral_Value','Loan_Amount','Loan_Term','Education_Level',
    'Employment_Status_Salaried','Employment_Status_Self-employed',
    'Employment_Status_Unemployed','Marital_Status_Single',
    'Loan_Purpose_Car','Loan_Purpose_Education','Loan_Purpose_Home',
    'Loan_Purpose_Personal','Property_Area_Semiurban',
    'Property_Area_Urban','Gender_Male',
    'Employer_Category_Government','Employer_Category_MNC',
    'Employer_Category_Private','Employer_Category_Unemployed'
]

# =========================
# TITLE
# =========================
st.title("🏦 CreditWise AI Loan Predictor")

st.write("🚀 Smart AI checks your loan eligibility in seconds")

import random
import streamlit as st

def heart_rain():
    hearts = ["💖", "💙", "💜", "💚", "💛"]

    html = ""
    for i in range(50):  # density of rain
        html += f"""
        <div class='heart'
             style='left:{random.randint(0,100)}vw;
                    animation-duration:{random.uniform(2,5)}s;
                    animation-delay:{random.uniform(0,3)}s;'>
            {random.choice(hearts)}
        </div>
        """

    st.markdown(html, unsafe_allow_html=True)
# =========================
# INPUT
# =========================
with st.form("loan_form"):

    Applicant_Income = st.number_input("Applicant Income", 30000.0)
    Coapplicant_Income = st.number_input("Coapplicant Income", 10000.0)
    Age = st.number_input("Age", 30)
    Dependents = st.number_input("Dependents", 1)
    Credit_Score = st.number_input("Credit Score", 750.0)
    Existing_Loans = st.number_input("Existing Loans", 0)
    DTI_Ratio = st.number_input("DTI Ratio", 0.2)
    Savings = st.number_input("Savings", 10000.0)
    Collateral_Value = st.number_input("Collateral Value", 50000.0)
    Loan_Amount = st.number_input("Loan Amount", 20000.0)
    Loan_Term = st.number_input("Loan Term", 24)

    Education_Level = st.selectbox("Education", [0,1])

    Employment = st.selectbox("Employment", ["Salaried","Self-employed","Unemployed"])
    Marital_Status = st.selectbox("Marital Status", ["Single","Married"])
    Loan_Purpose = st.selectbox("Loan Purpose", ["Car","Education","Home","Personal"])
    Property_Area = st.selectbox("Property Area", ["Semiurban","Urban"])
    Gender = st.selectbox("Gender", ["Male","Female"])
    Employer_Category = st.selectbox("Employer Category", ["Government","MNC","Private","Unemployed"])

    submit = st.form_submit_button("💡 Predict Loan")

# =========================
# PREDICTION
# =========================
if submit:

    heart_rain()

    input_data = pd.DataFrame([{
        'Applicant_Income': Applicant_Income,
        'Coapplicant_Income': Coapplicant_Income,
        'Age': Age,
        'Dependents': Dependents,
        'Credit_Score': Credit_Score,
        'Existing_Loans': Existing_Loans,
        'DTI_Ratio': DTI_Ratio,
        'Savings': Savings,
        'Collateral_Value': Collateral_Value,
        'Loan_Amount': Loan_Amount,
        'Loan_Term': Loan_Term,
        'Education_Level': Education_Level,

        'Employment_Status_Salaried': 1 if Employment=="Salaried" else 0,
        'Employment_Status_Self-employed': 1 if Employment=="Self-employed" else 0,
        'Employment_Status_Unemployed': 1 if Employment=="Unemployed" else 0,

        'Marital_Status_Single': 1 if Marital_Status=="Single" else 0,

        'Loan_Purpose_Car': 1 if Loan_Purpose=="Car" else 0,
        'Loan_Purpose_Education': 1 if Loan_Purpose=="Education" else 0,
        'Loan_Purpose_Home': 1 if Loan_Purpose=="Home" else 0,
        'Loan_Purpose_Personal': 1 if Loan_Purpose=="Personal" else 0,

        'Property_Area_Semiurban': 1 if Property_Area=="Semiurban" else 0,
        'Property_Area_Urban': 1 if Property_Area=="Urban" else 0,

        'Gender_Male': 1 if Gender=="Male" else 0,

        'Employer_Category_Government': 1 if Employer_Category=="Government" else 0,
        'Employer_Category_MNC': 1 if Employer_Category=="MNC" else 0,
        'Employer_Category_Private': 1 if Employer_Category=="Private" else 0,
        'Employer_Category_Unemployed': 1 if Employer_Category=="Unemployed" else 0
    }])

    input_data = input_data[feature_order]
    scaled = scaler.transform(input_data)

    prob = model.predict_proba(scaled)[0][1]

    threshold = 0.40

    st.progress(int(prob * 100))

    if prob >= threshold:
        st.markdown(f"""
        <div class="result-box approved">
            ✅ LOAN APPROVED<br>
            Probability: {prob:.4f}
        </div>
        """, unsafe_allow_html=True)
        st.balloons()
    else:
        st.markdown(f"""
        <div class="result-box rejected">
            ❌ LOAN REJECTED<br>
            Probability: {prob:.4f}
        </div>
        """, unsafe_allow_html=True)

    st.info(f"Threshold Used: {threshold}")