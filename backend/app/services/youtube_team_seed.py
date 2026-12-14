from app.services.agent_registry import AgentProfile, register_agent

YOUTUBE_TEAMS = {
    "YT01": [
        ("Abror", "Mahmudov", "Jamoa rahbari"),
        ("Umidbek", "Sattorov", "Strateg"),
        ("Javohir", "Nabiyev", "Tadqiqotchi"),
        ("Malika", "Islomova", "G'oya yaratuvchi"),
        ("Shoxrux", "Mamatov", "Ssenariy muallifi"),
        ("Kamola", "Yusupova", "Ovoz mutaxassisi"),
        ("Otabek", "Jo'rayev", "Prodyuser"),
        ("Bobur", "Xudoyberdiyev", "Video montajchi"),
        ("Sevara", "To'xtayeva", "Thumbnail dizayneri"),
        ("Asadbek", "Mirzayev", "YouTube SEO mutaxassisi"),
        ("Munisa", "Hamroyeva", "Sifat nazoratchisi"),
        ("Eldor", "Fayziyev", "Nashr mutaxassisi"),
        ("Shukrullo", "Norov", "Tahlilchi"),
    ],
    "YT02": [
        ("Baxtiyor", "Qodirov", "Jamoa rahbari"),
        ("Dilnoza", "Raximova", "Strateg"),
        ("Sardorbek", "G'ofurov", "Tadqiqotchi"),
        ("Mohinur", "Abduvaliyeva", "G'oya yaratuvchi"),
        ("Temurbek", "Jalilov", "Ssenariy muallifi"),
        ("Fotima", "Xudoyberdiyeva", "Ovoz mutaxassisi"),
        ("Rustam", "Kamilov", "Prodyuser"),
        ("Ilhomjon", "Eshmatov", "Video montajchi"),
        ("Shirin", "Abdullayeva", "Thumbnail dizayneri"),
        ("Muhammadali", "Vohidov", "YouTube SEO mutaxassisi"),
        ("Zarina", "Qodirova", "Sifat nazoratchisi"),
        ("Farhodbek", "Tursunov", "Nashr mutaxassisi"),
        ("Ma'suda", "Ergasheva", "Tahlilchi"),
    ],
    "YT03": [
        ("Jamoliddin", "Xasanov", "Jamoa rahbari"),
        ("Nilufar", "Murodova", "Strateg"),
        ("Dostonbek", "Aliyev", "Tadqiqotchi"),
        ("Saodat", "Karimova", "G'oya yaratuvchi"),
        ("Akbarjon", "Rasulov", "Ssenariy muallifi"),
        ("Nigora", "Sattorova", "Ovoz mutaxassisi"),
        ("Oybek", "G'aniyev", "Prodyuser"),
        ("Mirjalol", "Xolmatov", "Video montajchi"),
        ("Nafisa", "Jo'rayeva", "Thumbnail dizayneri"),
        ("Sanjarbek", "Mirzayev", "YouTube SEO mutaxassisi"),
        ("Diyora", "Mahmudova", "Sifat nazoratchisi"),
        ("Anvarbek", "Po'latov", "Nashr mutaxassisi"),
        ("Ra'no", "Ismoilova", "Tahlilchi"),
    ],
    "YT04": [
        ("Ziyodbek", "Rahimov", "Jamoa rahbari"),
        ("Gulrux", "Saidova", "Strateg"),
        ("Shavkatbek", "Nazarov", "Tadqiqotchi"),
        ("Madinabegim", "Tohirova", "G'oya yaratuvchi"),
        ("Komronbek", "Yuldashev", "Ssenariy muallifi"),
        ("Aziza", "Norqulova", "Ovoz mutaxassisi"),
        ("Bunyodbek", "Sodiqov", "Prodyuser"),
        ("Farruhbek", "Hakimov", "Video montajchi"),
        ("Laylo", "Rasulova", "Thumbnail dizayneri"),
        ("Mardonbek", "Valiyev", "YouTube SEO mutaxassisi"),
        ("Sevinoy", "G'ulomova", "Sifat nazoratchisi"),
        ("Odilbek", "Mamatov", "Nashr mutaxassisi"),
        ("Muqaddas", "Xoliqulova", "Tahlilchi"),
    ],
}


def seed_youtube_agents():
    created = 0

    for team_id, employees in YOUTUBE_TEAMS.items():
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
        "youtube_jamoalari": len(YOUTUBE_TEAMS),
        "yangi_xodimlar": created,
    }
