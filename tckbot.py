import telebot
from telebot import types
import json
import os

# 🔑 Токен
bot = telebot.TeleBot("7860635210:AAHJTX-b5yBI_eNQumr6Xm73yhNcGksyhq8")

# 📌 Имя файла для хранения статистики
STATS_FILE = "stats.json"

# 📌 Загрузка статистики из файла
def load_stats():
    if os.path.exists(STATS_FILE):
        with open(STATS_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    else:
        return {"users": [], "active_users": []}

# 📌 Сохранение статистики в файл
def save_stats():
    with open(STATS_FILE, "w", encoding="utf-8") as f:
        json.dump(stats, f, ensure_ascii=False, indent=2)

# Загружаем статистику
stats = load_stats()

# 📌 Список областей Украины
regions = [
    "Вінницька", "Волинська", "Дніпропетровська", "Донецька", "Житомирська",
    "Закарпатська", "Запорізька", "Івано-Франківська", "Київська", "Кіровоградська",
    "Львівська", "Миколаївська", "Одеська", "Полтавська",
    "Рівненська", "Сумська", "Тернопільська", "Харківська", "Херсонська",
    "Хмельницька", "Черкаська", "Чернівецька", "Чернігівська", "м. Київ"
]

# 📌 Функция для меню областей
def regions_menu():
    markup = types.InlineKeyboardMarkup(row_width=2)
    buttons = [types.InlineKeyboardButton(region, callback_data=f"region_{region}") for region in regions]
    help_btn = types.InlineKeyboardButton("👨‍💻 Адміністратор", callback_data="help")
    markup.add(*buttons)
    markup.add(help_btn)
    return markup

# 📌 Функция для меню выбора после региона
def choice_menu(region):
    markup = types.InlineKeyboardMarkup(row_width=2)
    btn1 = types.InlineKeyboardButton("💶 20 USDT TRC20", callback_data=f"choice1_{region}")
    btn2 = types.InlineKeyboardButton("💳 850 грн на картку", callback_data=f"choice2_{region}")
    back = types.InlineKeyboardButton("⬅️ Назад", callback_data="back_to_regions")
    markup.add(btn1)
    markup.add(btn2)
    markup.add(back)
    return markup

# 📌 Команда /start
@bot.message_handler(commands=['start'])
def start(message):
    user_id = message.chat.id

    # Добавляем пользователя в список, если его ещё нет
    if user_id not in stats["users"]:
        stats["users"].append(user_id)
        save_stats()

    # Приветствие
    first_name = message.from_user.first_name or ""
    last_name = message.from_user.last_name or ""
    greeting = f"Вітаю, {first_name} {last_name}!\n\nЗазначений бот надає доступ до онлайн мапи постів ТЦК 👮🏻‍♂️"

    # Отправляем картинку
    photo = open("welcome.jpg", "rb")  # картинка должна быть рядом
    bot.send_photo(message.chat.id, photo, caption=greeting)

    # Отправляем меню
    bot.send_message(message.chat.id, "Для початку користування ботом, оберіть область зі списку 👇", reply_markup=regions_menu())

# 📌 Обработка кнопок
@bot.callback_query_handler(func=lambda call: True)
def callback(call):
    user_id = call.message.chat.id

    # Добавляем в активных
    if user_id not in stats["active_users"]:
        stats["active_users"].append(user_id)
        save_stats()

    if call.data.startswith("region_"):
        region = call.data.replace("region_", "")
        bot.answer_callback_query(call.id)
        bot.send_message(call.message.chat.id, f"Ви обрали {region}\n\nКвитанцію по оплаті надійшліть адміністратору 👨‍💻", reply_markup=choice_menu(region))

    elif call.data == "back_to_regions":
        bot.answer_callback_query(call.id)
        bot.send_message(call.message.chat.id, "⬅️ Повертаю до списку областей:", reply_markup=regions_menu())

    elif call.data.startswith("choice1_"):
        region = call.data.replace("choice1_", "")
        bot.answer_callback_query(call.id)
        bot.send_message(call.message.chat.id, f"TYzaYELGREb7LvKqAdvksqXPDqB6fEgn4B")

    elif call.data.startswith("choice2_"):
        region = call.data.replace("choice2_", "")
        bot.answer_callback_query(call.id)
        bot.send_message(call.message.chat.id, f"Карка банку\n4323347365619706\nДорожко Євгеній Олександрович")

    elif call.data == "help":
        bot.answer_callback_query(call.id)
        bot.send_message(call.message.chat.id, "Адміністратор боту - @the_modfather")

# 📌 Команда /stats для админа
@bot.message_handler(commands=['stats'])
def stats_cmd(message):
    bot.send_message(
        message.chat.id,
        f"📊 Статистика:\n"
        f"Унікальних користувачів: {len(stats['users'])}\n"
        f"Активних користувачів: {len(stats['active_users'])}"
    )

bot.polling(none_stop=True)