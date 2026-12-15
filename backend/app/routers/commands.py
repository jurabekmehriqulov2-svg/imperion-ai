import hmac
import os

from fastapi import APIRouter, Header, HTTPException, status
from pydantic import BaseModel, Field

from app.services.ai_brain import imperion_brain
from app.services.ai_provider import ai_provider

router = APIRouter(
    prefix="/api/v1/commands",
    tags=["Markaziy AI boshqaruv"],
)


class CommandRequest(BaseModel):
    text: str = Field(min_length=2, max_length=3000)


def require_brain_token(x_imperion_token: str | None):
    expected = os.getenv("IMPERION_BRAIN_TOKEN", "").strip()
    if not expected:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Brain himoya tokeni serverda sozlanmagan.",
        )
    if not x_imperion_token or not hmac.compare_digest(x_imperion_token, expected):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Ruxsat yo'q. IMPERION Brain tokeni noto'g'ri.",
        )


@router.get("/status")
def brain_status():
    return {
        "service": "IMPERION AI Brain",
        "protected": True,
        "ai_configured": ai_provider.is_configured(),
        "provider": "openai" if ai_provider.is_configured() else "not_configured",
        "publication_allowed": False,
    }


@router.post("/preview")
def preview_command(
    command: CommandRequest,
    x_imperion_token: str | None = Header(default=None),
):
    require_brain_token(x_imperion_token)

    # Existing deterministic router classifies the request and creates a task draft.
    result = imperion_brain.process_command(command.text)
    ai_result = ai_provider.generate(command.text)

    return {
        "holat": "buyruq_tahlil_qilindi",
        "natija": result,
        "ai": {
            "configured": ai_provider.is_configured(),
            "success": ai_result.success,
            "provider": ai_result.provider,
            "javob": ai_result.content if ai_result.success else None,
            "xatolik": ai_result.error,
        },
        "tasdiq_talab_qilinadi": True,
        "avtomatik_nashr": False,
    }
