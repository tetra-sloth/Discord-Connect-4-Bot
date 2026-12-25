import discord
import global_variables
class Game:
    def play(column: int, matrix, interaction: discord.Interaction, ):
        await find_empty_cell(column)

    

async def find_empty_cell(column: int, matrix):
    if column == 7:
        return

    else:
        if matrix[0][column] == 0:
            for i in range(6, 0, -1):
                if matrix[i][column] != 0:
                    matrix[i][column] = int(global_variables.current_player)
        else:
            print("Full")



async def render(matrix, interaction: discord.Interaction, current_player: bool):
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
        description = f"{interaction.user.mention}'s Turn {cells[current_player+1]}\n" + output_matrix,
        color = discord.Color.blurple()
    )
    await interaction.response.send_message(embed=embed,
                                       view=view)