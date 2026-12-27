import asyncio
import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup, WebAppInfo
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

BOT_TOKEN = "9028847840:AAH9RVNnME2F9CN_JGFPC99tmyYcX0Y7VI0"
WEBAPP_URL = "https://shahrad077-creator.github.io/bani_adam/"

TEXTS = {
    "fa": {
        "choose": "🌐 زبان خود را انتخاب کنید:",
        "open": "برای دیدن شعر «بنی‌آدم» روی دکمه زیر بزنید:",
        "btn": "📖 باز کردن بنی‌آدم",
    },
    "en": {
        "choose": "🌐 Choose your language:",
        "open": "To see the poem “Bani Adam”, tap the button below:",
        "btn": "📖 Open Bani Adam",
    },
    "ru": {
        "choose": "🌐 Выберите язык:",
        "open": "Чтобы увидеть стихотворение «Бени Адам», нажмите кнопку ниже:",
        "btn": "📖 Открыть Бени Адам",
    },
    "es": {
        "choose": "🌐 Elige tu idioma:",
        "open": "Para ver el poema «Bani Adam», toca el botón de abajo:",
        "btn": "📖 Abrir Bani Adam",
    },
}

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [
            InlineKeyboardButton("🇮🇷 فارسی", callback_data="lang_fa"),
            InlineKeyboardButton("🇬🇧 English", callback_data="lang_en"),
        ],
        [
            InlineKeyboardButton("🇷🇺 Русский", callback_data="lang_ru"),
            InlineKeyboardButton("🇪🇸 Español", callback_data="lang_es"),
        ],
    ]
    await update.message.reply_text(
        TEXTS["fa"]["choose"],
        reply_markup=InlineKeyboardMarkup(keyboard),
    )


async def lang_choice(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    lang_code = query.data.split("_")[1]
    t = TEXTS.get(lang_code, TEXTS["en"])

    keyboard = [
        [
            InlineKeyboardButton(
                t["btn"],
                web_app=WebAppInfo(url=f"{WEBAPP_URL}?lang={lang_code}"),
            )
        ]
    ]
    await query.message.reply_text(
        t["open"],
        reply_markup=InlineKeyboardMarkup(keyboard),
    )


async def main():
    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(lang_choice, pattern="^lang_"))

    await app.initialize()
    await app.start()
    await app.updater.start_polling()

    logger.info("Bot is running...")
    await asyncio.sleep(55 * 60)

    await app.updater.stop()
    await app.stop()
    await app.shutdown()
    logger.info("Bot stopped.")


if __name__ == "__main__":
    asyncio.run(main())
