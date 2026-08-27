import os
import discord
from deep_translator import GoogleTranslator

TOKEN = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.default()
intents.message_content = True

client = discord.Client(intents=intents)

# ID du salon dans lequel la traduction automatique sera active
TRANSLATION_CHANNEL_ID = int(os.getenv("TRANSLATION_CHANNEL_ID", "0"))

# Langue vers laquelle traduire
TARGET_LANGUAGE = os.getenv("TARGET_LANGUAGE", "en")


@client.event
async def on_ready():
    print(f"🤖 Bot connecté : {client.user}")


@client.event
async def on_message(message):

    # Ignore les messages du bot
    if message.author.bot:
        return

    # Ignore les autres salons
    if message.channel.id != TRANSLATION_CHANNEL_ID:
        return

    if not message.content.strip():
        return

    try:

        traduction = GoogleTranslator(
            source="auto",
            target=TARGET_LANGUAGE
        ).translate(message.content)

        await message.channel.send(
            f"🌍 **Traduction :** {traduction}"
        )

    except Exception as erreur:

        print(f"Erreur traduction : {erreur}")


client.run(TOKEN)
