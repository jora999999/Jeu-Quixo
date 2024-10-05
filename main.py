"""Jeu Quixo

Ce programme permet de joueur au jeu Quixo.
"""
from api import initialiser_partie, jouer_un_coup
from quixo import (
    interpréter_la_commande,
    formater_le_jeu,
    choisir_un_coup,
)

# Mettre ici votre secret récupérer depuis le site de PAX
SECRET = ""


if __name__ == "__main__":
    args = interpréter_la_commande()
    id_partie, joueurs, plateau = initialiser_partie(args.idul, SECRET)
    while True:
        # Afficher la partie
        print(formater_le_jeu(joueurs, plateau))
        # Demander au joueur de choisir son prochain coup
        origine, direction = choisir_un_coup()
        # Envoyez le coup au serveur
        id_partie, joueurs, plateau = jouer_un_coup(
            id_partie,
            origine,
            direction,
            args.idul,
            SECRET,
        )
