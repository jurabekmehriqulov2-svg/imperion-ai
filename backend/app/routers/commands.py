from fastapi import APIRouter
from pydantic import BaseModel, Field

router = APIRouter(
    prefix="/api/v1/commands",
    tags=["Markaziy AI boshqaruv"],
)


class CommandRequest(BaseModel):
    text: str = Field(min_length=2, max_length=5000)


@router.post("/preview")
def preview_command(command: CommandRequest):
    return {
        "buyruq": command.text,
        "holat": "qabul_qilindi",
        "til": "uz",
        "markaziy_ai": "IMPERION AI BRAIN",
        "vazifa_taqsimlash": "hali_ulanmagan",
        "foydalanuvchi_tasdigi": True,
        "avtomatik_nashr": False,
        "izoh": "Buyruq qabul qilindi. AI rejalashtirish moduli hali ulanmagan."
    }
