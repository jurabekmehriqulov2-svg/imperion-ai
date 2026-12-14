from app.services.agent_seed import seed_agents
from app.services.instagram_team_seed import seed_instagram_agents
from app.services.youtube_team_seed import seed_youtube_agents
from app.services.agent_registry import list_agents


def seed_all_agents():
    seed_agents()
    seed_instagram_agents()
    seed_youtube_agents()

    agents = list_agents()

    return {
        "kompaniya": "IMPERION AI",
        "jami_xodimlar": len(agents),
        "markaziy_xodimlar": len([
            a for a in agents if a.department == "central"
        ]),
        "instagram_xodimlari": len([
            a for a in agents if a.department.startswith("IG")
        ]),
        "youtube_xodimlari": len([
            a for a in agents if a.department.startswith("YT")
        ]),
        "holat": "royxat_tayyor",
    }
