from app.services.command_router import analyze_command
from app.services.task_dispatcher import dispatch_task


class ImperionBrain:

    def process_command(self, text: str):
        # 1. Buyruqni tahlil qilish
        route = analyze_command(text)

        # 2. Vazifa rejasini yaratish
        task = dispatch_task(
            task_title=text,
            department=route.department,
            priority="normal",
        )

        # 3. Natijani qaytarish
        return {
            "company": "IMPERION AI",
            "brain": "IMPERION CENTRAL AI",
            "original_command": text,
            "department": task.department,
            "task_title": task.task_title,
            "priority": task.priority,
            "status": task.status,
            "approval_required": route.requires_approval,
            "publication_allowed": False,
            "message": route.message,
        }


imperion_brain = ImperionBrain()
