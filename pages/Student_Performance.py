# Student Performance Analysis

import joblib
import pandas as pd
import streamlit as st
from utils.model_loader import load_model
from assistant.context_builder import build_context

# MODEL

model = load_model("models/student_performance_model.pkl")
technology_encoder = load_model("models/technology_encoder.pkl")
grade_encoder = load_model("models/grade_encoder.pkl")

st.set_page_config(layout="wide")

# CSS

st.markdown("""
<style>

html, body, [data-testid="stAppViewContainer"] {
    background:#0D0D12 !important;
    color:#E4E6EB !important;
}

.block-container {
    padding: 1rem 2rem !important;
}

/* Card */
.card {
    background:#111118;
    padding:18px;
    border-radius:14px;
    border:1px solid rgba(255,255,255,0.06);
}

/* Buttons */
div.stButton > button {
    width:100% !important;
    padding:14px;
    border-radius:12px;
    font-weight:700;
    background:linear-gradient(135deg,#9A76FF,#B7D1FF);
    color:white;
    border:none;
}

/* HEADER */
.header {
    text-align:center;
    padding:16px;
    margin-bottom:10px;
    background:linear-gradient(135deg,#1E1E2E,#2B2B45);
    border-radius:14px;
}

/* RESULT BANNER */
.result-banner {
    background:#1A1A24;
    padding:12px 18px;
    border-radius:12px;
    border:1px solid rgba(255,255,255,0.08);
    text-align:center;
    font-size:16px;
    font-weight:600;
    margin-bottom:12px;
}

</style>
""", unsafe_allow_html=True)

# HEADER

st.markdown("""
<div class="header">
<h2>🎓 Student Performance Analyzer</h2>
</div>
""", unsafe_allow_html=True)

# INPUTS

left, right = st.columns(2, gap="large")

with left:
    st.markdown('<div class="card">', unsafe_allow_html=True)

    st.subheader("🧾 Basic Inputs")

    technology = st.selectbox("Technology", technology_encoder.classes_)
    welcome_test = st.slider("Welcome Test", 30, 50, 40)
    presentation = st.slider("Presentation", 90, 150, 120)
    mini_projects = st.slider("Mini Projects", 60, 100, 80)
    hrskills = st.slider("HR Skills", 90, 150, 120)

    st.markdown('</div>', unsafe_allow_html=True)


with right:
    st.markdown('<div class="card">', unsafe_allow_html=True)

    st.subheader("📊 Major Assessments")

    project_presentation = st.slider("Project Presentation", 160, 250, 205)
    project_submission = st.slider("Project Submission", 200, 300, 251)
    attendance = st.slider("Attendance", 70, 100, 85)
    discipline = st.slider("Discipline", 60, 100, 80)

    predict_btn = st.button("🚀 Predict Grade")

    st.markdown('</div>', unsafe_allow_html=True)


# =========================
# PREDICTION
# =========================
if predict_btn:

    input_data = pd.DataFrame({
        'Technology': [technology_encoder.transform([technology])[0]],
        'Welcome_test': [welcome_test],
        'Presentation': [presentation],
        'Mini_projects': [mini_projects],
        'Hrskills': [hrskills],
        'Project_presentation': [project_presentation],
        'Project_submission': [project_submission],
        'Attendance': [attendance],
        'Discipline': [discipline]
    })

    prediction = model.predict(input_data)
    result = grade_encoder.inverse_transform(prediction)[0]

    st.session_state["assistant_context"] = build_context(
        module_name="Student Performance",
        inputs={
            "Technology": technology,
            "Welcome_test": welcome_test,
            "Presentation": presentation,
            "Mini_projects": mini_projects,
            "Hrskills": hrskills,
            "Project_presentation": project_presentation,
            "Project_submission": project_submission,
            "Attendance": attendance,
            "Discipline": discipline,
        },
        result={
            "predicted_grade": result
        }
    )

    st.session_state.result = result


# =========================
# RESULT (ONE LINE CLEAN BANNER)
# =========================
if "result" in st.session_state:

    st.markdown(f"""
    <div class="result-banner">
        🎯 Predicted Grade: <span style="color:#9A76FF;">{st.session_state.result}</span>
    </div>
    """, unsafe_allow_html=True)