import os
from dataclasses import dataclass


@dataclass
class AIResponse:
    success: bool
    content: str
    provider: str
    error: str | None = None


class AIProvider:

    def __init__(self):
        self.provider = os.getenv("AI_PROVIDER", "")
        self.api_key = os.getenv("AI_API_KEY", "")

    def is_configured(self) -> bool:
        return bool(self.provider and self.api_key)

    def generate(self, prompt: str) -> AIResponse:
        if not self.is_configured():
            return AIResponse(
                success=False,
                content="",
                provider="not_configured",
                error="AI provayder hali ulanmagan.",
            )

        return AIResponse(
            success=False,
            content="",
            provider=self.provider,
            error="AI API integratsiyasi hali amalga oshirilmagan.",
        )


ai_provider = AIProvider()
