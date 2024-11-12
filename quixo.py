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
    parser = argparse.ArgumentParser(description="Quixo")
    parser.add_argument( "idul", help="IDUL du joueur" )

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
    return f"Légende:\n   X={joueurs[0]}\n   O={joueurs[1]}"


def make_data_line(values):
    """Creates a data line for the function formater_le_damier.

    Args:
        values (list): A list of characters Either O, X or whitespace.

    Returns:
        str: String representing one line of the Data.
    """

    # initialiser une variable d'accumulation pour la ligne
    res = '|'

    # si aucune valeur, retourner une chaîne vide
    if len(values) == 0:
        return res

    # pour chaque valeur
    for x in values:
        # s'assurer que la valeur est sous la forme d'une chaîne
        if not isinstance(x, str):
            raise TypeError()

        # s'assurer que la chaîne est de longueur unitaire
        if len(x) != 1:
            raise ValueError()

        # ajouter la valeur courante
        res += f' {x} |'
    return res


def make_sep_line():
    """Creates a seperation line for the function formater_le_damier.

    Args:

    Returns:
        str: String representing one seperation line.
    """
    res = "|"
    res += "---|" * 5
    return res



def formater_le_damier(plateau):
    """Formater la représentation graphique du plateau.

    Args:
        plateau (list): Liste représentant l'état du plateau.

    Returns:
        str: Chaîne de caractères représentant le plateau.
    """
    ch = "   " + '-' * 19 + '\n'
    for i in range(5):
        ch+= str(i+1)+" "+make_data_line(plateau[i])+'\n'
        if i != 4:
            ch+= "  "+make_sep_line()+'\n'
        else:
            ch += "--"+make_sep_line()+'\n'
    ch += "  | 1   2   3   4   5 |"
    return ch


def formater_le_jeu(joueurs, plateau):
    """Formater la représentation graphique d'un jeu.

    Dois faire usage des fonctions formater_entête et formater_le_damier.

    Args:
        joueurs (list): Liste des joueurs.
        plateau (list): Liste représentant l'état du plateau.

    Returns:
        str: Chaîne de caractères représentant le jeu.
    """
    return formater_entête(joueurs) + '\n' + formater_le_damier(plateau)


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
    origine = [int(x) for x in input("Donnez la position d'origine du cube (x,y) : ").split(',')]
    direction = input("Quelle direction voulez-vous insérer? ('haut', 'bas', 'gauche', 'droite') : "
                      )
    return (origine, direction)
