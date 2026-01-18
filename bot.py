import discord
from discord import File
from discord.ext import commands
from logic import get_new_quiz
from collections import defaultdict
from config import TOKEN

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents)

user_responses = {}
points = defaultdict(int)
user_quizzes = {}

async def send_question(ctx_or_interaction,user_id, questions_lists):
    question = questions_lists[user_responses[user_id]]
    buttons = question.gen_buttons()
    view = discord.ui.View()
    for button in buttons:
        view.add_item(button)

    if isinstance(ctx_or_interaction, commands.Context):
        await ctx_or_interaction.send(question.text, view=view)
    else:
        await ctx_or_interaction.followup.send(question.text, view=view)

@bot.event
async def on_ready():
    print(f'Yeni giriş: {bot.user}!')

@bot.event
async def on_interaction(interaction):
    user_id = interaction.user.id
    if user_id not in user_responses:
        await interaction.response.send_message("Please start the quiz with the !quiz command!")
        return

    custom_id = interaction.data["custom_id"]
    if custom_id.startswith("correct"):
        sfx = File("sounds/correct.mp3")
        await interaction.response.send_message("✨ Correct :D!", file=sfx, ephemeral=True)
    
        points[user_id] += 1
    elif custom_id.startswith("wrong"):
        sfx = File("sounds/wrong.mp3")
        await interaction.response.send_message("❌ Not quite! :')", file=sfx, ephemeral=True)

    user_responses[user_id] += 1
    current_quiz = user_quizzes[user_id]

    if user_responses[user_id] > len(current_quiz) - 1:
        await interaction.followup.send("THE QUIZ IS FINISHED!")
        await interaction.followup.send(f"YOUR SCORE: {points[user_id]}")
    else:
        await send_question(interaction, user_id,current_quiz)

@bot.command()
async def quiz(ctx):
    user_id = ctx.author.id
    questions = get_new_quiz() 
    user_quizzes[user_id] = questions 
    user_responses[user_id] = 0
    await send_question(ctx, user_id, questions)

bot.run(TOKEN)