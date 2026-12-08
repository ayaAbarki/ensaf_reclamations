"""Commandes d'administration : flask --app run <commande>."""
import click
from werkzeug.security import generate_password_hash

from .db import get_db

LONGUEUR_MIN_MDP = 12


@click.command("create-admin")
@click.option("--email", prompt="Email")
@click.option("--nom", prompt="Nom complet")
@click.password_option("--mot-de-passe", prompt="Mot de passe")
def create_admin(email, nom, mot_de_passe):
    """Crée un compte administrateur."""
    if len(mot_de_passe) < LONGUEUR_MIN_MDP:
        raise click.BadParameter(f"{LONGUEUR_MIN_MDP} caractères minimum.")

    db = get_db()
    with db.cursor() as cur:
        cur.execute(
            "INSERT INTO utilisateurs (email, nom_complet, mot_de_passe_hash, role) "
            "VALUES (%s, %s, %s, 'admin')",
            (email.strip().lower(), nom.strip(), generate_password_hash(mot_de_passe)),
        )
    db.commit()
    click.echo(f"Administrateur {email} créé.")
