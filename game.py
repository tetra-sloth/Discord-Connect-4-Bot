import discord
import global_variables
import renderer
import asyncio
class Game:

    async def play(column: int, interaction: discord.Interaction):
            if not await find_empty_cell(column, interaction):
                return

            if (await win_check(int(global_variables.current_player+1))):
                await renderer.render(interaction, edit=False)
                await interaction.edit_original_response(content=f"🏆 {global_variables.players[global_variables.current_player].mention} victor! 🏆", embed=None, view=None)
                global_variables.match_started = False
                return

            global_variables.current_player = not global_variables.current_player
            await renderer.render(interaction, edit=False)
            global_variables.bot.dispatch("valid_move")

    async def start(interaction: discord.Interaction):
        await interaction.response.send_message(f"{interaction.user.mention} Challenges {global_variables.players[False].mention}\nAccept or Decline?")

        global_variables.matrix = [[0] * 7 for _ in range(6)]
        
        message = await interaction.original_response()
        
        await message.add_reaction("✅")
        await message.add_reaction("❌")

        global_variables.game_message = message
        try:
            reaction, user = await interaction.client.wait_for(
                "reaction_add",
                check = lambda r,u:(
                    r.message.id == message.id
                    and u == global_variables.players[False]
                ),
                timeout=120
            )
        except TimeoutError:
            await global_variables.game_message.clear_reactions()
            await global_variables.game_message.edit(content="No response, timed out.")
            return
        if user == global_variables.players[False] and not global_variables.match_started:
            await global_variables.game_message.clear_reactions()
            if reaction.emoji == '✅':
                global_variables.match_started = True
                asyncio.create_task(move_timer())
                await renderer.render(interaction, edit=True)
            elif reaction.emoji == '❌':
                await interaction.edit_original_response(content=f"{global_variables.players[False].mention} has declined the challenge.")
                return

async def find_empty_cell(column: int, interaction: discord.Interaction):
    if column == 7:
        other = next(e for e in global_variables.players.values() if e != interaction.user)
        await global_variables.game_message.edit(content=f"😮‍💨 {interaction.user.mention} has resigned, {other.mention} victor! 🏆",
                                                 embed=None,
                                                 view=None)

        global_variables.match_started = False
        return
    else:
        if global_variables.matrix[0][column] == 0:
            for i in range(5, -1, -1):
                if global_variables.matrix[i][column] == 0:
                    global_variables.matrix[i][column] = int(global_variables.current_player)+1
                    global_variables.last_cell = [i, column]
                    # global_variables.current_player = not global_variables.current_player
                    return True
        else:
            await interaction.response.send_message(content="The column is full...", ephemeral=True)
            return False

async def win_check(player: int):
    row, column = global_variables.last_cell[0], global_variables.last_cell[1]
    directions = [(0,1),
                  (1,0),
                  (1, 1),
                  (1, -1)]

    board = global_variables.matrix

    for dr, dc in directions:
        counter = 1
        for sign in [1, -1]:
            r = row + dr * sign
            c = column + dc * sign

            while (0 <= r < 6 and 0 <= c < 7 and board[r][c] == player):
                counter += 1

                r += dr * sign
                c += dc * sign

        if counter >= 4:
            return True
    return False
async def move_timer():
    while global_variables.match_started:
        try:
            async with asyncio.timeout(60):
                await global_variables.bot.wait_for("valid_move")
        except TimeoutError:
            await global_variables.game_message.edit(content=f"⏰ {global_variables.players[global_variables.current_player].mention} lost on timeout. {global_variables.players[not global_variables.current_player].mention} victor! 🏆",
                                                    embed=None,
                                                    view=None)
            global_variables.match_started = False
            return