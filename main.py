
import unicodedata
from collections import Counter
from pathlib import Path


# =========================================================
# CRYPTOBOX - TP2 : VIGENERE
# =========================================================

BASE_DIR = Path(__file__).resolve().parent


# =========================================================
# 1. PREPARATION DU TEXTE
# =========================================================

def remove_accents(text):
    """Supprime les accents."""
    normalized = unicodedata.normalize("NFD", text)

    return "".join(
        char for char in normalized
        if unicodedata.category(char) != "Mn"
    )


def normalize_text(text):
    """Convertit le texte en majuscules et supprime les accents."""
    return remove_accents(text).upper()


def get_letters(text):
    """Garde uniquement les lettres de A a Z."""
    text = normalize_text(text)

    return "".join(
        char for char in text
        if 'A' <= char <= 'Z'
    )


# =========================================================
# 2. CHIFFREMENT DE VIGENERE
# =========================================================

def vigenere_encrypt(message, key):

    message = normalize_text(message)
    key = get_letters(key)

    if not key:
        raise ValueError("La cle doit contenir des lettres.")

    result = ""
    key_index = 0

    for char in message:

        if 'A' <= char <= 'Z':

            message_value = ord(char) - ord('A')

            key_value = ord(
                key[key_index % len(key)]
            ) - ord('A')

            encrypted_value = (
                message_value + key_value
            ) % 26

            result += chr(encrypted_value + ord('A'))

            # La cle avance uniquement sur les lettres
            key_index += 1

        else:
            # On conserve espaces, chiffres et ponctuation
            result += char

    return result


# =========================================================
# 3. DECHIFFREMENT DE VIGENERE
# =========================================================

def vigenere_decrypt(ciphertext, key):

    ciphertext = normalize_text(ciphertext)
    key = get_letters(key)

    if not key:
        raise ValueError("La cle doit contenir des lettres.")

    result = ""
    key_index = 0

    for char in ciphertext:

        if 'A' <= char <= 'Z':

            cipher_value = ord(char) - ord('A')

            key_value = ord(
                key[key_index % len(key)]
            ) - ord('A')

            decrypted_value = (
                cipher_value - key_value
            ) % 26

            result += chr(decrypted_value + ord('A'))

            key_index += 1

        else:
            result += char

    return result


# =========================================================
# 4. ANALYSE FREQUENTIELLE
# =========================================================

def find_key(ciphertext, key_length):
    """
    Retrouve une cle Vigenere lorsque sa longueur est connue.

    Methode :
    - Garder uniquement les lettres.
    - Diviser le texte en colonnes.
    - Trouver la lettre la plus frequente.
    - Supposer que cette lettre correspond a E.
    - Calculer le decalage.
    """

    letters = get_letters(ciphertext)

    if key_length <= 0:
        raise ValueError(
            "La longueur de la cle doit etre positive."
        )

    if len(letters) < key_length:
        raise ValueError(
            f"Texte trop court : {len(letters)} lettres "
            f"disponibles pour une cle de {key_length} lettres."
        )

    key = ""

    print("\n--- ANALYSE DES COLONNES ---")

    for column_index in range(key_length):

        # Extraction des lettres de la colonne
        column = letters[column_index::key_length]

        if not column:
            raise ValueError(
                f"La colonne {column_index + 1} est vide."
            )

        # Calcul des frequences
        frequencies = Counter(column)

        # Lettre la plus frequente
        most_common_letter = frequencies.most_common(1)[0][0]

        # Conversion en valeurs numeriques
        encrypted_value = (
            ord(most_common_letter) - ord('A')
        )

        e_value = ord('E') - ord('A')

        # Calcul du decalage
        shift = (encrypted_value - e_value) % 26

        # Conversion du decalage en lettre
        key_letter = chr(shift + ord('A'))

        key += key_letter

        print(
            f"Colonne {column_index + 1}: "
            f"lettre frequente = {most_common_letter}, "
            f"decalage = {shift}, "
            f"lettre de cle = {key_letter}"
        )

    return key


