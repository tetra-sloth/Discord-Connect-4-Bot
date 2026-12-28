players = {}
current_player = True
matrix = [[0] * 7 for _ in range(6)]

cells = {
    0 : '⚫',
    1 : '🔴',
    2 : '🟡'
}

game_message = 0
match_started = False
last_cell = [0, 0]