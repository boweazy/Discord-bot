
import os
import discord
import openai

intents = discord.Intents.default()
intents.message_content = True
client = discord.Client(intents=intents)

# Initialize OpenAI
openai.api_key = os.getenv('OPENAI_API_KEY')

@client.event 
async def on_ready():
    print('We have logged in as {0.user}'.format(client))

@client.event
async def on_message(message):
    if message.author == client.user:
        return

    if message.content.startswith('$hello'):
        await message.channel.send('Hello!')
    
    if message.content.startswith('$ask '):
        question = message.content[5:]  # Remove the '$ask ' prefix
        try:
            response = openai.ChatCompletion.create(
                model="gpt-3.5-turbo",
                messages=[{"role": "user", "content": question}]
            )
            answer = response.choices[0].message.content
            await message.channel.send(answer)
        except Exception as e:
            await message.channel.send("Sorry, I couldn't process that request.")

def main():
    try:
        client.run(os.getenv('TOKEN'))
    except Exception as err:
        print("Error: Make sure you have set the TOKEN in the Secrets tab")
        raise err

if __name__ == '__main__':
    main()
