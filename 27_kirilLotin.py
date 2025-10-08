from transliterate import to_cyrillic,to_latin
import telebot

TOKEN = '7917548113:AAHT7poNnfF3Qg2UGmjpN55xvTtjfhnNOy4'
bot = telebot.TeleBot(TOKEN, parse_mode=None)

@bot.message_handler(commands=['start'])
def send_welcome(message):
    answer = "Assalomu alaykum, Xush kelisiz!"
    answer += "\nMatn kiriting va sizga Lotin yoki Kiril alifbosiga o`girib beramiz!:"
    bot.reply_to(message, answer)

@bot.message_handler(func=lambda m: True)
def echo_all(message):
    msg = message.text
    answer = lambda msg: to_cyrillic(msg) if msg.isascii() else to_latin(msg)
    #   if msg.isascii():
    #        answer = to_cyrillic(msg)
    #   else:
    #        answer = to_latin(msg)
    bot.reply_to(message, answer(msg))
		
bot.polling()
#print(to_cyrillic('dastur'))
# matn = input("Matn kiritng:")
# if matn.isascii():
#     print(to_cyrillic(matn))
# else:
#     print(to_latin(matn))