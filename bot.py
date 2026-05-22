"""
⚖️ ADOLAT ONLINE — Telegram Bot
"""

import logging
import os
from telegram import (
    Update,
    ReplyKeyboardMarkup,
    KeyboardButton,
    ReplyKeyboardRemove,
)
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ConversationHandler,
    ContextTypes,
    filters,
)

# ── Sozlamalar (Railway environment variables orqali) ──
BOT_TOKEN = os.environ.get("BOT_TOKEN", "")
ADMIN_ID  = int(os.environ.get("ADMIN_ID", "0"))

logging.basicConfig(
    format="%(asctime)s | %(levelname)s | %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)

# ── ConversationHandler holatlari ──
(
    FIO, LICENSE, EXPERIENCE, DIRECTION,
    REGION, DISTRICT, PHONE, USERNAME,
    ONLINE, WORKTIME, BIO,
) = range(11)

# ══════════════════════════════════════════════
#  LOYIHA HAQIDA matni
# ══════════════════════════════════════════════
LOYIHA_TEXT = """
━━━━━━━━━━━━━━━━━━━

⚖️ *"Adolat Online"* —
ISHONCH PRIME MChJ tomonidan ishlab chiqilayotgan *LegalTech* raqamli platforma hisoblanadi\\.

🏢 *MChJ:*
ISHONCH PRIME MChJ

👤 *Asoschi:*
Abdaliyev Shermat Mamadaliyevich

👤 *Direktor:*
Rahimova Nargiza Otaxonovna

━━━━━━━━━━━━━━━━━━━

🎯 *PLATFORMA MAQSADI*

• Fuqarolarga huquqiy axborot berish
• Murojaatlarni qabul qilish
• Advokatlarga yo'naltirish
• Raqamli huquqiy muhit yaratish

━━━━━━━━━━━━━━━━━━━

⚖️ *PLATFORMA QANDAY ISHLAYDI*

Platforma:
• Fuqaro va advokat o'rtasida
• Qonuniy va shaffof
• Raqamli vositachilik xizmatini amalga oshiradi\\.

📌 Advokat mustaqil faoliyat yuritadi\\.
📌 Xizmat narxini advokatning o'zi belgilaydi\\.
📌 Platforma vositachilik uchun komissiya asosida ishlaydi\\.

━━━━━━━━━━━━━━━━━━━

🕌 *SHARIAT MUVOFIQLIGI*

O'zbekiston Respublikasi Musulmonlar idorasi Fatvo markazining rasmiy javob xatiga ko'ra, platformaning hozirgi ishlash mexanizmi *shariatga muvofiq va joiz* deb topilgan\\.

━━━━━━━━━━━━━━━━━━━

🚀 *HOZIRGI HOLAT*

Platforma hozirda *MVP test bosqichida* ishlamoqda\\.

━━━━━━━━━━━━━━━━━━━

📩 *ALOQA*

Telegram: @Adolat\\_Onlain\\_Uz
"""

# ══════════════════════════════════════════════
#  Asosiy menyu
# ══════════════════════════════════════════════
def main_menu():
    return ReplyKeyboardMarkup(
        [
            [KeyboardButton("📜 Loyiha haqida")],
            [KeyboardButton("⚖️ Advokat sifatida ro'yxatdan o'tish")],
        ],
        resize_keyboard=True,
    )

# ══════════════════════════════════════════════
#  /start
# ══════════════════════════════════════════════
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Assalomu alaykum\\! ⚖️ *Adolat Online* botiga xush kelibsiz\\.\n\n"
        "Quyidagi bo'limlardan birini tanlang 👇",
        parse_mode="MarkdownV2",
        reply_markup=main_menu(),
    )

# ══════════════════════════════════════════════
#  Loyiha haqida
# ══════════════════════════════════════════════
async def loyiha_haqida(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        LOYIHA_TEXT,
        parse_mode="MarkdownV2",
        reply_markup=main_menu(),
    )

