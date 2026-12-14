import os
import httpx


class TelegramNotifier:

    def __init__(self):
        self.bot_token = os.getenv("TELEGRAM_BOT_TOKEN")
        self.admin_chat_id = os.getenv("TELEGRAM_ADMIN_CHAT_ID")

    def is_configured(self) -> bool:
        return bool(self.bot_token and self.admin_chat_id)

    async def send_message(self, message: str):
        if not self.is_configured():
            return {
                "success": False,
                "error": "Telegram hali sozlanmagan."
            }

        url = (
            f"https://api.telegram.org/"
            f"bot{self.bot_token}/sendMessage"
        )

        payload = {
            "chat_id": self.admin_chat_id,
            "text": message,
        }

        async with httpx.AsyncClient(timeout=15) as client:
            response = await client.post(url, json=payload)
            response.raise_for_status()
            return response.json()


telegram_notifier = TelegramNotifier()
