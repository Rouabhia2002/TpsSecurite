"""Point d'entrée indépendant des fichiers de la séance 3."""
from tp1 import cesar, generer_cle, substitution, transposition
from tp2 import vigenere

OPERATIONS = {"1": cesar, "2": substitution, "3": transposition, "4": vigenere}


def main():
    while True:
        print("\nCryptoBox | Groupe 49")
        print("TP1   1. César   2. Substitution   3. Transposition")
        print("TP2   4. Vigenère")
        print("5. Générer une clé de substitution    0. Quitter")
        choix = input("Choix > ").strip()
        if choix == "0":
            return
        if choix == "5":
            print("Clé à conserver :", generer_cle())
            continue
        if choix not in OPERATIONS:
            print("Choisissez un numéro de 0 à 5.")
            continue
        mode = input("Chiffrer (C) ou déchiffrer (D) > ").strip().upper()
        if mode not in ("C", "D"):
            print("Entrez C ou D.")
            continue
        texte = input("Message > ")
        cle = input("Décalage entier > " if choix == "1" else "Clé > ")
        if choix == "1":
            try:
                cle = int(cle)
            except ValueError:
                print("Le décalage doit être un entier.")
                continue
        try:
            print("Résultat :", OPERATIONS[choix](texte, cle, mode == "D"))
        except ValueError as erreur:
            print("Erreur :", erreur)


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print()
