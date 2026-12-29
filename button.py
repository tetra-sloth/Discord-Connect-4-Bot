import discord
import game
import global_variables
class Button(discord.ui.Button):
    emojis = ['1️⃣', '2️⃣', '3️⃣', '4️⃣', '5️⃣', '6️⃣', '7️⃣', '🚩']
    def __init__(self, column: int):
        super().__init__(
            #label = str(column + 1),
            style = discord.ButtonStyle.primary,
            emoji = self.emojis[column]
        )
        self.column = column

    async def callback(self, interaction: discord.Interaction):
        if (interaction.user == global_variables.players[global_variables.current_player] or self.column == 7) and (interaction.user in global_variables.players.values()):
            await game.Game.play(self.column, interaction)
        else:
            await interaction.response.send_message(content="Not your turn.", ephemeral = True)