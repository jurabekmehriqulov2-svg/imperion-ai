from fastapi import APIRouter
from pydantic import BaseModel, Field

from app.services.command_router import analyze_command

router = APIRouter(
    prefix="/api/v1/commands",
    tags=["Markaziy AI boshqaruv"],
)


class CommandRequest(BaseModel):
    text: str = Field(min_length=2, max_length=5000)


@router.post("/preview")
def preview_command(command: CommandRequest):
    result = analyze_command(command.text)

    return {
        "buyruq": command.text,
        "holat": "tahlil_qilindi",
        "bolim": result.department,
        "vazifa": result.action,
        "tasdiq_talab_qilinadi": result.requires_approval,
        "izoh": result.message,
        "avtomatik_nashr": False,
    }
