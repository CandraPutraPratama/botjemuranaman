from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes
import requests
import os

BOT_TOKEN = os.getenv("BOT_TOKEN")
WEATHER_KEY = os.getenv("WEATHER_KEY")

def get_weather():
    url = (
        "https://api.openweathermap.org/data/2.5/forecast"
        "?q=Jakarta&units=metric&appid=" + WEATHER_KEY
    )
    return requests.get(url).json()


async def jemur(update: Update, context: ContextTypes.DEFAULT_TYPE):
    data = get_weather()
    aman = []

    for item in data["list"][:8]:
        jam = item["dt_txt"][11:16]
        pop = item.get("pop", 0)

        if pop < 0.3:
            aman.append(jam)

    if aman:
        text = "☀️ Aman jemur jam:\n" + " – ".join(aman)
    else:
        text = "🌧️ Hari ini rawan hujan, jangan jemur dulu 😭"

    await update.message.reply_text(text)


def main():
    app = ApplicationBuilder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("jemur", jemur))
    print("🤖 Bot jalan brok...")
    app.run_polling()


if __name__ == "__main__":
    main()
