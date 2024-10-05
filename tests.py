"""Tests Quixo

Ce module contient des tests unitaires pour le projet Quixo.
"""
from quixo import formater_le_damier, formater_le_jeu, formater_entête


def test_formater_entête():
    """Test de la fonction formater_entête."""
    joueurs = ["josmi42", "automate"]

    attendu = (
        "Légende:\n"
        "   X=josmi42\n"
        "   O=automate\n"
    )

    résultat = formater_entête(joueurs)

    assert résultat == attendu, "Échec du test de formater_entête"


def test_formater_le_damier_pour_une_nouvelle_partie():
    """Test de la fonction formater_le_damier pour une nouvelle partie."""
    plateau = [
        [" ", " ", " ", " ", " "],
        [" ", " ", " ", " ", " "],
        [" ", " ", " ", " ", " "],
        [" ", " ", " ", " ", " "],
        [" ", " ", " ", " ", " "],
    ]

    attendu = (
        "   -------------------\n"
        "1 |   |   |   |   |   |\n"
        "  |---|---|---|---|---|\n"
        "2 |   |   |   |   |   |\n"
        "  |---|---|---|---|---|\n"
        "3 |   |   |   |   |   |\n"
        "  |---|---|---|---|---|\n"
        "4 |   |   |   |   |   |\n"
        "  |---|---|---|---|---|\n"
        "5 |   |   |   |   |   |\n"
        "--|---|---|---|---|---|\n"
        "  | 1   2   3   4   5 |\n"
    )

    résultat = formater_le_damier(plateau)

    assert résultat == attendu, "Échec du test de formater_le_damier pour une nouvelle partie"


def test_formater_le_jeu_pour_une_nouvelle_partie():
    """Test de la fonction formater_le_jeu pour une nouvelle partie."""
    joueurs = ["josmi42", "automate"]
    plateau = [
        [" ", " ", " ", " ", " "],
        [" ", " ", " ", " ", " "],
        [" ", " ", " ", " ", " "],
        [" ", " ", " ", " ", " "],
        [" ", " ", " ", " ", " "],
    ]

    attendu = (
        "Légende:\n"
        "   X=josmi42\n"
        "   O=automate\n"
        "   -------------------\n"
        "1 |   |   |   |   |   |\n"
        "  |---|---|---|---|---|\n"
        "2 |   |   |   |   |   |\n"
        "  |---|---|---|---|---|\n"
        "3 |   |   |   |   |   |\n"
        "  |---|---|---|---|---|\n"
        "4 |   |   |   |   |   |\n"
        "  |---|---|---|---|---|\n"
        "5 |   |   |   |   |   |\n"
        "--|---|---|---|---|---|\n"
        "  | 1   2   3   4   5 |\n"
    )

    résultat = formater_le_jeu(joueurs, plateau)

    assert résultat == attendu, "Échec du test de formater_le_jeu pour une nouvelle partie"


def test_formater_le_jeu_pour_une_partie_avancée():
    """Test de la fonction formater_le_jeu pour une partie avancée."""
    joueurs = ["josmi42", "automate"]
    plateau = [
        [" ", " ", "X", " ", " "],
        [" ", " ", " ", " ", " "],
        [" ", " ", " ", " ", "O"],
        [" ", " ", " ", " ", " "],
        [" ", " ", " ", " ", " "],
    ]

    attendu = (
        "Légende:\n"
        "   X=josmi42\n"
        "   O=automate\n"
        "   -------------------\n"
        "1 |   |   | X |   |   |\n"
        "  |---|---|---|---|---|\n"
        "2 |   |   |   |   |   |\n"
        "  |---|---|---|---|---|\n"
        "3 |   |   |   |   | O |\n"
        "  |---|---|---|---|---|\n"
        "4 |   |   |   |   |   |\n"
        "  |---|---|---|---|---|\n"
        "5 |   |   |   |   |   |\n"
        "--|---|---|---|---|---|\n"
        "  | 1   2   3   4   5 |\n"
    )

    résultat = formater_le_jeu(joueurs, plateau)

    assert résultat == attendu, "Échec du test de formater_le_jeu pour une partie avancée"



if __name__ == "__main__":
    test_formater_entête()
    print("Test de formater_entête pour une nouvelle partie réussi")
    test_formater_le_damier_pour_une_nouvelle_partie()
    print("Test de formater_le_damier pour une nouvelle partie réussi")
    test_formater_le_jeu_pour_une_nouvelle_partie()
    print("Test de formater_le_jeu pour une nouvelle partie réussi")
    test_formater_le_jeu_pour_une_partie_avancée()
    print("Test de formater_le_jeu pour une partie avancée réussi")
