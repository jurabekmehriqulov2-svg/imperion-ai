from dataclasses import dataclass


@dataclass
class CommandRoute:
    department: str
    action: str
    requires_approval: bool
    message: str


def analyze_command(text: str) -> CommandRoute:
    command = text.lower().strip()

    if any(word in command for word in ["instagram", "reels", "post"]):
        return CommandRoute(
            department="instagram",
            action="content_creation",
            requires_approval=True,
            message="Instagram jamoasiga yo'naltirildi."
        )

    if any(word in command for word in ["youtube", "video", "shorts"]):
        return CommandRoute(
            department="youtube",
            action="content_creation",
            requires_approval=True,
            message="YouTube jamoasiga yo'naltirildi."
        )

    if any(word in command for word in ["pul", "daromad", "xarajat", "moliya"]):
        return CommandRoute(
            department="finance",
            action="financial_analysis",
            requires_approval=False,
            message="Moliya bo'limiga yo'naltirildi."
        )

    if any(word in command for word in ["hisobot", "statistika", "tahlil"]):
        return CommandRoute(
            department="analytics",
            action="report",
            requires_approval=False,
            message="Tahlil bo'limiga yo'naltirildi."
        )

    return CommandRoute(
        department="central",
        action="manual_review",
        requires_approval=True,
        message="Buyruq markaziy boshqaruv tekshiruviga yuborildi."
    )
