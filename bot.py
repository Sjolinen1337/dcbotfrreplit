import discord
from discord.ext import commands
import requests
import asyncio
import random

# -------------------------------
# Dina automatiska svar
# -------------------------------
auto_responses = {
    "hej micke": "Ja det är jag som är Micke",
    "vad bildas mellan vägen och däcket": "Luft",
    "men micke": "Vad roligt att ni säger mitt namn",
    "fickspegel": "Bästa sättet å leta efter mask",
    "buss": "Bussar är det jag springer framför",
    "gröt": "Gröt slukar jag på under 2min",
    "iphone 4": "Bästa mobilen att spela subway surfers på",
    "tycker du det känns bra": "Det känns faktiskt väldigt bra gör de",
    "kalkylator": "Katalysator",
    "årjäng": "Bästa staden att bo i, inte ett dugg fel",
    "säg ett skämt": "Jag",
    "inavel": "Vem? Jag?",
    "molly": "Finns inget bättre än hennes öron",
    "kaminrör": "Ett varmt kaminrör och subway surfers slår fan inte fel",
    "en te": "Får jag va med?",
    "ljuskopp": "Bästa stället och dumpa lastet i",
    "nej neger": "jag är inte svart, jag är ju vit",
    "varför vill du inte bo i denna lägenheten": "Jag ska ha klass och stil",
    "krig": "https://cdn.discordapp.com/attachments/1348666435756490805/1444104343929487435/raw.png"
}

# -------------------------------
# Ämnen + dumma 12-årings-svar
# -------------------------------
topics = {
    "mat": {
        "keywords": ["mat", "pizza", "hamburgare", "pasta", "äta", "hungrig", "snacks", "godis"],
        "responses": [
            "Jag åt nästan samma sak igår!",
            "Jag blev hungrig nu… tack.",
            "Kan du spara lite till mig?",
            "Jag äter allt, även det där.",
            "Det låter gott men jag orkar inte tugga."
        ]
    },
    "bf": {
        "keywords": ["battlefield", "bf6", "bf"],
        "responses": [
            "Får jag va med och panga?",
            "Jag kan spela också",
            "Kan man spela battlefield på iphone 4?",
        ]
    },
    "spel": {
        "keywords": ["spela", "game", "spel", "fortnite", "minecraft", "roblox", "cs", "battlefield", "bf6", "bf"],
        "responses": [
            "jag har en iphone 4",
            "Skynda in",
            "Jag, Micke är bra på subway surfers",
            "Vill någon vara med på subway surfers?"
        ]
        
    },
    "skola": {
        "keywords": ["skola", "läxa", "prov", "lektion", "plugga"],
        "responses": [
            "Jag gjorde inte läxan… igen.",
            "Jag fattade noll på lektionen idag.",
            "Kan vi ta rast istället?",
            "Jag skriver bara mitt namn och lämnar in.",
            "Matte gav mig hjärnskada."
        ]
    },
    "djur": {
        "keywords": ["hund", "djur", "råtta"],
        "responses": [
            "Ja har en dammråtta",
            "Mollys öron😍",
        ]
    },
    "bilar": {
        "keywords": ["bil", "motor", "hjul", "växel", "köra"],
        "responses": [
            "Jag körde molly på vespan",
            "Jag har en dammsugare"
        ]
    },
    "hockey": {
        "keywords": ["hockey", "färjestad", "puck"],
        "responses": [
            "Heja Säffle fotboll",
            "Jag kan också spela hockey",
            "Jag spelar för färjestad"
        ]
    }
}

# -------------------------------
# Discord intents
# -------------------------------
intents = discord.Intents.default()
intents.message_content = True
intents.voice_states = True

bot = commands.Bot(command_prefix="!", intents=intents)

# -------------------------------
# Voicechat-kommandon
# -------------------------------
@bot.command()
async def bra(ctx):
    if ctx.author.voice is None:
        return await ctx.send("Du måste vara i en voice channel först!")

    voice_channel = ctx.author.voice.channel
    vc = await voice_channel.connect()

    audio = discord.FFmpegPCMAudio("ljud.mp3")
    vc.play(audio)

    while vc.is_playing():
        await asyncio.sleep(0.5)

    await vc.disconnect()


@bot.command()
async def tufft(ctx):
    if ctx.author.voice is None:
        return await ctx.send("Du måste vara i en voice channel först!")

    voice_channel = ctx.author.voice.channel
    vc = await voice_channel.connect()

    audio = discord.FFmpegPCMAudio("Bra.mp3")
    vc.play(audio)

    while vc.is_playing():
        await asyncio.sleep(0.5)

    await vc.disconnect()

# -------------------------------
# När botten startar
# -------------------------------
@bot.event
async def on_ready():
    await bot.change_presence(
        status=discord.Status.online,
        activity=discord.Game("Spelar Subway Surfers")
    )
    print(f"{bot.user} är redo för slaveri")



    # -------------------------------
# Micke Facts
# -------------------------------
micke_facts = [
    "Jag åt kokande gröt på 2 minuter en gång",
    "Jag hoppade framför bussen för att jag var sen",
    "Jag dumpa lastet i ljuskoppen",
    "Jag spelar subway surfers på min iphone 4",
    "Jag älskar att sniffa molly i öronen",
    "Jag har använt en fickspegel för att leta mask",
    "Jag brukar dra på kaminröret när de är kallt",
]

@bot.command()
async def micke(ctx):
    """Fakta om Micke"""
    fact = random.choice(micke_facts)
    await ctx.send(fact)


# -------------------------------
# Botten svarar med ämnes-logik
# -------------------------------
@bot.event
async def on_message(message):
    if message.author == bot.user:
        return

    msg = message.content.lower()

    # 1. Fördefinierade svar
    if msg in auto_responses:
        await message.channel.send(auto_responses[msg])
        return

    # 2. Kolla vilket ämne meddelandet handlar om
    chosen_topic = None
    for topic, data in topics.items():
        for keyword in data["keywords"]:
            if keyword in msg:
                chosen_topic = topic
                break
        if chosen_topic:
            break

    # 3. Om ämne hittas → svara inom ämnet
    if chosen_topic:
        await message.channel.send(random.choice(topics[chosen_topic]["responses"]))
    

    # 5. Kommandon ska fungera
    await bot.process_commands(message)

# -------------------------------
# Lägg till nya autosvar
# -------------------------------
@bot.command()
async def läggtill(ctx, trigger: str, *, svar: str):
    auto_responses[trigger.lower()] = svar
    await ctx.send(f"La till nytt svar: **{trigger} → {svar}**")

# -------------------------------
# Väderkommando
# -------------------------------
@bot.command()
async def väder(ctx):
    lat = 59.208
    lon = 12.331
    url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true&timezone=Europe/Stockholm"
    
    try:
        resp = requests.get(url).json()
        temp = resp["current_weather"]["temperature"]
        await ctx.send(f"Vädret i Årjäng: {temp}°C")
    except Exception as e:
        print("Fel vid väderhämtning:", e)
        await ctx.send("Kunde inte hämta vädret just nu 😕")

# -------------------------------
# Starta botten
# -------------------------------
bot.run("")