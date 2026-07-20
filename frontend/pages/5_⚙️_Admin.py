"""
SupportSense AI
Enterprise Admin Console
"""

from __future__ import annotations
import streamlit as st
import pandas as pd

from components.page_header import render_header
from components.sidebar import render_sidebar
from components.loading import loading
from services.api import api

st.set_page_config(page_title="Admin", page_icon="⚙️", layout="wide")

@st.cache_data(ttl=30)
def load_data():
    return api.admin()

def main():
    render_sidebar()
    render_header(
        title="Enterprise Admin Console",
        subtitle="SupportSense AI • ApexIT Solutions",
        icon="⚙️"
    )

    c1,c2=st.columns([1,5])
    with c1:
        if st.button("🔄 Refresh",use_container_width=True):
            st.cache_data.clear()
            st.rerun()

    with loading("Loading admin dashboard..."):
        data=load_data()

    app=data["application"]
    system=data["system"]
    knowledge=data["knowledge"]
    analytics=data["analytics"]
    providers=data["providers"]

    a,b,c=st.columns(3)
    a.metric("Application",app["name"])
    b.metric("Version",app["version"])
    c.metric("Company",app["company"])

    st.divider()

    l,r=st.columns([2,1])

    with l:
        st.subheader("System Information")
        s1,s2,s3=st.columns(3)
        s1.success(system["backend"])
        s2.info(system["python"])
        s3.info(system["platform"])

        st.subheader("AI Providers")
        df=pd.DataFrame(providers)
        st.dataframe(df,use_container_width=True,hide_index=True)

        st.subheader("Upload Knowledge Document")
        uploaded=st.file_uploader(
            "Select PDF",
            type=["pdf"],
            help="Upload a knowledge document."
        )

        if uploaded:
            st.success(f"Selected: {uploaded.name}")
            if st.button("🚀 Upload Document",use_container_width=True):
                with st.spinner("Processing document..."):
                    result=api.upload_knowledge(uploaded)
                st.success(result["message"])
                st.cache_data.clear()

    with r:
        st.subheader("Knowledge Base")
        st.metric("📄 Documents",knowledge["documents"])
        st.metric("🧩 Chunks",knowledge["chunks"])

        st.subheader("Runtime Analytics")
        st.metric("Questions",analytics["total_questions"])
        st.metric("Successful",analytics["successful_requests"])
        st.metric("Failed",analytics["failed_requests"])
        st.metric("Avg Response",f'{analytics["average_response_time"]:.2f}s')

        total=max(
            analytics["successful_requests"]+analytics["failed_requests"],1
        )
        st.subheader("Health")
        st.progress(analytics["successful_requests"]/total)
        st.success("🟢 All Systems Operational")

if __name__=="__main__":
    main()