import discord
from discord.ext import commands , tasks
import json
from datetime import timedelta


bad_words = ["duck"]

class Modlook(commands.Cog):
    def __init__(self , bot):
        self.bot = bot
        self.update.start()
        
    @commands.Cog.listener()
    async def on_message(self, message):
        if message.author.bot:
            return
        
        if message.content in bad_words:
            with open("counter.json" , "r") as f:
                count = json.load(f)

            await message.delete()
            await message.channel.send("Dont send that word")

            if str(message.author.id) not in count :
                count[str(message.author.id)] = 1
                with open("counter.json" , "w") as f:
                    json.dump(count , f)
                return

            if str(message.author.id) in count:
                
                count[str(message.author.id)] = count.get(str(message.author.id) , 0) + 1

                if count[str(message.author.id)] >= 3 :
                    await message.author.timeout(
                        discord.utils.utcnow() + timedelta(minutes= 5),
                        reason = "Bad word"
                    )

                with open("counter.json" , "w") as f:
                    json.dump(count , f)

    @tasks.loop(minutes = 2)
    async def update(self):
        with open("counter.json" , "w") as f:
            json.dump({} , f)        


                

            


async def setup(bot):
    await bot.add_cog(Modlook(bot))
        



    