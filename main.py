import discord
import discord_token
from button import Button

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
    
    async def challenge(self, player: discord.Interaction, opponent: discord.Member):
        self.game_matrix = [[0] * 7 for _ in range(6)]
        if (opponent != player.user):
            # await player.response.send_message(f"{player.user.mention} Challenges {opponent.mention}",
            #                                    embed=render(self.game_matrix))
            await render(self.game_matrix, player)
            self.players = [player.user, opponent]
        else:
            await player.response.send_message("You cannot challenge yourself... or can you?",
                                                    ephemeral=True)
bot = Bot()

async def render(matrix, player: discord.Interaction):
    output_matrix = ""
    for i in range(len(matrix)):
        for j in range(len(matrix[i])):
            output_matrix +=  f"{cells[matrix[i][j]]} "
        output_matrix += '\n'

    view = discord.ui.View()

    for column in range(8):
        view.add_item(Button(column))

    embed = discord.Embed(
        title = "Connect 4",
        description = output_matrix,
        color = discord.Color.blurple()
    )
    await player.response.send_message(embed=embed,
                                 view=view)

bot.run(discord_token.value)

