import discord
from discord.ext import commands
import os
from dotenv import load_dotenv
import random
import time
from datetime import datetime

def coinflip():
    """Flip a coin and return the result."""
    return random.choice(["Heads", "Tails"])

def roll_dice(sides):
    """Roll a dice with specified number of sides."""
    if sides < 2:
        return "Invalid dice: must have at least 2 sides"
    return random.randint(1, sides)

def choose_option(options):
    """Choose a random option from a list of options."""
    if not options or len(options) < 2:
        return "Please provide at least 2 options"
    return random.choice(options)

def main():
    """Main function to run the Discord bot."""
    load_dotenv()
    
    intents = discord.Intents.default()
    intents.message_content = True
    
    bot = commands.Bot(command_prefix='!', intents=intents)
    
    @bot.event
    async def on_ready():
        print(f'Bot is ready! Logged in as {bot.user}')
    
    @bot.command()
    async def ping(ctx):
        await ctx.send(f'Pong! Latency: {round(bot.latency * 1000)}ms')
    
    @bot.command()
    async def hello(ctx):
        await ctx.send(f'Hello {ctx.author.mention}!')
    
    @bot.command()
    async def info(ctx):
        embed = discord.Embed(title="Bot Info", description="A simple Discord bot", color=0x00ff00)
        embed.add_field(name="Server Count", value=len(bot.guilds), inline=True)
        embed.add_field(name="User Count", value=len(bot.users), inline=True)
        embed.add_field(name="Ping", value=f"{round(bot.latency * 1000)}ms", inline=True)
        await ctx.send(embed=embed)
    
    @bot.command()
    async def flip(ctx):
        result = coinflip()
        await ctx.send(f"The coin landed on: {result}")
    
    @bot.command()
    async def roll(ctx, sides: int = 6):
        result = roll_dice(sides)
        if isinstance(result, str):
            await ctx.send(result)
        else:
            await ctx.send(f"You rolled a {result}")
    
    @bot.command()
    async def choose(ctx, *, options):
        if "," not in options:
            await ctx.send("Please provide options separated by commas")
            return
        choices = [option.strip() for option in options.split(",")]
        result = choose_option(choices)
        await ctx.send(f"I choose: {result}")
    
    @bot.command()
    async def joke(ctx):
        jokes = [
            "Why don't scientists trust atoms? Because they make up everything!",
            "Why did the scarecrow win an award? He was outstanding in his field!",
            "Why don't eggs tell jokes? They'd crack each other up!",
            "What do you call a fake noodle? An impasta!",
            "Why did the math book look so sad? Because it had too many problems!"
        ]
        await ctx.send(random.choice(jokes))
    
    @bot.command()
    async def userinfo(ctx, member: discord.Member = None):
        member = member or ctx.author
        embed = discord.Embed(title="User Information", color=member.color)
        embed.add_field(name="Name", value=member.name, inline=True)
        embed.add_field(name="ID", value=member.id, inline=True)
        embed.add_field(name="Joined", value=member.joined_at.strftime("%Y-%m-%d"), inline=True)
        embed.add_field(name="Account Created", value=member.created_at.strftime("%Y-%m-%d"), inline=True)
        embed.set_thumbnail(url=member.display_avatar.url)
        await ctx.send(embed=embed)
    
    @bot.command()
    async def serverinfo(ctx):
        guild = ctx.guild
        embed = discord.Embed(title="Server Information", color=0x00ff00)
        embed.add_field(name="Server Name", value=guild.name, inline=True)
        embed.add_field(name="Member Count", value=guild.member_count, inline=True)
        embed.add_field(name="Created", value=guild.created_at.strftime("%Y-%m-%d"), inline=True)
        embed.add_field(name="Owner", value=guild.owner.name, inline=True)
        if guild.icon:
            embed.set_thumbnail(url=guild.icon.url)
        await ctx.send(embed=embed)
    
    @bot.command()
    async def avatar(ctx, member: discord.Member = None):
        member = member or ctx.author
        embed = discord.Embed(title=f"{member.name}'s Avatar")
        embed.set_image(url=member.display_avatar.url)
        await ctx.send(embed=embed)
    
    @bot.command()
    async def poll(ctx, question, *options):
        if len(options) < 2:
            await ctx.send("Please provide at least 2 options for the poll")
            return
        if len(options) > 10:
            await ctx.send("Please provide no more than 10 options")
            return
        
        emojis = ["1️⃣", "2️⃣", "3️⃣", "4️⃣", "5️⃣", "6️⃣", "7️⃣", "8️⃣", "9️⃣", "🔟"]
        
        embed = discord.Embed(title="Poll", description=question, color=0x00ff00)
        for i, option in enumerate(options):
            embed.add_field(name=f"{emojis[i]} {option}", value="", inline=False)
        
        poll_message = await ctx.send(embed=embed)
        
        for i in range(len(options)):
            await poll_message.add_reaction(emojis[i])
    
    @bot.command()
    async def kick(ctx, member: discord.Member, *, reason="No reason provided"):
        if not ctx.author.guild_permissions.kick_members:
            await ctx.send("You don't have permission to kick members")
            return
        try:
            await member.kick(reason=reason)
            await ctx.send(f"{member.name} has been kicked. Reason: {reason}")
        except:
            await ctx.send("I don't have permission to kick this user")
    
    @bot.command()
    async def ban(ctx, member: discord.Member, *, reason="No reason provided"):
        if not ctx.author.guild_permissions.ban_members:
            await ctx.send("You don't have permission to ban members")
            return
        try:
            await member.ban(reason=reason)
            await ctx.send(f"{member.name} has been banned. Reason: {reason}")
        except:
            await ctx.send("I don't have permission to ban this user")
    
    @bot.command()
    async def clear(ctx, amount: int):
        if not ctx.author.guild_permissions.manage_messages:
            await ctx.send("You don't have permission to delete messages")
            return
        if amount < 1 or amount > 100:
            await ctx.send("Please specify a number between 1 and 100")
            return
        try:
            deleted = await ctx.channel.purge(limit=amount + 1)
            await ctx.send(f"Deleted {len(deleted) - 1} messages", delete_after=5)
        except:
            await ctx.send("I don't have permission to delete messages in this channel")
    
    @bot.command()
    async def help_commands(ctx):
        embed = discord.Embed(title="Bot Commands", description="Here are all available commands:", color=0x00ff00)
        embed.add_field(name="!ping", value="Check bot latency", inline=False)
        embed.add_field(name="!hello", value="Get a greeting", inline=False)
        embed.add_field(name="!info", value="Get bot information", inline=False)
        embed.add_field(name="!flip", value="Flip a coin", inline=False)
        embed.add_field(name="!roll [sides]", value="Roll a dice", inline=False)
        embed.add_field(name="!choose [options]", value="Let the bot choose for you", inline=False)
        embed.add_field(name="!joke", value="Get a random joke", inline=False)
        embed.add_field(name="!userinfo [user]", value="Get user information", inline=False)
        embed.add_field(name="!serverinfo", value="Get server information", inline=False)
        embed.add_field(name="!avatar [user]", value="Get user's avatar", inline=False)
        embed.add_field(name="!poll [question] [options]", value="Create a poll", inline=False)
        embed.add_field(name="!kick [user] [reason]", value="Kick a user", inline=False)
        embed.add_field(name="!ban [user] [reason]", value="Ban a user", inline=False)
        embed.add_field(name="!clear [amount]", value="Delete messages", inline=False)
        embed.add_field(name="!help", value="Show this help message", inline=False)
        await ctx.send(embed=embed)
    
    token = os.getenv('DISCORD_TOKEN')
    if not token:
        print("Error: DISCORD_TOKEN not found in .env file")
        print("Please create a .env file with your bot token:")
        print("DISCORD_TOKEN=your_bot_token_here")
        exit(1)
    
    bot.run(token)

if __name__ == "__main__":
    main()
