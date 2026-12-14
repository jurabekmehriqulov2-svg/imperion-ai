from app.config import settings


def get_runtime_status():
    return {
        "company": settings.APP_NAME,
        "version": settings.APP_VERSION,
        "environment": settings.ENVIRONMENT,
        "database_configured": bool(settings.DATABASE_URL),
        "openai_configured": bool(settings.OPENAI_API_KEY),
        "telegram_configured": bool(settings.TELEGRAM_BOT_TOKEN),
    }
