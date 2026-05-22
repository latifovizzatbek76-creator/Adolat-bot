# ⚖️ Adolat Online — Telegram Bot

## Railway ga deploy qilish

### 1. GitHub ga yuklash
1. github.com ga kiring → "New repository" → nom bering
2. Barcha fayllarni yuklang (bot.py, requirements.txt, Procfile)

### 2. Railway sozlash
1. railway.app ga kiring → GitHub bilan login
2. "New Project" → "Deploy from GitHub repo"
3. Repository ni tanlang

### 3. Environment Variables
Railway dashboard → Variables bo'limiga quyidagilarni kiriting:

```
BOT_TOKEN   =  yangi_tokeningiz
ADMIN_ID    =  -5230476694
```

### 4. Deploy
Variables kiritilgandan keyin Railway avtomatik deploy qiladi ✅

---

## ⚠️ MUHIM: Token yangilash

Bot tokeningiz ommaga oshkor bo'ldi!
@BotFather ga boring:
/mybots → botni tanlang → API Token → Revoke current token
Yangi tokenni Railway Variables ga kiriting.
