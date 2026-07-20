"""
SupportSense AI
Enterprise Knowledge Metrics Component
"""

from typing import Dict, Any
import streamlit as st


def render_metrics(stats: Dict[str, Any]) -> None:
    """
    Render Enterprise Knowledge Repository metrics.
    """

    st.subheader("📊 Repository Overview")

    c1, c2, c3, c4, c5 = st.columns(5)

    with c1:
        status = stats.get("status", "Healthy")

        if str(status).lower() == "healthy":
            st.metric("Platform", "Healthy")
        else:
            st.metric("Platform", status)

    with c2:
        st.metric(
            "Documents",
            stats.get("total_documents", 0)
        )

    with c3:
        st.metric(
            "Knowledge Chunks",
            stats.get("total_chunks", 0)
        )

    with c4:
        st.metric(
            "Vector Records",
            stats.get("total_vectors", 0)
        )

    with c5:

        model = stats.get(
            "embedding_model",
            "Unknown"
        )

        if len(model) > 16:
            model = model[:16] + "..."

        st.metric(
            "AI Model",
            model
        )