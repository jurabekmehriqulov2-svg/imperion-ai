from dataclasses import dataclass


@dataclass
class Department:
    department_id: str
    name: str
    platform: str
    employee_count: int
    status: str = "inactive"


DEPARTMENTS = [
    Department("IG01", "Instagram 01", "instagram", 12),
    Department("IG02", "Instagram 02", "instagram", 12),
    Department("IG03", "Instagram 03", "instagram", 12),
    Department("IG04", "Instagram 04", "instagram", 12),
    Department("YT01", "YouTube 01", "youtube", 13),
    Department("YT02", "YouTube 02", "youtube", 13),
    Department("YT03", "YouTube 03", "youtube", 13),
    Department("YT04", "YouTube 04", "youtube", 13),
]


def list_departments():
    return DEPARTMENTS


def get_department(department_id: str):
    for department in DEPARTMENTS:
        if department.department_id == department_id:
            return department

    return None


def get_department_summary():
    return {
        "jami_jamoalar": len(DEPARTMENTS),
        "instagram_jamoalari": 4,
        "youtube_jamoalari": 4,
        "jami_xodimlar": sum(
            department.employee_count
            for department in DEPARTMENTS
        ),
    }
