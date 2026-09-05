import discord
import discord.ui
import json
import asyncio


category_id = None
staff_role_id = None
filter_server = ["e-girls" , "dating" ]
partnership_channel_id = None

# buttons view
class TicketButtons(discord.ui.View):
    def __init__(self):
        super().__init__(timeout= None)
    
# ================================================================ 1st Ticket ======================================================= #

    @discord.ui.Button(label= "Report" , emoji = "📢" , style= discord.ButtonStyle.gray , custom_id= "reportid")
    async def report(self, interaction: discord.Interaction , button: discord.ui.Button ):
        
        # ---------------- Tickets formation along with permissions and channel registration in system ---------

        guild = interaction.guild
        category = guild.get_channel(category_id)
        over = {guild.default_role: discord.PermissionOverwrite(view_channel= False),
                interaction.user : discord.PermissionOverwrite(view_channel= True , send_messages= True),
                staff_role_id : discord.PermissionOverwrite(view_channel=True , send_messages= True)}

        #------------------------- Checking if ticket already open ----------------------------------------------

        existing = discord.utils.get(guild.channels , name= f"rp-{interaction.user.name}")
        if existing :
            await interaction.send("You already have a ticket open, please use that ticket." , ephemeral = True)
            return
        
        # ------------- Actual ticket formation with topic as ID to help later to remove ticket -------------

        ticket = await guild.create_text_channel(name= f"rp-{interaction.user.name}" , overwrites=over , category= category , topic= interaction.user.id)
        await interaction.send(f"{interaction.user.name} your report ticket has been created at {ticket.mention}")
        await ticket.send(embed=discord.Embed(
            color=discord.Color.from_str("#32CD32"),
            title=f"{interaction.user.name}'s Report ticket",
            description="Please send your complain respectfully, our staff will attend to your ticket as soon as possible\nMake sure to include evidences for easier solution\nEvidence can be:-\n- Message link\n-Screenshot"
        ))

        # ------------ Ticket formation completed -------------------------

#  ================================================================= 2nd Ticket ======================================================= #

    @discord.ui.Button(label= "Partnership" , emoji= "🤝" , style= discord.ButtonStyle.grey , custom_id="partnershipid")
    async def partner(self , interaction: discord.Interaction):

        # ---------------- Tickets formation along with permissions and channel registration in system ---------

        guild = interaction.guild
        category = guild.get_channel(category_id)
        over = {guild.default_role: discord.PermissionOverwrite(view_channel= False),
                interaction.user : discord.PermissionOverwrite(view_channel= True , send_messages= True),
                staff_role_id : discord.PermissionOverwrite(view_channel=True , send_messages= True)}

        #------------------------- Checking if ticket already open ----------------------------------------------
        
        existing = discord.utils.get(guild.channels , name= f"pr-{interaction.user.name}")
        if existing :
            await interaction.send("You already have a ticket open, please use that ticket." , ephemeral = True)
            return
        

        # ------------- Actual ticket formation with topic as ID to help later to remove ticket -------------

        ticket = await guild.create_text_channel(name= f"pr-{interaction.user.name}" , overwrites=over , category= category , topic= interaction.user.id)
        await interaction.send(f"{interaction.user.name} your partnership ticket has been created at {ticket.mention}")
        await ticket.send(embed=discord.Embed(
            color=discord.Color.from_str("#F926E4DD"),
            title=f"{interaction.user.name}'s Partnership ticket",
            description="# This is a Hybrid Partnership Handler \nPlease make sure that you have read our Partnership requirements and also Discord Tos and Community GuidelinesnServer Partnership requirements:-\n-No NSFW\n-No Dating server\nNo E-girl\n\nPlease send in your whole server invite"
        ))

        # ----------------- Ticket formed, now making bot take server invite from requester and validating it ---------------------
        

        valid = 0 
        while valid == 0 :

            reply = await interaction.client.wait_for( "message" , check = lambda m : m.author == interaction.user and m.channel == interaction.channel)

            if any(word in reply.content.lower().split() for word in ("yes", "y", "yez")):
                await ticket.send(embed= discord.Embed(
                    color=discord.Colour.from_str("#68CE49"),
                    description="Thats great please proceed with sending a Valid Server invite of your server"
                ))
                valid = 1

                invite_v = 0
                while invite_v == 0:
                    server_invite = await interaction.client.wait_for("message" , check = lambda m : m.author == interaction.user and m.channel == interaction.channel )

                    if "discord.gg/" in server_invite.content.lower() :
                        if filter_server in server_invite.content.lower():
                            await ticket.send(discord.Embed(
                                colour=discord.Colour.from_str("#CE4949"),
                                topic ="❌ Blacklisted Words detected" ,
                                description= "It appears your server doesnt meet our server requirements as per your Server Ad\nWe would have to decline your request"
                            ))

                            return

                        await ticket.send(embed=discord.Embed(
                            color=discord.Colour.from_str("#44D480"),
                            title="✅ Your Server ad has been accepted awaiting staff approval..\nYou will be pinged once its verified"
                        ))
                        invite_v = 1
                        with open("server_invites.json" , "r") as f:
                            user = json.load(f)

                        user[interaction.user.id] = server_invite.content
                        with open("server_invites.json" , "w") as f:
                            json.dump(user, f)
                        await ticket.send(view= PartnershipApproval(timeout=None))


                    if "discord.gg/" not in server_invite.content.lower():
                        await ticket.send(embed=discord.Embed(
                            color=discord.Colour.from_str("#CE4949"),
                            title="❌ Server invite not found, Please send a Valid invite link to proceed",
                            
                        ))
                        invite_v = 0



            elif any(word in reply.content.lower().split() for word in ("nope", "n", "no")) :
                await ticket.send(embed=discord.Embed(
                    colour= discord.Colour.from_str("#68CE49"),
                    description="That means your server doesnt meet out partnership requirements. Unfortunately than we cant proceed\nThanks for reaching us out! Let us know if you need any other assistance\n-#If you think this is mistake please proceed to ping any online staff for asistance"
                ))
                valid = 1
                
            else :
                await ticket.send(embed=discord.Embed(
                    color=discord.Colour.from_str("#68CE49"),
                    title="Invalid Reply",
                    description="Please only answer with [yes/no] if your server requirements"
                ))
                valid = 0
        


    

# >>>>>>>>>>>>>>>>>>>>>>>>>>> View to proceed ahead with Confirmation of partnerships <<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<

class PartnershipApproval(discord.ui.View):

    @discord.ui.Button()
    async def agree(self, interaction : discord.Interaction):
        channel = interaction.channel
        id = int(channel.topic)
        member = interaction.guild.get_member(id)
        pr = interaction.guild.get_channel(partnership_channel_id)
        await interaction.response.message(f"✅Partnership confirmed\n{member.mention} Your server ad would be sent in {pr.mention} after 5 mins... Please share a screenshot of our ad posted in your server if possible.")
        with open("server_invites.json" , "r") as f:
            data = json.load(f)

        invite = data[str(id)]
        asyncio.sleep(300)
        await pr.send(invite)
        
        


    
