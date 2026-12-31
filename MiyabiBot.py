import os
from dotenv import load_dotenv, find_dotenv
import discord
from discord.ext import commands
from discord import app_commands
import mysql.connector
import random
load_dotenv(find_dotenv())

db = mysql.connector.connect(
    host = 'localhost',
    user = os.getenv('DATABASE_USER'),
    password = os.getenv('DATABASE_PASSWORD'),
    database = 'miyabiart',
)
mycursor = db.cursor()
token = os.getenv('MIYABIBOT_TOKEN') #token you get from the bot tab in the discord dev portal
intents = discord.Intents.default()
intents.message_content = True

class Client(commands.Bot):
    async def on_ready(self):
        print("Hoshimi Miyabi, reporting for duty")

        try: 
            synced = await self.tree.sync()
            print(f"Tailless has been unsheathed {len(synced)} times")

        except Exception as e:
            print(f"the sword broke: ", e)

    async def on_message(self, message):
            if message.author == self.user:
                return
            
            if message.content.startswith("hello"):
                await message.channel.send(f"melon")

client = Client(command_prefix='!', intents=intents)

def SlashCommandAllowedEverywhere(name, description):
    def wrapper(func) :
        func = app_commands.allowed_installs(guilds=True, users=True)(func)
        func2 = app_commands.allowed_contexts(guilds=True, dms=True, private_channels=True)(func)
        return client.tree.command(name=name, description=description)(func2)
    return wrapper

def BasicCommand(name, description, reply):
    @SlashCommandAllowedEverywhere(name, description)
    async def ears(interaction: discord.Interaction):
        await interaction.response.send_message(reply)

def EmbedCommand(name, description, title, embedUrl, embedDescription, embedColor, thumbnailUrl):
    @SlashCommandAllowedEverywhere(name, description)
    async def carrd(interaction: discord.Interaction):
        embed = discord.Embed(title=title, url=embedUrl, description=embedDescription, color=embedColor)
        embed.set_thumbnail(url=thumbnailUrl)
        await interaction.response.send_message(embed=embed)

Basic_Commands = [
    ("ears", "Miyabi ears", "I'm all ears"), #1
    ("no", "miyabi no", "https://klipy.com/gifs/miyabi-hoshimi-miyabi"), #2
    ("run", "miyabi melon", "https://klipy.com/gifs/miyabi-zzz-10"), #3
    ("sword", "tailless", "https://klipy.com/gifs/miyabi-hoshimi-miyabi-3"), #4
    ("pat", "miyabi pat", "https://klipy.com/gifs/zenless-zone-zero-miyabi-7"), #5
    ("concert", "miyabi concert", "https://klipy.com/gifs/zenless-zone-zero-miyabi-9") #6
]
for name, description, reply in Basic_Commands:
    BasicCommand(name, description, reply)

YuCarrd = {
    'name': "carrd",
    'description': "embeds yu's cardd",
    'title': "Yu's carrd",
    'embedUrl': "https://archpriestyu.carrd.co",
    'embedDescription': "I have the very boring job of linking my creator's carrd (-_-)",
    'embedColor': discord.Colour.light_theme(),
    'thumbnailUrl': "https://cdn.discordapp.com/attachments/1519574395000061982/1543208730810908702/IMG_9874.png?ex=6a9408a0&is=6a92b720&hm=349d2ad7adda723a798e386785eb93ee098981dd82228b75311f6f0aadc846ed"
}
EmbedCommands = [YuCarrd]
for dictionary in EmbedCommands:
    EmbedCommand(**dictionary)

@SlashCommandAllowedEverywhere("echo","Miyabi says")
async def echo(interaction: discord.Interaction, echo:str):
    await interaction.response.send_message(echo)

@SlashCommandAllowedEverywhere("art", "Sends a random Miyabi image" )
async def art(interaction: discord.Interaction):
    x  = random.randint(1, 1000)
    mycursor.execute('SELECT BooruLink FROM Arts WHERE N = %s', (x,)) 
    BooruLink = mycursor.fetchone()[0]
    mycursor.execute('SELECT SrcLink FROM Arts WHERE N = %s', (x,))
    SrcLink = mycursor.fetchone()[0]
    if SrcLink == None:
        SrcLink = 'Unknown'
    await interaction.response.send_message(f'Link: {BooruLink} \n' f'Source: <{SrcLink}> \n')

client.run(token) 