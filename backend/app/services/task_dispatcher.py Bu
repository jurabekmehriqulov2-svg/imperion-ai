from dataclasses import dataclass


@dataclass
class TaskAssignment:
    task_title: str
    department: str
    assigned_agent_id: str | None
    priority: str
    status: str = "pending"


def dispatch_task(
    task_title: str,
    department: str,
    assigned_agent_id: str | None = None,
    priority: str = "normal",
) -> TaskAssignment:

    allowed_departments = {
        "instagram",
        "youtube",
        "finance",
        "analytics",
        "central",
    }

    if department not in allowed_departments:
        raise ValueError("Bunday bo'lim mavjud emas.")

    if priority not in {"low", "normal", "high", "urgent"}:
        raise ValueError("Vazifa ustuvorligi noto'g'ri.")

    return TaskAssignment(
        task_title=task_title,
        department=department,
        assigned_agent_id=assigned_agent_id,
        priority=priority,
    )
