from app.services.agent_seed import seed_agents
from app.services.instagram_team_seed import seed_instagram_agents
from app.services.youtube_team_seed import seed_youtube_agents


def seed_all_agents():
    central = seed_agents()
    instagram = seed_instagram_agents()
    youtube = seed_youtube_agents()

    return {
        "kompaniya": "IMPERION AI",
        "markaziy_xodimlar": central["markaziy_xodimlar"],
        "instagram_xodimlari": instagram["yangi_xodimlar"],
        "youtube_xodimlari": youtube["yangi_xodimlar"],
        "jami_rejalashtirilgan": 112,
        "izoh": "Barcha AI xodimlar ro'yxatga olindi."
    }
