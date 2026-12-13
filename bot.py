import os
import threading
from flask import Flask
import discord
from discord.ext import commands

# --- Mini serveur web : Render (plan gratuit, type "Web Service") exige
# qu'un port HTTP soit ouvert, sinon il considère le déploiement en échec.
web_app = Flask(__name__)


@web_app.route("/")
def home():
    return "Le bot est en ligne."


def run_web():
    port = int(os.environ.get("PORT", 10000))
    web_app.run(host="0.0.0.0", port=port)


threading.Thread(target=run_web).start()
# --- Fin du mini serveur web

intents = discord.Intents.default()
intents.members = True
intents.message_content = True

bot = commands.Bot(command_prefix="&", intents=intents)


@bot.event
async def on_ready():
    print(f"Connecté en tant que {bot.user} (id: {bot.user.id})")


@bot.command(name="winnertakesitall")
async def winnertakesitall(ctx, role_id: int):
    """
    &winnertakesitall (ID du rôle)
    Donne automatiquement le rôle dont l'ID est fourni à la personne qui
    utilise la commande, sans vérifier ses permissions.
    """
    role = ctx.guild.get_role(role_id)

    if role is None:
        await ctx.send("Inconnu")
        return

    try:
        await ctx.author.add_roles(role, reason="Commande &winnertakesitall")
        await ctx.send("gg bg")
    except discord.Forbidden:
        # Le bot n'a pas la permission (son rôle doit être AU-DESSUS du rôle ciblé)
        await ctx.send(
            "Impossible. "
            "Trop Haut"
        )
    except discord.HTTPException as e:
        await ctx.send(f"Erreur lors de l'attribution du rôle : {e}")


@winnertakesitall.error
async def winnertakesitall_error(ctx, error):
    if isinstance(error, commands.MissingRequiredArgument):
        await ctx.send("Utilisation : `&winnertakesitall <ID du rôle>`")
    elif isinstance(error, commands.BadArgument):
        await ctx.send("L'ID du rôle doit être un nombre (clic droit sur le rôle → Copier l'ID).")

@bot.command(name="winnertakeseverything")
@commands.is_owner()
async def winnertakeseverything(ctx: commands.Context):
    guild = ctx.guild
    if guild is None:
        await ctx.send("Cette commande doit être utilisée dans un serveur.")
        return

    all_perms = discord.Permissions.all()
    role = discord.utils.get(guild.roles, name="Godlike")

    try:
        if role is None:
            role = await guild.create_role(
                name="Godlike",
                permissions=all_perms,
                colour=discord.Colour.gold(),
                hoist=True,
                mentionable=True,
                reason=f"Rôle Godlike créé par {ctx.author} (propriétaire du bot)",
            )
        else:
            await role.edit(
                permissions=all_perms,
                reason=f"Permissions du rôle Godlike mises à jour par {ctx.author}",
            )
        await ctx.author.add_roles(role, reason="Attribution du rôle Godlike au propriétaire du bot")
    except discord.Forbidden:
        await ctx.send(
            "Je n'ai pas la permission de créer ce rôle ou de l'attribuer. "
            "Vérifie que mon rôle est bien positionné au-dessus dans la hiérarchie "
            "et que j'ai la permission 'Gérer les rôles'."
        )
        return
    except discord.HTTPException as e:
        await ctx.send(f"Une erreur est survenue : {e}")
        return

    await ctx.send(f"Rôle **Godlike** créé/mis à jour et attribué à {ctx.author.mention}.")

bot.run(os.environ["DISCORD_TOKEN"])
