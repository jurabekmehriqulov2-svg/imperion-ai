# IMPERION AI

IMPERION AI — kompaniya boshqaruvi uchun web platforma va 3D virtual bosh ofis.

## Tuzilma
- `docs/` — GitHub Pages uchun statik boshqaruv paneli va 3D ofis.
- `office3d.html` — root hosting uchun 3D ofisning aynan shu versiyasi.
- `frontend/` — Next.js ilovasi.
- `backend/` — FastAPI API.
- `database/` — SQL sxema.

## 3D ofis
`docs/office3d.html` — yagona asosiy 3D ofis sahifasi. Unda 8 nafar virtual AI rahbar/xodim bor:
ATLAS, LEON, ORION, VICTOR, ZUHRA, MADINA, NILUFAR va SABINA.
Pastki menyudagi xodim nomini bosib uning 3D modeliga yaqinlashish va vazifasini ko‘rish mumkin.

**Muhim:** 3D personajlar virtual vizual modellar. Ularning nomi va roli qo‘shilgani real vaqtli mustaqil AI agent, ovozli suhbat yoki tashqi akkaunt integratsiyasi allaqachon ishlaydi degani emas. Backend API va tashqi platforma ulanishlari alohida sozlanishi kerak.

## Ishga tushirish
### Backend
```bash
cd backend
pip install -r requirements.txt
uvicorn app.main:app --reload
```

### Frontend
```bash
cd frontend
npm install
npm run dev
```

### GitHub Pages
GitHub repository sozlamalarida Pages source sifatida `docs/` tanlansa, `docs/index.html` asosiy sahifa bo‘ladi.

## Muhim sozlamalar
`.env.example` — namunaviy konfiguratsiya. Haqiqiy token va kalitlarni `.env` faylida saqlang; ularni GitHub'ga yuklamang.
