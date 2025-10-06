import discord
from discord import app_commands
import os

class AuroraBotClient(discord.Client):
    def __init__(self):
        intents = discord.Intents.default()
        super().__init__(intents=intents)
        self.tree = app_commands.CommandTree(self)

    async def setup_hook(self):
        print("Синхронизация slash-команд...")
        await self.tree.sync()
        print("✅ Slash-команды синхронизированы успешно")

client = AuroraBotClient()

@client.event
async def on_ready():
    if client.user:
        print(f'✅ Бот {client.user.name} ({client.user.id}) успешно запущен!')
        print(f'🎮 Готов принимать команды в Discord!')

@client.tree.command(name="send", description="Отправить красивое сообщение от имени бота в embed-панели")
@app_commands.describe(
    title="Заголовок сообщения",
    description="Текст сообщения",
    color="Цвет панели в HEX формате (например: #FF5733 или просто FF5733)"
)
async def send_embed(
    interaction: discord.Interaction,
    title: str,
    description: str,
    color: str = "#7289DA"
):
    try:
        if color.startswith('#'):
            color = color[1:]
        
        color_int = int(color, 16)
        
        embed = discord.Embed(
            title=title,
            description=description,
            color=color_int
        )
        
        embed.set_footer(text=f"Отправил: {interaction.user.name}")
        
        await interaction.response.send_message(embed=embed)
        
    except ValueError:
        await interaction.response.send_message(
            f"❌ Неверный формат цвета! Используйте HEX формат, например: #FF5733 или FF5733",
            ephemeral=True
        )
    except Exception as e:
        await interaction.response.send_message(
            f"❌ Произошла ошибка: {str(e)}",
            ephemeral=True
        )

token = os.getenv('DISCORD_BOT_TOKEN')
if not token:
    print("❌ ОШИБКА: Не найден токен бота!")
    print("Пожалуйста, добавьте DISCORD_BOT_TOKEN в секреты проекта")
else:
    client.run(token)
