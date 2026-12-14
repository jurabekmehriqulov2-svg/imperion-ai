from fastapi import APIRouter

router = APIRouter(
    prefix="/api/v1/agents",
    tags=["AI xodimlar"],
)


@router.get("/")
def list_agents():
    return {
        "jami_rejalashtirilgan": 112,
        "instagram_jamoalari": 4,
        "youtube_jamoalari": 4,
        "markaziy_xodimlar": 12,
        "xodimlar": [],
        "izoh": "AI xodimlar ro'yxati keyingi bosqichda bazadan yuklanadi."
    }


@router.get("/{agent_id}")
def get_agent(agent_id: str):
    return {
        "xodim_id": agent_id,
        "holat": "hali_yaratilmagan",
        "izoh": "Xodim profili ma'lumotlar bazasi ulangandan keyin ochiladi."
    }
