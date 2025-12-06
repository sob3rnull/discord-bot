import discord
from discord import app_commands
from discord.ext import commands
import os
from dotenv import load_dotenv
import random

# Load environment variables from .env file
load_dotenv()

TOKEN = os.getenv('DISCORD_TOKEN')
GUILD_ID = os.getenv('GUILD_ID')

# Verify token is loaded
if not TOKEN:
    raise ValueError("DISCORD_TOKEN not found in .env file!")

if not GUILD_ID:
    raise ValueError("GUILD_ID not found in .env file!")

try:
    GUILD_ID = int(GUILD_ID)
except ValueError:
    raise ValueError("GUILD_ID must be a valid integer!")

# Set up intents
intents = discord.Intents.default()
intents.message_content = True

# Create bot instance
bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"✅ Bot is online as {bot.user}")
    print(f"📡 Syncing commands for guild: {GUILD_ID}")
    try:
        synced = await bot.tree.sync()
        print(f"✅ Synced {len(synced)} command(s).")
    except Exception as e:
        print(f"❌ Failed to sync commands: {e}")

@bot.tree.command(name="ping", description="Replies with Pong!")
async def ping(interaction: discord.Interaction):
    """Responds with Pong and latency"""
    await interaction.response.send_message(f"Pong! 🏓 ({bot.latency*1000:.0f}ms)")

@bot.tree.command(name="dice", description="Roll a dice")
@app_commands.describe(sides="Number of sides on the dice (default: 6)")
async def dice(interaction: discord.Interaction, sides: int = 6):
    """Roll a dice with specified number of sides"""
    if sides < 1:
        await interaction.response.send_message("❌ Dice must have at least 1 side!")
        return
    
    if sides > 1000:
        await interaction.response.send_message("❌ Dice can't have more than 1000 sides!")
        return
    
    result = random.randint(1, sides)
    await interaction.response.send_message(
        f"🎲 {interaction.user.mention} rolled a **{sides}-sided dice**\n"
        f"Result: **{result}**"
    )

@bot.tree.command(name="coinflip", description="Flip a coin")
async def coinflip(interaction: discord.Interaction):
    """Flip a coin (Heads or Tails)"""
    result = random.choice(["Heads", "Tails"])
    emoji = "🪙"
    
    await interaction.response.send_message(
        f"{emoji} {interaction.user.mention} flipped a coin\n"
        f"Result: **{result}**"
    )

@bot.tree.command(name="roulette", description="Spin a roulette wheel")
async def roulette(interaction: discord.Interaction):
    """Spin a roulette wheel (0-36)"""
    result = random.randint(0, 36)
    
    # Determine color
    if result == 0:
        color = "🟢 Green"
    elif result % 2 == 0:
        color = "⚫ Black"
    else:
        color = "🔴 Red"
    
    await interaction.response.send_message(
        f"🎡 {interaction.user.mention} spun the roulette wheel\n"
        f"Result: **{result}** - {color}"
    )

@bot.tree.command(name="roll", description="Roll multiple dice")
@app_commands.describe(
    dice_count="Number of dice to roll (default: 1)",
    sides="Number of sides per dice (default: 6)"
)
async def roll(interaction: discord.Interaction, dice_count: int = 1, sides: int = 6):
    """Roll multiple dice and get the sum"""
    if dice_count < 1 or dice_count > 100:
        await interaction.response.send_message("❌ You can only roll between 1 and 100 dice!")
        return
    
    if sides < 1 or sides > 1000:
        await interaction.response.send_message("❌ Dice must have between 1 and 1000 sides!")
        return
    
    rolls = [random.randint(1, sides) for _ in range(dice_count)]
    total = sum(rolls)
    
    # Format the rolls nicely
    rolls_str = ", ".join(map(str, rolls))
    if len(rolls_str) > 100:
        rolls_str = f"{rolls_str[:100]}..." 
    
    await interaction.response.send_message(
        f"🎲 {interaction.user.mention} rolled **{dice_count}d{sides}**\n"
        f"Rolls: {rolls_str}\n"
        f"Total: **{total}**"
    )

@bot.tree.command(name="hello", description="Greets the user")
async def hello(interaction: discord.Interaction):
    """Greets the user"""
    await interaction.response.send_message(f"Hello {interaction.user.mention}! 👋")

# Run the bot
if __name__ == "__main__":
    bot.run(TOKEN)