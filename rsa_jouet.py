"""CryptoBox - brique 3, partie A : RSA jouet codé à la main.

Aucune bibliothèque RSA, et pas de pow(m, e, n) : la puissance modulaire
est une simple boucle (voir puissance_mod).
"""


def verifier_e(e, phi):
    """Vrai si aucun nombre de 2 à e ne divise à la fois e et phi."""
    for k in range(2, e + 1):
        if e % k == 0 and phi % k == 0:
            return False
    return True


def trouver_d(e, phi):
    """Essaie d = 1, 2, 3... jusqu'à (e * d) mod phi == 1."""
    d = 1
    while (e * d) % phi != 1:
        d += 1
        if d >= phi:  # sécurité : pas d'inverse (e et phi pas premiers entre eux)
            raise ValueError("Pas d'inverse de e modulo phi")
    return d


def fabriquer_cles(p, q, e):
    """Renvoie (n, phi, d) à partir de p, q et e."""
    n = p * q
    phi = (p - 1) * (q - 1)
    if n <= 25:
        raise ValueError("Il faut n > 25 pour chiffrer des lettres")
    if not verifier_e(e, phi):
        raise ValueError("e n'est pas premier avec phi")
    d = trouver_d(e, phi)
    return n, phi, d


def puissance_mod(m, e, n):
    """Calcule m^e mod n : r = 1, puis e fois r = (r * m) mod n."""
    r = 1
    for _ in range(e):
        r = (r * m) % n
    return r


def chiffrer(m, e, n):
    return puissance_mod(m, e, n)


def dechiffrer(c, d, n):
    return puissance_mod(c, d, n)


def lettre_vers_nombre(lettre):
    return ord(lettre.upper()) - ord("A")  # A = 0 ... Z = 25


def nombre_vers_lettre(x):
    return chr(x + ord("A"))


def chiffrer_mot(mot, e, n):
    """Chaque lettre est chiffrée seule : un mot de 8 lettres -> 8 nombres."""
    if n <= 25:
        raise ValueError("Il faut n > 25")
    return [chiffrer(lettre_vers_nombre(l), e, n) for l in mot if l.isalpha()]


def dechiffrer_mot(nombres, d, n):
    return "".join(nombre_vers_lettre(dechiffrer(c, d, n)) for c in nombres)


def plus_petit_diviseur(n):
    """Essaie 2, 3, 4... jusqu'à trouver un diviseur de n."""
    k = 2
    while k < n:
        if n % k == 0:
            return k
        k += 1
    return None  # n est premier


def casser_cle_publique(n, e):
    """Retrouve p, q, phi et d à partir de la seule clé publique (n, e)."""
    p = plus_petit_diviseur(n)
    if p is None:
        raise ValueError("n est premier : impossible de le factoriser")
    q = n // p
    phi = (p - 1) * (q - 1)
    d = trouver_d(e, phi)
    return p, q, phi, d


if __name__ == "__main__":  # auto-tests avec les exemples du TP
    assert fabriquer_cles(5, 11, 3) == (55, 40, 27)
    assert chiffrer(9, 3, 55) == 14 and dechiffrer(14, 27, 55) == 9
    assert chiffrer_mot("BSD", 3, 55) == [1, 2, 27]
    assert fabriquer_cles(61, 53, 17)[0::2] == (3233, 2753)
    assert chiffrer(65, 17, 3233) == 2790
    print("RSA : tous les exemples du TP sont corrects")