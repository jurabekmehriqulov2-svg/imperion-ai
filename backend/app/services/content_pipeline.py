from dataclasses import dataclass
from enum import Enum


class ContentStage(str, Enum):
    IDEA = "idea"
    RESEARCH = "research"
    SCRIPT = "script"
    PRODUCTION = "production"
    EDITING = "editing"
    QUALITY_CHECK = "quality_check"
    OWNER_APPROVAL = "owner_approval"
    PUBLISHED = "published"
    REVISION = "revision"


@dataclass
class ContentItem:
    content_id: str
    title: str
    platform: str
    account_id: str
    stage: ContentStage = ContentStage.IDEA


def move_content(
    content: ContentItem,
    new_stage: ContentStage,
):
    allowed = {
        ContentStage.IDEA: {ContentStage.RESEARCH},
        ContentStage.RESEARCH: {ContentStage.SCRIPT},
        ContentStage.SCRIPT: {ContentStage.PRODUCTION},
        ContentStage.PRODUCTION: {ContentStage.EDITING},
        ContentStage.EDITING: {ContentStage.QUALITY_CHECK},
        ContentStage.QUALITY_CHECK: {
            ContentStage.OWNER_APPROVAL,
            ContentStage.REVISION,
        },
        ContentStage.OWNER_APPROVAL: {
            ContentStage.PUBLISHED,
            ContentStage.REVISION,
        },
        ContentStage.REVISION: {ContentStage.PRODUCTION},
        ContentStage.PUBLISHED: set(),
    }

    if new_stage not in allowed[content.stage]:
        raise ValueError("Kontent jarayonining bu o'tishiga ruxsat yo'q.")

    if new_stage == ContentStage.PUBLISHED:
        raise PermissionError(
            "Haqiqiy nashr uchun egasining tasdig'i va alohida ruxsat tekshiruvi shart."
        )

    content.stage = new_stage
    return content
