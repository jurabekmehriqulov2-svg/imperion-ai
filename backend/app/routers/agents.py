from fastapi import APIRouter, HTTPException

from app.services.agent_registry import list_agents, get_agent

router = APIRouter(
    prefix="/api/v1/agents",
    tags=["AI xodimlar"],
)


@router.get("/")
def agents_list(department: str | None = None):
    agents = list_agents(department)

    return {
        "jami": len(agents),
        "xodimlar": [
            {
                "employee_id": agent.employee_id,
                "first_name": agent.first_name,
                "last_name": agent.last_name,
                "role": agent.role,
                "department": agent.department,
                "status": agent.status,
            }
            for agent in agents
        ],
    }


@router.get("/{employee_id}")
def agent_detail(employee_id: str):
    agent = get_agent(employee_id)

    if agent is None:
        raise HTTPException(
            status_code=404,
            detail="AI xodim topilmadi",
        )

    return {
        "employee_id": agent.employee_id,
        "first_name": agent.first_name,
        "last_name": agent.last_name,
        "role": agent.role,
        "department": agent.department,
        "status": agent.status,
    }
