# This example requires the 'message_content' intent.
import os
import discord
import images
bot_token = os.getenv("BOT_TOKEN")
intents = discord.Intents.default()
intents.message_content = True

client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print(f'Logged in as {client.user}',flush=True)

@client.event
async def on_message(message):
    if message.author == client.user:
        return
    if message.content.startswith('$Привет'):
        await message.channel.send(f'Привет {message.author.global_name}!')
    elif message.content.startswith("$Uma"):
        await message.channel.send(images.randuma())

client.run(bot_token)
