"""
SupportSense AI
Reusable Loading Component
"""

from contextlib import contextmanager
import streamlit as st


@contextmanager
def loading(message: str = "Processing..."):
    """
    Reusable loading spinner.

    Usage:
        with loading("Searching Knowledge Base..."):
            ...
    """
    with st.spinner(message):
        yield


def show_info(message: str) -> None:
    """Display an informational message."""
    st.info(f"ℹ️ {message}")


def show_success(message: str) -> None:
    """Display a success message."""
    st.success(f"✅ {message}")


def show_warning(message: str) -> None:
    """Display a warning message."""
    st.warning(f"⚠️ {message}")


def show_error(message: str) -> None:
    """Display an error message."""
    st.error(f"❌ {message}")


def show_progress(step: str, progress: float) -> None:
    """
    Display a progress indicator.

    Args:
        step: Description of current step.
        progress: Float between 0.0 and 1.0.
    """
    progress = max(0.0, min(progress, 1.0))
    st.write(f"**{step}**")
    st.progress(progress)


# ----------------------------------------------------------------------
# Example
# ----------------------------------------------------------------------
#
# from components.loading import loading, show_success
#
# with loading("Searching Enterprise Knowledge Base..."):
#     response = search_documents()
#
# show_success("Response generated successfully.")
#
