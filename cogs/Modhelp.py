import discord
from discord.ext import commands
from discord import app_commands
from datetime import timedelta

class Modhelp(commands.Cog):

    def __init__(self , bot):
        self.bot = bot

    @app_commands.command(name= "stasis" , description="To descalate certain situations[timeout]")
    async def stasis(self , interaction: discord.Interaction , user1 :discord.Member , user2:discord.Member , user3:discord.Member = None , user4:discord.Member = None):
        users = [ user1 , user2]

        for user in (user3 , user4):
            if user is not None:
                users.append(user)

        stasis_embed = discord.Embed(
            color=discord.Colour.from_str("#CD4747"),
            title="⚡Stasis Called by a Staff⚡",
            description=f"Placed the follwing {len(users)} users into stasis[timeout]\nUsers:{"\n".join(user.mention for user in users)}"
        )

        for user in users:
            await user.timeout(discord.utils.utcnow() + timedelta(minutes= 10) , reason= "Stasis Call")

        await interaction.response.send_message(embed = stasis_embed)


async def setup(bot):
    await bot.add_cog(Modhelp(bot))