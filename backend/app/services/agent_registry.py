from dataclasses import dataclass


@dataclass
class AgentProfile:
    employee_id: str
    first_name: str
    last_name: str
    role: str
    department: str
    status: str = "inactive"


AGENT_REGISTRY = []


def register_agent(agent: AgentProfile):
    if any(
        item.employee_id == agent.employee_id
        for item in AGENT_REGISTRY
    ):
        raise ValueError("Bu xodim ID raqami band.")

    AGENT_REGISTRY.append(agent)
    return agent


def get_agent(employee_id: str):
    for agent in AGENT_REGISTRY:
        if agent.employee_id == employee_id:
            return agent

    return None


def list_agents(department: str | None = None):
    if department is None:
        return AGENT_REGISTRY

    return [
        agent for agent in AGENT_REGISTRY
        if agent.department == department
    ]
