import os
import logging
from telegram import Update
from telegram.ext import ApplicationBuilder, ContextTypes, MessageHandler, filters

# Берем токен и ID из настроек Render
BOT_TOKEN = os.environ.get('BOT_TOKEN')
ADMIN_ID = os.environ.get('ADMIN_ID')

logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_text = update.message.text
    anonymous_message = f"🔔 Новое анонимное сообщение:\n\n{user_text}"
    
    try:
        await context.bot.send_message(chat_id=ADMIN_ID, text=anonymous_message)
        await update.message.reply_text(
            "✅ Спасибо! Ваше сообщение передано администрации столовой анонимно."
        )
    except Exception as e:
        print(f"Ошибка: {e}")
        await update.message.reply_text("Ошибка при отправке.")

if __name__ == '__main__':
    application = ApplicationBuilder().token(BOT_TOKEN).build()
    application.add_handler(MessageHandler(filters.TEXT & (~filters.COMMAND), handle_message))
    print("Бот запущен...")
    application.run_polling()
