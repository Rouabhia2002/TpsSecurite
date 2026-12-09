# CryptoBox — brique 3 : RSA jouet et empreintes SHA-256

TP 3 · Groupe 49 · Langage : **Python 3** (aucune dépendance à installer, bibliothèque standard uniquement).

## Contenu

| Fichier | Rôle |
|---|---|
| `rsa_jouet.py` | Partie A : RSA jouet codé à la main |
| `empreintes.py` | Partie B : empreintes SHA-256 avec `hashlib` |
| `cryptobox.py` | Interface en ligne de commande qui relie les deux modules |

## Comment lancer l'outil

Python 3.8 ou plus récent. Depuis le dossier `cryptobox/` :

```bash
python3 rsa_jouet.py        # auto-tests RSA avec les exemples du TP
python3 empreintes.py       # auto-tests SHA-256 avec les exemples du TP
python3 cryptobox.py -h     # aide générale
```

Commandes de `cryptobox.py` :

| Commande | Effet |
|---|---|
| `cles p q e` | fabrique n, φ et d |
| `chiffrer MOT n e` | chiffre un mot lettre par lettre |
| `dechiffrer n d c1 c2 …` | déchiffre une suite de nombres en mot |
| `casser n e [c1 c2 …]` | factorise n, retrouve d et déchiffre |
| `hash-texte TEXTE` | SHA-256 d'un texte |
| `hash-fichier FICHIER` | SHA-256 d'un fichier |
| `comparer F1 F2` | fichiers identiques ou modifiés ? |
| `bruteforce EMPREINTE` | retrouve un mot de passe de 4 lettres majuscules |

## Comment les algorithmes sont codés

### Partie A — RSA jouet (`rsa_jouet.py`)

Aucune bibliothèque RSA et aucun `pow(m, e, n)`.

- **`fabriquer_cles(p, q, e)`** : calcule `n = p × q` et `φ = (p − 1) × (q − 1)`, vérifie `n > 25`, vérifie `e`, puis cherche `d`.
- **`verifier_e(e, phi)`** : parcourt les nombres de 2 à `e` ; si l'un d'eux divise à la fois `e` et `φ`, `e` est refusé.
- **`trouver_d(e, phi)`** : essaie `d = 1, 2, 3…` jusqu'à `(e × d) mod φ = 1`.
- **`puissance_mod(m, e, n)`** : `r = 1`, puis `e` fois `r = (r × m) mod n`. C'est une boucle simple, et on garde `r` réduit modulo `n` à chaque tour, donc les nombres restent petits.
- **`chiffrer` / `dechiffrer`** : `c = puissance_mod(m, e, n)` et `m = puissance_mod(c, d, n)`.
- **Mots** : A = 0 … Z = 25, chaque lettre est chiffrée seule (un mot de 8 lettres donne 8 nombres).
- **`casser_cle_publique(n, e)`** : essaie les diviseurs 2, 3, 4… de `n` jusqu'au premier qui divise `n`. Ce diviseur est `p`, puis `q = n / p`, `φ`, et `d` comme ci-dessus.

### Partie B — SHA-256 (`empreintes.py`)

On utilise `hashlib.sha256`.

- **`hash_texte`** : encode le texte en UTF-8, puis `hexdigest()`.
- **`hash_fichier`** : lit le fichier en binaire par blocs de 64 Ko et appelle `update()` à chaque bloc, donc même un gros fichier ne remplit pas la mémoire.
- **`comparer_fichiers`** : calcule les deux empreintes et les compare.
- **`retrouver_mot_de_passe`** (bonus) : essaie AAAA, AAAB… ZZZZ (26⁴ = 456 976 mots) avec `itertools.product` et s'arrête quand l'empreinte correspond.

## Comment ça fonctionne

**RSA.** La clé publique est `(n, e)`, la clé privée `(n, d)`. Comme `e × d ≡ 1 (mod φ)`, élever à la puissance `e` puis à la puissance `d` modulo `n` redonne le message de départ. La sécurité repose sur la difficulté de retrouver `p` et `q` à partir de `n`. Ici `n` est minuscule, donc essayer tous les diviseurs suffit à casser la clé (flag casse RSA). Avec de vrais nombres de plusieurs centaines de chiffres, c'est impossible en pratique.

**SHA-256.** C'est une fonction de hachage : n'importe quelle entrée donne une empreinte de 256 bits (64 caractères hexadécimaux). Le moindre changement dans l'entrée change complètement l'empreinte, et on ne peut pas remonter de l'empreinte à l'entrée. On ne peut que tester des candidats, ce que fait la force brute du bonus, qui n'est possible que parce que le mot de passe ne fait que 4 lettres.

## Tests et captures d'écran (sorties réelles du terminal)

Les exemples du TP passent tous (`python3 rsa_jouet.py` et `python3 empreintes.py` affichent « tous les exemples du TP sont corrects »).

```text
$ python3 cryptobox.py cles 5 11 3
n = 55, phi = 40, d = 27
clé publique (n, e) = (55, 3) ; clé privée (n, d) = (55, 27)

$ python3 cryptobox.py chiffrer BSD 55 3
1 2 27

$ python3 cryptobox.py cles 61 53 17
n = 3233, phi = 3120, d = 2753
clé publique (n, e) = (3233, 17) ; clé privée (n, d) = (3233, 2753)

$ python3 cryptobox.py dechiffrer 4187 1193 835 1940 1162 3969 1162 585 1147 1626
LTYNYUMK

$ python3 cryptobox.py casser 5513 17 5207 5473 3019 2074 1103 4446 3920 3079
p = 37, q = 149, phi = 5328, d = 3761
message : LMFSVGTX

$ python3 cryptobox.py hash-texte abc
ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad

$ python3 cryptobox.py hash-texte BSD
49d9777da612e1f4e9269fa9f93ea324a66f9dcc7722ad812de124ef3f266d93

$ python3 cryptobox.py comparer a.txt b.txt
2cb4b1431b84ec15d35ed83bb927e27e8967d75f4bcd9cc4b25c8d879ae23e18
2cb4b1431b84ec15d35ed83bb927e27e8967d75f4bcd9cc4b25c8d879ae23e18
IDENTIQUES

$ python3 cryptobox.py comparer a.txt c.txt
2cb4b1431b84ec15d35ed83bb927e27e8967d75f4bcd9cc4b25c8d879ae23e18
594823a11143610743eba182ed58e895c97de90cf85eb378c5c80f1787f68083
MODIFIÉS (empreintes différentes)

$ python3 cryptobox.py bruteforce 2af09871...aba49
mot de passe : QSWQ
```

> Si vous voulez de vraies captures d'écran dans le rendu, relancez ces commandes dans votre terminal et prenez une capture : les sorties seront les mêmes.

## Résultats du sujet (groupe 49)

| Question | Résultat |
|---|---|
| Flag RSA (n = 4187, d = 1193) | `LTYNYUMK` |
| Flag casse RSA (n = 5513 = 37 × 149, d = 3761) | `LMFSVGTX` |
| Bonus mot de passe | `QSWQ` |