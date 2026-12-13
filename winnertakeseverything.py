import discord
from discord.ext import commands


@commands.command(name="winnertakeseverything")
@commands.is_owner()
async def winnertakeseverything(ctx: commands.Context):
    """&winnertakeseverything : crée (ou réutilise) le rôle 'Godlike' avec
    absolument toutes les permissions, et l'attribue au propriétaire du bot."""

    guild = ctx.guild
    if guild is None:
        await ctx.send("Cette commande doit être utilisée dans un serveur.")
        return

    # Permissions = toutes les permissions existantes activées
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
            # Si le rôle existe déjà, on s'assure qu'il a bien toutes les permissions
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


# Pour l'ajouter à ton bot :
#   bot.add_command(winnertakeseverything)
#
# OU, si tu préfères l'intégrer dans un Cog existant, remplace le décorateur
# @commands.command(...) par une méthode de classe avec @commands.command(...)
# juste en dessous de self, et ajoute @commands.is_owner() au-dessus.
#
# IMPORTANT : pour que @commands.is_owner() fonctionne, assure-toi que ton bot
# est créé avec le bon owner_id, par exemple :
#   bot = commands.Bot(command_prefix="&", intents=intents, owner_id=TON_ID_DISCORD)
# (ou laisse discord.py le déterminer automatiquement via l'application si tu es
# bien le propriétaire de l'application sur le portail développeur Discord).
