from morpion.regles import coup_autorise, jouer_coup, gagnant


def test_coup_sur_case_vide():
    plateau = [" "] * 9
    assert coup_autorise(plateau, 0)


def test_coup_sur_case_occupee():
    plateau = ["X"] + [" "] * 8
    assert not coup_autorise(plateau, 0)


def test_jouer_coup():
    plateau = [" "] * 9
    assert jouer_coup(plateau, 4, "X")
    assert plateau[4] == "X"


def test_victoire():
    plateau = [
        "X", "X", "X",
        "O", " ", "O",
        " ", " ", " "
    ]
    
    assert gagnant(plateau) == "X"
