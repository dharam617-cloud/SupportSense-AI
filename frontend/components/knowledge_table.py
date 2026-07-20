"""
SupportSense AI
Enterprise Knowledge Assets Component
"""

from __future__ import annotations

from typing import Any, Dict, List

import pandas as pd
import streamlit as st


def render_document_table(documents: List[Dict[str, Any]]) -> None:
    """
    Render Enterprise Knowledge Assets.
    """

    st.subheader("📚 Enterprise Knowledge Assets")

    if not documents:
        st.info("No enterprise knowledge assets have been indexed.")
        return

    rows = []

    for index, doc in enumerate(documents, start=1):

        rows.append(
            {
                "ID": index,
                "Knowledge Asset": doc.get("document", "Unknown"),
                "Indexed Chunks": doc.get("chunks", 0),
                "Status": "Indexed"
            }
        )

    df = pd.DataFrame(rows)

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True,
    )

    st.success(
        f"✅ {len(df)} enterprise knowledge assets are available for AI retrieval."
    )