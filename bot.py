import telebot

# Замените 'YOUR_TOKEN' на токен вашего бота от @BotFather
BOT_TOKEN = '8926703175:AAEq2D5qO5iO58fZzNwqBG_uZf8gZyNeyZU'

bot = telebot.TeleBot(BOT_TOKEN)

@bot.message_handler(commands=['start'])
def handle_start(message):
    bot.reply_to(message, "Привет")

if __name__ == '__main__':
    print("Бот запущен...")
    bot.infinity_polling()
