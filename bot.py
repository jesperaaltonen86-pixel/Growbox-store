import discord
from discord.ext import commands
import os

TOKEN = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.default()
bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"Growbox Store online: {bot.user}")

@bot.tree.command(name="store", description="Open Growbox Auto Store")
async def store(interaction: discord.Interaction):

    embed = discord.Embed(
        title="💎 GROWBOX AUTO STORE",
        description="Welcome to our store!\nChoose an option below.",
        color=0x008cff
    )

    view = discord.ui.View()

    view.add_item(discord.ui.Button(
        label="Top Up Balance",
        style=discord.ButtonStyle.primary,
        custom_id="topup"
    ))

    view.add_item(discord.ui.Button(
        label="Check Balance",
        style=discord.ButtonStyle.success,
        custom_id="balance"
    ))

    await interaction.response.send_message(
        embed=embed,
        view=view
    )

bot.run(TOKEN)
