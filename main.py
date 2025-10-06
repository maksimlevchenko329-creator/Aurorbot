import discord
from discord import app_commands
from discord.ui import View, Button
import os
import json
from datetime import datetime

PASSPORT_FILE = "passports.json"
CITY_ROLES = [1424721001442447360, 1424721281093341254, 1424721139577655357, 1424721407136497706, 1424720739457831053]
GUILD_ROLES = [1424695697630036018, 1424696267728224267, 1424696501938032722, 1424697393932402799, 1424697601357254748, 1424698063146057888, 1424698336497373214, 1424698514109104228, 1424698678626746459, 1424698959560966184, 1424699207884996618, 1424699394933915649, 1424699571308597258, 1424699720672084028, 1424699878113804288]

def load_passports():
    if os.path.exists(PASSPORT_FILE):
        with open(PASSPORT_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return {}

def save_passports(data):
    with open(PASSPORT_FILE, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def get_next_passport_number(passports):
    if not passports:
        return "001"
    max_num = max(int(p["number"]) for p in passports.values())
    return f"{max_num + 1:03d}"

class PassportButton(Button):
    def __init__(self):
        super().__init__(label="🪪 Получить Паспорт", style=discord.ButtonStyle.primary, custom_id="passport_button")
    
    async def callback(self, interaction: discord.Interaction):
        passports = load_passports()
        user_id = str(interaction.user.id)
        
        if user_id not in passports:
            passports[user_id] = {
                "number": get_next_passport_number(passports),
                "date": datetime.now().strftime("%d.%m.%Y")
            }
            save_passports(passports)
        
        passport = passports[user_id]
        
        if interaction.guild:
            member = interaction.guild.get_member(interaction.user.id)
            if not member:
                await interaction.response.send_message("❌ Не удалось получить информацию о пользователе", ephemeral=True)
                return
        else:
            await interaction.response.send_message("❌ Команда доступна только на сервере", ephemeral=True)
            return
        
        city_roles = [role.name for role in member.roles if role.id in CITY_ROLES]
        guild_roles = [role.name for role in member.roles if role.id in GUILD_ROLES]
        
        city_text = ", ".join(city_roles) if city_roles else "*отсутствует*"
        guild_text = ", ".join(guild_roles) if guild_roles else "*безработный*"
        
        passport_text = f"""🪪 **ПАСПОРТ ГРАЖДАНИНА АВРОРАПОЛИСА**

**Имя:** {member.mention}
**Город:** {city_text}
**Гильдия:** {guild_text}
**Дата:** {passport["date"]}
**Номер:** {passport["number"]}"""
        
        await interaction.response.send_message(passport_text, ephemeral=True)

class PassportView(View):
    def __init__(self):
        super().__init__(timeout=None)
        self.add_item(PassportButton())

class AuroraBotClient(discord.Client):
    def __init__(self):
        intents = discord.Intents.default()
        super().__init__(intents=intents)
        self.tree = app_commands.CommandTree(self)

    async def setup_hook(self):
        print("Синхронизация slash-команд...")
        self.add_view(PassportView())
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

@client.tree.command(name="отправитьпаспорт", description="Отправить сообщение с возможностью получения паспорта")
@app_commands.describe(
    channel="Канал, куда отправить сообщение"
)
async def send_passport(
    interaction: discord.Interaction,
    channel: discord.TextChannel
):
    try:
        embed = discord.Embed(
            title="",
            description="Здесь ты можешь получить паспорт гражданина Аврораполиса. Для этого нажми на кнопку ниже\n👇",
            color=0xFFD700
        )
        
        view = PassportView()
        await channel.send(embed=embed, view=view)
        await interaction.response.send_message(f"✅ Сообщение с паспортом отправлено в {channel.mention}", ephemeral=True)
    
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
