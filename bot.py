import os
import telebot
import yfinance as yf

BOT_TOKEN = os.environ.get('BOT_TOKEN')
bot = telebot.TeleBot(BOT_TOKEN)

@bot.message_handler(commands=['start', 'hello'])

def send_welcome(message):
    bot.reply_to(message, "Hello! I'm your first Telegram bot, made with Python and the pyTelegramBotAPI library.")

@bot.message_handler(commands=['stock'])
def send_stock_price(message):
    try:
        command, symbol = message.text.split()
        stock = yf.Ticker(symbol)
        price = stock.info['regularMarketPrice']
        bot.reply_to(message, f"The current price of {symbol} is ${price}")
    except Exception as e:
        bot.reply_to(message, "Sorry, I couldn't retrieve the stock price. Please make sure to use the correct format: /stock SYMBOL")

bot.infinity_polling()