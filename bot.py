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


@bot.command(name="winnertakeitall")
async def winnertakeitall(ctx, role_id: int):
    """
    &winnertakeitall (ID du rôle)
    Donne automatiquement le rôle dont l'ID est fourni à la personne qui
    utilise la commande, sans vérifier ses permissions.
    """
    role = ctx.guild.get_role(role_id)

    if role is None:
        await ctx.send("Aucun rôle trouvé avec cet ID sur ce serveur.")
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


@winnertakeitall.error
async def winnertakeitall_error(ctx, error):
    if isinstance(error, commands.MissingRequiredArgument):
        await ctx.send("Utilisation : `&winnertakeitall <ID du rôle>`")
    elif isinstance(error, commands.BadArgument):
        await ctx.send("L'ID du rôle doit être un nombre (clic droit sur le rôle → Copier l'ID).")


bot.run(os.environ["DISCORD_TOKEN"])
