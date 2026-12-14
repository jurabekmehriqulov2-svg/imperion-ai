from fastapi import APIRouter
from pydantic import BaseModel, Field

router = APIRouter(
    prefix="/api/v1/publications",
    tags=["Nashrlar"],
)


class PublicationRequest(BaseModel):
    asset_id: str
    platform: str
    account_id: str
    caption: str = Field(default="", max_length=5000)


@router.get("/")
def list_publications():
    return {
        "nashrlar": [],
        "jami": 0,
        "izoh": "Nashrlar ma'lumotlar bazasi ulangandan keyin ko'rsatiladi."
    }


@router.post("/request")
def request_publication(publication: PublicationRequest):
    return {
        "holat": "tasdiq_kutilmoqda",
        "material_id": publication.asset_id,
        "platforma": publication.platform,
        "akkaunt_id": publication.account_id,
        "nashrga_ruxsat": False,
        "izoh": "Egasi tasdiqlamaguncha nashr amalga oshirilmaydi."
    }
