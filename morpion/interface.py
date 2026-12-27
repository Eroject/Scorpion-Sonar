from morpion.regles import coup_autorise, jouer_coup, gagnant


def afficher_plateau(plateau):
    for i in range(0, 9, 3):
        print(" | ".join(plateau[i:i+3]))
        if i < 6:
            print("---------")


def lancer_jeu():
    plateau = [" "] * 9
    joueur = "X"

    while True:
        afficher_plateau(plateau)
        case = int(input(f"Joueur {joueur}, choisissez une case (0-8) : "))

        if not jouer_coup(plateau, case, joueur):
            print("Coup invalide !")
            continue

        if gagnant(plateau):
            afficher_plateau(plateau)
            print(f"Le joueur {joueur} a gagné !")
            break

        if " " not in plateau:
            print("Match nul !")
            break

        joueur = "O" if joueur == "X" else "X"
