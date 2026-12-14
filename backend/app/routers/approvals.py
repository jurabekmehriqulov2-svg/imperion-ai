from fastapi import APIRouter
from pydantic import BaseModel, Field

from app.services.approval_policy import (
    ApprovalStatus,
    can_publish,
)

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
        "izoh": "Tasdiqlash uchun materiallar mavjud emas."
    }


@router.post("/{asset_id}/decision")
def decide_approval(asset_id: str, decision: ApprovalDecision):
    status = (
        ApprovalStatus.APPROVED
        if decision.approved
        else ApprovalStatus.REVISION_REQUIRED
    )

    return {
        "material_id": asset_id,
        "holat": status.value,
        "izoh": decision.comment,
        "nashrga_ruxsat": can_publish(status),
    }
