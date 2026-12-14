from fastapi import APIRouter
from pydantic import BaseModel, Field

router = APIRouter(
    prefix="/api/v1/finance",
    tags=["Moliya"],
)


class ExpenseCreate(BaseModel):
    title: str = Field(min_length=2, max_length=200)
    amount: float = Field(gt=0)
    currency: str = "UZS"
    department_id: str | None = None
    category: str = "other"
    description: str = Field(default="", max_length=2000)


@router.get("/summary")
def finance_summary():
    return {
        "valyuta": "UZS",
        "jami_daromad": 0,
        "jami_xarajat": 0,
        "sof_foyda": 0,
        "holat": "ma'lumotlar bazasi kutilmoqda"
    }


@router.get("/expenses")
def list_expenses():
    return {
        "xarajatlar": [],
        "jami": 0
    }


@router.post("/expenses")
def create_expense(expense: ExpenseCreate):
    return {
        "holat": "qabul_qilindi",
        "xarajat": expense.model_dump(),
        "izoh": "Xarajat ma'lumotlar bazasi ulangandan keyin saqlanadi."
    }
