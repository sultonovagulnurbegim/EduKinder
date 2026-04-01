# EduKinder — Bolalar bog‘chasi boshqaruv tizimi

## Loyiha haqida
EduKinder — bu bog‘cha xodimlari, direktor va ota-onalar uchun yagona platforma. 
Ota-onalar farzandining kundalik faoliyatini (ovqat, uyqu, mashg‘ulot) kuzatadi,
tarbiyachilar esa guruh bo‘yicha surat va sharh yuboradi.

## Funksiyalar
### Ota-ona uchun:
- Bolasining kundalik hisobotini ko‘rish
- Bog‘cha haqida ma’lumot olish (joylashuv, sig‘im)
- To‘lovlar holatini kuzatish

### Tarbiyachi uchun:
- Guruhdagi bolalar uchun kundalik hisobot yuritish
- Rasm va sharh qoldirish (har bir bola uchun alohida emas, guruh bo‘yicha)

### Direktor uchun:
- Bog‘cha ma’lumotlarini boshqarish
- Xodimlar haqida ma’lumot
- Hisobotlarni ko‘rish

### Bog‘cha haqida:
- Joylashuv, bolalar sig‘imi
- Bog‘cha haqida batafsil ma’lumot

## Texnologiyalar
- **Backend:** Django, Django REST Framework
- **Database:** SQLite (ishlab chiqish), PostgreSQL (produksion)
- **Container:** Docker, Docker Compose
- **Auth:** JWT yoki DRF Token

## O‘rnatish
```bash
git clone <repo-url>
cd EduKinder
docker-compose up --build