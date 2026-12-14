import unittest

from app.services.command_router import analyze_command


class CommandRouterTests(unittest.TestCase):

    def test_instagram_command(self):
        result = analyze_command("Instagram uchun Reels tayyorla")
        self.assertEqual(result.department, "instagram")

    def test_youtube_command(self):
        result = analyze_command("YouTube uchun video tayyorla")
        self.assertEqual(result.department, "youtube")

    def test_finance_command(self):
        result = analyze_command("Kompaniya xarajatlarini tahlil qil")
        self.assertEqual(result.department, "finance")

    def test_analytics_command(self):
        result = analyze_command("Haftalik statistika hisobotini tayyorla")
        self.assertEqual(result.department, "analytics")

    def test_unknown_command(self):
        result = analyze_command("Yangi loyiha boshlash")
        self.assertEqual(result.department, "central")


if __name__ == "__main__":
    unittest.main()
