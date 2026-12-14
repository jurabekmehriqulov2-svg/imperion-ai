from fastapi import APIRouter
from pydantic import BaseModel, Field

router = APIRouter(
    prefix="/api/v1/assets",
    tags=["Media materiallar"],
)


class AssetCreate(BaseModel):
    title: str = Field(min_length=2, max_length=200)
    asset_type: str
    platform: str
    department_id: str | None = None
    description: str = Field(default="", max_length=3000)


@router.get("/")
def list_assets():
    return {
        "materiallar": [],
        "jami": 0,
        "izoh": "Media materiallar hali bazaga ulanmagan."
    }


@router.post("/")
def create_asset(asset: AssetCreate):
    return {
        "holat": "qabul_qilindi",
        "material": asset.model_dump(),
        "tasdiq_talab_qilinadi": True,
        "nashrga_ruxsat": False
    }


@router.get("/{asset_id}")
def get_asset(asset_id: str):
    return {
        "material_id": asset_id,
        "holat": "topilmadi"
    }
