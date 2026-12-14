from fastapi import APIRouter, HTTPException

from app.services.account_manager import (
    list_accounts,
    get_account,
)

router = APIRouter(
    prefix="/api/v1/accounts",
    tags=["Ijtimoiy tarmoq akkauntlari"],
)


@router.get("/")
def accounts_list(platform: str | None = None):
    accounts = list_accounts(platform)

    return {
        "jami": len(accounts),
        "akkauntlar": [
            {
                "account_id": account.account_id,
                "platform": account.platform,
                "team_id": account.team_id,
                "content_direction": account.content_direction,
                "status": account.status,
            }
            for account in accounts
        ],
    }


@router.get("/{account_id}")
def account_detail(account_id: str):
    account = get_account(account_id)

    if account is None:
        raise HTTPException(
            status_code=404,
            detail="Akkaunt topilmadi",
        )

    return {
        "account_id": account.account_id,
        "platform": account.platform,
        "team_id": account.team_id,
        "content_direction": account.content_direction,
        "status": account.status,
    }
