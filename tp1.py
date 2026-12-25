"""Séance 1 — chiffrement et déchiffrement avec une clé fournie."""
from random import SystemRandom
from unicodedata import normalize, combining

ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def normaliser(texte):
    texte = texte.upper().replace("Œ", "OE").replace("Æ", "AE")
    return "".join(c for c in normalize("NFD", texte) if not combining(c))


def lettres(texte):
    return "".join(c for c in normaliser(texte) if c in ALPHABET)


def mot_cle(cle):
    cle = normaliser(cle.strip())
    if not cle or any(c not in ALPHABET for c in cle):
        raise ValueError("La clé doit contenir uniquement des lettres A à Z.")
    return cle


def cesar(texte, k, dechiffrer=False):
    if dechiffrer:
        k = -k
    return "".join(ALPHABET[(ALPHABET.index(c) + k) % 26] for c in lettres(texte))


def generer_cle():
    alphabet = list(ALPHABET)
    SystemRandom().shuffle(alphabet)
    return "".join(alphabet)


def substitution(texte, cle, dechiffrer=False):
    cle = mot_cle(cle)
    if sorted(cle) != list(ALPHABET):
        raise ValueError("Il faut exactement une occurrence de chaque lettre A à Z.")
    source, cible = (cle, ALPHABET) if dechiffrer else (ALPHABET, cle)
    return "".join(cible[source.index(c)] for c in lettres(texte))


def transposition(texte, cle, dechiffrer=False):
    texte = lettres(texte)
    cle = mot_cle(cle)
    largeur = len(cle)
    # Le tri stable laisse les lettres identiques dans leur ordre initial.
    ordre = sorted(range(largeur), key=lambda i: cle[i])
    if not dechiffrer:
        texte += "X" * ((-len(texte)) % largeur)
        return "".join(texte[i::largeur] for i in ordre)

    hauteur, reste = divmod(len(texte), largeur)
    if reste:
        raise ValueError("Longueur incompatible avec le nombre de colonnes.")
    colonnes = [""] * largeur
    for rang, position in enumerate(ordre):
        debut = rang * hauteur
        colonnes[position] = texte[debut:debut + hauteur]
    # Un X final peut appartenir au message. On le conserve.
    return "".join("".join(ligne) for ligne in zip(*colonnes))
