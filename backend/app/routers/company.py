from fastapi import APIRouter

router = APIRouter(
    prefix="/api/v1/company",
    tags=["Kompaniya"],
)


@router.get("/summary")
def company_summary():
    return {
        "kompaniya": "IMPERION AI",
        "jami_xodimlar": 112,
        "instagram_jamoalari": 4,
        "youtube_jamoalari": 4,
        "markaziy_xodimlar": 12,
        "nashr_uchun_tasdiq_shart": True,
        "avtomatik_nashr": False,
    }
