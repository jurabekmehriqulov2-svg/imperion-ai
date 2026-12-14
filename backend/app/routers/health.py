from fastapi import APIRouter
from sqlalchemy import text

from app.database import engine
from app.services.ai_provider import ai_provider
from app.services.telegram_notifier import telegram_notifier

router = APIRouter(
    prefix="/api/v1/system",
    tags=["Tizim holati"],
)


@router.get("/health")
def system_health():
    database_status = "offline"

    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))
        database_status = "online"
    except Exception:
        database_status = "offline"

    return {
        "company": "IMPERION AI",
        "backend": "online",
        "database": database_status,
        "ai_provider": (
            "configured"
            if ai_provider.is_configured()
            else "not_configured"
        ),
        "telegram": (
            "configured"
            if telegram_notifier.is_configured()
            else "not_configured"
        ),
    }
