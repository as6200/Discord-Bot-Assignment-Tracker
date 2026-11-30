import os
from AssignmentTracker import AssignmentTracker, parse_date
from datetime import date, datetime, time
from zoneinfo import ZoneInfo
import discord
from discord import app_commands
from discord.ext import commands, tasks
from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")
CHANNEL_ID = os.getenv("CHANNEL_ID")

TIMEZONE = ZoneInfo("America/Indiana/Indianapolis")
PING_TIME = time(hour=8, minute=0, tzinfo=TIMEZONE)

intents = discord.Intents.default()
intents.message_content = True

class Bot(commands.Bot):
    def __init__(self):
        super().__init__(command_prefix="!", intents=intents)

    async def setup_hook(self):
        await self.tree.sync()
        print("Slash commands synced!")
        daily_ping.start()

    async def on_ready(self):
        print(f"Logged in as {self.user} (ID: {self.user.id})")

bot = Bot()
tracker = AssignmentTracker()

@tasks.loop(time=PING_TIME)
async def daily_ping():
    today = datetime.now(TIMEZONE).date()
    due_today = tracker.get_assignments_due_on(today)
    if not due_today:
        return

    channel = bot.get_channel(int(CHANNEL_ID))
    if channel is None:
        print("Could not find the channel. Check CHANNEL_ID in your .env file.")
        return

    lines = []
    for assignment in due_today:
        lines.append(f"- {assignment}")
    message = "Good morning! These assignments are due today:\n" + "\n".join(lines)
    await channel.send(message)

@daily_ping.before_loop
async def before_daily_ping():
    await bot.wait_until_ready()

@bot.tree.command(name="ping", description="Check the bot's latency")
async def ping(interaction: discord.Interaction):
    latency = round(bot.latency * 1000)
    await interaction.response.send_message(f"Pong! `{latency}ms`")

@bot.tree.command(name="add", description="Add a new assignment (due date format: YYYY-MM-DD)")
async def add_assignment(interaction: discord.Interaction, assignment: str, due_date: str):
    try:
        due = parse_date(due_date)
    except ValueError as e:
        await interaction.response.send_message(str(e), ephemeral=True)
        return

    if due < date.today():
        await interaction.response.send_message("That date is in the past. Please enter today or a future date.", ephemeral=True)
        return

    if assignment in tracker.get_assignments():
        tracker.add_assignment(assignment, due)
        await interaction.response.send_message(f"Assignment updated: {assignment} (Due: {due})")
    else:
        tracker.add_assignment(assignment, due)
        await interaction.response.send_message(f"Assignment added: {assignment} (Due: {due})")

@bot.tree.command(name="list", description="List all assignments")
async def list_assignments(interaction: discord.Interaction):
    assignments = tracker.get_assignments()
    if not assignments:
        await interaction.response.send_message("No assignments found.")
    else:
        assignment_list = "\n".join([f"- {assignment} (Due: {due_date})" for assignment, due_date in assignments.items()])
        await interaction.response.send_message(f"Assignments:\n{assignment_list}")

@bot.tree.command(name="remove", description="Remove an assignment")
async def remove_assignment(interaction: discord.Interaction, assignment: str):
    if tracker.remove_assignment(assignment):
        await interaction.response.send_message(f"Assignment removed: {assignment}")
    else:
        await interaction.response.send_message(f"No assignment named '{assignment}' found.", ephemeral=True)

@bot.event
async def on_message(message: discord.Message):
    if message.author == bot.user:
        return

    await bot.process_commands(message)

if __name__ == "__main__":
    if not TOKEN:
        raise ValueError("No DISCORD_TOKEN found in .env file.")
    if not CHANNEL_ID:
        raise ValueError("No CHANNEL_ID found in .env file.")
    bot.run(TOKEN)