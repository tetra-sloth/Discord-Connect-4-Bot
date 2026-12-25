import discord
import global_variables
import renderer
class Game:
    async def start(interaction: discord.Interaction):
        await renderer.render(interaction, edit=False)

    async def play(column: int, interaction: discord.Interaction):
        await find_empty_cell(column)
        global_variables.current_player = not global_variables.current_player
        await renderer.render(interaction, edit=True)

    

async def find_empty_cell(column: int):
    if column == 7:
        pass

    else:
        if global_variables.matrix[0][column] == 0:
            for i in range(5, -1, -1):
                if global_variables.matrix[i][column] == 0:
                    global_variables.matrix[i][column] = int(global_variables.current_player)+1
                    break
        else:
            print("Full")

