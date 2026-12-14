from dataclasses import dataclass, field
from datetime import datetime, timezone


@dataclass
class MemoryEntry:
    content: str
    category: str
    created_at: str = field(
        default_factory=lambda: datetime.now(
            timezone.utc
        ).isoformat()
    )


class EmployeeMemory:
    def __init__(self, employee_id: str):
        self.employee_id = employee_id
        self.entries: list[MemoryEntry] = []

    def remember(self, content: str, category: str = "general"):
        entry = MemoryEntry(
            content=content,
            category=category,
        )
        self.entries.append(entry)
        return entry

    def recall(self, category: str | None = None):
        if category is None:
            return self.entries

        return [
            entry for entry in self.entries
            if entry.category == category
        ]

    def clear(self):
        self.entries.clear()


MEMORY_REGISTRY: dict[str, EmployeeMemory] = {}


def get_employee_memory(employee_id: str):
    if employee_id not in MEMORY_REGISTRY:
        MEMORY_REGISTRY[employee_id] = EmployeeMemory(employee_id)

    return MEMORY_REGISTRY[employee_id]
