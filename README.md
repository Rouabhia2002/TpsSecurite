# CryptoBox — TP1, TP2, TP3 et TP4

Groupe 49 · Langage : **Python 3** (bibliothèque standard pour les TP1 à TP3 ; OpenCV et NumPy pour le TP4).

CryptoBox est un projet pédagogique développé progressivement au cours des séances de sécurité informatique. Il regroupe plusieurs algorithmes de chiffrement classique, de chiffrement asymétrique de hachage et de comparaison d’empreintes digitales.

## Organisation du projet

| Fichier | Rôle |
|---|---|
| `tp1.py` | César, substitution et transposition |
| `tp2.py` | Chiffrement et déchiffrement de Vigenère |
| `menu.py` | Interface interactive des TP1 et TP2 |
| `test_tp12.py` | Tests automatiques des TP1 et TP2 |
| `rsa_jouet.py` | RSA jouet codé à la main |
| `empreintes.py` | Empreintes SHA-256 avec hashlib |
| `cryptobox.py` | Interface en ligne de commande du TP3 |
| `tp4.py` | Comparaison d’empreintes digitales et déchiffrement de Vigenère |
| `trace49.png` | Trace à comparer pour le groupe 49 |
| `empreintes_TP4_equipes.zip` | Archive des 49 images de référence |

## Comment lancer l'outil

Python 3.8 ou plus récent. Depuis la racine du dépôt :

```bash
python menu.py             # lancer les TP1 et TP2
python test_tp12.py        # tests automatiques TP1 et TP2
python rsa_jouet.py        # auto-tests RSA
python empreintes.py       # auto-tests SHA-256
python cryptobox.py -h     # aide générale du TP3
python -m pip install opencv-python numpy  # dépendances TP4
python tp4.py             # lancer le TP4
```

---

# TP1 — Chiffrements classiques

## Comment les algorithmes sont codés

### 1. César

La fonction `cesar()` décale chaque lettre du message de `k` positions dans l'alphabet, avec A = 0 et Z = 25.

- Chiffrement : `C = (M + k) mod 26`
- Déchiffrement : `M = (C - k) mod 26`

Le modulo 26 permet de revenir au début de l'alphabet lorsque le décalage dépasse Z.

### 2. Substitution

Chaque lettre est remplacée par la lettre correspondante dans un alphabet mélangé de 26 lettres.

- `generer_cle()` génère une permutation aléatoire de l'alphabet.
- `substitution()` vérifie la validité de la clé et effectue le chiffrement.
- Le déchiffrement utilise la correspondance inverse.

### 3. Transposition par colonnes

La fonction `transposition()` écrit le message en lignes sous un mot-clé, puis lit les colonnes dans l'ordre alphabétique des lettres du mot-clé.

La dernière ligne est complétée par des X si nécessaire. Le déchiffrement reconstruit les colonnes avant de lire les lignes.

## Tests et exemples d'exécution

| Algorithme | Message | Clé | Résultat |
|---|---|---|---|
| César | BONJOUR | 3 | ERQMRXU |
| Substitution | ATTAQUE | QWERTYUIOPASDFGHJKLZXCVBNM | QZZQJXT |
| Transposition | RENDEZVOUSAMIDI | PORTE | ESIEVMRZANOIDUD |

```text
Choix > 1
Chiffrer (C) ou déchiffrer (D) > C
Message > BONJOUR
Décalage entier > 3
Résultat : ERQMRXU
```

---

# TP2 — Chiffrement de Vigenère

## Comment ça fonctionne

Vigenère utilise une clé répétée pour appliquer un décalage différent à chaque lettre du message.

- Chiffrement : `Cᵢ = (Mᵢ + Kᵢ) mod 26`
- Déchiffrement : `Mᵢ = (Cᵢ - Kᵢ) mod 26`

La fonction `vigenere()` parcourt le message caractère par caractère et utilise un compteur pour déterminer la lettre courante de la clé. Le modulo permet de répéter automatiquement la clé.

## Conventions respectées

- Conversion en majuscules et suppression des accents.
- Conservation des espaces, chiffres et signes de ponctuation.
- Avancement de la clé uniquement sur les lettres.
- Répétition automatique de la clé.

## Tests et exemples d'exécution

| Message | Clé | Résultat |
|---|---|---|
| ATTAQUE A L'AUBE | CLE | CEXCBYG L P'CFFG |
| LA CLE, 14H | TP | EP VAX, 14W |

```text
Choix > 4
Chiffrer (C) ou déchiffrer (D) > C
Message > LA CLE, 14H
Clé > TP
Résultat : EP VAX, 14W
```

## Résultat du sujet (groupe 49)

| Question | Résultat |
|---|---|
| Challenge 1 — Vigenère | `PBXDTGXI` |

## Tests automatiques des TP1 et TP2

```bash
python test_tp12.py
```

```text
test_accents ... ok
test_cesar ... ok
test_doublons_et_remplissage ... ok
test_erreurs ... ok
test_generation ... ok
test_ponctuation ... ok
test_substitution ... ok
test_transposition ... ok
test_vigenere ... ok

Ran 9 tests in 0.005s

OK
```

Les neuf tests des fonctionnalités implémentées sont validés.

---

# TP3 — RSA jouet et empreintes SHA-256

TP 3 · Groupe 49 · Langage : **Python 3** (aucune dépendance à installer, bibliothèque standard uniquement).

