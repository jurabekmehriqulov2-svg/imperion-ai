from fastapi import APIRouter

router = APIRouter(
    prefix="/api/v1/analytics",
    tags=["Tahlil va statistika"],
)


@router.get("/overview")
def analytics_overview():
    return {
        "kompaniya": "IMPERION AI",
        "akkauntlar_soni": 8,
        "instagram_akkauntlar": 4,
        "youtube_akkauntlar": 4,
        "jami_korishlar": 0,
        "jami_obunachilar": 0,
        "jami_nashrlar": 0,
        "holat": "ma'lumotlar bazasi va platformalar API si kutilmoqda"
    }


@router.get("/accounts/{account_id}")
def account_analytics(account_id: str):
    return {
        "akkaunt_id": account_id,
        "korishlar": 0,
        "obunachilar": 0,
        "nashrlar": 0,
        "daromad": 0,
        "xarajat": 0,
        "holat": "hali_ma'lumot_mavjud_emas"
    }
