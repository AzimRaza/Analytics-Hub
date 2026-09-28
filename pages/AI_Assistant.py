import streamlit as st

from assistant.llm import answer_project_question
from utils.style import apply_css

apply_css()

st.markdown(
    '<h1 class="ai-title">🤖 AI Analytics Assistant</h1>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="ai-subtitle">Your intelligent companion for the SoftPro AI Analytics Suite</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="ai-divider"></div>',
    unsafe_allow_html=True
)

if "assistant_context" not in st.session_state:
    st.session_state["assistant_context"] = None


context = st.session_state["assistant_context"]


if context:
    st.info(f"🤖 Context loaded from: {context['module']}")

    with st.expander("View prediction context"):
        st.json(context)


question = st.text_input(
    "💬 Ask your AI Assistant",
    placeholder="e.g. Which model is used for Course Recommendation?"
)


if question:
    answer = answer_project_question(question, context)

    st.markdown("### Assistant")
    st.write(answer)