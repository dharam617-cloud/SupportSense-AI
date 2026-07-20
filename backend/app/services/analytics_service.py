"""
SupportSense AI
Enterprise Runtime Analytics Service
"""

from threading import Lock
from app.services.knowledge_service import knowledge_service


class AnalyticsService:
    """
    Thread-safe runtime analytics.
    """

    def __init__(self):

        self.lock = Lock()

        self.reset()

    def reset(self):

        self.total_questions = 0
        self.successful_requests = 0
        self.failed_requests = 0
        self.fallback_count = 0

        self.total_response_time = 0.0

        self.provider_usage = {
            "OpenAI": 0,
            "Gemini": 0
        }

    def record_request(
        self,
        provider,
        response_time,
        fallback=False,
        success=True
    ):

        with self.lock:

            self.total_questions += 1

            if success:
                self.successful_requests += 1
            else:
                self.failed_requests += 1

            if fallback:
                self.fallback_count += 1

            self.total_response_time += response_time

            if provider not in self.provider_usage:

                self.provider_usage[provider] = 0

            self.provider_usage[provider] += 1

    @property
    def average_response_time(self):

        if self.total_questions == 0:
            return 0.0

        return round(
            self.total_response_time /
            self.total_questions,
            2
        )

    def get_metrics(self):

        return {

            "system": {

                "backend": "Healthy",

                "providers_online": 2,

                "knowledge_base": "Ready"

            },

            "usage": {

                "total_questions": self.total_questions,

                "successful_requests": self.successful_requests,

                "failed_requests": self.failed_requests,

                "fallback_count": self.fallback_count,

                "average_response_time": self.average_response_time

            },

            "knowledge": knowledge_service.get_stats(),

            "providers": [

                {

                    "name": "OpenAI",

                    "requests": self.provider_usage["OpenAI"]

                },

                {

                    "name": "Gemini",

                    "requests": self.provider_usage["Gemini"]

                }

            ]
        }


analytics_service = AnalyticsService()