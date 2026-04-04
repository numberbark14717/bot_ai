import discord
from discord.ext import commands
from mio_modello import get_class  # importiamo la funzione get_class dal file mio_modello (entrambi non esistono)
import os
from dotenv import load_dotenv

load_dotenv()

# Diamo i permessi al bot
intents = discord.Intents.default()
intents.message_content = True
# creaimo il bot
bot = commands.Bot(command_prefix='$', intents=intents)
@bot.event
async def on_ready():
    print(f'Bot {bot.user} online')

@bot.command()
async def test(ctx):
    await ctx.send('Test OK')
@bot.command()
async def check(ctx):
    # Verifica se nel messaggio c'e' una immagine e la salva
    immagini = ctx.message.attachments
    if immagini:
        # recuperiamo informazioni delle immagini e poi le salviamo
        for immagine in immagini:
            # recuperiamo il nome del file
            file_name = immagine.filename
            print(file_name)
            # recuperiamo l'url dove e' salvato il file nei server di discord
            file_url = immagine.url
            print(file_url)
            # Salviamo il file dentro la cartella img
            img_path = f"img/{file_name}"
            await immagine.save(img_path)
            
            # chiamo la funzione appena importata
            percentuale, classe = get_class('keras_model.h5', 'labels.txt', f"img/{file_name}")
            if classe == 'Tartufi':
                await ctx.send(" e' commestibile")
            
            if percentuale >= 50:
                await ctx.send(f"L'immagine e' {classe}")
                await ctx.send(f"La percentuale di accuratezza e' {percentuale}")
            else:
                await ctx.send(f"L'immagine non e' riconosciuta con sufficiente accuratezza. Percentuale: {percentuale}")
    else:
        await ctx.send('Non ci sono immagini da salvare')



bot.run(os.getenv('DISCORD_TOKEN'))