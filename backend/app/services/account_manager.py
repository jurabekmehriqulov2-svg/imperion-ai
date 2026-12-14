from dataclasses import dataclass


@dataclass
class SocialAccount:
    account_id: str
    platform: str
    team_id: str
    content_direction: str
    status: str = "inactive"


ACCOUNTS = [
    SocialAccount("IG-001", "instagram", "IG01", "AI va texnologiya"),
    SocialAccount("IG-002", "instagram", "IG02", "Ko'ngilochar"),
    SocialAccount("IG-003", "instagram", "IG03", "Ta'lim"),
    SocialAccount("IG-004", "instagram", "IG04", "Hayot tarzi"),
    SocialAccount("YT-001", "youtube", "YT01", "AI va texnologiya"),
    SocialAccount("YT-002", "youtube", "YT02", "Ko'ngilochar"),
    SocialAccount("YT-003", "youtube", "YT03", "Ta'lim"),
    SocialAccount("YT-004", "youtube", "YT04", "Hujjatli filmlar va hikoyalar"),
]


def list_accounts(platform: str | None = None):
    if platform is None:
        return ACCOUNTS

    return [
        account for account in ACCOUNTS
        if account.platform == platform
    ]


def get_account(account_id: str):
    for account in ACCOUNTS:
        if account.account_id == account_id:
            return account

    return None
