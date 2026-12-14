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
    status,
)

app = FastAPI(
    title="IMPERION AI",
    description="AI boshqaruv va avtomatlashtirish platformasi",
    version="1.0.0",
)

# CORS — hozircha ishlab chiqish muhiti uchun
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def root():
    return {
        "company": "IMPERION AI",
        "message": "Tizim ishlashga tayyor",
        "version": "1.0.0",
    }


@app.get("/health")
def health_check():
    return {
        "status": "ok",
        "service": "IMPERION AI Backend",
    }


# Barcha bo‘limlarni ulash
app.include_router(company.router)
app.include_router(agents.router)
app.include_router(tasks.router)
app.include_router(approvals.router)
app.include_router(assets.router)
app.include_router(publications.router)
app.include_router(finance.router)
app.include_router(analytics.router)
app.include_router(audit.router)
app.include_router(commands.router)
app.include_router(accounts.router)
app.include_router(departments.router)
app.include_router(admin.router)
app.include_router(health.router)
app.include_router(status.router)
