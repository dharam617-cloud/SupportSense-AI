"""
SupportSense AI
Enterprise AI Support Assistant
"""

from __future__ import annotations
import streamlit as st

from components.page_header import render_header
from components.sidebar import render_sidebar
from services.api import api

st.set_page_config(
    page_title="AI Support Assistant",
    page_icon="💬",
    layout="wide",
)

if "messages" not in st.session_state:
    st.session_state.messages = []

render_sidebar()

render_header(
    title="AI Support Assistant",
    subtitle="SupportSense AI • ApexIT Solutions",
    icon="💬",
)

# ==========================================================
# Sidebar
# ==========================================================

with st.sidebar:
    st.header("Conversation")

    st.metric("Messages", len(st.session_state.messages))

    if st.button(
        "🗑️ Clear Conversation",
        use_container_width=True,
        key="chat_clear_button",
    ):
        st.session_state.messages = []
        st.rerun()

# ==========================================================
# Quick Questions
# ==========================================================

st.subheader("Quick Questions")

c1, c2, c3, c4, c5 = st.columns(5)

suggestions = [
    "VPN not connecting",
    "Outlook not syncing",
    "Password reset",
    "SAP login issue",
    "Printer not working",
]

clicked = None

for idx, (col, question_text) in enumerate(
    zip([c1, c2, c3, c4, c5], suggestions)
):
    if col.button(
        question_text,
        key=f"quick_question_{idx}",
        use_container_width=True,
    ):
        clicked = question_text

# ==========================================================
# Welcome
# ==========================================================

if not st.session_state.messages:
    st.info(
        "Welcome to SupportSense AI. Ask any enterprise IT support question or use a quick question above."
    )

# ==========================================================
# Chat History
# ==========================================================

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

        meta = message.get("meta")

        if message["role"] == "assistant" and meta:

            c1, c2, c3 = st.columns(3)

            c1.metric("Provider", meta.get("provider", "N/A"))
            c2.metric("Model", meta.get("model", "N/A"))
            c3.metric(
                "Response",
                f"{meta.get('response_time',0):.2f}s",
            )

            if meta.get("sources"):

                with st.expander("📚 Knowledge Sources"):

                    for source in meta["sources"]:

                        if isinstance(source, dict):

                            st.markdown(
                                f"**📄 {source.get('file_name','Unknown')}**"
                            )

                            st.caption(
                                f"Page: {source.get('page','-')}"
                            )

                            if source.get("preview"):
                                st.write(source["preview"])

                            st.divider()

                        else:
                            st.write(str(source))

# ==========================================================
# User Input
# ==========================================================

question = clicked or st.chat_input(
    "Ask your IT support question..."
)

if question:

    st.session_state.messages.append(
        {
            "role": "user",
            "content": question,
        }
    )

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):

        with st.spinner("Searching enterprise knowledge base..."):

            try:

                response = api.chat(question)

                result = response["response"]

                answer = result.get(
                    "answer",
                    "No response received.",
                )

                st.markdown(answer)

                c1, c2, c3 = st.columns(3)

                c1.metric(
                    "Provider",
                    result.get("provider", "N/A"),
                )

                c2.metric(
                    "Model",
                    result.get("model", "N/A"),
                )

                c3.metric(
                    "Response",
                    f"{result.get('response_time',0):.2f}s",
                )

                if result.get("sources"):

                    with st.expander(
                        "📚 Knowledge Sources",
                        expanded=True,
                    ):

                        for source in result["sources"]:

                            if isinstance(source, dict):

                                st.markdown(
                                    f"**📄 {source.get('file_name','Unknown')}**"
                                )

                                st.caption(
                                    f"Page: {source.get('page','-')}"
                                )

                                if source.get("preview"):
                                    st.write(source["preview"])

                                st.divider()

                            else:
                                st.write(str(source))

                st.session_state.messages.append(
                    {
                        "role": "assistant",
                        "content": answer,
                        "meta": {
                            "provider": result.get("provider"),
                            "model": result.get("model"),
                            "response_time": result.get(
                                "response_time",
                                0,
                            ),
                            "sources": result.get(
                                "sources",
                                [],
                            ),
                        },
                    }
                )

            except Exception as ex:

                st.error(str(ex))

                st.session_state.messages.append(
                    {
                        "role": "assistant",
                        "content": f"Error: {ex}",
                    }
                )