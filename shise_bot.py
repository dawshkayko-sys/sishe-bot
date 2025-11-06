import telebot
from telebot import types

# 🧩 توکن رباتت
TOKEN = "8500119576:AAHxUZo2xVQJkHEusFuZQ2kIgfSfM2xWV04"
bot = telebot.TeleBot(TOKEN)

# 💰 قیمت‌های آزمایشی
prices = {
    "شیشه 10 میل": 1_000_000,
    "شیشه 8 میل": 800_000,
    "شیشه 6 میل": 500_000
}

# 🧮 منوی اصلی
def main_menu():
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.row("🛒 خرید", "ℹ️ درباره ما", "📞 ارتباط با ما")
    return markup

# 🟢 /start
@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(
        message.chat.id,
        "سلام 👋\nبه ربات محاسبه و خرید شیشه خوش اومدی!",
        reply_markup=main_menu()
    )

# ℹ️ درباره ما
@bot.message_handler(func=lambda msg: msg.text == "ℹ️ درباره ما")
def about(message):
    text = (
        "🔷 درباره ما:\n"
        "ما یک مجموعه تخصصی در فروش و نصب انواع شیشه‌های ساختمانی هستیم.\n"
        "کیفیت بالا و قیمت مناسب، هدف ماست 💎"
    )
    bot.send_message(message.chat.id, text)

# 📞 ارتباط با ما
@bot.message_handler(func=lambda msg: msg.text == "📞 ارتباط با ما")
def contact(message):
    text = (
        "📞 09197612284 شماره تماس: \n"
        "📧 ایمیل: dawshkayko@gmail.com\n"
        "📱 آیدی تلگرام: @fia_amirali\n"
        "📸 اینستاگرام: @fia_amirali"
    )
    bot.send_message(message.chat.id, text)

# 🛒 خرید
@bot.message_handler(func=lambda msg: msg.text == "🛒 خرید")
def buy(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.row("شیشه 10 میل", "شیشه 8 میل", "شیشه 6 میل")
    markup.row("🔙 بازگشت")
    bot.send_message(message.chat.id, "نوع شیشه را انتخاب کنید:", reply_markup=markup)

# انتخاب نوع شیشه
@bot.message_handler(func=lambda msg: msg.text in prices.keys())
def get_area(message):
    glass_type = message.text
    bot.send_message(message.chat.id, f"نوع انتخابی: {glass_type}\nحالا متراژ رو وارد کن (مثلاً 2.5)")
    bot.register_next_step_handler(message, lambda m: ask_name(m, glass_type))

# گرفتن نام
def ask_name(message, glass_type):
    try:
        area = float(message.text)
        message.chat.area = area  # ذخیره متراژ در خود چت
        message.chat.glass_type = glass_type
        bot.send_message(message.chat.id, "✅ متراژ ثبت شد.\nحالا لطفاً نام خودت رو بنویس:")
        bot.register_next_step_handler(message, ask_phone, glass_type, area)
    except ValueError:
        bot.send_message(message.chat.id, "❌ لطفاً عدد درست بنویس (مثلاً 3 یا 2.5).")

# گرفتن شماره تماس
def ask_phone(message, glass_type, area):
    name = message.text
    bot.send_message(message.chat.id, "📱 لطفاً شماره تماس خود را وارد کنید:")
    bot.register_next_step_handler(message, lambda m: finish_order(m, name, glass_type, area))

# ذخیره نهایی سفارش
def finish_order(message, name, glass_type, area):
    phone = message.text
    total = prices[glass_type] * area

    # ذخیره در فایل
    with open("orders.txt", "a", encoding="utf-8") as f:
        f.write(f"👤 نام: {name}\n📞 شماره: {phone}\n🪟 نوع شیشه: {glass_type}\n📏 متراژ: {area}\n💰 قیمت کل: {int(total):,} تومان\n-----------------------\n")

    bot.send_message(
        message.chat.id,
        f"✅ سفارش ثبت شد!\n\n"
        f"👤 نام: {name}\n"
        f"📞 شماره: {phone}\n"
        f"🪟 نوع شیشه: {glass_type}\n"
        f"📏 متراژ: {area}\n"
        f"💰 قیمت کل: {int(total):,} تومان\n\n"
        "با تشکر از خرید شما 🙏",
        reply_markup=main_menu()
    )

# 🔙 بازگشت
@bot.message_handler(func=lambda msg: msg.text == "🔙 بازگشت")
def go_back(message):
    bot.send_message(message.chat.id, "بازگشتی به منوی اصلی 🔙", reply_markup=main_menu())

# 🚀 اجرای ربات
bot.polling()