# =========================================================
# 5. CASSEUR AUTOMATIQUE
# =========================================================

def break_vigenere(ciphertext, key_length):

    letters = get_letters(ciphertext)

    print("\n========== DIAGNOSTIC ==========")
    print("Nombre de caracteres :", len(ciphertext))
    print("Nombre de lettres A-Z :", len(letters))
    print("Longueur de cle demandee :", key_length)

    if len(letters) < key_length:
        raise ValueError(
            "Le fichier ne contient pas assez de lettres. "
            "Verifie que le texte chiffre complet est present."
        )

    # Recherche de la cle
    key = find_key(ciphertext, key_length)

    # Dechiffrement avec la cle trouvee
    plaintext = vigenere_decrypt(ciphertext, key)

    return key, plaintext


# =========================================================
# 6. BONUS : LONGUEUR DE CLE INCONNUE
# =========================================================

def bonus_unknown_length(ciphertext):

    print("\n===================================")
    print("       BONUS : LONGUEUR INCONNUE")
    print("===================================")

    for length in range(2, 11):

        try:

            key, plaintext = break_vigenere(
                ciphertext, length
            )

            print("\nLongueur testee :", length)
            print("Cle trouvee :", key)

            print("\nDebut du texte dechiffre :")
            print(plaintext[:350])

            print("\n" + "-" * 55)

        except ValueError as error:

            print(
                f"Longueur {length} impossible : {error}"
            )


# =========================================================
# 7. LECTURE DES FICHIERS
# =========================================================

def read_file(filename):

    # Enlever les guillemets eventuels
    filename = filename.strip().strip('"').strip("'")

    path = Path(filename).expanduser()

    # Si le chemin n'est pas absolu,
    # on le cherche depuis le dossier du projet.
    if not path.is_absolute():
        path = BASE_DIR / path

    path = path.resolve()

    if not path.exists():
        raise FileNotFoundError(
            f"Fichier introuvable : {path}"
        )

    if not path.is_file():
        raise ValueError(
            f"Le chemin indique un dossier et non un fichier : {path}"
        )

    # utf-8-sig gere aussi les fichiers avec BOM
    content = path.read_text(encoding="utf-8-sig")

    if not content.strip():
        raise ValueError(
            f"Le fichier est vide : {path}"
        )

    print("\nFichier charge avec succes !")
    print("Chemin :", path)
    print("Caracteres :", len(content))
    print("Lettres A-Z :", len(get_letters(content)))

    return content


# =========================================================
# 8. SAUVEGARDE DU RESULTAT
# =========================================================

def save_result(filename, content):

    path = BASE_DIR / filename

    path.parent.mkdir(parents=True, exist_ok=True)

    path.write_text(content, encoding="utf-8")

    print("\nResultat sauvegarde dans :", path)


# =========================================================
# 9. TESTS AUTOMATIQUES
# =========================================================

def run_tests():

    print("\n========== TESTS AUTOMATIQUES ==========")

    # TEST 1
    message1 = "ATTAQUE A L'AUBE"
    key1 = "CLE"

    encrypted1 = vigenere_encrypt(message1, key1)

    expected1 = "CEXCBYG L P'CFFG"

    print("\nTest 1")
    print("Message :", message1)
    print("Cle :", key1)
    print("Resultat :", encrypted1)
    print("Attendu :", expected1)

    assert encrypted1 == expected1

    decrypted1 = vigenere_decrypt(encrypted1, key1)

    assert decrypted1 == message1

    # TEST 2
    message2 = "LA CLE, 14H"
    key2 = "TP"

    encrypted2 = vigenere_encrypt(message2, key2)

    expected2 = "EP VAX, 14W"

    print("\nTest 2")
    print("Message :", message2)
    print("Cle :", key2)
    print("Resultat :", encrypted2)
    print("Attendu :", expected2)

    assert encrypted2 == expected2

    decrypted2 = vigenere_decrypt(encrypted2, key2)

    assert decrypted2 == message2

    # TEST ACCENTS ET PONCTUATION
    message3 = "Clé à l'école !"
    encrypted3 = vigenere_encrypt(message3, "CLE")

    print("\nTest 3 : accents")
    print("Message :", message3)
    print("Resultat :", encrypted3)

    assert normalize_text(message3) == "CLE A L'ECOLE !"

    print("\nTous les tests sont reussis !")


