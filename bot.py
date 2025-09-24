import discord
from discord.ext import commands

# Intents necesarios para detectar miembros
intents = discord.Intents.default()
intents.members = True
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    print(f'✅We have logged in as {bot.user}')

@bot.command()
async def hello(ctx):
    await ctx.send(f'Hola, soy un bot {bot.user}!')

@bot.command()
async def heh(ctx, count_heh = 5):
    await ctx.send("he" * count_heh)

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"Bot conectado como {bot.user}")

@bot.event
async def on_member_join(member):
    # Buscar canal llamado "bienvenida"
    channel = discord.utils.get(member.guild.text_channels, name="bienvenida")
    if channel:
        await channel.send(f"🎉 Bienvenido/a {member.mention} al servidor **{member.guild.name}**!🚀 ")

bot.run("Token :)")
