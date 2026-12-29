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


#1
@client.tree.command(name="art", description="Sends a random Miyabi image")
@app_commands.allowed_installs(guilds=True, users=True)
@app_commands.allowed_contexts(guilds=True, dms=True, private_channels=True)
async def ears(interaction: discord.Interaction):
    x  = random.randint(1, 1000)
    mycursor.execute('SELECT BooruLink FROM Arts WHERE N = %s', (x,)) 
    BooruLink = mycursor.fetchone()[0]
    mycursor.execute('SELECT SrcLink FROM Arts WHERE N = %s', (x,))
    SrcLink = mycursor.fetchone()[0]
    if SrcLink == None:
        SrcLink = 'Unknown'
    await interaction.response.send_message(f'Link: {BooruLink} \n' f'Source: <{SrcLink}> \n')

#2
@client.tree.command(name="ears", description="Miyabi ears")
@app_commands.allowed_installs(guilds=True, users=True)
@app_commands.allowed_contexts(guilds=True, dms=True, private_channels=True)
async def ears(interaction: discord.Interaction):
    await interaction.response.send_message("I'm all ears")

#3
@client.tree.command(name="echo", description="Miyabi says")
@app_commands.allowed_installs(guilds=True, users=True)
@app_commands.allowed_contexts(guilds=True, dms=True, private_channels=True)
async def echo(interaction: discord.Interaction, echo:str):
    await interaction.response.send_message(echo)

#4
@client.tree.command(name="carrd", description="embeds yu's cardd")
@app_commands.allowed_installs(guilds=True, users=True)
@app_commands.allowed_contexts(guilds=True, dms=True, private_channels=True)
async def carrd(interaction: discord.Interaction):
    embed = discord.Embed(title = "Yu's carrd", url="https://archpriestyu.carrd.co", description= "I have the very boring job of linking my creator's carrd (-_-)", color= discord.Colour.light_theme())
    embed.set_thumbnail(url="https://cdn.discordapp.com/attachments/1519574395000061982/1543208730810908702/IMG_9874.png?ex=6a9408a0&is=6a92b720&hm=349d2ad7adda723a798e386785eb93ee098981dd82228b75311f6f0aadc846ed")
    await interaction.response.send_message(embed = embed)

#5
@client.tree.command(name="no", description="miyabi no")
@app_commands.allowed_installs(guilds=True, users=True)
@app_commands.allowed_contexts(guilds=True, dms=True, private_channels=True)
async def no (interaction: discord.Interaction):
    await interaction.response.send_message("https://klipy.com/gifs/miyabi-hoshimi-miyabi")

#6
@client.tree.command(name="run", description="miyabi melon")
@app_commands.allowed_installs(guilds=True, users=True)
@app_commands.allowed_contexts(guilds=True, dms=True, private_channels=True)
async def run (interaction: discord.Interaction):
    await interaction.response.send_message("https://klipy.com/gifs/miyabi-zzz-10")

#7
@client.tree.command(name="sword", description="tailless")
@app_commands.allowed_installs(guilds=True, users=True)
@app_commands.allowed_contexts(guilds=True, dms=True, private_channels=True)
async def sword (interaction: discord.Interaction):
    await interaction.response.send_message("https://klipy.com/gifs/miyabi-hoshimi-miyabi-3")

#8
@client.tree.command(name="pat", description="miyabi pat")
@app_commands.allowed_installs(guilds=True, users=True)
@app_commands.allowed_contexts(guilds=True, dms=True, private_channels=True)
async def pat (interaction: discord.Interaction):
    await interaction.response.send_message("https://klipy.com/gifs/zenless-zone-zero-miyabi-7")

#9
@client.tree.command(name="concert", description="miyabi concert")
@app_commands.allowed_installs(guilds=True, users=True)
@app_commands.allowed_contexts(guilds=True, dms=True, private_channels=True)
async def concert (interaction: discord.Interaction):
    await interaction.response.send_message("https://klipy.com/gifs/zenless-zone-zero-miyabi-9")


client.run(token) 