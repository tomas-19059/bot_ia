import discord
from discord.ext import commands
import random
from model import get_class
intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

#indica que el bot entro al servidor

@bot.event
async def on_ready():
    print(f'We have logged in as {bot.user}')


@bot.event
async def on_ready():
    print(f'Logged in as {bot.user} (ID: {bot.user.id})')
    print('------')

#es un comando para sumar dos numeros
@bot.command()
async def add(ctx, left: int, right: int):
    """Adds two numbers together."""
    await ctx.send(left + right)

@bot.command()
async def multiplicar(ctx, left: int, right: int):
    """Multiply two numbers together."""
    await ctx.send(left * right)

#repite un mensaje varias veces
@bot.command()
async def repeat(ctx, times: int, content='repeating...'):
    """Repeats a message multiple times."""
    for i in range(times):
        await ctx.send(content)
#comando que responde con un saludo
@bot.command()
async def hello(ctx):
    await ctx.send(f'Hola, soy un bot {bot.user}!')
#comando que responde con un mensaje de heh repetido
@bot.command()
async def heh(ctx, count_heh = 5):
    await ctx.send("he" * count_heh)
    
@bot.command()
async def guarda_imagen(ctx):
  await ctx.send('En este lugar es obligatorion usar tapabocas')
  if ctx.message.attachments:
    for archivo in ctx.message.attachments:
      file_name = archivo.filename
      file_url =  archivo.url
      await archivo.save(f'./{file_name}')
      await ctx.send(f'Su imagen fue guardada con exito, por nombre {file_name}')
  else:
    await ctx.send('No se ha enviado ninguna imagen')

#comando que sugiere una idea de proyecto
# @bot.command()
# async def idea(ctx, *, idea_text: str):
#     lista = ["suma y resta dos numeros", "repite un mensaje varias veces", "Traductor","multiplicar", "dividir", "calcular raiz cuadrada",  "juego de adivinar el numero", "juego de piedra papel o tijeras"]
#     random_idea = random.choice(["suma y resta dos numeros", "repite un mensaje varias veces", "Traductor","multiplicar", "dividir", "calcular raiz cuadrada",  "juego de adivinar el numero", "juego de piedra papel o tijeras"])
#     await ctx.send(f'Tu idea: {idea_text}\nIdea sugerida: {random_idea}')

@bot.command()
async def ia_analisa(ctx):
  if ctx.message.attachments:
    for archivo in ctx.message.attachments:
      file_name = archivo.filename
      file_url =  archivo.url
      await archivo.save(f'./{file_name}')
      clase, porcentage = get_class(model_path="keras_model.h5", labels_path="labels.txt", image_path=file_name)
      await ctx.send(f'La imagen fue analizada con exito, por nombre {file_name}\nClase: {clase[2:]}, Porcentage: {porcentage*100:.2f}%')
  else:
    await ctx.send('No se ha enviado ninguna imagen')

bot.run=""