## Contenu

| Fichier | Rôle |
|---|---|
| `rsa_jouet.py` | Partie A : RSA jouet codé à la main |
| `empreintes.py` | Partie B : empreintes SHA-256 avec `hashlib` |
| `cryptobox.py` | Interface en ligne de commande qui relie les deux modules |

## Comment lancer l'outil

Python 3.8 ou plus récent. Depuis la racine du dépôt :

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
| `hash-texte TEXTE` | SHA-256 d'un texte |
| `hash-fichier FICHIER` | SHA-256 d'un fichier |
| `comparer F1 F2` | fichiers identiques ou modifiés ? |

## Comment les algorithmes sont codés

### Partie A — RSA jouet (`rsa_jouet.py`)

Aucune bibliothèque RSA et aucun `pow(m, e, n)`.

- **`fabriquer_cles(p, q, e)`** : calcule `n = p × q` et `φ = (p − 1) × (q − 1)`, vérifie `n > 25`, vérifie `e`, puis cherche `d`.
- **`verifier_e(e, phi)`** : parcourt les nombres de 2 à `e` et refuse `e` si l'un d'eux divise à la fois `e` et `φ`.
- **`trouver_d(e, phi)`** : détermine `d` tel que `(e × d) mod φ = 1`.
- **`puissance_mod(m, e, n)`** : `r = 1`, puis `e` fois `r = (r × m) mod n`. C'est une boucle simple, et on garde `r` réduit modulo `n` à chaque tour, donc les nombres restent petits.
- **`chiffrer` / `dechiffrer`** : `c = puissance_mod(m, e, n)` et `m = puissance_mod(c, d, n)`.
- **Mots** : A = 0 … Z = 25, chaque lettre est chiffrée seule (un mot de 8 lettres donne 8 nombres).

### Partie B — SHA-256 (`empreintes.py`)

On utilise `hashlib.sha256`.

- **`hash_texte`** : encode le texte en UTF-8, puis `hexdigest()`.
- **`hash_fichier`** : lit le fichier en binaire par blocs de 64 Ko et appelle `update()` à chaque bloc, donc même un gros fichier ne remplit pas la mémoire.
- **`comparer_fichiers`** : calcule les deux empreintes et les compare.

## Comment ça fonctionne

**RSA.** La clé publique est `(n, e)`, la clé privée `(n, d)`. Comme `e × d ≡ 1 (mod φ)`, élever à la puissance `e` puis à la puissance `d` modulo `n` redonne le message de départ.

**SHA-256.** C'est une fonction de hachage qui transforme n'importe quelle entrée en une empreinte de 256 bits (64 caractères hexadécimaux). Une modification de l'entrée produit généralement une empreinte très différente. Cette propriété permet notamment de vérifier l'intégrité des fichiers.

## Tests et captures d'écran (sorties réelles du terminal)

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
```

## Résultats du sujet (groupe 49)

| Question | Résultat |
|---|---|
| Flag RSA (n = 4187, d = 1193) | `LTYNYUMK` |

---

# TP4 — Comparaison d’empreintes digitales et Vigenère

TP 4 · Groupe 49 · Langage : **Python 3**.

## Objectif

Comparer la trace `trace49.png` aux 49 empreintes de référence. Si le meilleur score dépasse strictement 0,60, utiliser le nom de la référence comme clé de Vigenère pour déchiffrer le message et extraire le code. Sinon, retourner `INCONNU`.

## Comment lancer l’outil

Depuis la racine du dépôt, sans extraire l’archive des empreintes :

```bash
python -m pip install opencv-python numpy
python tp4.py
```

## Comment l’algorithme est codé

- **`lire()`** : décode les images PNG en niveaux de gris avec OpenCV.
- **`score()`** : réduit les images de moitié, teste les rotations de −60° à +60° par pas de 3°, puis compare la partie centrale de la trace à la référence avec `cv2.matchTemplate` et la corrélation normalisée `TM_CCOEFF_NORMED`. Conserve le meilleur score et la zone correspondante.
- **`comparer()`** : vérifie la présence de 49 références distinctes, calcule leurs scores et les classe par ordre décroissant.
- **`reponse()`** : retourne `INCONNU` si le score est inférieur ou égal à 0,60. Sinon, déchiffre le message avec la fonction `vigenere()` du TP2 et extrait le code après `LE CODE EST`.
- **`main()`** : affiche le classement et, si le seuil est dépassé, génère `zone_tp4.png` avec un rectangle rouge autour de la zone correspondante.

## Résultat du sujet (groupe 49)

Extrait de la sortie obtenue lors de l’exécution du programme :

```text
GLYCINE         0.411410
CYPRES          0.371523
BAMBOU          0.338064
Maximum : GLYCINE (0.411410) | seuil strict : > 0.60
Réponse : INCONNU
```

Le meilleur score est inférieur au seuil fixé. Le programme retourne donc `INCONNU` sans déchiffrer le message ni générer `zone_tp4.png`. Ce résultat correspond à l’exécution du code fourni ; il ne constitue pas une validation indépendante de l’identité de la trace ni du corrigé officiel.

---

## Environnement de développement

- Langage : Python 3
- Bibliothèques : bibliothèque standard Python (TP1 à TP3), OpenCV et NumPy (TP4)
- Interface : terminal
- Groupe : 49
- Projet : CryptoBox
