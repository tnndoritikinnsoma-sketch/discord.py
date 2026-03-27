import discord
from discord.ext import commands, tasks
import asyncio

intents = discord.Intents.default()
bot = commands.Bot(command_prefix="!", intents=intents)

# 切り替えたいメッセージ
status_messages = [
    "DM For Mod Help!",
    "Number of Servers in Use: 2894!",
    "!Not using a Templates"
]

@tasks.loop(seconds=10) # 10秒ごとにリストの次のメッセージへ
async def change_status():
    # 現在のループ回数に合わせてメッセージを選択
    current_index = change_status.current_loop % len(status_messages)
    new_message = status_messages[current_index]

    await bot.change_presence(
        activity=discord.Streaming(
            name=new_message, 
            url="https://www.twitch.tv/discord" # これがある限りずっと配信中
        )
    )

@bot.event
async def on_ready():
    print(f'Logged in as {bot.user.name}')
    # ループが動いていない場合のみ開始
    if not change_status.is_running():
        change_status.start()

bot.run("MTQ4NjM3NjE2MjA4MTg5ODUzNw.Gp5ePf.lB_Y4jehW5T74m9hXcEDhA6ptNOvuYLQtffoe8")
