# This example requires the 'message_content' intent.
import os
import discord

bot_token = os.getenv("BOT_TOKEN")

class MyClient(discord.Client):
    async def on_ready(self):
        print(f'Logged on as {self.user}!',flush=True)

    async def on_message(self, message):
        print(f'Message from {message.author}: {message.content}',flush=True)

intents = discord.Intents.default()
intents.message_content = True

client = MyClient(intents=intents)
client.run(bot_token)
