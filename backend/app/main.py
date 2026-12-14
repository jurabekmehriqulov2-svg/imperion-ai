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
    commands,
    accounts,
    departments,
    admin,
    health,
)

app = FastAPI(
    title="IMPERION AI",
    version="0.4.0",
    description="IMPERION AI markaziy boshqaruv tizimi",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

routers = [
    company.router,
    agents.router,
    tasks.router,
    approvals.router,
    assets.router,
    publications.router,
    finance.router,
    analytics.router,
    audit.router,
    commands.router,
    accounts.router,
    departments.router,
    admin.router,
    health.router,
]

for router in routers:
    app.include_router(router)


@app.get("/")
def home():
    return {
        "loyiha": "IMPERION AI",
        "holat": "ishlamoqda",
        "til": "O'zbekcha",
    }


@app.get("/health")
def health_check():
    return {"holat": "ishlamoqda"}