# =========================================================
# 10. AFFICHAGE DES RESULTATS
# =========================================================

def display_result(key, plaintext):

    print("\n===================================")
    print("          RESULTAT DU CASSEUR")
    print("===================================")

    print("\nCle trouvee :", key)

    print("\nTexte dechiffre :")
    print(plaintext)

    print("\n===================================")

    save = input(
        "\nVoulez-vous sauvegarder le resultat ? (o/n) : "
    ).strip().lower()

    if save == "o":

        save_result(
            "resultats/dechiffrement.txt",
            "CLE TROUVEE : " + key + "\n\n" + plaintext
        )


# =========================================================
# 11. MENU PRINCIPAL
# =========================================================

def main():

    while True:

        print("\n")
        print("=" * 48)
        print("                 CRYPTOBOX")
        print("              TP2 - VIGENERE")
        print("=" * 48)

        print("1. Chiffrer un message")
        print("2. Dechiffrer un message")
        print("3. Casser Vigenere (longueur connue)")
        print("4. Bonus (longueur inconnue)")
        print("5. Executer les tests")
        print("6. Diagnostiquer un fichier")
        print("7. Quitter")

        print("=" * 48)

        choice = input("Votre choix : ").strip()

        try:

            # ---------------------------------------------
            # OPTION 1 : CHIFFREMENT
            # ---------------------------------------------

            if choice == "1":

                message = input("\nMessage : ")
                key = input("Cle : ")

                result = vigenere_encrypt(message, key)

                print("\nMessage chiffre :")
                print(result)

            # ---------------------------------------------
            # OPTION 2 : DECHIFFREMENT
            # ---------------------------------------------

            elif choice == "2":

                message = input("\nMessage chiffre : ")
                key = input("Cle : ")

                result = vigenere_decrypt(message, key)

                print("\nMessage dechiffre :")
                print(result)

            # ---------------------------------------------
            # OPTION 3 : CASSEUR
            # ---------------------------------------------

            elif choice == "3":

                print("\n--- CASSEUR VIGENERE ---")

                filename = input(
                    "Chemin du fichier : "
                )

                ciphertext = read_file(filename)

                key_length = int(
                    input("Longueur de la cle : ")
                )

                key, plaintext = break_vigenere(
                    ciphertext, key_length
                )

                display_result(key, plaintext)

            # ---------------------------------------------
            # OPTION 4 : BONUS
            # ---------------------------------------------

            elif choice == "4":

                print("\n--- BONUS ---")

                filename = input(
                    "Chemin du fichier bonus : "
                )

                ciphertext = read_file(filename)

                bonus_unknown_length(ciphertext)

            # ---------------------------------------------
            # OPTION 5 : TESTS
            # ---------------------------------------------

            elif choice == "5":

                run_tests()

            # ---------------------------------------------
            # OPTION 6 : DIAGNOSTIC FICHIER
            # ---------------------------------------------

            elif choice == "6":

                filename = input(
                    "\nChemin du fichier a verifier : "
                )

                content = read_file(filename)

                print("\n--- DIAGNOSTIC TERMINE ---")
                print("Apercu du texte :")
                print(content[:300])

            # ---------------------------------------------
            # OPTION 7 : QUITTER
            # ---------------------------------------------

            elif choice == "7":

                print("\nMerci d'avoir utilise CryptoBox !")
                break

            else:

                print("\nChoix invalide. Reessayez.")

        except ValueError as error:

            print("\nERREUR :", error)

        except FileNotFoundError as error:

            print("\nERREUR :", error)

        except AssertionError:

            print("\nERREUR : Un test automatique a echoue.")

        except Exception as error:

            print("\nERREUR INATTENDUE :", error)


# =========================================================
# POINT D'ENTREE
# =========================================================

if __name__ == "__main__":
    main()
