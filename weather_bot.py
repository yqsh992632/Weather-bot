import os
import urllib.request
import json
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

BOT_TOKEN = os.environ.get("BOT_TOKEN")
WEATHER_API = os.environ.get("WEATHER_API")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🌤️ Weather Bot mein swagat hai!\n\n"
        "Shehar ka naam likho — mausam bataunga!\n\n"
        "✅ Example: Delhi\n"
        "✅ Example: Mumbai"
    )

async def weather(update: Update, context: ContextTypes.DEFAULT_TYPE):
    city = update.message.text.strip()
    try:
        url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={WEATHER_API}&units=metric"
        with urllib.request.urlopen(url) as r:
            data = json.loads(r.read())
        temp = data['main']['temp']
        feels = data['main']['feels_like']
        humidity = data['main']['humidity']
        desc = data['weather'][0]['description']
        wind = data['wind']['speed']
        msg = (
            f"🌍 {city.upper()} का मौसम\n"
            f"{'='*20}\n"
            f"🌡️ तापमान: {temp}°C\n"
            f"🤔 महसूस: {feels}°C\n"
            f"💧 नमी: {humidity}%\n"
            f"🌬️ हवा: {wind} km/h\n"
            f"☁️ स्थिति: {desc}\n"
            f"{'='*20}"
        )
        await update.message.reply_text(msg)
    except:
        await update.message.reply_text(
            f"❌ '{city}' नहीं मिला!\n"
            "सही शहर का नाम लिखो"
        )

def main():
    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, weather))
    print("🌤️ Weather Bot chalu hai!")
    app.run_polling(drop_pending_updates=True)

if __name__ == "__main__":
    main()
