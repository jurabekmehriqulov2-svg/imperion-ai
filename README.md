# imperion-ai
IMPERION AI — Sun’iy intellekt asosidagi raqamli korporatsiya

## AI Brain — backend tayyorlash
Backenddagi Brain endpoint OpenAI Responses API bilan ishlashga tayyorlandi.
Haqiqiy ishlashi uchun serverda `.env` sozlamalari (`OPENAI_API_KEY`, `IMPERION_BRAIN_TOKEN`,
`OPENAI_MODEL`) va backend hosting kerak. Bu maxfiy qiymatlarni GitHub'ga joylamang.
GitHub Pages o'zi Python backendni ishga tushirmaydi.

## Luxury 3D virtual office
- Open `docs/office3d.html` from the GitHub Pages site.
- The home dashboard includes a shortcut card to the 3D office.
- The scene uses Three.js from jsDelivr CDN, so the first load needs an internet connection.
- Touch-drag rotates the camera; pinch zooms; department buttons move the camera to each zone.
- This is an interactive 3D prototype. Avatars and departments are visual placeholders; no live AI employees or platform actions are connected yet.

## 3D yurish rejimi
- 3D sahifada `Yurish rejimi` tugmasini bosing.
- iPhone: chap pastdagi joystick bilan oldinga/orqaga va yon tomonga yuring; ekranning bo'sh joyini surib atrofga qarang.
- Kompyuter: WASD yoki strelkalar bilan yuring; sichqonchani sahnada surib atrofga qarang.
- `Ko‘rish rejimi` tugmasi orbital kameraga qaytaradi.
- Yurish harakati hozircha virtual maketning umumiy chegarasi bilan cheklangan; devor/eshik collision va zinapoya animatsiyasi keyingi iteratsiyada qo‘shiladi.
