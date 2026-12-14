from pydantic import BaseModel, Field, ConfigDict
from typing import Optional


class DepartmentCreate(BaseModel):
    name: str = Field(min_length=2, max_length=150)
    platform: Optional[str] = None
    description: Optional[str] = None


class AgentCreate(BaseModel):
    employee_code: str = Field(min_length=3, max_length=30)
    first_name: str = Field(min_length=2, max_length=100)
    last_name: str = Field(min_length=2, max_length=100)
    role: str = Field(min_length=2, max_length=150)
    department_id: Optional[str] = None


class TaskCreate(BaseModel):
    title: str = Field(min_length=3, max_length=200)
    description: Optional[str] = None
    assigned_agent_id: Optional[str] = None
    priority: str = "normal"


class AssetCreate(BaseModel):
    title: str = Field(min_length=2, max_length=200)
    asset_type: str
    platform: str
    department_id: Optional[str] = None


class ApprovalDecision(BaseModel):
    approved: bool
    comment: str = Field(default="", max_length=2000)


class ExpenseCreate(BaseModel):
    title: str = Field(min_length=2, max_length=200)
    amount: float = Field(gt=0)
    currency: str = "UZS"
    category: str = "other"


class AgentResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    employee_code: str
    first_name: str
    last_name: str
    role: str
