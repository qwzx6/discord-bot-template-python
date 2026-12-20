import os
import pathlib

import discord
from discord.ext import commands
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("TOKEN")
PREFIX = os.getenv("PREFIX", "!")
GUILD_ID = os.getenv("GUILD_ID")  # Optional: your server ID so slash commands show up instantly

intents = discord.Intents.default()
intents.message_content = True  # Also enable Message Content Intent in the Developer Portal


class Bot(commands.Bot):
    async def setup_hook(self):
        # Automatically loads every file in the cogs/ folder
        for file in sorted(pathlib.Path("cogs").glob("*.py")):
            if file.name.startswith("_"):
                continue
            await self.load_extension(f"cogs.{file.stem}")
            print(f"Loaded: {file.stem}")

        # Sync slash commands with Discord
        if GUILD_ID:
            guild = discord.Object(id=int(GUILD_ID))
            self.tree.copy_global_to(guild=guild)
            await self.tree.sync(guild=guild)
        else:
            await self.tree.sync()

    async def on_ready(self):
        print(f"{self.user} is ready!")

    async def on_command_error(self, ctx, error):
        if isinstance(error, commands.CommandNotFound):
            return
        if isinstance(error, commands.MissingRequiredArgument):
            return await ctx.send(f"Usage: `{ctx.clean_prefix}{ctx.command.qualified_name} {ctx.command.signature}`")
        print(error)
        await ctx.send("An error occurred while running the command!")


bot = Bot(command_prefix=PREFIX, intents=intents, help_command=None)

if __name__ == "__main__":
    if not TOKEN:
        raise SystemExit("TOKEN is missing in the .env file")
    bot.run(TOKEN)
