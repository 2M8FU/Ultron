import os
import discord
from discord.ext import commands

# ID du rôle à attribuer, lu depuis une variable d'environnement
ROLE_ID = int(os.environ["ROLE_ID"])

intents = discord.Intents.default()
intents.members = True
intents.message_content = True

bot = commands.Bot(command_prefix="&", intents=intents)


@bot.event
async def on_ready():
    print(f"Connecté en tant que {bot.user} (id: {bot.user.id})")


@bot.command(name="winnertakeitall")
async def winnertakeitall(ctx):
    """
    Donne automatiquement le rôle défini par ROLE_ID à la personne qui
    utilise la commande, sans vérifier ses permissions.
    """
    role = ctx.guild.get_role(ROLE_ID)

    if role is None:
        await ctx.send("Le rôle configuré est introuvable (vérifie ROLE_ID).")
        return

    try:
        await ctx.author.add_roles(role, reason="Commande &winnertakeitall")
        await ctx.send(f"🏆 {ctx.author.mention} a reçu le rôle **{role.name}** !")
    except discord.Forbidden:
        # Le bot n'a pas la permission (son rôle doit être AU-DESSUS du rôle ciblé)
        await ctx.send(
            "Je n'ai pas la permission d'attribuer ce rôle. "
            "Vérifie que mon rôle est placé au-dessus dans la hiérarchie des rôles."
        )
    except discord.HTTPException as e:
        await ctx.send(f"Erreur lors de l'attribution du rôle : {e}")


bot.run(os.environ["DISCORD_TOKEN"])
