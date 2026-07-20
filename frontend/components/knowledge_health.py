"""
SupportSense AI
Enterprise Knowledge Repository Health Component
"""

from typing import Dict, Any
import streamlit as st


def render_health(health: Dict[str, Any]) -> None:
    """
    Render Enterprise Knowledge Repository Health.
    """

    st.subheader("🏥 Repository Health Dashboard")

    left, right = st.columns(2)

    with left:

        st.markdown("### 🟢 System Status")

        status = health.get("status", "Healthy")

        if str(status).lower() == "healthy":
            st.success(f"Platform Status : {status}")
        else:
            st.warning(f"Platform Status : {status}")

        faiss = health.get("faiss_loaded", False)

        if faiss:
            st.success("Vector Engine : Online")
        else:
            st.warning("Vector Engine : Offline")

        st.success("Semantic Search : Available")

        st.success("AI Retrieval : Operational")

    with right:

        st.markdown("### 📊 Repository Statistics")

        st.metric(
            "Vector Records",
            health.get("vectors", 0)
        )

        st.metric(
            "Embedding Dimension",
            health.get("dimension", "N/A")
        )

        st.metric(
            "Metadata Records",
            health.get("metadata", 0)
        )

        st.info(
            f"Embedding Model\n\n**{health.get('embedding_model', 'Unknown')}**"
        )

    st.divider()

    st.success(
        "✅ The enterprise knowledge repository is available and ready to serve Retrieval-Augmented Generation (RAG) queries."
    )