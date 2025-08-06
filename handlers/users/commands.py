from telebot.types import Message
from loader import bot
from handlers.users.callbacks import book_menu

@bot.message_handler(commands=["start"])
def reaction_to_start(message: Message):
    chat_id = message.chat.id
    bot.send_message("Assalomu alaykum!", reply_markup=book_menu())