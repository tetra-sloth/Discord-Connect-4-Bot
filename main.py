import discord
import discord_token


class Bot(discord.Client):
    def __init__(self):
        super().__init__(intents=discord.Intents.default())
        self.tree = discord.app_commands.CommandTree(self)
        self.tree.command(name="challenge",
                          description="Challenge someone to Connect 4")(self.challenge)
    
    async def on_ready(self):
        await self.tree.sync()
        print(f"Logged on as {self.user}")
    
    async def challenge(self, interaction: discord.Interaction):
        print(f"{interaction.user} Challenges")
        await interaction.response.send_message("Challenge registered!")

bot = Bot()

bot.run(discord_token.value)