"""Module Quixo

Functions:
    * interpréter_la_commande - Génère un interpréteur de commande.
    * formater_entête - Formater la représentation graphique de la légende.
    * formater_le_damier - Formater la représentation graphique du plateau.
    * formater_le_jeu - Formater la représentation graphique d'un jeu.
    * choisir_un_coup - Demander le prochain coup à jouer au joueur.
"""
import argparse


def interpréter_la_commande():
    """Génère un interpréteur de commande.
    Returns:
        Namespace: Un objet Namespace tel que retourné par parser.parse_args().
            Cet objet aura l'attribut «idul» représentant l'idul du joueur.
    """
    parser = argparse.ArgumentParser()

    # Complétez le code ici
    # vous pourriez aussi avoir à ajouter des arguments dans ArgumentParser(...)

    return parser.parse_args()


def formater_entête(joueurs):
    """Formater la représentation graphique de la légende.

    Args:
        joueurs (list): Liste des joueurs.

    Returns:
        str: Chaîne de caractères représentant la légende.
    """
    pass


def formater_le_damier(plateau):
    """Formater la représentation graphique du plateau.

    Args:
        plateau (list): Liste représentant l'état du plateau.

    Returns:
        str: Chaîne de caractères représentant le plateau.
    """
    pass


def formater_le_jeu(joueurs, plateau):
    """Formater la représentation graphique d'un jeu.

    Dois faire usage des fonctions formater_entête et formater_le_damier.

    Args:
        joueurs (list): Liste des joueurs.
        plateau (list): Liste représentant l'état du plateau.

    Returns:
        str: Chaîne de caractères représentant le jeu.
    """
    pass


def choisir_un_coup():
    """Demander le prochain coup à jouer au joueur.

    Returns:
        tuple: Tuple de 2 éléments composé de l'origine du bloc à déplacer et de sa direction.
            L'origine est une liste de 2 entiers [x, y].
            La direction est une chaîne de caractères.

    Examples:
        Donnez la position d'origine du bloc (x,y) :
        Quelle direction voulez-vous insérer? ('haut', 'bas', 'gauche', 'droite') :
    """
    pass
