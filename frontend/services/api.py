"""
SupportSense AI
Frontend API Client
"""

from __future__ import annotations

import os
from typing import Any, Dict

import requests


class APIClient:
    """
    Centralized API client for the frontend.
    """

    # Docker: backend
    # Local Windows: http://127.0.0.1:8000
    import os

    BASE_URL = os.getenv("API_BASE", "http://backend:8000")

    def __init__(self):
        self.timeout = 30

    # ---------------------------------------------------------
    # Generic HTTP Methods
    # ---------------------------------------------------------

    def _get(self, endpoint: str):

        response = requests.get(
            f"{self.BASE_URL}{endpoint}",
            timeout=self.timeout
        )

        response.raise_for_status()

        return response.json()

    def _post(self, endpoint: str, **kwargs):

        response = requests.post(
            f"{self.BASE_URL}{endpoint}",
            timeout=self.timeout,
            **kwargs
        )

        response.raise_for_status()

        return response.json()

    # ---------------------------------------------------------
    # Health
    # ---------------------------------------------------------

    def health(self) -> Dict[str, Any]:
        return self._get("/health")

    # ---------------------------------------------------------
    # Providers
    # ---------------------------------------------------------

    def providers(self):
        return self._get("/providers")

    # ---------------------------------------------------------
    # Analytics
    # ---------------------------------------------------------

    def analytics(self):
        return self._get("/analytics")

    # ---------------------------------------------------------
    # Admin
    # ---------------------------------------------------------

    def admin(self):
        return self._get("/admin")

    def upload_knowledge(self, uploaded_file):

        files = {
            "file": (
                uploaded_file.name,
                uploaded_file.getvalue(),
                "application/pdf"
            )
        }

        return self._post(
            "/admin/upload-knowledge",
            files=files
        )

    # ---------------------------------------------------------
    # Knowledge Base
    # ---------------------------------------------------------

    def knowledge_stats(self):
        return self._get("/knowledge/stats")

    def knowledge_documents(self):
        return self._get("/knowledge/documents")

    def knowledge_health(self):
        return self._get("/knowledge/health")

    def knowledge_info(self):
        return self._get("/knowledge/info")

    # ---------------------------------------------------------
    # Chat
    # ---------------------------------------------------------

    def chat(self, question):

        return self._post(
            "/chat",
            json={"question": question}
        )


api = APIClient()