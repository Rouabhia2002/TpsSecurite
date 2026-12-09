#!/usr/bin/env python3
"""CryptoBox - brique 3 : interface en ligne de commande."""
import argparse
import sys

import rsa_jouet as rsa
import empreintes as emp


def main():
    ap = argparse.ArgumentParser(prog="cryptobox", description="CryptoBox - RSA jouet et SHA-256")
    sub = ap.add_subparsers(dest="cmd", required=True)

    s = sub.add_parser("cles", help="fabriquer les clés à partir de p, q, e")
    s.add_argument("p", type=int); s.add_argument("q", type=int); s.add_argument("e", type=int)

    s = sub.add_parser("chiffrer", help="chiffrer un mot avec (n, e)")
    s.add_argument("mot"); s.add_argument("n", type=int); s.add_argument("e", type=int)

    s = sub.add_parser("dechiffrer", help="déchiffrer des nombres avec (n, d)")
    s.add_argument("n", type=int); s.add_argument("d", type=int)
    s.add_argument("nombres", type=int, nargs="+")

    s = sub.add_parser("casser", help="casser une clé publique (n, e) et déchiffrer")
    s.add_argument("n", type=int); s.add_argument("e", type=int)
    s.add_argument("nombres", type=int, nargs="*")

    s = sub.add_parser("hash-texte", help="SHA-256 d'un texte")
    s.add_argument("texte")

    s = sub.add_parser("hash-fichier", help="SHA-256 d'un fichier")
    s.add_argument("fichier")

    s = sub.add_parser("comparer", help="comparer deux fichiers")
    s.add_argument("fichier1"); s.add_argument("fichier2")

    s = sub.add_parser("bruteforce", help="retrouver un mot de passe de 4 lettres majuscules")
    s.add_argument("empreinte")

    a = ap.parse_args()
    try:
        if a.cmd == "cles":
            n, phi, d = rsa.fabriquer_cles(a.p, a.q, a.e)
            print(f"n = {n}, phi = {phi}, d = {d}")
            print(f"clé publique (n, e) = ({n}, {a.e}) ; clé privée (n, d) = ({n}, {d})")
        elif a.cmd == "chiffrer":
            print(" ".join(map(str, rsa.chiffrer_mot(a.mot, a.e, a.n))))
        elif a.cmd == "dechiffrer":
            print(rsa.dechiffrer_mot(a.nombres, a.d, a.n))
        elif a.cmd == "casser":
            p, q, phi, d = rsa.casser_cle_publique(a.n, a.e)
            print(f"p = {p}, q = {q}, phi = {phi}, d = {d}")
            if a.nombres:
                print("message :", rsa.dechiffrer_mot(a.nombres, d, a.n))
        elif a.cmd == "hash-texte":
            print(emp.hash_texte(a.texte))
        elif a.cmd == "hash-fichier":
            print(emp.hash_fichier(a.fichier))
        elif a.cmd == "comparer":
            ident, h1, h2 = emp.comparer_fichiers(a.fichier1, a.fichier2)
            print(h1); print(h2)
            print("IDENTIQUES" if ident else "MODIFIÉS (empreintes différentes)")
        elif a.cmd == "bruteforce":
            mot = emp.retrouver_mot_de_passe(a.empreinte)
            print("mot de passe :", mot if mot else "introuvable (pas 4 lettres majuscules ?)")
    except (ValueError, OSError) as err:
        print("Erreur :", err, file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()