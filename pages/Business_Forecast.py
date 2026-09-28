# Full Year Business Forecast 2025
import warnings
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import streamlit as st
from sklearn.linear_model import LinearRegression
from assistant.context_builder import build_context

warnings.filterwarnings("ignore")

st.set_page_config(layout="wide")

# =========================
# CSS (CLEAN + SAFE)
# =========================
st.markdown("""
<style>
html, body, [data-testid="stAppViewContainer"] {
    background-color: #0D0D12 !important;
    color: #E4E6EB !important;
}

.block-container {
    padding: 1.2rem 2rem !important;
}

/* Card look */
.card {
    background:#111118;
    padding:14px;
    border-radius:14px;
    border:1px solid rgba(255,255,255,0.06);
}

/* Metric spacing fix */
[data-testid="stMetric"] {
    background:#111118;
    padding:10px;
    border-radius:12px;
    border:1px solid rgba(255,255,255,0.05);
}
</style>
""", unsafe_allow_html=True)

# =========================
# HEADER
# =========================
st.markdown("""
<div style="
text-align:center;
padding:18px;
background: linear-gradient(135deg,#1E1E2E,#2B2B45);
border-radius:16px;
margin-bottom:15px;
border:1px solid rgba(255,255,255,0.08);
">
<h2 style="color:white;margin:0;">📊 Business Forecast Dashboard 2025</h2>
<p style="color:#CFCFE8;margin:5px;">AI-powered enrollment prediction</p>
</div>
""", unsafe_allow_html=True)

# =========================
# UPLOAD
# =========================
uploaded_file = st.file_uploader("Upload Excel File", type=["xlsx"])

if uploaded_file:

    df = pd.read_excel(uploaded_file, sheet_name="Sheet1")

    # FIXED DATE HANDLING
    df['Reg.Date'] = pd.to_datetime(df['Reg.Date'], errors='coerce')
    df = df.dropna(subset=['Reg.Date'])
    df['YearMonth'] = df['Reg.Date'].dt.to_period('M')

    # =========================
    # LAYOUT SPLIT (IMPORTANT)
    # =========================
    left, right = st.columns([1, 2], gap="large")

    # =========================
    # LEFT PANEL (FILTERS)
    # =========================
    with left:
        st.markdown("### 🎛️ Filters")

        technologies = df['Subject'].dropna().unique()
        colleges = df['College'].dropna().unique()
        locations = df['Location'].dropna().unique()

        selected_tech = st.selectbox("Technology", sorted(technologies))
        selected_college = st.selectbox("College", ['All'] + sorted(colleges.tolist()))
        selected_location = st.selectbox("Location", ['All'] + sorted(locations.tolist()))

        st.markdown("---")

        st.info("Select filters and view 2025 forecast")

    # =========================
    # DATA FILTERING
    # =========================
    data = df[df['Subject'] == selected_tech]

    if selected_college != 'All':
        data = data[data['College'] == selected_college]

    if selected_location != 'All':
        data = data[data['Location'] == selected_location]

    if data.empty:
        st.warning("No data found for selected filters")
        st.stop()

    st.session_state["assistant_context"] = build_context(
        module_name="Business Forecast",
        inputs={
            "Technology": selected_tech,
            "College": selected_college,
            "Location": selected_location,
        },
        result=None
    )

    # =========================
    # MONTHLY AGGREGATION
    # =========================
    monthly = data.groupby('YearMonth').size().reset_index(name='Enrollments')
    monthly = monthly.set_index('YearMonth').asfreq('M').fillna(0)
    monthly.index = monthly.index.to_timestamp()

    if len(monthly) < 2:
        st.warning("Not Enough Data For Prediction")
        st.stop()

    # =========================
    # MODEL
    # =========================
    X = np.array([d.toordinal() for d in monthly.index]).reshape(-1, 1)
    y = monthly['Enrollments'].values

    model = LinearRegression()
    model.fit(X, y)

    future_date = pd.date_range("2025-01-01", "2025-12-01", freq='MS')
    X_future = np.array([d.toordinal() for d in future_date]).reshape(-1, 1)
    y_pred = model.predict(X_future)

    forecast_df = pd.DataFrame({
        "Month": future_date.strftime('%b %Y'),
        "Predicted": np.round(y_pred).astype(int)
    })

    st.session_state["assistant_context"] = build_context(
        module_name="Business Forecast",
        inputs={
            "Technology": selected_tech,
            "College": selected_college,
            "Location": selected_location,
        },
        result={
            "total": int(y_pred.sum()),
            "average": int(y_pred.mean()),
            "peak": int(y_pred.max()),
            "monthly_forecast": forecast_df.to_dict("records"),
        }
    )

    # =========================
    # RIGHT PANEL (RESULTS)
    # =========================
    with right:

        st.markdown("### 📊 Forecast Overview")

        # KPI ROW
        c1, c2, c3 = st.columns(3)

        c1.metric("📦 Total", int(y_pred.sum()))
        c2.metric("📊 Avg", int(y_pred.mean()))
        c3.metric("🚀 Peak", int(y_pred.max()))

        # TABLE (compact container)
        st.markdown("### 📅 Monthly Forecast")

        st.dataframe(forecast_df, use_container_width=True, height=320)

        # CHART
        st.markdown("### 📈 Trend")

        fig, ax = plt.subplots(figsize=(8, 3.5), facecolor='#0D0D12')
        ax.set_facecolor('#111118')

        ax.plot(future_date, y_pred, marker='o', color='#9A76FF')

        ax.set_title("2025 Forecast Trend", color='white')
        ax.tick_params(colors='white')

        for spine in ax.spines.values():
            spine.set_color('white')

        plt.xticks(rotation=45)
        plt.tight_layout()

        st.pyplot(fig)

        # SUMMARY
        st.success(f"Total Predicted Enrollments: {int(y_pred.sum())}")