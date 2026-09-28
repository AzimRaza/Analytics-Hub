# Course recommendation system
#import essential libraries
import warnings

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
import streamlit as st
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
from assistant.context_builder import build_context

warnings.filterwarnings("ignore")
#load and pre-process data
df=pd.read_excel("datasets/MIS data.xlsx")
df.columns=df.columns.str.strip().str.replace(" ","_").str.replace("-","_")
df["College"]=df["College"].fillna("Not Provided")
df["Branch"]=df["Branch"].str.strip().str.title()
df["Course"]=df["Course"].str.strip().str.title()
df["Subject"]=df["Subject"].str.strip().str.title()

#Encode Features And Train ML Model For Prediction.
features=['Branch','College','Course','Year']
target='Subject'
df_ml=df.dropna(subset=features+[target])
encoders={}
for col in features+[target]:
    le=LabelEncoder()
    df_ml[col]=le.fit_transform(df_ml[col])
    encoders[col]=le
X=df_ml[features]
y=df_ml[target]
model=RandomForestClassifier(n_estimators=100,random_state=42)
model.fit(X,y)

def predict_subjects_ml(branch,college,course,year,top_n=3):
    input_df=pd.DataFrame([[branch,college,course,year]],columns=features)
    for col in features:
        input_df[col]=encoders[col].transform(input_df[col])
    probs=model.predict_proba(input_df)[0]
    top_indices=np.argsort(probs)[::-1][:top_n]
    subjects_name=encoders[target].inverse_transform(top_indices)
    return list(zip(subjects_name,probs[top_indices]))

#CSS
st.markdown("""
<style>

/* =========================
   GLOBAL BACKGROUND
========================= */
html, body, [data-testid="stAppViewContainer"], [data-testid="stApp"] {
    background-color: #0D0D12 !important;
}

/* =========================
   PAGE SPACING
========================= */
.block-container {
    padding-top: 1.5rem !important;
    padding-bottom: 2rem !important;
    padding-left: 2.5rem !important;
    padding-right: 2.5rem !important;
}

/* =========================
   CARD STYLE (STREAMLIT CONTAINERS)
========================= */
.card {
    background: #111118;
    padding: 15px;
    border-radius: 14px;
    margin-bottom: 12px;
    border: 1px solid rgba(255,255,255,0.05);
    width: 100%;
    transition: all 0.2s ease;
}

.card:hover {
    transform: translateY(-3px);
    box-shadow: 0 10px 25px rgba(154,118,255,0.12);
}

.progress-bar-bg {
    height: 4px;
    width: 100%;
    background: #2A2A3D;
    border-radius: 10px;
    overflow: hidden;
}

.progress-bar-fill {
    height: 4px;
    background: linear-gradient(90deg,#9A76FF,#B7D1FF);
}

/* =========================
   HEADINGS
========================= */
h1, h2, h3 {
    text-align: center !important;
    color: #E4E6EB !important;
}

/* =========================
   TEXT STYLING
========================= */
p {
    line-height: 1.6 !important;
    font-size: 15px !important;
    color: #D1D5DB !important;
}

label {
    color: #D1D5DB !important;
    font-weight: 600 !important;
}

/* =========================
   DROPDOWN STYLING
========================= */
div[data-baseweb="select"] {
    background: #1a1a24 !important;
    border-radius: 10px !important;
}

/* =========================
   BUTTON WRAPPER
========================= */
div.stButton {
    display: flex !important;
    justify-content: center !important;
    width: 100% !important;
}

/* =========================
   PRIMARY BUTTON
========================= */
div.stButton > button {
    width: 68% !important;
    min-width: 220px !important;
    max-width: 480px !important;

    padding: 14px 26px !important;
    border-radius: 14px !important;

    font-size: 18px !important;
    font-weight: 700 !important;

    background: linear-gradient(135deg, #9A76FF 0%, #B7D1FF 100%) !important;
    color: #FFFFFF !important;

    border: none !important;
    cursor: pointer !important;

    box-shadow: 0 8px 20px rgba(120, 90, 255, 0.12) !important;
    transition: all 0.2s ease !important;
}

/* Button hover */
div.stButton > button:hover {
    transform: scale(1.04);
    box-shadow: 0 0 14px rgba(154,118,255,0.5);
}

/* Button click effect */
div.stButton > button:active {
    transform: scale(0.98);
}

/* =========================
   CENTER OUTPUT TEXT
========================= */
.markdown-text-container {
    text-align: center !important;
}

</style>
""", unsafe_allow_html=True)


#Streamlit UI
st.markdown("""
<div style="
background: linear-gradient(135deg,#1E1E2E,#2B2B45);
padding:30px;
border-radius:18px;
border:1px solid rgba(255,255,255,0.08);
text-align:center;
margin-bottom:25px;
">

<h1 style="color:white;margin-bottom:8px;">
📚 Course Recommendation System
</h1>

<p style="color:#CFCFE8;font-size:18px;margin-bottom:20px;">
Get AI-powered subject recommendations based on your academic profile.
</p>

<div style="
display:flex;
justify-content:center;
gap:15px;
flex-wrap:wrap;
">

<span style="
background:#23233A;
padding:8px 15px;
border-radius:20px;
color:#B7D1FF;
font-weight:600;">
🤖 Random Forest
</span>

<span style="
background:#23233A;
padding:8px 15px;
border-radius:20px;
color:#B7D1FF;
font-weight:600;">
📊 ML Based
</span>

<span style="
background:#23233A;
padding:8px 15px;
border-radius:20px;
color:#B7D1FF;
font-weight:600;">
⚡ Instant Prediction
</span>

</div>

</div>
""", unsafe_allow_html=True)

#Sidebar Input

col1, col2 = st.columns([1, 1.2], gap="large")

with col1:

    st.markdown("### 🎯 Student Profile")

    selected_branch = st.selectbox("🏫 Branch", sorted(df["Branch"].dropna().unique()))
    selected_college = st.selectbox("🎓 College", sorted(df["College"].dropna().unique()))
    selected_course = st.selectbox("📖 Course", sorted(df["Course"].dropna().unique()))
    selected_year = st.selectbox("📅 Year", sorted(df["Year"].dropna().unique()))

    btn = st.button("🚀 Recommend Subjects", use_container_width=True)


with col2:

    st.markdown("### 🧠 AI Predictions")

    if btn:
        with st.spinner("Analyzing student profile..."):
            ml_recommendations = predict_subjects_ml(
                selected_branch,
                selected_college,
                selected_course,
                selected_year
            )

        ml_recommendations = ml_recommendations[:3]

        st.session_state["assistant_context"] = build_context(
        module_name="Course Recommendation",
        inputs={
            "Branch": selected_branch,
            "College": selected_college,
            "Course": selected_course,
            "Year": selected_year,
        },
        result=[
            {
                "subject": subject,
                "confidence": float(score)
            }
            for subject, score in ml_recommendations
            ]   
        )

        st.success("Prediction Ready 🎯")

        st.markdown("### 🧠 Recommended Subjects")

        for i, (subject, score) in enumerate(ml_recommendations, 1):

            emoji = "🥇" if i == 1 else "🥈" if i == 2 else "🥉"

            colA, colB = st.columns([0.2, 0.8])

            with colA:
                st.markdown(f"## {emoji}")

            with colB:
                st.markdown(f"**{subject}**")
                st.progress(float(score))
                st.caption(f"Confidence: {score*100:.1f}%")

    else:
        st.info("Results will appear here after prediction")
        