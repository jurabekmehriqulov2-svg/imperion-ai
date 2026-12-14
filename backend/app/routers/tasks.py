from fastapi import APIRouter
from pydantic import BaseModel, Field

router = APIRouter(
    prefix="/api/v1/tasks",
    tags=["Vazifalar"],
)


class TaskCreate(BaseModel):
    title: str = Field(min_length=3, max_length=200)
    description: str = Field(default="", max_length=5000)
    department_id: str | None = None
    assigned_agent_id: str | None = None
    priority: str = "normal"


@router.get("/")
def list_tasks():
    return {
        "vazifalar": [],
        "jami": 0,
        "izoh": "Vazifalar ma'lumotlar bazasi ulangandan keyin ko'rsatiladi."
    }


@router.post("/")
def create_task(task: TaskCreate):
    return {
        "holat": "qabul_qilindi",
        "vazifa": task.model_dump(),
        "bajarilish": "hali_boshlanmagan"
    }


@router.get("/{task_id}")
def get_task(task_id: str):
    return {
        "vazifa_id": task_id,
        "holat": "topilmadi",
        "izoh": "Vazifa bazaga ulangandan keyin topiladi."
    }
