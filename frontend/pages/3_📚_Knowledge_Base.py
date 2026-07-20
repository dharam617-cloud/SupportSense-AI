"""
SupportSense AI
Enterprise Knowledge Base Dashboard
"""

from __future__ import annotations
from typing import Any, Dict
import streamlit as st

from components.page_header import render_header
from components.sidebar import render_sidebar
from components.loading import loading
from components.knowledge_metrics import render_metrics
from components.knowledge_health import render_health
from components.knowledge_table import render_document_table
from components.knowledge_info import render_info
from services.api import api

st.set_page_config(page_title="Knowledge Base", page_icon="📚", layout="wide")

@st.cache_data(ttl=60)
def load_dashboard() -> Dict[str, Any]:
    return {
        "stats": api.knowledge_stats(),
        "health": api.knowledge_health(),
        "documents": api.knowledge_documents(),
        "info": api.knowledge_info(),
    }

def render_dashboard():
    render_sidebar()
    render_header(
        title="Enterprise Knowledge Base",
        subtitle="SupportSense AI • ApexIT Solutions",
        icon="📚",
    )

    stats = load_dashboard()["stats"]

    m1,m2,m3,m4 = st.columns(4)
    m1.metric("📄 Documents", stats.get("total_documents",0))
    m2.metric("🧩 Chunks", stats.get("total_chunks",0))
    m3.metric("⚡ Vectors", stats.get("total_vectors",0))
    m4.metric("🧠 Embeddings", stats.get("embedding_model","N/A"))

    st.divider()

    c1,c2,c3 = st.columns([1,1,5])

    with c1:
        if st.button("🔄 Refresh", use_container_width=True):
            st.cache_data.clear()
            st.rerun()

    with c2:
        st.download_button(
            "📊 Export",
            data=str(stats),
            file_name="knowledge_stats.txt",
            use_container_width=True,
        )

    with loading("Loading Knowledge Base..."):
        dashboard = load_dashboard()

    st.divider()
    render_metrics(dashboard["stats"])
    st.divider()
    render_health(dashboard["health"])
    st.divider()
    st.subheader("📚 Indexed Documents")
    render_document_table(dashboard["documents"])
    st.divider()
    st.subheader("ℹ️ System Information")
    render_info(dashboard["info"])

def main():
    try:
        render_dashboard()
    except Exception as ex:
        st.error(f"Unable to load Knowledge Base\n\n{ex}")

if __name__ == "__main__":
    main()
