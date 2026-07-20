import streamlit as st
import requests

import os

API_BASE = os.getenv("API_BASE", "http://backend:8000")

st.set_page_config(
    page_title="SupportSense AI",
    page_icon="🤖",
    layout="wide"
)

from pathlib import Path
css_path = Path(__file__).parent / "assets" / "styles.css"
with open(css_path, "r", encoding="utf-8") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

st.title("🤖 SupportSense AI")
st.subheader("Enterprise IT Support Resolution Agent")
st.caption("Developed for ApexIT Solutions")

st.divider()

# -----------------------------
# Helper
# -----------------------------
def safe_get(endpoint):
    try:
        response = requests.get(f"{API_BASE}{endpoint}", timeout=10)

        if response.status_code == 200:
            return response.json()

        return None

    except Exception:
        return None


# -----------------------------
# Fetch Backend Data
# -----------------------------
health = safe_get("/health")
providers = safe_get("/providers")

knowledge_stats = safe_get("/knowledge/stats")
knowledge_health = safe_get("/knowledge/health")


# -----------------------------
# Dashboard Cards
# -----------------------------
col1, col2, col3 = st.columns(3)

# Backend
with col1:

    st.subheader("Backend")

    if health:
        st.success("🟢 Online")
    else:
        st.error("🔴 Offline")


# AI Providers
with col2:

    st.subheader("AI Providers")

    if providers:

        for provider in providers["providers"]:

            if provider["status"] == "Healthy":

                st.success(
                    f"✅ {provider['name']} (Priority {provider['priority']})"
                )

            else:

                st.error(
                    f"❌ {provider['name']}"
                )

    else:

        st.warning("No Providers Found")


# Knowledge Base
# Knowledge Base
with col3:

    st.subheader("Knowledge Base")

    if knowledge_stats and knowledge_health:

        if knowledge_health.get("status") == "Healthy":
            st.success("🟢 Healthy")
        else:
            st.warning("🟡 Empty")

        st.write(
            f"**Engine:** {knowledge_stats.get('vector_store', 'FAISS')}"
        )

        st.write(
            f"**Documents:** {knowledge_stats.get('total_documents', 0)}"
        )

        st.write(
            f"**Chunks:** {knowledge_stats.get('total_chunks', 0)}"
        )

        st.write(
            f"**Vectors:** {knowledge_stats.get('total_vectors', 0)}"
        )

    else:

        st.error("Knowledge API Unavailable")
# -----------------------------
# Overview
# -----------------------------

st.header("Welcome")

st.write(
    """
SupportSense AI is an enterprise Retrieval-Augmented Generation (RAG)
platform designed to help IT Support teams resolve incidents using
AI-powered knowledge retrieval and Large Language Models.
"""
)

st.subheader("Platform Features")

features = [
    "🤖 Multi-LLM Architecture",
    "📚 Enterprise Knowledge Base",
    "🔍 Retrieval Augmented Generation (RAG)",
    "⚡ FAISS Vector Search",
    "🧠 OpenAI + Gemini Providers",
    "📊 Analytics Dashboard",
    "💬 AI Support Chat",
    "🐳 Docker Deployment Ready",
]

for feature in features:
    st.markdown(f"- {feature}")

st.divider()

st.info(
    "Use the navigation menu on the left to access Chat, Knowledge Base, Analytics and Admin."
)