import os
import asyncio
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
import urllib.request
import json

BOT_TOKEN = os.environ.get("BOT_TOKEN")
WEATHER_API = os.environ.get("48b3db5470c12b716203caf1a1040da8")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🌤️ Weather Bot mein swagat hai!\n\n"
        "Kisi bhi shehar ka mausam jaanne ke liye\n"
        "sirf shehar ka naam likho!\n\n"
        "Example: Delhi\n"
        "Example: Mumbai\n"
        "Example: London"
    )

async def get_weather(update: Update, context: ContextTypes.DEFAULT_TYPE):
    city = update.message.text
    
    try:
        url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={WEATHER_API}&units=metric&lang=hi"
        
        with urllib.request.urlopen(url) as response:
            data = json.loads(response.read())
        
        temp = data['main']['temp']
        feels_like = data['main']['feels_like']
        humidity = data['main']['humidity']
        description = data['weather'][0]['description']
        wind = data['wind']['speed']
        
        message = (
            f"🌍 {city.upper()} का मौसम\n"
            f"{'='*25}\n"
            f"🌡️ तापमान: {temp}°C\n"
            f"🤔 महसूस होता है: {feels_like}°C\n"
            f"💧 नमी: {humidity}%\n"
            f"🌬️ हवा: {wind} km/h\n"
            f"☁️ स्थिति: {description}\n"
            f"{'='*25}\n"
            f"📍 सटीक जानकारी OpenWeather से"
        )
        
        await update.message.reply_text(message)
        
    except Exception as e:
        await update.message.reply_text(
            f"❌ '{city}' नहीं मिला!\n"
            "सही शहर का नाम लिखो\n"
            "Example: Delhi, Mumbai, Jaipur"
        )

def main():
    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, get_weather))
    print("Weather Bot chalu hai! 🌤️")
    app.run_polling()

if __name__ == "__main__":
    main()
