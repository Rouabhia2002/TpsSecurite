"""Séance 2 — Vigenère, partie A."""
from tp1 import ALPHABET, mot_cle, normaliser


def vigenere(texte, cle, dechiffrer=False):
    cle = mot_cle(cle)
    resultat = []
    j = 0
    for c in normaliser(texte):
        if c not in ALPHABET:
            resultat.append(c)
            continue
        decalage = ALPHABET.index(cle[j % len(cle)])
        if dechiffrer:
            decalage = -decalage
        resultat.append(ALPHABET[(ALPHABET.index(c) + decalage) % 26])
        j += 1
    return "".join(resultat)
