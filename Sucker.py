import discord
from discord.ext import commands
import asyncio

intents = discord.Intents.all()
bot = commands.Bot(command_prefix="!", intents=intents)

@bot.command()
async def sucker(ctx):
    # The message/link you want to spread
    nuke_link = "discord.gg/tonight"

    # Cycles through every text channel in the server
    for channel in ctx.guild.text_channels:
        try:
            # 1. Create a public thread named "tonight"
            thread = await channel.create_thread(
                name="tonight", 
                auto_archive_duration=60
            )
            # 2. Send the message with @everyone ping inside that thread
            await thread.send(f"@everyone join {nuke_link}")
            
            # Short delay to help avoid Discord rate limits
            await asyncio.sleep(0.3)
        except Exception as e:
            # Skips channels where the bot doesn't have permission to talk/create threads
            continue

bot.run('MTQ1MDc5MjgxNzMwNjYzNjM2OA.GSBSR5.0gSQzpuUeKv6otTDQuLSsYu1AvkJmKXHEN6t4g')
