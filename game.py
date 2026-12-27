import discord
import global_variables
import renderer
class Game:

    async def play(column: int, interaction: discord.Interaction):
            global_variables.match_started = True
            await find_empty_cell(column)
            global_variables.current_player = not global_variables.current_player
            await renderer.render(interaction, edit=False)

    async def start(interaction: discord.Interaction):
        if not global_variables.match_started:
            await interaction.response.send_message(f"{interaction.user.mention} Challenges {global_variables.players[False].mention}\nAccept or Decline?")
            
            message = await interaction.original_response()
            
            await message.add_reaction("✅")
            await message.add_reaction("❌")

            global_variables.game_message = message

            reaction, user = await interaction.client.wait_for(
                "reaction_add",
                check = lambda r,u:(
                    r.message.id == message.id
                    and u == global_variables.players[False]
                )
            )
            if user == global_variables.players[False]:
                await global_variables.message.clear_reaction()
                if reaction.emoji == '✅':
                    await renderer.render(interaction, edit=True)
                elif reaction.emoji == '❌':
                    await interaction.edit_original_response(content=f"{global_variables.players[False].mention} has declined the challenge.")
                    return      
        else:
            return

    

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

