# IMPERION AI Backend

## AI Brain sozlash
1. Python 3.11+ o'rnating.
2. `pip install -r requirements.txt` bajaring.
3. Root `.env.example` faylidan `.env` yarating.
4. Server `.env` faylida quyidagilarni kiriting:
   - `OPENAI_API_KEY` — OpenAI platformasidan olingan API kalit.
   - `OPENAI_MODEL=gpt-4.1-mini` — ishlatiladigan model.
   - `IMPERION_BRAIN_TOKEN` — uzun, tasodifiy maxfiy token.
   - `CORS_ORIGINS` — frontend domenlari, vergul bilan ajratilgan.
5. Backend papkasida `uvicorn app.main:app --host 0.0.0.0 --port 8000` bilan ishga tushiring.

## API
- `GET /api/v1/commands/status` — AI ulanish holati.
- `POST /api/v1/commands/preview` — `X-Imperion-Token` header va JSON `{"text":"..."}` talab qiladi.

API kalit va Brain tokenni GitHub'ga, frontend HTML/JS'ga yoki chatga joylamang.
Hozirgi GitHub Pages interfeysi statik demo; server manzili va autentifikatsiyalangan frontend ulanishi keyingi bosqichda sozlanadi.
Ijtimoiy tarmoqlarga avtomatik nashr o'chirilgan; egasining tasdig'isiz post yuborilmaydi.
