from fastapi import APIRouter
from pydantic import BaseModel, Field

router = APIRouter(
    prefix="/api/v1/approvals",
    tags=["Tasdiqlash"],
)


class ApprovalDecision(BaseModel):
    approved: bool
    comment: str = Field(default="", max_length=2000)


@router.get("/")
def list_approvals():
    return {
        "kutilayotgan_tasdiqlar": [],
        "jami": 0,
        "izoh": "Tasdiqlash uchun materiallar hali mavjud emas."
    }


@router.post("/{asset_id}/decision")
def decide_approval(asset_id: str, decision: ApprovalDecision):
    if decision.approved:
        return {
            "material_id": asset_id,
            "holat": "tasdiqlandi",
            "izoh": decision.comment,
            "nashrga_ruxsat": True
        }

    return {
        "material_id": asset_id,
        "holat": "qayta_ishlashga_yuborildi",
        "izoh": decision.comment,
        "nashrga_ruxsat": False
    }
