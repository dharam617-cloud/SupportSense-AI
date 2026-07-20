"""
SupportSense AI
Enterprise Sidebar Component
"""

from __future__ import annotations

import streamlit as st

# NEW
try:
    from services.api import api
except Exception:
    api = None


def render_sidebar(
    conversation_count: int = 0,
    provider: str = "",
    model: str = "",
    knowledge_documents: int = 0,
    backend_status: str = "",
    vector_store: str = "",
):
    """
    Enterprise Sidebar
    Automatically loads platform status when values
    are not supplied by the page.
    """

    # -------------------------------------------------
    # Auto-load values
    # -------------------------------------------------

    if api:

        try:
            if not backend_status:
                health = api.health()
                backend_status = health.get("status", "Healthy")

            if knowledge_documents == 0 or not model or not vector_store:
                kb = api.knowledge_stats()

                knowledge_documents = kb.get(
                    "total_documents",
                    knowledge_documents,
                )

                model = kb.get(
                    "embedding_model",
                    model or "N/A",
                )

                vector_store = kb.get(
                    "vector_store",
                    vector_store or "FAISS",
                )

            if not provider:
                providers = api.providers().get("providers", [])

                if providers:
                    provider = " / ".join(
                        p.get("name", "Unknown")
                        for p in providers
                    )
                else:
                    provider = "OpenAI / Gemini"

        except Exception:
            if not backend_status:
                backend_status = "Offline"

            if not provider:
                provider = "OpenAI / Gemini"

            if not model:
                model = "N/A"

            if not vector_store:
                vector_store = "FAISS"

    status = str(backend_status).lower()

    with st.sidebar:

        # =====================================================
        # Logo / Branding
        # =====================================================

        st.markdown(
            """
            <div style="text-align:center;padding-top:8px;padding-bottom:12px;">
                <div style="font-size:55px;">🧠</div>
                <h2 style="margin-bottom:0;color:white;">
                    SupportSense AI
                </h2>
                <p style="margin-top:4px;
                          color:#cbd5e1;
                          font-size:14px;">
                    Enterprise IT Support Platform
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.divider()

        # =====================================================
        # Platform Status
        # =====================================================

        st.markdown("### 🖥️ Platform Status")

        if status in ("healthy", "running", "online"):
            st.success("Backend Online")

        elif status == "warning":
            st.warning("Backend Warning")

        else:
            st.error("Backend Offline")

        st.metric(
            "Knowledge Base",
            knowledge_documents,
        )

        st.metric(
            "Conversations",
            conversation_count,
        )

        st.divider()

        # =====================================================
        # AI Engine
        # =====================================================

        st.markdown("### 🤖 AI Engine")

        st.markdown(
            f"""
**Provider**

{provider}

**Model**

{model}

**Vector Store**

{vector_store}
"""
        )

        st.divider()

        # =====================================================
        # Features
        # =====================================================

        st.markdown("### 🚀 Platform Features")

        for feature in [
            "Multi-LLM",
            "RAG Search",
            "FAISS Vector DB",
            "PDF Knowledge Base",
            "Enterprise AI",
            "Docker Ready",
        ]:
            st.markdown(f"✅ {feature}")

        st.divider()

        # =====================================================
        # Actions
        # =====================================================

        st.markdown("### ⚙️ Actions")

        if st.button(
            "🗑️ Clear Conversation",
            use_container_width=True,
            key="sidebar_clear_button",
        ):
            st.session_state.messages = []
            st.rerun()

        st.divider()

        # =====================================================
        # Footer
        # =====================================================

        st.caption(
            "SupportSense AI\n\nVersion 1.0 Enterprise Edition"
        )