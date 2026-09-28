import streamlit as st

def apply_css():
    st.markdown("""
    <style>

    .stApp{
        background:linear-gradient(145deg,#0A0A0F,#111118,#1A1A26);
    }

    .hero-text{
        font-size:20px;
        color:#CFCFE8;
        margin-bottom:25px;
    }

    .block-container{
        padding-top:1.2rem !important;
        padding-bottom:1rem !important;
        padding-left:3rem !important;
        padding-right:3rem !important;
    }

    div[data-testid="stVerticalBlockBorderWrapper"]{
        min-height:270px;
        padding:12px !important;
        border-radius:16px !important;
        border:1px solid rgba(255,255,255,.08) !important;
        background:#111118 !important;
        transition: all 0.25s ease;
        position: relative;
        overflow: hidden;
    }

    div[data-testid="stVerticalBlockBorderWrapper"]:hover{
        transform: translateY(-6px);
        box-shadow: 0 12px 30px rgba(154,118,255,0.25);
        border: 1px solid rgba(154,118,255,0.25) !important;
    }


    .stPageLink a{
        padding:8px 14px !important;
        font-size:15px !important;
        border-radius:10px !important;
        width:100%;
        text-align:center;
        background:linear-gradient(135deg,#9A76FF,#B7D1FF);
        color:white !important;
        text-decoration:none;
        font-weight:600;
    }

    .stPageLink a:hover{
        text-decoration:none;
        box-shadow:0 0 15px rgba(154,118,255,.4);
    }

    hr{
        margin:8px 0 !important;
    }

    h1, h2, h3{
        color:#FFFFFF !important;
    }   

    p{
        color:#D8D8E8 !important;
    }

    small{
        color:#B8B8C8 !important;
    }


    .card-icon {
        position: absolute;
        top: 10px;
        right: 10px;
        font-size: 18px;
        background: rgba(120, 120, 255, 0.12);
        padding: 6px 8px;
        border-radius: 10px;
        backdrop-filter: blur(6px);
    }

    .ai-title {
        color: #9A76FF !important;
        font-size: 40px !important;
        font-weight: 800 !important;
    }

    .ai-subtitle {
        color: #B7D1FF !important;
        font-size: 17px !important;
    }

    .ai-divider {
        border-bottom: 3px solid #9A76FF;
        width: 180px;
        margin: 12px auto 20px auto;
    }

    </style>
    """, unsafe_allow_html=True)