import os
from AssignmentTracker import AssignmentTracker
import discord
from discord import app_commands
from discord.ext import commands
from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.default()
intents.message_content = True

class Bot(commands.Bot):
    def __init__(self):
        super().__init__(command_prefix="!", intents=intents)

    async def setup_hook(self):
        await self.tree.sync()
        print("Slash commands synced!")

    async def on_ready(self):
        print(f"Logged in as {self.user} (ID: {self.user.id})")

bot = Bot()
tracker = AssignmentTracker()

@bot.tree.command(name="ping", description="Check the bot's latency")
async def ping(interaction: discord.Interaction):
    latency = round(bot.latency * 1000)
    await interaction.response.send_message(f"Pong! `{latency}ms`")

@bot.tree.command(name="add", description="Add a new assignment")
async def add_assignment(interaction: discord.Interaction, assignment: str, due_date: str):
    tracker.add_assignment(assignment, due_date)
    await interaction.response.send_message(f"Assignment added: {assignment} (Due: {due_date})")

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
    tracker.remove_assignment(assignment)
    await interaction.response.send_message(f"Assignment removed: {assignment}")

@bot.event
async def on_message(message: discord.Message):
    if message.author == bot.user:
        return

    await bot.process_commands(message)

if __name__ == "__main__":
    if not TOKEN:
        raise ValueError("No DISCORD_TOKEN found in .env file.")
    bot.run(TOKEN)