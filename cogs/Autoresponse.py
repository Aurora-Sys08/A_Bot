import discord
from discord.ext import commands

channel_id = 1516836100239265954



class Autoresponse(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.Cog.listener()
    async def on_member_join(self , member : discord.Member):
        
        channel = await self.bot.fetch_channel(channel_id)
        await channel.send(f"{member.mention}")
        welcome = discord.Embed(
            color=discord.Colour.from_str("#47CDCD"),
            title= f"{member.name} welcome...",
            description= '''✦ **Welcome to Cosmic Lounge!** ✦

⟢ We're happy to have you here.
❖ Make yourself comfortable, chat with others, and enjoy the cozy cosmic vibes.
✦ Please be kind, respectful, and help keep this a friendly space for everyone.

⋆ Have fun, and enjoy your stay among the stars! ⋆
'''   
        )
        welcome.set_image(url ="https://klipy.com/gifs/we-do-a-little-trolling-mischief")
        await channel.send(embed= welcome)

    

async def setup(bot):
    await bot.add_cog(Autoresponse(bot))