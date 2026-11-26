import telebot
from telebot import types

TOKEN = '8616321451:AAFxodmKK45fmnMFDnzF8eX6u4IQajAqL_U'
bot = telebot.TeleBot(TOKEN)

ADMIN_ID = 8994978470

@bot.message_handler(commands=['start'])
def start(message):
    global ADMIN_ID
    if ADMIN_ID is None:
        ADMIN_ID = message.chat.id

    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn1 = types.KeyboardButton("💈 Услуги и цены")
    btn2 = types.KeyboardButton("📝 Оставить заявку")
    btn3 = types.KeyboardButton("📍 Контакты и адрес")
    markup.add(btn1, btn2)
    markup.add(btn3)

    bot.send_message(
        message.chat.id,
        f"Привет, {message.from_user.first_name}! 👋\n\nЯ бот-помощник для быстрой записи. Выбери нужный раздел в меню ниже:",
        reply_markup=markup
    )

@bot.message_handler(content_types=['text'])
def handle_text(message):
    if message.text == "💈 Услуги и цены":
        text = (
            "🔥 **Наш прайс-лист:**\n\n"
            "• Мужская стрижка — **1 800 ₽**\n"
            "• Моделирование бороды — **1 400 ₽**\n"
            "• Комбо (Стрижка + Борода) — **2 800 ₽**\n\n"
            "Нажми «📝 Оставить заявку», чтобы забронировать время!"
        )
        bot.send_message(message.chat.id, text, parse_mode="Markdown")

    elif message.text == "📍 Контакты и адрес":
        text = (
            "📍 **Адрес:** Москва, проспект Вернадского, 45\n"
            "⏰ **График:** Ежедневно с 10:00 до 22:00\n"
            "📞 **Телефон:** +7 (999) 123-45-67"
        )
        bot.send_message(message.chat.id, text, parse_mode="Markdown")

    elif message.text == "📝 Оставить заявку":
        msg = bot.send_message(message.chat.id, "Напишите ваше **имя и номер телефона** (или удобное время) одним сообщением:")
        bot.register_next_step_handler(msg, process_order)

def process_order(message):
    client_info = message.text
    username = f"@{message.from_user.username}" if message.from_user.username else "без юзернейма"

    bot.send_message(message.chat.id, "✅ **Заявка принята!** Менеджер свяжется с вами в течение 5 минут.", parse_mode="Markdown")

    if ADMIN_ID:
        admin_text = (
            "🔔 **НОВАЯ ЗАЯВКА С БОТА!**\n\n"
            f"👤 Клиент: {message.from_user.first_name} ({username})\n"
            f"📄 Данные: {client_info}"
        )
        bot.send_message(ADMIN_ID, admin_text, parse_mode="Markdown")

print("Бот запущен и готов к работе...")
bot.polling(none_stop=True)