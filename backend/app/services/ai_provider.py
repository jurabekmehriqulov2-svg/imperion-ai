import os
from dataclasses import dataclass

from openai import OpenAI


@dataclass
class AIResponse:
    success: bool
    content: str
    provider: str
    error: str | None = None


class AIProvider:
    """Server-side AI adapter. Never expose the API key to the browser."""

    def __init__(self):
        self.provider = os.getenv("AI_PROVIDER", "openai").strip().lower()
        self.api_key = os.getenv("OPENAI_API_KEY", "").strip()
        self.model = os.getenv("OPENAI_MODEL", "gpt-4.1-mini").strip()

    def is_configured(self) -> bool:
        return self.provider == "openai" and bool(self.api_key and self.model)

    def generate(self, prompt: str) -> AIResponse:
        if not self.is_configured():
            return AIResponse(
                success=False,
                content="",
                provider="not_configured",
                error="OpenAI ulanishi sozlanmagan. Serverda OPENAI_API_KEY kiriting.",
            )

        try:
            client = OpenAI(api_key=self.api_key, timeout=45.0, max_retries=1)
            response = client.responses.create(
                model=self.model,
                instructions=(
                    "Siz IMPERION AI kompaniyasining markaziy yordamchi miyasiz. "
                    "Faqat o'zbek tilida, aniq va amaliy javob bering. "
                    "Buyruqni tushuntiring, kerak bo'lsa bosqichlarga ajrating. "
                    "Hech qachon bajarilmagan ishni bajarildi deb aytmang. "
                    "Instagram yoki YouTube'da post/video e'lon qilmang, "
                    "tashqi tizimda hech qanday amal bajarmang. "
                    "Bunday amallar uchun egasining alohida tasdig'i shart."
                ),
                input=prompt,
                max_output_tokens=700,
            )
            answer = (response.output_text or "").strip()
            if not answer:
                return AIResponse(
                    success=False, content="", provider="openai",
                    error="AI bo'sh javob qaytardi. Qayta urinib ko'ring."
                )
            return AIResponse(
                success=True, content=answer, provider="openai"
            )
        except Exception:
            # Do not return provider exception details or secrets to the client.
            return AIResponse(
                success=False, content="", provider="openai",
                error="AI xizmatiga ulanishda xatolik. Server sozlamalari va limitlarni tekshiring."
            )


ai_provider = AIProvider()
