import discord
import requests

TOKEN = "YOUR_DISCORD_BOT_TOKEN"
SCRIPT_URL = "YOUR_APPS_SCRIPT_URL"

intents = discord.Intents.default()
intents.message_content = True

client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print(f"Logged in as {client.user}")

@client.event
async def on_message(message):
    if message.author.bot:
        return

    if message.content.startswith("!"):
        try:
            res = requests.post(SCRIPT_URL, json={
                "content": message.content,
                "author": str(message.author)
            })

            reply = res.json().get("reply", "No response.")
            await message.channel.send(reply)

        except Exception as e:
            await message.channel.send("Error contacting sheet.")

client.run(TOKEN)
