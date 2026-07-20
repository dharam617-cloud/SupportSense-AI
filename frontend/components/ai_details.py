"""
SupportSense AI
Reusable AI Details Component
"""

from typing import Any, Dict
import streamlit as st


def render_ai_details(meta: Dict[str, Any] | None) -> None:
    """Render AI response metadata in a reusable format."""

    if not meta:
        return

    provider = meta.get("provider", "N/A")
    model = meta.get("model", "N/A")
    response_time = float(meta.get("response_time", 0))
    fallback = meta.get("fallback", False)
    confidence = meta.get("confidence")

    st.divider()
    st.subheader("🧠 AI Response Details")

    c1, c2 = st.columns(2)
    c1.metric("Provider", provider)
    c2.metric("Model", model)

    c3, c4 = st.columns(2)
    c3.metric("Response Time", f"{response_time:.2f} sec")
    c4.metric("Fallback", "Yes" if fallback else "No")

    if confidence is not None:
        try:
            conf = float(confidence)
            conf = max(0.0, min(conf, 1.0))
            st.markdown("**Confidence**")
            st.progress(conf)
            st.caption(f"{conf*100:.1f}%")
        except (TypeError, ValueError):
            pass


# ----------------------------------------------------------------------
# Example
# ----------------------------------------------------------------------
#
# from components.ai_details import render_ai_details
#
# render_ai_details(result)
#
