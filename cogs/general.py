from typing import Optional

import discord
from discord.ext import commands


class General(commands.Cog):
    """General commands"""

    def __init__(self, bot: commands.Bot):
        self.bot = bot

    @commands.hybrid_command(name="help", description="Shows the list of commands")
    async def help(self, ctx: commands.Context):
        prefix = "/" if ctx.interaction else ctx.clean_prefix
        lines = [
            f"`{prefix}{cmd.name}` - {cmd.description or 'No description'}"
            for cmd in self.bot.commands
        ]
        embed = discord.Embed(title="📖 Commands", description="\n".join(lines), color=0x5865F2)
        await ctx.send(embed=embed)

    @commands.hybrid_command(name="ping", description="Replies with Pong! and shows the latency")
    async def ping(self, ctx: commands.Context):
        await ctx.send(f"Pong! 🏓 {round(self.bot.latency * 1000)}ms")

    @commands.hybrid_command(name="say", description="Makes the bot repeat your message")
    async def say(self, ctx: commands.Context, *, text: str):
        await ctx.send(text, allowed_mentions=discord.AllowedMentions.none())

    @commands.hybrid_command(name="avatar", description="Shows your avatar or the avatar of another user")
    async def avatar(self, ctx: commands.Context, user: Optional[discord.User] = None):
        user = user or ctx.author
        embed = discord.Embed(title=f"{user.display_name}'s avatar", color=0x5865F2)
        embed.set_image(url=user.display_avatar.with_size(1024).url)
        await ctx.send(embed=embed)

    @commands.hybrid_command(name="userinfo", description="Shows information about a user")
    async def userinfo(self, ctx: commands.Context, user: Optional[discord.Member] = None):
        member = user or ctx.author
        embed = discord.Embed(title=str(member), color=0x5865F2)
        embed.set_thumbnail(url=member.display_avatar.url)
        embed.add_field(name="ID", value=str(member.id), inline=False)
        embed.add_field(name="Account created", value=discord.utils.format_dt(member.created_at, "D"), inline=True)
        joined = getattr(member, "joined_at", None)
        embed.add_field(
            name="Joined server",
            value=discord.utils.format_dt(joined, "D") if joined else "N/A",
            inline=True,
        )
        await ctx.send(embed=embed)


async def setup(bot: commands.Bot):
    await bot.add_cog(General(bot))
