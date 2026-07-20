"""
SupportSense AI
Reusable Source Card Component
"""

from typing import Any, Dict, List
import streamlit as st


def render_source_card(source: Dict[str, Any]) -> None:
    """Render a single enterprise source card."""

    file_name = source.get("file_name", "Unknown Document")
    page = source.get("page", "-")
    preview = source.get("preview", "No preview available.")
    confidence = source.get("confidence")

    with st.container(border=True):

        st.markdown(f"### 📄 {file_name}")

        col1, col2 = st.columns([1, 1])

        with col1:
            st.caption(f"📖 Page: {page}")

        with col2:
            if confidence is not None:
                try:
                    conf = float(confidence)
                    if conf > 1:
                        conf = conf / 100
                    conf = max(0.0, min(conf, 1.0))
                    st.caption(f"🎯 Confidence: {conf*100:.1f}%")
                except (TypeError, ValueError):
                    st.caption("🎯 Confidence: N/A")

        st.markdown("**Preview**")
        st.info(preview)

        if confidence is not None:
            try:
                value = float(confidence)
                if value > 1:
                    value = value / 100
                value = max(0.0, min(value, 1.0))
                st.progress(value)
            except Exception:
                pass

        st.caption("📚 Enterprise Knowledge Base")


def render_sources(sources: List[Any] | None) -> None:
    """
    Render all retrieved sources.

    Supports both dictionary-based and string-based sources.
    """

    st.divider()
    st.subheader("📚 Retrieved Sources")

    if not sources:
        st.warning("No matching knowledge found.")
        return

    for source in sources:
        if isinstance(source, dict):
            render_source_card(source)
        else:
            with st.container(border=True):
                st.write(str(source))


# Example:
#
# from components.source_card import render_sources
# render_sources(result.get("sources", []))
