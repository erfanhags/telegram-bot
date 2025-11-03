from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

# --------------- تنظیم توکن بات ---------------
TOKEN = "8565175299:AAErBvfBtdg65Nvt1hWRk2rWnXyxR_3sVEc"

# --------------- دستورات بات ------------------
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("سلام 👋 من یه بات تلگرام ساده‌ام!")

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("دستور /start رو بزن تا باهات حرف بزنم.")

async def Parmida_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("افرین درست حدس زدی پارمیدا عاشق منه")

# --------------- تنظیم و اجرای برنامه ---------------
app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("help", help_command))
app.add_handler(CommandHandler("parmida", Parmida_command))


print("✅ Bot is running...")

app.run_polling()


