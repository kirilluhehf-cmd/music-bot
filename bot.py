import logging
import re
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# ========== ТВОИ ДАННЫЕ ==========
TOKEN = '8296985979:AAE9Q_eFrmUNfGCdGNf6E0jhxQ80W16TG1c'
ADMIN_ID = 8199975393
# =================================

logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    if user.id == ADMIN_ID:
        await update.message.reply_text("👋 Ты админ. Отвечай на сообщения пользователей, чтобы отправить файл.")
        return
    await update.message.reply_text("🎵 Привет! Напиши название песни или фонограммы, я передам администратору.")

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    message = update.message

    if user.id == ADMIN_ID:
        if message.reply_to_message:
            reply_text = message.reply_to_message.text or message.reply_to_message.caption or ""
            match = re.search(r'ID: (\d+)', reply_text)
            if match:
                user_id = int(match.group(1))
                try:
                    if message.audio:
                        await context.bot.send_audio(chat_id=user_id, audio=message.audio.file_id, caption="🎵 Твой трек")
                        await message.reply_text("✅ Отправлено!")
                    elif message.voice:
                        await context.bot.send_voice(chat_id=user_id, voice=message.voice.file_id)
                        await message.reply_text("✅ Отправлено!")
                    elif message.document:
                        await context.bot.send_document(chat_id=user_id, document=message.document.file_id, caption="📁 Файл")
                        await message.reply_text("✅ Отправлено!")
                    elif message.photo:
                        await context.bot.send_photo(chat_id=user_id, photo=message.photo[-1].file_id, caption="🖼 Фото")
                        await message.reply_text("✅ Отправлено!")
                    elif message.text:
                        await context.bot.send_message(chat_id=user_id, text=message.text)
                        await message.reply_text("✅ Отправлено!")
                except Exception as e:
                    await message.reply_text(f"❌ Ошибка: {e}")
            else:
                await message.reply_text("❌ Нет ID. Ответь на сообщение с ID.")
        else:
            await message.reply_text("💡 Нажми 'Ответить' на сообщение пользователя.")
        return

    # Пользователь
    text = f"🎵 Запрос от {user.first_name} ID: {user.id}\n\n"
    if message.text:
        text += f"📝 {message.text}"
        await context.bot.send_message(chat_id=ADMIN_ID, text=text)
    elif message.audio:
        text += f"🎵 Аудио"
        await context.bot.send_message(chat_id=ADMIN_ID, text=text)
        await context.bot.send_audio(chat_id=ADMIN_ID, audio=message.audio.file_id)
    elif message.voice:
        text += f"🎤 Голосовое"
        await context.bot.send_message(chat_id=ADMIN_ID, text=text)
        await context.bot.send_voice(chat_id=ADMIN_ID, voice=message.voice.file_id)
    
    await message.reply_text("✅ Отправлено администратору. Ждите ответа.")

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.ALL, handle_message))
    print("✅ Бот запущен на сервере!")
    app.run_polling()

if __name__ == '__main__':
    main()w
