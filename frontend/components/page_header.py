"""
SupportSense AI
Enterprise Page Header Component
"""

from __future__ import annotations

from typing import Optional
import streamlit as st


def render_header(
    title: str,
    subtitle: str = "",
    icon: Optional[str] = None,
    status: Optional[str] = None,
    show_divider: bool = True,
) -> None:
    """
    Enterprise Header
    Reusable across all pages.
    """

    # -------------------------------------------------------
    # Hero Banner
    # -------------------------------------------------------

    st.markdown(
        f"""
<div style="
background:linear-gradient(135deg,#2563eb,#1e3a8a);
padding:28px;
border-radius:18px;
margin-bottom:18px;
box-shadow:0 10px 25px rgba(0,0,0,.15);
">

<div style="display:flex;justify-content:space-between;align-items:center;">

<div>

<div style="
font-size:16px;
color:#cbd5e1;
font-weight:600;
margin-bottom:6px;
">
ApexIT Solutions
</div>

<div style="
font-size:36px;
font-weight:700;
color:white;
line-height:1.2;
">
{icon if icon else "🤖"} {title}
</div>

<div style="
font-size:17px;
margin-top:8px;
color:#e2e8f0;
">
{subtitle}
</div>

</div>

<div style="text-align:right;">

<div style="
background:rgba(255,255,255,.15);
padding:12px 20px;
border-radius:12px;
font-size:15px;
color:white;
font-weight:600;
">

{"🟢 Healthy" if str(status).lower()=="healthy"
else "🟡 Warning" if str(status).lower()=="warning"
else "🔴 Offline" if str(status).lower()=="offline"
else "⚡ Enterprise AI"}

</div>

</div>

</div>

</div>
""",
        unsafe_allow_html=True,
    )

    # -------------------------------------------------------
    # Quick Platform Ribbon
    # -------------------------------------------------------

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        st.success("🤖 Multi-LLM")

    with c2:
        st.success("📚 Knowledge Base")

    with c3:
        st.success("⚡ FAISS Vector DB")

    with c4:
        st.success("🐳 Docker Ready")

    if show_divider:
        st.divider()