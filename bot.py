import telebot
import psutil
import os

TOKEN = os.getenv('BOT_TOKEN')
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start', 'stats'])
def send_stats(message):
    cpu = psutil.cpu_percent(interval=1)
    mem = psutil.virtual_memory()
    disk = psutil.disk_usage('/host_root')

    text = (f"📊 **Состояние сервера:**\n\n"
            f"🖥 **CPU:** {cpu}%\n"
            f"💾 **RAM:** {mem.percent}% ({mem.used // (1024**2)} MB / {mem.total // (1024**2)} MB)\n"
            f"💽 **Disk:** {disk.percent}% ({disk.free // (1024**3)} GB свободно)")
    
    bot.send_message(message.chat.id, text, parse_mode='Markdown')

bot.polling(none_stop=True)
