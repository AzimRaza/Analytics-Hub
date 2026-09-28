import streamlit as st
from utils.style import apply_css

st.set_page_config(
    page_title="SoftPro AI Analytics Suite",
    page_icon="🚀",
    layout="wide"
)

apply_css()

st.markdown("""
<div style="text-align:center;padding:5px 0px 15px 0px;">

<h1 style="font-size:44px;font-weight:800;margin-bottom:4px;">
🚀 SoftPro AI Analytics Suite
</h1>

<p style="font-size:18px;color:#B7D1FF;">
AI-Powered Educational Analytics Platform
</p>

</div>
""", unsafe_allow_html=True)

st.markdown("""
<div style="text-align:center;
font-size:18px;
color:#9A76FF;
margin-bottom:20px;">

📚 4 Modules &nbsp;&nbsp;|&nbsp;&nbsp;
🤖 4 ML Models &nbsp;&nbsp;|&nbsp;&nbsp;
⚡ Interactive Dashboard

</div>
""", unsafe_allow_html=True)


def feature_card(icon, title, description, tech_stack, page):
    with st.container(border=True):

        st.markdown(f"""
        <div class="card-wrapper">
            <div class="card-icon">{icon}</div>
        """, unsafe_allow_html=True)

        st.markdown(f"### {title}")
        st.caption(description)

        st.divider()

        st.markdown("**🛠 Tech Stack**")
        st.caption(tech_stack)

        st.page_link(
            page,
            label="🚀 Launch Module",
            use_container_width=True
        )

        st.markdown("</div>", unsafe_allow_html=True)

col1, col2 = st.columns(2, gap="large")

with col1:
    feature_card(
        "📚",
        "Course Recommendation System",
        "AI-powered subject recommendation based on student profile.",
        "Python • Pandas • NumPy • Scikit-learn • Random Forest • Streamlit",
        "pages/Course_Recommendation.py"
    )

with col2:
    feature_card(
        "📈",
        "Business Forecast System",
        "Forecast future enrollments from historical MIS data.",
        "Python • Pandas • NumPy • Matplotlib • Scikit-learn • Linear Regression",
        "pages/Business_Forecast.py"
    )

st.markdown("<br>", unsafe_allow_html=True)

col3, col4 = st.columns(2, gap="large")

with col3:
    feature_card(
        "🎓",
        "Student Performance Prediction",
        "Predict students' final grades using academic performance.",
        "Python • Pandas • Scikit-learn • Random Forest • Joblib • Streamlit",
        "pages/Student_Performance.py"
    )

with col4:
    feature_card(
        "💼",
        "Language vs Placement Prediction",
        "Estimate placement packages from programming language skills.",
        "Python • Pandas • Scikit-learn • Decision Tree • MultiLabelBinarizer • Streamlit",
        "pages/Language_Placement.py"
    )

st.markdown("---")
st.caption("Built with ❤️ using Python, Streamlit and Machine Learning")

st.markdown("""
<style>
.ai-floating-button {
    position: fixed;
    right: 28px;
    bottom: 28px;
    width: 62px;
    height: 62px;
    z-index: 999999;

    display: flex;
    align-items: center;
    justify-content: center;

    background: linear-gradient(135deg, #171522, #252039);
    color: white;

    border: 1px solid rgba(154, 118, 255, 0.65);
    border-radius: 50%;

    font-size: 27px;
    text-decoration: none;

    box-shadow:
        0 0 18px rgba(154, 118, 255, 0.35),
        0 6px 20px rgba(0, 0, 0, 0.45);

    transition: all 0.25s ease;
}

.ai-floating-button:hover {
    transform: scale(1.08);
    border-color: #B7D1FF;

    box-shadow:
        0 0 25px rgba(154, 118, 255, 0.55),
        0 8px 25px rgba(0, 0, 0, 0.5);
}

.ai-floating-button::after {
    content: "AI Assistant";
    position: absolute;
    right: 72px;

    background: #171522;
    color: #B7D1FF;

    padding: 7px 11px;
    border-radius: 8px;

    font-size: 13px;
    font-weight: 600;

    white-space: nowrap;

    opacity: 0;
    pointer-events: none;
    transform: translateX(5px);

    transition: all 0.2s ease;
}

.ai-floating-button:hover::after {
    opacity: 1;
    transform: translateX(0);
}
</style>

<a class="ai-floating-button"
   href="/AI_Assistant"
   target="_self"
   aria-label="Open AI Assistant">
    🤖
</a>
""", unsafe_allow_html=True)