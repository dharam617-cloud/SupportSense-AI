"""
SupportSense AI
Enterprise Analytics Dashboard
"""

from __future__ import annotations
import streamlit as st
import pandas as pd

from components.page_header import render_header
from components.sidebar import render_sidebar
from components.loading import loading
from services.api import api

st.set_page_config(page_title="Analytics", page_icon="📊", layout="wide")

@st.cache_data(ttl=30)
def load_data():
    return api.analytics()

def main():
    render_sidebar()
    render_header(
        title="Enterprise Analytics Dashboard",
        subtitle="SupportSense AI • ApexIT Solutions",
        icon="📊"
    )

    c1,c2=st.columns([1,5])
    with c1:
        if st.button("🔄 Refresh",use_container_width=True):
            st.cache_data.clear()
            st.rerun()

    with loading("Loading analytics..."):
        data=load_data()

    usage=data["usage"]
    system=data["system"]
    knowledge=data["knowledge"]
    providers=data["providers"]

    a,b,c,d=st.columns(4)
    a.metric("💬 Questions",usage["total_questions"])
    b.metric("✅ Successful",usage["successful_requests"])
    c.metric("❌ Failed",usage["failed_requests"])
    d.metric("⚡ Avg Response",f'{usage["average_response_time"]} sec')

    st.divider()

    left,right=st.columns([2,1])

    with left:
        st.subheader("System Overview")
        s1,s2,s3=st.columns(3)
        s1.success(f'Backend\n\n{system["backend"]}')
        s2.info(f'Providers\n\n{system["providers_online"]}')
        s3.success(f'Knowledge\n\n{system["knowledge_base"]}')

        st.subheader("Provider Requests")
        df=pd.DataFrame(providers)
        if not df.empty:
            st.bar_chart(df.set_index("name")["requests"])

        st.subheader("Provider Details")
        st.dataframe(df,use_container_width=True,hide_index=True)

    with right:
        st.subheader("Knowledge Base")
        st.metric("📄 Documents",knowledge["documents"])
        st.metric("🧩 Chunks",knowledge["chunks"])
        st.metric("🗂️ Vector DB",knowledge["vector_database"])

        success=usage["successful_requests"]
        failed=usage["failed_requests"]
        total=max(success+failed,1)
        st.subheader("Success Rate")
        st.progress(success/total)
        st.write(f"{(success/total)*100:.1f}%")

        st.subheader("Summary")
        st.info(
            f"""Backend: {system["backend"]}

Providers Online: {system["providers_online"]}

Knowledge Status: {system["knowledge_base"]}

Average Response: {usage["average_response_time"]} sec"""
        )

if __name__=="__main__":
    main()
