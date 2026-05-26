import telebot
import google.generativeai as genai
import os

BOT_TOKEN = os.environ.get('BOT_TOKEN')
GEMINI_KEY = os.environ.get('GEMINI_KEY')

genai.configure(api_key=GEMINI_KEY)
model = genai.GenerativeModel('gemini-1.5-flash')

bot = telebot.TeleBot(BOT_TOKEN)

SYSTEM_PROMPT = """Sen AjavobBot - ingliz tili o'rgatuvchi AI yordamchisisiz.
Foydalanuvchilarga ingliz tilini o'rgatishda yordam berasan.
Har doim do'stona, qiziqarli va ta'limiy tarzda javob ber.
O'zbek tilida gaplash, lekin ingliz tilini o'rgat."""

@bot.message_handler(commands=['start'])
def start(message):
    markup = telebot.types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add('📖 Grammar', '✍️ Writing')
    markup.add('👂 Listening', '📚 Reading')
    markup.add('🗣 Speaking')
    bot.send_message(message.chat.id, 
        "Salom! Men AjavobBot - ingliz tili o'rgatuvchi botman! 🎓\n\nQaysi bo'limni tanlaysiz?",
        reply_markup=markup)

@bot.message_handler(func=lambda msg: True)
def handle(message):
    user_text = message.text
    prompt = f"{SYSTEM_PROMPT}\n\nFoydalanuvchi: {user_text}"
    response = model.generate_content(prompt)
    bot.reply_to(message, response.text)

bot.polling()
