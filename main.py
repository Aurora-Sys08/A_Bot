import discord
from discord.ext import commands
import os
from dotenv import load_dotenv

load_dotenv()
        

intents = discord.Intents.default()
intents.message_content = True
intents.presences = True
intents.members = True
id_g = os.getenv("guildmy")
class Immortal(commands.Bot):
    async def setup_hook(self):
        try:
            
            await self.load_extension("cogs.Modlook")
            await self.load_extension("cogs.Autoresponse")
            await self.load_extension("cogs.Modhelp")
            MY_GUILD = discord.Object(id=id_g)
            bot.tree.copy_global_to(guild=MY_GUILD)
            await self.tree.sync(guild=MY_GUILD)
        except Exception as f:
            print(f)

bot = Immortal(command_prefix="--", intents=intents)
bot_token = os.getenv("TOKEN")

bot.run(bot_token)