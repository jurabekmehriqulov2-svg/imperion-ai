from app.services.agent_registry import (
    AgentProfile,
    register_agent,
    list_agents,
)


def seed_agents():
    if list_agents():
        return {
            "holat": "allaqachon_mavjud",
            "jami": len(list_agents()),
        }

    # Markaziy boshqaruv xodimlari
    central_team = [
        ("HQ-001", "Jasur", "Mehmonov", "Bosh AI direktor"),
        ("HQ-002", "Sardor", "Rahimov", "Operatsion direktor"),
        ("HQ-003", "Kamoliddin", "Valiyev", "Texnik direktor"),
        ("HQ-004", "Asilbek", "Norqulov", "Marketing direktori"),
        ("HQ-005", "Maftuna", "Karimova", "Kontent direktori"),
        ("HQ-006", "Shavkat", "Ergashev", "Strategiya mutaxassisi"),
        ("HQ-007", "Doston", "Qodirov", "Loyiha menejeri"),
        ("HQ-008", "Zilola", "Abdullayeva", "Kadrlar menejeri"),
        ("HQ-009", "Rustam", "Islomov", "Xavfsizlik mutaxassisi"),
        ("HQ-010", "Gulnoza", "Sobirova", "Biznes tahlilchi"),
        ("HQ-011", "Farrux", "Aliyev", "Tizim administratori"),
        ("HQ-012", "Mohinur", "Rasulova", "Hisobot mutaxassisi"),
    ]

    for employee_id, first, last, role in central_team:
        register_agent(
            AgentProfile(
                employee_id=employee_id,
                first_name=first,
                last_name=last,
                role=role,
                department="central",
            )
        )

    return {
        "holat": "muvaffaqiyatli",
        "markaziy_xodimlar": len(central_team),
        "jami": len(list_agents()),
        "izoh": "Instagram va YouTube xodimlari keyingi bosqichda qo'shiladi.",
    }
