import json
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes

# Load your JSON data (same folder)
with open("disk1.json", "r", encoding="utf-8", errors="ignore") as f:

    data = json.load(f)

# Create dictionary {mobile: user}
user_data = {str(u["mobile"]): u for u in data if "mobile" in u}

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("📱 Send a phone number to search details.")

async def search_by_number(update: Update, context: ContextTypes.DEFAULT_TYPE):
    number = update.message.text.strip()
    user = user_data.get(number)

    if user:
        msg = (
            f"👤 *Name:* {user.get('name', 'N/A')}\n"
            f"👨‍👦 *Father's Name:* {user.get('fname', 'N/A')}\n"
            f"🏠 *Address:* {user.get('address', 'N/A')}\n"
            f"📞 *Mobile:* {user.get('mobile', 'N/A')}\n"
            f"🌐 *Circle:* {user.get('circle', 'N/A')}\n"
            f"🆔 *ID:* {user.get('id', 'N/A')}"
        )
    else:
        msg = "❌ No record found for that phone number."
    await update.message.reply_text(msg, parse_mode="Markdown")

BOT_TOKEN = "8363723333:AAEF1IAVlL5RT7G_BSJeBoDl7ZhAKR5VyUE"

app = ApplicationBuilder().token(BOT_TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, search_by_number))

print("✅ Bot is running...")
app.run_polling()


