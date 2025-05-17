import os
import discord

intents = discord.Intents.default()
client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print('We have logged in as {0.user}'.format(client))

@client.event
async def on_message(message):
    if message.author == client.user:
        return

    if message.content.startswith('$hello'):
        await message.channel.send('Hello!')

def main():
    try:
        client.run(os.getenv('TOKEN'))
    except Exception as err:
        print("Error: Make sure you have set the TOKEN in the Secrets tab")
        raise err

if __name__ == '__main__':
    main()