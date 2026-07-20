from __future__ import annotations

import streamlit as st
from components.page_header import render_header
from components.sidebar import render_sidebar
from services.api import api

st.set_page_config(page_title="SupportSense AI", page_icon="🏠", layout="wide")


@st.cache_data(ttl=30)
def load_dashboard():
    return {
        "health": api.health(),
        "providers": api.providers(),
        "knowledge": api.knowledge_stats(),
    }


def main():
    data = load_dashboard()

    health = data.get("health", {})
    providers = data.get("providers", {})
    knowledge = data.get("knowledge", {})

    render_sidebar(
        conversation_count=0,
        provider="OpenAI / Gemini",
        model=knowledge.get("embedding_model", "N/A"),
        knowledge_documents=knowledge.get("total_documents", 0),
        backend_status=health.get("status", "Healthy"),
        vector_store=knowledge.get("vector_store", "FAISS"),
    )

    render_header(
        title="SupportSense AI",
        subtitle="Enterprise IT Support Resolution Platform",
        icon="🤖",
    )

    st.markdown("## Enterprise Dashboard")
    st.caption("ApexIT Solutions • Multi‑LLM • RAG • Production Ready")
    st.divider()

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("📚 Documents", knowledge.get("total_documents", 0))
    c2.metric("🧩 Chunks", knowledge.get("total_chunks", 0))
    c3.metric("⚡ Vectors", knowledge.get("total_vectors", 0))
    c4.metric("🤖 Providers", len(providers.get("providers", [])))

    st.divider()

    left, right = st.columns([2, 1])

    with left:
        st.subheader("🏢 Platform Health")

        with st.container(border=True):
            st.write(f"**Backend:** {health.get('status', 'Healthy')}")
            st.write(f"**Vector Store:** {knowledge.get('vector_store', 'FAISS')}")
            st.write(f"**Embedding Model:** {knowledge.get('embedding_model', 'N/A')}")
            st.write(f"**Embedding Dimension:** {knowledge.get('embedding_dimension', 'N/A')}")

        st.subheader("🚀 Platform Capabilities")

        f1, f2 = st.columns(2)

        with f1:
            st.success("📄 PDF Knowledge Ingestion")
            st.success("🔍 Retrieval Augmented Generation")
            st.success("💬 AI Support Assistant")
            st.success("⚡ Vector Search")

        with f2:
            st.success("🤖 Multi‑LLM")
            st.success("📊 Analytics")
            st.success("🔐 Enterprise Ready")
            st.success("🐳 Docker Ready")

    with right:
        st.subheader("🤖 AI Providers")

        plist = providers.get("providers", [])

        if plist:
            for provider in plist:
                with st.container(border=True):
                    st.markdown(f"**{provider.get('name', 'Unknown')}**")
                    st.write(f"Status: {provider.get('status', 'Unknown')}")
                    st.write(f"Priority: {provider.get('priority', '-')}")

        else:
            st.info("No providers available")

        st.subheader("📈 Overview")
        st.metric("Knowledge Base", knowledge.get("total_documents", 0))
        st.metric("Indexed Chunks", knowledge.get("total_chunks", 0))
        st.metric("Vectors", knowledge.get("total_vectors", 0))

    st.divider()
    st.success("✅ SupportSense AI is ready for enterprise demonstrations.")


if __name__ == "__main__":
    main()
