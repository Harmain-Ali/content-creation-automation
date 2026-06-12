import streamlit as st
import requests

# --- Custom Styling ---
st.set_page_config(page_title="Content OS", layout="wide")
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Press+Start+2P&display=swap');

    /* Dark, ambient background */
    .stApp {
        background-color: #050505;
        color: #ededed;
    }

    /* Text Input Override */
    .stTextInput > div > div > input {
        background-color: #121212 !important;
        color: white !important;
        border: 1px solid #333 !important;
    }

    /* Pixel-based, reduced size font for project titles */
    .project-name {
        font-family: 'Press Start 2P', cursive;
        font-size: 0.75rem;
        color: #a3a3a3;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        margin-bottom: 10px;
        display: block;
    }

    /* Video card container */
    .video-card {
        background-color: #111111;
        border: 1px solid #222222;
        padding: 20px;
        border-radius: 8px;
        margin-bottom: 15px;
        transition: border 0.3s ease;
    }
    .video-card:hover {
        border: 1px solid #444;
    }
    </style>
""", unsafe_allow_html=True)

# --- Header ---
st.title("Content OS Dashboard")
st.caption("Autonomous Video Pipeline Control Center")
st.divider()

# --- Manual Trigger Section ---
st.subheader("Launch New Pipeline")
with st.form("trigger_form", clear_on_submit=True):
    user_prompt = st.text_input("Enter video idea or paste a URL:", placeholder="Make a video about the history of Rome...")
    submitted = st.form_submit_button("Generate Video")

    if submitted and user_prompt:
        payload = {
            "message": {
                "chat": {"id": 00000}, # Mock Telegram ID
                "text": user_prompt
            }
        }
        try:
            # Hit the FastAPI webhook
            response = requests.post("http://localhost:8000/api/telegram", json=payload)
            if response.status_code == 200:
                st.success("✅ Prompt accepted! Celery is building the video in the background.")
            else:
                st.error(f"⚠️ API Error: {response.status_code}")
        except requests.exceptions.ConnectionError:
            st.error("🚨 Connection Error: Is your FastAPI server running on port 8000?")

# --- Active Jobs Dashboard ---
st.write("### Active Render Queue")

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
        <div class="video-card">
            <span class="project-name">The Rome Empire</span>
            <p style="color: #888; font-size: 14px;">Educational short explaining the engineering marvels of the Roman aqueducts.</p>
            <div style="background-color: #333; height: 6px; border-radius: 10px; width: 100%; margin-top: 15px;">
                <div style="background-color: #fff; height: 6px; border-radius: 10px; width: 70%;"></div>
            </div>
            <p style="color: #fff; font-size: 12px; margin-top: 5px; text-align: right;">RENDERING - 70%</p>
        </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
        <div class="video-card">
            <span class="project-name">Tech News Today</span>
            <p style="color: #888; font-size: 14px;">Daily update on the latest AI models and market shifts.</p>
            <div style="background-color: #333; height: 6px; border-radius: 10px; width: 100%; margin-top: 15px;">
                <div style="background-color: #4CAF50; height: 6px; border-radius: 10px; width: 100%;"></div>
            </div>
            <p style="color: #4CAF50; font-size: 12px; margin-top: 5px; text-align: right;">COMPLETED</p>
        </div>
    """, unsafe_allow_html=True)
