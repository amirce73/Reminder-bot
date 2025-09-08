import telebot
import schedule
import time
import threading

# 🔑 توکن رباتت
TOKEN = "8223657559:AAGra1X3hm8uSVzvNYVqZD2sdhfuZ-o30aQ"
CHAT_ID = 1205975771  # عددی که از @userinfobot گرفتی

bot = telebot.TeleBot(TOKEN)

# قوانین (یکبار تعریف می‌کنیم که هم در /rules استفاده بشه هم در یادآوری)
rules = [
    "1. kh mamnoo !",
    "2. dont wake up later than 8 ☆",
    "3. God ☆",
    "4. see the channel ☆",
    "5. do your WORK ☆"
]

# 📌 وقتی /start زده بشه
@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "سلام ✋ این ربات منه 😎\nهر روز قوانینم رو یادت میاره 📌\nبرای دیدن قوانین همین الان دستور /rules رو بزن.")

# 📌 وقتی /rules زده بشه
@bot.message_handler(commands=['rules'])
def send_rules(message):
    text = "\n".join(rules)
    bot.send_message(message.chat.id, f"📜 قوانین امروز:\n\n{text}")

# 📌 یادآوری خودکار (مثلاً ساعت ۸ صبح)
def send_reminder():
    text = "\n".join(rules)
    bot.send_message(CHAT_ID, f"⏰ یادآوری روزانه:\n\n{text}")

# تنظیم زمان‌بندی
schedule.every().day.at("08:00").do(send_reminder)

# اجرای زمان‌بندی در یک نخ جدا
def run_schedule():
    while True:
        schedule.run_pending()
        time.sleep(1)

threading.Thread(target=run_schedule, daemon=True).start()

# اجرای همیشگی برای شنیدن پیام‌ها
bot.infinity_polling()
