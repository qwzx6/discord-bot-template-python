# 🤖 Discord Bot Template (Python + discord.py)

Free, modular Discord bot template with **prefix commands and slash commands from the same code** (hybrid commands).
*Versión en español: [plantilla-bot-discord-python](https://github.com/qwzx6/plantilla-bot-discord-python)*

![Python](https://img.shields.io/badge/python-%3E%3D3.10-blue)
![discord.py](https://img.shields.io/badge/discord.py-2.x-blue)
![License](https://img.shields.io/badge/license-MIT-lightgrey)

## ✨ Features
- One command works as prefix (`!ping`) **and** as slash (`/ping`)
- Cog system: every file in `cogs/` is loaded automatically
- Slash commands sync on startup (no deploy script needed)
- Configurable prefix from `.env`
- Built-in `help` command that lists your commands
- MIT license: use and modify it freely

## 🛠 Installation

```bash
git clone https://github.com/qwzx6/discord-bot-template-python.git
cd discord-bot-template-python
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

Copy `.env.example` to `.env` and fill it in:

```env
TOKEN=YOUR_DISCORD_TOKEN
PREFIX=!
GUILD_ID=            # optional: instant slash commands in your server
```

Start the bot:

```bash
python bot.py
```

> ⚠️ In the [Developer Portal](https://discord.com/developers/applications) → Bot,
> enable **Message Content Intent**, or the bot won't read prefix commands.
> When inviting the bot, select the `bot` and `applications.commands` scopes.
>
> Without `GUILD_ID`, slash commands are global and can take up to 1 hour to appear.

## 📜 Included commands

| Prefix | Slash | Description |
|---|---|---|
| `!help` | `/help` | List of commands |
| `!ping` | `/ping` | Pong! and latency |
| `!say <text>` | `/say text:` | Makes the bot repeat your message |
| `!avatar [@user]` | `/avatar` | Shows an avatar |
| `!userinfo [@user]` | `/userinfo` | Info about a user |

## ➕ Add a command

Create `cogs/hello.py`:

```python
from discord.ext import commands


class Hello(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot

    @commands.hybrid_command(name="hello", description="Says hello")
    async def hello(self, ctx: commands.Context):
        await ctx.send(f"Hello, {ctx.author.display_name}!")


async def setup(bot: commands.Bot):
    await bot.add_cog(Hello(bot))
```

Restart the bot and it works as both `!hello` and `/hello`.

## 🤝 Contributing
PRs are welcome. If this helped you, leave a ⭐
