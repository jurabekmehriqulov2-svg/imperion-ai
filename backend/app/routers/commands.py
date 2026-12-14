from fastapi import APIRouter
from pydantic import BaseModel, Field

from app.services.ai_brain import imperion_brain

router = APIRouter(
    prefix="/api/v1/commands",
    tags=["Markaziy AI boshqaruv"],
)


class CommandRequest(BaseModel):
    text: str = Field(min_length=2, max_length=5000)


@router.post("/preview")
def preview_command(command: CommandRequest):
    result = imperion_brain.process_command(command.text)

    return {
        "holat": "buyruq_tahlil_qilindi",
        "natija": result,
        "tasdiq_talab_qilinadi": True,
        "avtomatik_nashr": False,
    }
