import discord
class Button(discord.ui.Button):
    emojis = ['1️⃣', '2️⃣', '3️⃣', '4️⃣', '5️⃣', '6️⃣', '7️⃣', '🚩']
    def __init__(self, column: int):
        super().__init__(
            #label = str(column + 1),
            style = discord.ButtonStyle.primary,
            emoji = self.emojis[column]
        )
        self.column = column
        

    