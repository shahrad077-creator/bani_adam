import asyncio
import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup, WebAppInfo
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

BOT_TOKEN = "9028847840:AAH9RVNnME2F9CN_JGFPC99tmyYcX0Y7VI0"
WEBAPP_URL = "https://shahrad077-creator.github.io/bani_adam/"

LANG_NAMES = {
    "fa": "فارسی",
    "en": "English",
    "ru": "Русский",
    "es": "Español",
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
        "🌐 زبان خود را انتخاب کنید:",
        reply_markup=InlineKeyboardMarkup(keyboard),
    )


async def lang_choice(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    lang_code = query.data.split("_")[1]
    lang_name = LANG_NAMES.get(lang_code, lang_code)

    keyboard = [
        [
            InlineKeyboardButton(
                f"📖 باز کردن بنی‌آدم ({lang_name})",
                web_app=WebAppInfo(url=WEBAPP_URL),
            )
        ]
    ]
    await query.message.reply_text(
        f"زبان {lang_name} انتخاب شد. برای باز کردن «بنی‌آدم» اینجا را بزنید:",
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