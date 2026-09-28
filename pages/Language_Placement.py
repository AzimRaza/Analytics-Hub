# Language VS Placement Correlation (UI Improved)

import warnings
import pandas as pd
import streamlit as st
from sklearn.preprocessing import MultiLabelBinarizer
from sklearn.tree import DecisionTreeRegressor
from assistant.context_builder import build_context

warnings.filterwarnings("ignore")

st.set_page_config(layout="wide")

# =========================
# CSS (SAAS CLEAN UI)
# =========================
st.markdown("""
<style>

html, body, [data-testid="stAppViewContainer"] {
    background-color:#0D0D12 !important;
    color:#E4E6EB !important;
}

.block-container {
    padding: 1rem 2rem !important;
}

/* Card */
.card {
    background:#111118;
    padding:16px;
    border-radius:14px;
    border:1px solid rgba(255,255,255,0.06);
}

/* Button */
div.stButton > button {
    width:100% !important;
    padding:12px;
    border-radius:12px;
    font-weight:700;
    background:linear-gradient(135deg,#9A76FF,#B7D1FF);
    color:white;
    border:none;
}

/* Headings */
h1, h2, h3 {
    text-align:center;
    color:#E4E6EB;
}

/* Table styling */
table {
    width:100%;
    border-collapse:collapse;
    background:#111118;
    color:#E4E6EB;
}

th {
    background:#1a1a24;
    padding:8px;
    text-align:center;
}

td {
    padding:8px;
    text-align:center;
    border:1px solid rgba(255,255,255,0.08);
}

tr:hover {
    background:#1f1f2a;
}

</style>
""", unsafe_allow_html=True)

# =========================
# TITLE
# =========================
st.markdown("<h1>💼 Language vs Placement Correlation</h1>", unsafe_allow_html=True)

uploaded_file = st.file_uploader("Upload CSV File", type=['csv'])

# =========================
# MAIN APP
# =========================
if uploaded_file:

    df = pd.read_csv(uploaded_file)

    # =========================
    # PREPROCESS
    # =========================
    df["Known_Languages"] = df["Known_Languages"].apply(lambda x: x.split(', '))

    mlb = MultiLabelBinarizer()
    language_df = pd.DataFrame(mlb.fit_transform(df['Known_Languages']),
                               columns=mlb.classes_)

    df_model = pd.concat([df, language_df], axis=1)

    X = df_model[language_df.columns]
    y = df_model['Package_LPA']

    model = DecisionTreeRegressor()
    model.fit(X, y)

    # =========================
    # LAYOUT
    # =========================
    left, right = st.columns([1.2, 1], gap="large")

    # =========================
    # LEFT SIDE
    # =========================
    with left:

        st.markdown("### 📂 Dataset Preview")

        st.markdown(df.head().to_html(index=False), unsafe_allow_html=True)

        st.markdown("### 🧠 Select Skills")

        selected_langs = st.multiselect(
            "Choose Programming Languages",
            options=list(X.columns)
        )

        predict_btn = st.button("🚀 Predict Package")

    # =========================
    # RIGHT SIDE (RESULT PANEL)
    # =========================
    with right:

        st.markdown("### 📊 Prediction Panel")

        if predict_btn:

            input_data = [1 if lang in selected_langs else 0 for lang in X.columns]
            predicted_package = model.predict([input_data])[0]

            st.session_state["assistant_context"] = build_context(
                module_name="Language vs Placement",
                inputs={
                    "Known_Languages": selected_langs
                },
                result={
                    "predicted_package": round(float(predicted_package), 2)
                }
            )

            st.markdown(f"""
            <div class="card" style="text-align:center;">
                <h2 style="color:#9A76FF;">💰 {predicted_package:.2f} LPA</h2>
                <p>Predicted Salary Package</p>
            </div>
            """, unsafe_allow_html=True)

        else:
            st.info("Select languages and click predict to see result")