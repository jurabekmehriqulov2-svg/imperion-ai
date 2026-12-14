
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

app = FastAPI(
    title="IMPERION AI",
    version="0.1.0",
    description="IMPERION AI markaziy boshqaruv tizimi"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

class CommandRequest(BaseModel):
    text: str = Field(min_length=2, max_length=5000)

@app.get("/")
def home():
    return {
        "loyiha": "IMPERION AI",
        "holat": "Tayyorlanmoqda",
        "til": "O'zbekcha"
    }

@app.get("/health")
def health():
    return {"holat": "ishlamoqda"}

@app.get("/api/v1/company/summary")
def company_summary():
    return {
        "xodimlar": 112,
        "instagram_jamoalari": 4,
        "youtube_jamoalari": 4,
        "markaziy_xodimlar": 12,
        "nashr_uchun_tasdiq_shart": True
    }

@app.post("/api/v1/commands/preview")
def preview_command(command: CommandRequest):
    return {
        "holat": "rejalashtirish_kutilmoqda",
        "buyruq": command.text,
        "tasdiq_talab_qilinadi": True,
        "avtomatik_nashr": False
    }
