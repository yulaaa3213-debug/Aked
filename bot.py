import os
import discord
from discord.ext import commands

intents = discord.Intents.all()
bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"البوت متصل وجاهز باسم: {bot.user}")

@bot.command()
async def ping(ctx):
    await ctx.send(f"البوت شغال! السرعة: {round(bot.latency * 1000)}ms")

bot.run(os.environ["TOKEN"])
