import os
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

# Read Token from Railway environment variables
TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN")

# Your specified message content
YOUR_MESSAGE = """The fastest, the best, the Captain of Hamburg

✅ Click on links HERE 👇


✅ FOR ORDER HERE 👆"""

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    # When user sends /start, reply with the specified message
    await update.message.reply_text(YOUR_MESSAGE)

if __name__ == '__main__':
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.run_polling()
