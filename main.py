import discord
import discord_token

cells = {
    0 : '⚫'
}


class Bot(discord.Client):
    def __init__(self):
        super().__init__(intents=discord.Intents.default())
        self.tree = discord.app_commands.CommandTree(self)
        self.tree.command(name="challenge",
                          description="Challenge someone to Connect 4")(self.challenge)
        self.game_matrix = [[0, 0, 0, 0, 0, 0],
                            [0, 0, 0, 0, 0, 0],
                            [0, 0, 0, 0, 0, 0],
                            [0, 0, 0, 0, 0, 0],
                            [0, 0, 0, 0, 0, 0],
                            [0, 0, 0, 0, 0, 0],
                            [0, 0, 0, 0, 0, 0]]
    
    async def on_ready(self):
        await self.tree.sync()
        print(f"Logged on as {self.user}")
    
    async def challenge(self, interaction: discord.Interaction, opponent: discord.Member):
        self.game_matrix = [[0, 0, 0, 0, 0, 0],
                            [0, 0, 0, 0, 0, 0],
                            [0, 0, 0, 0, 0, 0],
                            [0, 0, 0, 0, 0, 0],
                            [0, 0, 0, 0, 0, 0],
                            [0, 0, 0, 0, 0, 0],
                            [0, 0, 0, 0, 0, 0]]
        self.matrix = discord.Embed(
                    title = "Connect 4",
                    description = generate_output_matrix(self.game_matrix),
                    color = discord.Color.blurple()
                )
        #print(f"{interaction.user} Challenges")
        if (opponent != interaction.user):
            await interaction.response.send_message(f"{interaction.user.mention} Challenges {opponent.mention}",
                                                    embed=self.matrix)
        else:
            await interaction.response.send_message("You cannot challenge yourself... or can you?",
                                                    ephemeral=True)
bot = Bot()

def generate_output_matrix(matrix):
    output_matrix = ""
    for i in range(len(matrix)):
        for j in range(len(matrix[i])):
            output_matrix +=  f"{cells[matrix[i][j]]} "
        output_matrix += '\n'

    return output_matrix



bot.run(discord_token.value)