# ══════════════════════════════════════════════
#  ANKETA
# ══════════════════════════════════════════════
async def anketa_start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data.clear()
    await update.message.reply_text(
        "✅ Advokat anketa to'ldirish boshlandi\\.\n\n"
        "❌ Bekor qilish: /bekor\n\n"
        "━━━━━━━━━━━━━━━━━━━\n"
        "1️⃣  *F\\.I\\.O* \\(to'liq ism\\-sharif\\)ni kiriting:",
        parse_mode="MarkdownV2",
        reply_markup=ReplyKeyboardRemove(),
    )
    return FIO

async def get_fio(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data["fio"] = update.message.text
    await update.message.reply_text("2️⃣  *Litsenziya raqami*ni kiriting:", parse_mode="MarkdownV2")
    return LICENSE

async def get_license(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data["license"] = update.message.text
    await update.message.reply_text("3️⃣  *Ish tajribasi* \\(necha yil\\):", parse_mode="MarkdownV2")
    return EXPERIENCE

async def get_experience(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data["experience"] = update.message.text
    await update.message.reply_text(
        "4️⃣  *Yo'nalish*\\:\n_\\(masalan: Jinoiy huquq, Fuqarolik huquqi\\.\\.\\.\\_",
        parse_mode="MarkdownV2",
    )
    return DIRECTION

async def get_direction(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data["direction"] = update.message.text
    await update.message.reply_text("5️⃣  *Viloyat*ni kiriting:", parse_mode="MarkdownV2")
    return REGION

async def get_region(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data["region"] = update.message.text
    await update.message.reply_text("6️⃣  *Tuman / Shahar*ni kiriting:", parse_mode="MarkdownV2")
    return DISTRICT

async def get_district(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data["district"] = update.message.text
    await update.message.reply_text(
        "7️⃣  *Telefon raqam*ingizni kiriting:\n_\\(masalan: \\+998901234567\\)_",
        parse_mode="MarkdownV2",
    )
    return PHONE

async def get_phone(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data["phone"] = update.message.text
    await update.message.reply_text(
        "8️⃣  *Telegram username*ingizni kiriting:\n_\\(masalan: @username\\)_",
        parse_mode="MarkdownV2",
    )
    return USERNAME

async def get_username(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data["tg_username"] = update.message.text
    await update.message.reply_text(
        "9️⃣  *Onlayn ishlaya olasizmi?*",
        parse_mode="MarkdownV2",
        reply_markup=ReplyKeyboardMarkup(
            [["✅ Ha", "❌ Yo'q"]], resize_keyboard=True, one_time_keyboard=True
        ),
    )
    return ONLINE

async def get_online(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data["online"] = update.message.text
    await update.message.reply_text(
        "🔟  *Ish vaqti*ni kiriting:\n_\\(masalan: Du\\-Ju 09:00–18:00\\)_",
        parse_mode="MarkdownV2",
        reply_markup=ReplyKeyboardRemove(),
    )
    return WORKTIME

async def get_worktime(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data["worktime"] = update.message.text
    await update.message.reply_text(
        "1️⃣1️⃣  O'zingiz haqingizda *qisqacha ma'lumot* yozing\n_\\(tajriba, ixtisoslik, yutuqlar\\.\\.\\.\\)_:",
        parse_mode="MarkdownV2",
    )
    return BIO

async def get_bio(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data["bio"] = update.message.text
    d = context.user_data
    user = update.effective_user

    # Foydalanuvchiga tasdiq
    await update.message.reply_text(
        "━━━━━━━━━━━━━━━━━━━\n"
        "✅ *Anketangiz qabul qilindi\\!*\n\n"
        "Tez orada moderator siz bilan bog'lanadi\\. 🙏\n"
        "━━━━━━━━━━━━━━━━━━━",
        parse_mode="MarkdownV2",
        reply_markup=main_menu(),
    )

    # Adminga yuborish
    tg = d.get('tg_username', '—').replace('@', '').replace('_', '\\_')
    fio = d.get('fio', '—').replace('.', '\\.').replace('-', '\\-')
    admin_msg = (
        "📋 *YANGI ADVOKAT ANKETA*\n"
        "━━━━━━━━━━━━━━━━━━━\n"
        f"👤 *F\\.I\\.O:* {fio}\n"
        f"📄 *Litsenziya:* {d.get('license', '—')}\n"
        f"📅 *Tajriba:* {d.get('experience', '—')} yil\n"
        f"⚖️ *Yo'nalish:* {d.get('direction', '—')}\n"
        f"🗺 *Viloyat:* {d.get('region', '—')}\n"
        f"🏙 *Tuman/Shahar:* {d.get('district', '—')}\n"
        f"📞 *Telefon:* {d.get('phone', '—')}\n"
        f"✈️ *Telegram:* @{tg}\n"
        f"💻 *Onlayn:* {d.get('online', '—')}\n"
        f"🕐 *Ish vaqti:* {d.get('worktime', '—')}\n"
        f"📝 *Qisqacha:* {d.get('bio', '—')}\n"
        "━━━━━━━━━━━━━━━━━━━\n"
        f"🆔 Telegram ID: `{user.id}`"
    )

    try:
        await context.bot.send_message(
            chat_id=ADMIN_ID,
            text=admin_msg,
            parse_mode="MarkdownV2",
        )
    except Exception as e:
        logger.error(f"Admin ga yuborishda xato: {e}")

    context.user_data.clear()
    return ConversationHandler.END

async def cancel(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data.clear()
    await update.message.reply_text(
        "❌ Anketa bekor qilindi\\.",
        parse_mode="MarkdownV2",
        reply_markup=main_menu(),
    )
    return ConversationHandler.END

async def unknown(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Iltimos, quyidagi tugmalardan foydalaning 👇",
        reply_markup=main_menu(),
    )

# ══════════════════════════════════════════════
#  MAIN
# ══════════════════════════════════════════════
def main():
    app = Application.builder().token(BOT_TOKEN).build()

    conv = ConversationHandler(
        entry_points=[
            MessageHandler(
                filters.Regex("^⚖️ Advokat sifatida ro'yxatdan o'tish$"),
                anketa_start,
            )
        ],
        states={
            FIO:        [MessageHandler(filters.TEXT & ~filters.COMMAND, get_fio)],
            LICENSE:    [MessageHandler(filters.TEXT & ~filters.COMMAND, get_license)],
            EXPERIENCE: [MessageHandler(filters.TEXT & ~filters.COMMAND, get_experience)],
            DIRECTION:  [MessageHandler(filters.TEXT & ~filters.COMMAND, get_direction)],
            REGION:     [MessageHandler(filters.TEXT & ~filters.COMMAND, get_region)],
            DISTRICT:   [MessageHandler(filters.TEXT & ~filters.COMMAND, get_district)],
            PHONE:      [MessageHandler(filters.TEXT & ~filters.COMMAND, get_phone)],
            USERNAME:   [MessageHandler(filters.TEXT & ~filters.COMMAND, get_username)],
            ONLINE:     [MessageHandler(filters.TEXT & ~filters.COMMAND, get_online)],
            WORKTIME:   [MessageHandler(filters.TEXT & ~filters.COMMAND, get_worktime)],
            BIO:        [MessageHandler(filters.TEXT & ~filters.COMMAND, get_bio)],
        },
        fallbacks=[CommandHandler("bekor", cancel)],
    )

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.Regex("^📜 Loyiha haqida$"), loyiha_haqida))
    app.add_handler(conv)
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, unknown))

    logger.info("✅ Bot ishga tushdi!")
    app.run_polling()

if __name__ == "__main__":
    main()
