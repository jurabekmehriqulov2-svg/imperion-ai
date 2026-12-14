from fastapi import APIRouter

from app.services.agent_registry import list_agents
from app.services.department_manager import get_department_summary

router = APIRouter(
    prefix="/api/v1/admin",
    tags=["Egasi boshqaruv paneli"],
)


@router.get("/dashboard")
def admin_dashboard():
    employees = list_agents()
    departments = get_department_summary()

    return {
        "company": "IMPERION AI",
        "owner_access": "owner",
        "employees_registered": len(employees),
        "departments": departments,
        "publication_approval_required": True,
        "automatic_publication": False,
    }


@router.get("/system-status")
def system_status():
    return {
        "backend": "available",
        "database": "not_connected",
        "ai_brain": "not_connected",
        "telegram": "not_connected",
        "social_media": "not_connected",
        "virtual_office": "not_created",
    }
