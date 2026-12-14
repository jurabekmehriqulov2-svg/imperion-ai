from fastapi import APIRouter, HTTPException

from app.services.department_manager import (
    list_departments,
    get_department,
    get_department_summary,
)

router = APIRouter(
    prefix="/api/v1/departments",
    tags=["Kompaniya bo'limlari"],
)


@router.get("/")
def departments_list():
    departments = list_departments()

    return {
        "jami": len(departments),
        "jamoalar": [
            {
                "department_id": item.department_id,
                "name": item.name,
                "platform": item.platform,
                "employee_count": item.employee_count,
                "status": item.status,
            }
            for item in departments
        ],
    }


@router.get("/summary")
def departments_summary():
    return get_department_summary()


@router.get("/{department_id}")
def department_detail(department_id: str):
    department = get_department(department_id)

    if department is None:
        raise HTTPException(
            status_code=404,
            detail="Jamoa topilmadi",
        )

    return {
        "department_id": department.department_id,
        "name": department.name,
        "platform": department.platform,
        "employee_count": department.employee_count,
        "status": department.status,
    }
