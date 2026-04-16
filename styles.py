import streamlit as st

def apply_custom_styles():
    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;800&family=JetBrains+Mono:wght@400;700&display=swap');

    /* Main background */
    .stApp {
        background: radial-gradient(circle at top right, #1a1d24, #0b0e14);
        color: #e0e6ed;
        font-family: 'Inter', sans-serif;
    }
    
    /* Target Streamlit Containers (st.container(border=True)) */
    [data-testid="stVerticalBlockBorderWrapper"] {
        background: rgba(26, 29, 36, 0.6) !important;
        backdrop-filter: blur(10px) !important;
        -webkit-backdrop-filter: blur(10px) !important;
        border-radius: 16px !important;
        border: 1px solid rgba(255, 255, 255, 0.05) !important;
        padding: 24px !important;
        margin-bottom: 24px !important;
        box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.37) !important;
    }
    
    [data-testid="stVerticalBlockBorderWrapper"]:hover {
        border-color: rgba(0, 210, 255, 0.3) !important;
        transform: translateY(-2px);
    }

    /* Style for metrics specifically */
    [data-testid="stMetric"] {
        background: rgba(26, 29, 36, 0.4);
        padding: 20px;
        border-radius: 16px;
        border: 1px solid rgba(255, 255, 255, 0.05);
    }

    h1 { color: #ffffff !important; font-weight: 800; letter-spacing: -1px; }
    h2, h3 { color: #00d2ff !important; font-weight: 600; margin-bottom: 20px !important; }
    
    [data-testid="stMetricValue"] {
        font-size: 38px !important;
        color: #00d2ff !important;
        font-weight: 800;
        text-shadow: 0 0 10px rgba(0, 210, 255, 0.3);
    }

    .stButton>button {
        background: linear-gradient(135deg, #00d2ff 0%, #3a7bd5 100%);
        color: white; border: none; border-radius: 12px;
        padding: 12px 28px; font-weight: 700; width: 100%;
    }

    /* Sidebar Facts */
    .sidebar-fact, .sidebar-myth {
        padding: 15px; border-radius: 12px; margin-bottom: 20px; font-size: 0.9rem;
    }
    .sidebar-fact { background: rgba(0, 210, 255, 0.05); border-left: 3px solid #00d2ff; }
    .sidebar-myth { background: rgba(231, 76, 60, 0.05); border-left: 3px solid #e74c3c; }

    .path-trace {
        font-family: 'JetBrains Mono', monospace;
        color: #00d2ff; background: rgba(0, 0, 0, 0.3);
        padding: 15px; border-radius: 12px; border: 1px dashed rgba(0, 210, 255, 0.3);
    }
    
    .placeholder-content {
        display: flex; flex-direction: column; align-items: center; justify-content: center;
        text-align: center; color: #8b9eb5; opacity: 0.6;
    }

    /* Remove excessive padding/margin from Streamlit to keep it tight */
    .block-container { padding-top: 2rem !important; }
    
    /* Badge Styles */
    .badge {
        font-family: 'JetBrains Mono', monospace; font-weight: 700;
        padding: 4px 12px; border-radius: 20px; font-size: 11px;
    }
    .badge-allow { background-color: #27ae60; color: white; }
    .badge-block { background-color: #c0392b; color: white; }
    </style>
    """, unsafe_allow_html=True)
