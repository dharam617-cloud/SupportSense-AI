"""
SupportSense AI
Enterprise Knowledge Repository Information
"""

from __future__ import annotations

from typing import Any, Dict

import streamlit as st


def render_info(info: Dict[str, Any]) -> None:
    """
    Render Enterprise Knowledge Repository Information.
    """

    st.subheader("🏢 Enterprise Knowledge Repository")

    c1, c2 = st.columns(2)

    with c1:

        st.markdown("### 🧠 AI Configuration")

        st.success(
            f"Vector Store : {info.get('engine', 'FAISS')}"
        )

        st.info(
            f"Embedding Model : {info.get('embedding_model', 'Unknown')}"
        )

        st.info(
            f"Embedding Dimension : {info.get('dimension', 'Unknown')}"
        )

        st.success(
            f"Index Type : {info.get('index_type', 'Unknown')}"
        )

    with c2:

        st.markdown("### 📊 Repository Status")

        st.success("Knowledge Base : Active")

        st.success("Semantic Search : Enabled")

        st.success("Enterprise RAG : Enabled")

        st.success("AI Retrieval : Ready")

    st.divider()

    st.markdown("### 🚀 Enterprise Features")

    f1, f2 = st.columns(2)

    with f1:

        st.success("📄 Document Indexing")

        st.success("🧠 AI Embeddings")

        st.success("🔍 Semantic Search")

        st.success("⚡ High-Speed Retrieval")

    with f2:

        st.success("🤖 Multi-LLM Ready")

        st.success("📚 Knowledge Repository")

        st.success("🔐 Enterprise Security")

        st.success("🐳 Production Deployment")

    st.info(
        """
        **SupportSense AI** uses an enterprise Retrieval-Augmented Generation (RAG)
        architecture to retrieve the most relevant support documentation before
        generating AI-assisted responses. The knowledge repository is optimized
        for high-performance semantic search and enterprise-scale support operations.
        """
    )