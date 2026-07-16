import streamlit as st
import requests

st.set_page_config(
    page_title="SupportSense AI",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.title("🤖 SupportSense AI")
st.subheader("Enterprise IT Support Resolution Agent")

st.caption("Developed for ApexIT Solutions")

st.divider()

col1, col2, col3 = st.columns(3)

# Backend Status
with col1:
    st.markdown("### Backend")

    try:
        response = requests.get(
            "http://127.0.0.1:8000/health",
            timeout=5
        )

        if response.status_code == 200:
            st.success("🟢 Online")
        else:
            st.warning("🟡 Warning")

    except:
        st.error("🔴 Offline")

# AI Status
with col2:
    st.markdown("### AI Engine")
    st.info("⏳ Not Connected")

# Knowledge Base
with col3:
    st.markdown("### Knowledge Base")
    st.info("📚 Empty")

st.divider()

st.header("Welcome")

st.write("""
SupportSense AI is an Enterprise IT Support Resolution Agent
designed to help IT teams resolve incidents faster using
Artificial Intelligence.

### Features

- 🤖 AI Powered Support Assistant
- 📚 Enterprise Knowledge Base
- 🧠 Retrieval Augmented Generation (RAG)
- 🛠 Tool Calling
- 💬 Conversation Memory
- 📊 Evaluation Dashboard
- 🐳 Docker Deployment

Use the navigation menu on the left to explore the application.
""")