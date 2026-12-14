from enum import Enum


class ApprovalStatus(str, Enum):
    PENDING = "pending"
    APPROVED = "approved"
    REJECTED = "rejected"
    REVISION_REQUIRED = "revision_required"


def can_publish(status: ApprovalStatus) -> bool:
    """
    Faqat egasi tasdiqlagan material nashrga ruxsat oladi.
    """
    return status == ApprovalStatus.APPROVED


def get_approval_policy():
    return {
        "owner_approval_required": True,
        "automatic_publication": False,
        "rejected_content_returns_for_revision": True,
        "allowed_status": ApprovalStatus.APPROVED.value,
    }
