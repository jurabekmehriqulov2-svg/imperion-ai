from fastapi import APIRouter

router = APIRouter(
    prefix="/api/v1/audit",
    tags=["Audit va xavfsizlik"],
)


@router.get("/logs")
def list_audit_logs():
    return {
        "jami": 0,
        "yozuvlar": [],
        "izoh": "Audit jurnali ma'lumotlar bazasi ulangandan keyin ishlaydi."
    }


@router.get("/logs/{log_id}")
def get_audit_log(log_id: str):
    return {
        "log_id": log_id,
        "holat": "topilmadi"
    }
