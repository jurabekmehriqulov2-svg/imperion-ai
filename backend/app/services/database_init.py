from app.database import Base, engine

# Barcha modellarni ro'yxatdan o'tkazish
from app import models
from app import models_media


def initialize_database():
    """
    IMPERION AI ma'lumotlar bazasi jadvallarini yaratadi.
    """
    Base.metadata.create_all(bind=engine)

    return {
        "loyiha": "IMPERION AI",
        "holat": "database_initialized",
        "izoh": "Ma'lumotlar bazasi jadvallari tayyor."
    }
