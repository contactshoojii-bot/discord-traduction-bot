import os
import threading
import discord
from deep_translator import GoogleTranslator
from langdetect import detect, LangDetectException
from flask import Flask

TOKEN = os.environ.get("DISCORD_BOT_TOKEN", "COLLE_TON_TOKEN_ICI")
TRANSLATE_CHANNEL_IDS = []
TARGET_LANG = "fr"
FALLBACK_LANG = "en"

app = Flask(__name__)

@app.route("/")
def home():
    return "Bot de traduction en ligne !"

def run_web():
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)

intents = discord.Intents.default()
intents.message_content = True
client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print(f"Connecté en tant que {client.user}")

@client.event
async def on_message(message: discord.Message):
    if message.author == client.user or message.author.bot:
        return
    if not message.content.strip():
        return
    if TRANSLATE_CHANNEL_IDS and message.channel.id not in TRANSLATE_CHANNEL_IDS:
        return

    text = message.content
    try:
        detected = detect(text)
    except LangDetectException:
        return

    target = FALLBACK_LANG if detected == TARGET_LANG else TARGET_LANG
    if detected == target:
        return

    try:
        translated = GoogleTranslator(source="auto", target=target).translate(text)
    except Exception as e:
        print(f"Erreur de traduction: {e}")
        return

    if not translated or translated.strip().lower() == text.strip().lower():
        return

    flag = "🇫🇷" if target == "fr" else "🇬🇧"
    await message.reply(f"{flag} {translated}", mention_author=False)

if __name__ == "__main__":
    web_thread = threading.Thread(target=run_web)
    web_thread.daemon = True
    web_thread.start()
    client.run(TOKEN)
