"""Petit jeu : devine le nombre mystérieux."""

import random


def jouer() -> None:
    nombre_secret = random.randint(1, 100)
    tentatives = 0

    print("🎮 Devine le nombre entre 1 et 100 !")

    while True:
        try:
            proposition = int(input("Ton nombre : "))
        except ValueError:
            print("Merci d’entrer un nombre entier.")
            continue

        tentatives += 1

        if proposition < nombre_secret:
            print("Plus grand !")
        elif proposition > nombre_secret:
            print("Plus petit !")
        else:
            print(f"Bravo ! Tu as trouvé {nombre_secret} en {tentatives} tentative(s).")
            break


if __name__ == "__main__":
    jouer()
