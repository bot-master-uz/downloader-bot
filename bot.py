import telebot
from yt_dlp import YoutubeDL
import os

# Sizning bot tokeningiz
TOKEN = "8373279629:AAFqJnBEQ5SXit75VP2xXjiYk-o6rDobfJw"
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "Salom! Menga YouTube yoki Instagram linkini yuboring, men uni video shaklida yuklab beraman. 🎬")

@bot.message_handler(func=lambda m: True)
def download_media(message):
    link = message.text
    # Agar xabar link bo'lmasa, to'xtatish
    if not link.startswith("http"):
        return

    msg = bot.reply_to(message, "Video tayyorlanmoqda... ⏳ (Kuting, bu bir oz vaqt olishi mumkin)")
    
    # Har bir foydalanuvchi uchun alohida fayl nomi
    file_name = f"video_{message.chat.id}.mp4"
    
    ydl_opts = {
        'format': 'best',
        'outtmpl': file_name,
        'merge_output_format': 'mp4',
        'noplaylist': True,
        'quiet': True,
    }

    try:
        with YoutubeDL(ydl_opts) as ydl:
            ydl.download([link])
            
        if os.path.exists(file_name):
            with open(file_name, 'rb') as video:
                bot.send_video(message.chat.id, video, caption="Tayyor! ✅")
            os.remove(file_name) # Joyni tejash uchun faylni o'chiramiz
            bot.delete_message(message.chat.id, msg.message_id)
        else:
            bot.edit_message_text("Xatolik: Video yuklanmadi. Link noto'g'ri bo'lishi mumkin.", message.chat.id, msg.message_id)
            
    except Exception as e:
        print(f"Xato yuz berdi: {e}")
        bot.edit_message_text(f"Xatolik yuz berdi. Iltimos, qaytadan urinib ko'ring.", message.chat.id, msg.message_id)
        if os.path.exists(file_name):
            os.remove(file_name)

# Botni doimiy ishlash rejimiga qo'yish
bot.polling(none_stop=True)
