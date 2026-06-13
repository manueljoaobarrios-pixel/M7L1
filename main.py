import discord
from discord.ext import commands
from model import predict_image
import requests
intems = discord.Intents.default()
intems.message_content = True
client = commands.Bot(command_prefix='!', intents=intems)
@client.event
async def on_ready():
    print('Bot is ready')
@client.command()
async def ping(ctx):
    await ctx.send('Pong!')
@client.command()
async def predict(ctx, image_url):
    # Download the image from the provided URL
    response = requests.get(image_url)
    if response.status_code == 200:
        with open("1.jpg", "wb") as f:
            f.write(response.content)
        
        # Call the predict_image function from model.py
        class_name, confidence_score = predict_image("model.h5", "1.jpg", "labels.txt")
        
        # Send the prediction result back to Discord
        await ctx.send(f"Predicted Class: {class_name}\nConfidence Score: {confidence_score:.2f}")
    else:
        await ctx.send("Failed to download the image. Please check the URL.")
