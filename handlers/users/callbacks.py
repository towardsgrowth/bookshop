from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

def book_menu():
    markup = InlineKeyboardMarkup()
    btn1 = InlineKeyboardButton("Kitoblar", callback_data="Kitoblar")
    btn2 = InlineKeyboardButton("Biz bilan bog'laning", callback_data="Biz bilan bog'laning")
    markup.add(btn1, btn2)
    return markup
