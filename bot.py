import telebot
from telebot import types

with open("token.txt", encoding="utf-8") as f:
    TOKEN = f.read().strip()

bot = telebot.TeleBot(TOKEN)

# клавиатура с кнопками
def main_menu():
    keyboard = types.ReplyKeyboardMarkup(resize_keyboard=True)
    keyboard.row("👋 Привет", "ℹ️ О боте")
    keyboard.row("❓ Помощь")
    return keyboard

@bot.message_handler(commands=["start"])
def start(message):
    bot.send_message(message.chat.id, "Привет! Выбери кнопку 👇", reply_markup=main_menu())

@bot.message_handler(commands=["help"])
def help_command(message):
    bot.send_message(message.chat.id, "/start - меню\n/help - помощь")

@bot.message_handler(content_types=["text"])
def text(message):
    if message.text == "👋 Привет":
        answer = "Привет, " + message.from_user.first_name + "!"
    elif message.text == "ℹ️ О боте":
        answer = "Это мой первый бот на Python."
    elif message.text == "❓ Помощь":
        answer = "Нажимай кнопки или напиши /start"
    else:
        answer = "Ты написал: " + message.text
    bot.send_message(message.chat.id, answer)

print("Бот запущен")
bot.infinity_polling()