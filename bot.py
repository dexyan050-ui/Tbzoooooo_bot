import os
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN")

YOUR_MESSAGE = """The fastest, the best, the Captain of Hamburg

https://t.me/highplugaus
https://t.me/highplugaus

✅ Click on links HERE 👇

https://t.me/highplugaus
https://t.me/highplugaus

✅ FOR ORDER HERE 👆"""

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(YOUR_MESSAGE)

if __name__ == '__main__':
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.run_polling()
