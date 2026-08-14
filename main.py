from os import getenv
from dotenv import load_dotenv
import discord 
from discord.ext import commands
from langtools import translate_message
from image_tools import image_to_text

load_dotenv()
TOKEN = getenv('TOKEN')

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(
    command_prefix="/",
    intents=intents
)

@bot.tree.command(name="translate")
async def translate(interaction: discord.Interaction, message_id: str, language: str):
    message = await interaction.channel.fetch_message(int(message_id))
    
    await interaction.response.defer()

    translated: str | None = None

    if message.content:
        translated = translate_message(message.content, language)
    else:
        translated = "Message does not contain text, try /image instead"

    if translated == None:
        translated = "Couldn't translate :("

    await message.reply(
        translated,
        mention_author=False
    )

    await interaction.delete_original_response()

@bot.tree.command(name="image")
async def image(interaction: discord.Interaction, image_url: str, language: str):
    await interaction.response.defer()

    text: str = image_to_text(image_url)

    if text == None:
        text = "Couldn't read text :("

    translated: str | None = translate_message(text, language)
    if translated == None:
        translated = "Couldn't translate :("

    await interaction.followup.send(translated)

@bot.event
async def on_ready():
    await bot.tree.sync()
    print(f"Logged in as {bot.user}")

def main() -> None:
    bot.run(TOKEN)

if __name__ == "__main__":
    main()



