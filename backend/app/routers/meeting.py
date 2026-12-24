from pydantic import BaseModel, Field
from fastapi import APIRouter, HTTPException
from app.services.ai_provider import ai_provider

router = APIRouter(prefix="/api/v1/meeting", tags=["meeting"])

EMPLOYEES = {
    "ATLAS": "Bosh direktor va majlis raisi",
    "LEON": "Strateg va biznes rivojlantirish",
    "ORION": "Ma'lumotlar analitigi",
    "VICTOR": "Auditor va xavflar nazoratchisi",
    "ZUHRA": "Kontent menejeri",
    "MADINA": "Marketing rahbari",
    "NILUFAR": "Texnik direktor",
    "SABINA": "Moliyachi",
}

class MeetingMessage(BaseModel):
    message: str = Field(min_length=1, max_length=4000)
    employee: str = "all"
    history: list[dict] = Field(default_factory=list, max_length=12)

@router.get("/status")
def meeting_status():
    return {"configured": ai_provider.is_configured(), "employees": list(EMPLOYEES)}

@router.post("/chat")
def meeting_chat(payload: MeetingMessage):
    if not ai_provider.is_configured():
        raise HTTPException(
            status_code=503,
            detail="AI ulanmagan. Server muhitida OPENAI_API_KEY va OPENAI_MODEL sozlang."
        )
    chosen = payload.employee.upper()
    if chosen != "ALL" and chosen not in EMPLOYEES:
        raise HTTPException(status_code=400, detail="Noma'lum xodim.")
    history = []
    for item in payload.history[-12:]:
        role = "user" if item.get("role") == "user" else "assistant"
        content = str(item.get("content", ""))[:2500]
        if content:
            history.append(f"{role}: {content}")
    roster = "\n".join(f"- {name}: {role}" for name, role in EMPLOYEES.items())
    if chosen == "ALL":
        task = (
            "ATLAS majlisni boshqarsin. 8 xodimdan masalaga aloqadorlari o'z roli bo'yicha "
            "qisqa va mazmunli fikr bildirsin. Bir-birining fikrini tanqidiy tekshirsin, "
            "kelishmovchilik bo'lsa aytsin. Oxirida ATLAS aniq xulosa va keyingi qadamlarni bersin. "
            "Har bir javobni alohida qatorda NAME: javob formatida yoz. Keraksiz xodimlarni majburan gapirtirma."
        )
    else:
        task = f"Faqat {chosen} nomidan, uning lavozimiga mos holda javob ber. Boshqa xodimlarni gapirtirma."
    prompt = (
        "IMPERION AI direktorining yopiq kengash majlisi.\n"
        "Barcha javoblar o'zbek tilida, amaliy, aniq va halol bo'lsin. "
        "Bajarilmagan ishni bajarildi demang. Tashqi amallarni bajarmang; "
        "e'lon qilish, pul sarflash yoki akkauntni o'zgartirish uchun direktor tasdig'i shart.\n"
        f"Xodimlar:\n{roster}\n"
        f"Oldingi suhbat:\n{chr(10).join(history)}\n"
        f"Direktorning yangi gapi: {payload.message}\n\n{task}"
    )
    result = ai_provider.generate(prompt)
    if not result.success:
        raise HTTPException(status_code=502, detail=result.error or "AI javob bera olmadi.")
    replies = []
    for line in result.content.splitlines():
        if ":" in line:
            name, text = line.split(":", 1)
            name = name.strip().upper()
            if name in EMPLOYEES and text.strip():
                replies.append({"name": name, "text": text.strip()})
    if not replies:
        speaker = chosen if chosen != "ALL" else "ATLAS"
        replies = [{"name": speaker, "text": result.content.strip()}]
    return {"replies": replies, "chair": "ATLAS"}
