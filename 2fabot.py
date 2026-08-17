import re
import pyotp
from telegram import Update
from telegram.constants import ParseMode
from telegram.ext import Application, MessageHandler, ContextTypes, filters

BOT_TOKEN = "8930679912:AAEMCi-VklSTkXJJvOQ91pppl1Fp2B7N8jY"


async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not update.message or not update.message.text:
        return

    secret = update.message.text.strip().replace(" ", "").upper()

    # Base32 characters only
    if not re.fullmatch(r"[A-Z2-7]+=*", secret):
        return

    try:
        totp = pyotp.TOTP(secret)
        code = totp.now()

        # Telegram automatically makes this easy to copy
        await update.message.reply_text(
            f"🔐 <b>2FA Code</b>\n\n"
            f"<code>{code}</code>",
            parse_mode=ParseMode.HTML
        )

    except Exception:
        return


def main():
    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(
        MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message)
    )

    print("2FA Bot Started...")
    app.run_polling()


if __name__ == "__main__":
    main()