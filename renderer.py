import discord
import global_variables
import button
import time
async def render(interaction: discord.Interaction, edit: bool):
    output_matrix = "⬇️ ⬇️ ⬇️ ⬇️ ⬇️ ⬇️ ⬇️\n"
    for i in range(len(global_variables.matrix)):
        for j in range(len(global_variables.matrix[i])):
            output_matrix +=  f"{global_variables.cells[global_variables.matrix[i][j]]} "
        output_matrix += '\n'
    output_matrix += "1️⃣ 2️⃣ 3️⃣ 4️⃣ 5️⃣ 6️⃣ 7️⃣"
    view = discord.ui.View()

    for column in range(8):
        view.add_item(button.Button(column))
    deadline = int(time.time()) + 60
    embed = discord.Embed(
        title = "Connect 4",
        description = f"{global_variables.players[global_variables.current_player].mention}'s Turn {global_variables.cells[global_variables.current_player+1]}\n⏳ Time remaining: <t:{deadline}:R>s\n" + output_matrix,
        color = discord.Color.blurple()
    )
    if edit:
        await global_variables.game_message.edit(content=f"⚔️{global_variables.players[True].mention} vs {global_variables.players[False].mention}⚔️",
                                                embed=embed,
                                                view=view)
    else:
        await interaction.response.edit_message(content=f"⚔️{global_variables.players[True].mention} vs {global_variables.players[False].mention}⚔️",
                                                embed=embed,
                                                view=view)