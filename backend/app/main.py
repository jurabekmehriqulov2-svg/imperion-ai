from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routers import (
    company,
    agents,
    tasks,
    approvals,
    assets,
    publications,
    finance,
    analytics,
    audit,
)

app = FastAPI(
    title="IMPERION AI",
    version="0.2.0",
    description="IMPERION AI markaziy boshqaruv tizimi",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(company.router)
app.include_router(agents.router)
app.include_router(tasks.router)
app.include_router(approvals.router)
app.include_router(assets.router)
app.include_router(publications.router)
app.include_router(finance.router)
app.include_router(analytics.router)
app.include_router(audit.router)


@app.get("/")
def home():
    return {
        "loyiha": "IMPERION AI",
        "holat": "ishlamoqda",
        "til": "O'zbekcha",
    }


@app.get("/health")
def health():
    return {"holat": "ishlamoqda"}
