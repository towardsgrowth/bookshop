from loader import bot, db
from handlers import users

if __name__ == '__main__':
    db.create_table_users()
    bot.infinity_polling()