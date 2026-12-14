from enum import Enum
from dataclasses import dataclass


class WorkflowStatus(str, Enum):
    CREATED = "created"
    ASSIGNED = "assigned"
    IN_PROGRESS = "in_progress"
    REVIEW = "review"
    APPROVAL = "approval"
    COMPLETED = "completed"
    REVISION = "revision"


@dataclass
class Workflow:
    workflow_id: str
    title: str
    department: str
    status: WorkflowStatus = WorkflowStatus.CREATED


ALLOWED_TRANSITIONS = {
    WorkflowStatus.CREATED: {WorkflowStatus.ASSIGNED},
    WorkflowStatus.ASSIGNED: {WorkflowStatus.IN_PROGRESS},
    WorkflowStatus.IN_PROGRESS: {WorkflowStatus.REVIEW},
    WorkflowStatus.REVIEW: {
        WorkflowStatus.APPROVAL,
        WorkflowStatus.REVISION,
    },
    WorkflowStatus.APPROVAL: {
        WorkflowStatus.COMPLETED,
        WorkflowStatus.REVISION,
    },
    WorkflowStatus.REVISION: {WorkflowStatus.IN_PROGRESS},
    WorkflowStatus.COMPLETED: set(),
}


def change_status(
    workflow: Workflow,
    new_status: WorkflowStatus,
) -> Workflow:

    allowed = ALLOWED_TRANSITIONS[workflow.status]

    if new_status not in allowed:
        raise ValueError(
            f"Noto'g'ri jarayon o'tishi: "
            f"{workflow.status.value} -> {new_status.value}"
        )

    workflow.status = new_status
    return workflow
