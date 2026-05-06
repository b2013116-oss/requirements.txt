import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes, CallbackQueryHandler

TOKEN = os.getenv("8699065356:AAETKnYjKTyZQ_jusZiZNzrn80ybOh-sfJ8
")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("🎬 1-qism", callback_data="1")],
        [InlineKeyboardButton("🎬 2-qism", callback_data="2")],
    ]

    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text("👇 Qismni tanlang:", reply_markup=reply_markup)

async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data == "1":
        await query.message.reply_video("VIDEO_FILE_ID_YOKI_LINK")
    elif query.data == "2":
        await query.message.reply_video("VIDEO_FILE_ID_YOKI_LINK")

app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CallbackQueryHandler(button))

app.run_polling()
