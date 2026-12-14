from app.services.agent_registry import AgentProfile, register_agent

INSTAGRAM_TEAMS = {
    "IG01": [
        ("Dilshod", "Karimov", "Jamoa rahbari"),
        ("Madina", "Sobirova", "Strateg"),
        ("Azizbek", "Qodirov", "Trend tadqiqotchisi"),
        ("Shahnoza", "Ergasheva", "G'oya yaratuvchi"),
        ("Bekzod", "Ismoilov", "Ssenariy muallifi"),
        ("Diyorbek", "Aliyev", "Video montajchi"),
        ("Mohira", "Rasulova", "Dizayner"),
        ("Zafar", "Tursunov", "Audio mutaxassisi"),
        ("Nilufar", "Abdullayeva", "Matn muallifi"),
        ("Kamron", "Yo'ldoshev", "Sifat nazoratchisi"),
        ("Sardor", "Xolmatov", "Nashr mutaxassisi"),
        ("Feruza", "Akramova", "Tahlilchi"),
    ],
    "IG02": [
        ("Murodjon", "Hakimov", "Jamoa rahbari"),
        ("Gulbahor", "Nasriddinova", "Strateg"),
        ("Sherzod", "Raxmatov", "Trend tadqiqotchisi"),
        ("Durdona", "Fayziyeva", "G'oya yaratuvchi"),
        ("Asliddin", "Mahmudov", "Ssenariy muallifi"),
        ("Javlonbek", "Sodiqov", "Video montajchi"),
        ("Maftuna", "Jo'rayeva", "Dizayner"),
        ("Otabek", "G'ulomov", "Audio mutaxassisi"),
        ("Zarnigor", "Tohirova", "Matn muallifi"),
        ("Abror", "Eshonqulov", "Sifat nazoratchisi"),
        ("Komiljon", "Murodov", "Nashr mutaxassisi"),
        ("Sevinch", "Norboyeva", "Tahlilchi"),
    ],
    "IG03": [
        ("Ulug'bek", "Xoliqulov", "Jamoa rahbari"),
        ("Munisa", "G'aniyeva", "Strateg"),
        ("Shoxrux", "To'rayev", "Trend tadqiqotchisi"),
        ("Laylo", "Usmonova", "G'oya yaratuvchi"),
        ("Farrux", "Nazarov", "Ssenariy muallifi"),
        ("Akmalbek", "Ortiqov", "Video montajchi"),
        ("Diyora", "Saidova", "Dizayner"),
        ("Jamshidbek", "Po'latov", "Audio mutaxassisi"),
        ("Nargiza", "Qosimova", "Matn muallifi"),
        ("Sanjar", "Abdukarimov", "Sifat nazoratchisi"),
        ("Behruz", "Mirzayev", "Nashr mutaxassisi"),
        ("Shahzoda", "Karimova", "Tahlilchi"),
    ],
    "IG04": [
        ("Boburjon", "Yusupov", "Jamoa rahbari"),
        ("Ra'no", "Mamatova", "Strateg"),
        ("Doniyor", "Rustamov", "Trend tadqiqotchisi"),
        ("Madinabonu", "Xasanova", "G'oya yaratuvchi"),
        ("Shavkat", "Rahmonov", "Ssenariy muallifi"),
        ("Azizbek", "Mirzayev", "Video montajchi"),
        ("Umida", "Tursunova", "Dizayner"),
        ("Oybek", "Sobirov", "Audio mutaxassisi"),
        ("Farangiz", "Karimova", "Matn muallifi"),
        ("Ibrohim", "Saidov", "Sifat nazoratchisi"),
        ("Nodirbek", "Hamroyev", "Nashr mutaxassisi"),
        ("Gulnoza", "Valiyeva", "Tahlilchi"),
    ],
}


def seed_instagram_agents():
    created = 0

    for team_id, employees in INSTAGRAM_TEAMS.items():
        for number, (first, last, role) in enumerate(employees, start=1):
            employee_id = f"{team_id}-{number:02d}"

            try:
                register_agent(
                    AgentProfile(
                        employee_id=employee_id,
                        first_name=first,
                        last_name=last,
                        role=role,
                        department=team_id,
                    )
                )
                created += 1
            except ValueError:
                continue

    return {
        "instagram_jamoalari": len(INSTAGRAM_TEAMS),
        "yangi_xodimlar": created,
    }
