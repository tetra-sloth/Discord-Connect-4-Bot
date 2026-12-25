import discord
import discord_token
from button import Button
import global_variables
from game import play

cells = {
    0 : '⚫',
    1 : '🔴',
    2 : '🟡'
}


class Bot(discord.Client):
    def __init__(self):
        super().__init__(intents=discord.Intents.default())
        self.tree = discord.app_commands.CommandTree(self)
        self.tree.command(name="challenge",
                          description="Challenge someone to Connect 4")(self.challenge)
        self.game_matrix = [[0] * 7 for _ in range(6)]
        self.players = []
    
    async def on_ready(self):
        await self.tree.sync()
        print(f"Logged on as {self.user}")
    
    async def challenge(self, interaction: discord.Interaction, opponent: discord.Member):
        global_variables.players = {True: interaction.user, 
                                    False: opponent}
        global_variables.current_player = True
        if (opponent != interaction.user):
            # await player.response.send_message(f"{player.user.mention} Challenges {opponent.mention}",
            #                                    embed=render(self.game_matrix))
            await play(self.game_matrix, interaction, current_player)
            current_player = not current_player
        else:
            await interaction.response.send_message("You cannot challenge yourself... or can you?",
                                                    ephemeral=True)
bot = Bot()

bot.run(discord_token.value)

