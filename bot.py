import logging
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes

BOT_TOKEN = "8573674232:AAEjaJS4ril5eBSaYpmdCxkzOMP1p4jc2DY"
OWNER_CHAT_ID = 7268452549

logging.basicConfig(format="%(asctime)s - %(name)s - %(levelname)s - %(message)s", level=logging.INFO)

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    message = update.message
    name = user.full_name or "بدون اسم"
    username = f"@{user.username}" if user.username else "بدون يوزر"
    profile_link = f"https://t.me/{user.username}" if user.username else f"tg://user?id={user.id}"
    header = (f"📩 رسالة جديدة\n━━━━━━━━━━━━━━━━\n👤 الاسم: {name}\n🔖 اليوزر: {username}\n🔗 الرابط: {profile_link}\n━━━━━━━━━━━━━━━━\n💬 الرسالة:\n")
    try:
        await context.bot.send_message(chat_id=OWNER_CHAT_ID, text=header)
        await message.forward(chat_id=OWNER_CHAT_ID)
        await message.reply_text("✅ تم إرسال رسالتك بنجاح!")
    except Exception as e:
        logging.error(f"خطأ: {e}")
        await message.reply_text("❌ حدث خطأ، حاول مرة ثانية.")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("👋 أهلاً!\n\nأرسل رسالتك وسيتم إيصالها بشكل مجهول.\nيمكنك إرسال نص، صورة، فيديو، أو صوت.")

def main():
    from telegram.ext import CommandHandler
    app = ApplicationBuilder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.ALL & ~filters.COMMAND, handle_message))
    print("✅ البوت شغال...")
    app.run_polling()

if __name__ == "__main__":
    main()
