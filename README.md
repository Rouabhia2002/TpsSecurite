# CryptoBox — TP1, TP2 et TP3

**Groupe 49** · Langage : **Python 3**

CryptoBox est un projet pédagogique développé progressivement au cours des séances de sécurité informatique. Il regroupe plusieurs algorithmes de chiffrement classique, de cryptanalyse, de chiffrement asymétrique et de hachage.

Les différentes fonctionnalités sont développées en Python, sans dépendances externes lorsque la bibliothèque standard suffit.

---

# Organisation du projet

| Fichier | Rôle |
|---|---|
| `tp1.py` | César, substitution et transposition |
| `tp2.py` | Chiffrement et déchiffrement de Vigenère, si utilisé dans l'organisation TP1/TP2 |
| `menu.py` | Interface interactive des TP1 et TP2, si utilisé |
| `test_tp12.py` | Tests automatiques des TP1 et TP2 |
| `main.py` | Implémentation et interface interactive du TP2 Vigenère |
| `textes/challenge1.txt` | Texte chiffré du challenge 1 |
| `textes/challenge2.txt` | Texte chiffré du challenge 2 |
| `textes/bonus.txt` | Texte chiffré du bonus |
| `rsa_jouet.py` | RSA jouet codé à la main |
| `empreintes.py` | Empreintes SHA-256 avec hashlib |
| `cryptobox.py` | Interface en ligne de commande du TP3 |

---

# Comment lancer les outils

Python 3.8 ou plus récent.

Depuis la racine du dépôt :

```bash
python menu.py             # lancer les TP1 et TP2, si disponible
python main.py             # lancer l'outil Vigenère du TP2
python test_tp12.py        # tests automatiques TP1 et TP2
python rsa_jouet.py        # auto-tests RSA
python empreintes.py       # auto-tests SHA-256
python cryptobox.py -h     # aide générale du TP3
```

---

# TP1 — Chiffrements classiques

## 1. Chiffre de César

La fonction `cesar()` décale chaque lettre du message de `k` positions dans l'alphabet, avec A = 0 et Z = 25.

- Chiffrement : `C = (M + k) mod 26`
- Déchiffrement : `M = (C - k) mod 26`

Le modulo 26 permet de revenir au début de l'alphabet lorsque le décalage dépasse Z.

## 2. Substitution

Chaque lettre est remplacée par la lettre correspondante dans un alphabet mélangé de 26 lettres.

- `generer_cle()` génère une permutation aléatoire de l'alphabet.
- `substitution()` vérifie la validité de la clé et effectue le chiffrement.
- Le déchiffrement utilise la correspondance inverse.

## 3. Transposition par colonnes

La fonction `transposition()` écrit le message en lignes sous un mot-clé, puis lit les colonnes dans l'ordre alphabétique des lettres du mot-clé.

La dernière ligne est complétée par des X si nécessaire. Le déchiffrement reconstruit les colonnes avant de lire les lignes.

## Tests et exemples d'exécution

| Algorithme | Message | Clé | Résultat |
|---|---|---|---|
| César | BONJOUR | 3 | ERQMRXU |
| Substitution | ATTAQUE | QWERTYUIOPASDFGHJKLZXCVBNM | QZZQJXT |
| Transposition | RENDEZVOUSAMIDI | PORTE | ESIEVMRZANOIDUD |

Exemple d'exécution :

```text
Choix > 1
Chiffrer (C) ou déchiffrer (D) > C
Message > BONJOUR
Décalage entier > 3
Résultat : ERQMRXU
```

---

# TP2 — Chiffrement et cryptanalyse de Vigenère

## Présentation

Le TP2 ajoute deux fonctionnalités principales à CryptoBox :

- **Partie A :** chiffrement et déchiffrement de messages avec l'algorithme de Vigenère.
- **Partie B :** développement d'un casseur automatique permettant de retrouver une clé à partir d'un texte chiffré et de la longueur de cette clé.

Un bonus consiste à retrouver la longueur de la clé lorsqu'elle est inconnue.

## 1. Partie A — Module Vigenère

### Principe de fonctionnement

Le chiffre de Vigenère est un chiffrement polyalphabétique qui utilise une clé répétée pour appliquer différents décalages aux lettres du message.

Chaque lettre est représentée par un nombre entre 0 et 25 :

- A = 0
- B = 1
- ...
- Z = 25

Les formules utilisées sont :

**Chiffrement :**

`Cᵢ = (Mᵢ + Kᵢ) mod 26`

**Déchiffrement :**

`Mᵢ = (Cᵢ - Kᵢ) mod 26`

Où :

- `Mᵢ` représente la lettre du message original.
- `Kᵢ` représente la lettre correspondante de la clé.
- `Cᵢ` représente la lettre chiffrée.

La clé est répétée automatiquement jusqu'à couvrir toutes les lettres du message.

### Conventions respectées

L'implémentation respecte les conventions imposées par le sujet :

1. Toutes les lettres sont converties en majuscules.
2. Les accents sont supprimés.
3. Les espaces, chiffres et signes de ponctuation sont conservés.
4. La clé avance uniquement lorsqu'un caractère alphabétique est rencontré.
5. Les espaces, chiffres et signes de ponctuation ne consomment donc aucune position de la clé.

Par exemple, le message `Clé à l'école` devient `CLE A L'ECOLE` après normalisation.

### Exemples de validation

Les deux exemples imposés par le sujet sont utilisés pour vérifier le fonctionnement du module.

| Message | Clé | Résultat attendu |
|---|---|---|
| ATTAQUE A L'AUBE | CLE | CEXCBYG L P'CFFG |
| LA CLE, 14H | TP | EP VAX, 14W |

Ces exemples vérifient notamment que les caractères non alphabétiques sont conservés et que la clé avance uniquement sur les lettres.

## 2. Partie B — Casseur automatique de Vigenère

### Objectif

Le casseur reçoit :

- Un texte chiffré suffisamment long en français.
- La longueur connue de la clé `L`.

Il doit retrouver automatiquement la clé sans que l'utilisateur ait besoin de la connaître.

### Méthode utilisée : analyse fréquentielle

L'algorithme repose sur une propriété statistique de la langue française : la lettre E est généralement la lettre la plus fréquente.

Le fonctionnement suit les cinq étapes demandées dans le sujet.

**Étape 1 — Nettoyage du texte**

Le programme conserve uniquement les lettres de A à Z. Les espaces, chiffres, retours à la ligne et signes de ponctuation sont ignorés pour l'analyse.

**Étape 2 — Découpage en colonnes**

Le texte est réparti en `L` colonnes.

Chaque colonne contient les lettres chiffrées avec la même position de la clé :

- Colonne 1 : lettres aux positions 1, 1+L, 1+2L...
- Colonne 2 : lettres aux positions 2, 2+L, 2+2L...
- Et ainsi de suite jusqu'à la colonne L.

**Étape 3 — Analyse des fréquences**

Pour chaque colonne, le programme compte les occurrences des lettres et identifie la lettre la plus fréquente.

On suppose que cette lettre correspond à un E du texte original après application du décalage de Vigenère.

**Étape 4 — Calcul du décalage**

Le décalage est calculé avec la formule :

`Décalage = (lettre_la_plus_fréquente - E) mod 26`

La valeur obtenue correspond à une lettre de la clé, avec A = 0, B = 1, ..., Z = 25.

**Étape 5 — Reconstruction et vérification**

Les lettres obtenues dans chaque colonne sont assemblées pour former la clé.

Le programme utilise ensuite le module Vigenère de la partie A pour déchiffrer le texte. Le résultat est examiné afin de vérifier qu'il est lisible et cohérent en français.

### Limites de la méthode

Cette méthode repose sur l'hypothèse que E est la lettre la plus fréquente dans chaque colonne. Elle fonctionne mieux avec des textes français suffisamment longs et représentatifs.

L'analyse fréquentielle fournit une estimation statistique : elle peut donner une clé incorrecte lorsque les fréquences sont atypiques. La vérification du texte déchiffré reste donc indispensable.

## 3. Bonus — Recherche de la longueur inconnue

Le bonus consiste à retrouver la clé sans connaître sa longueur.

Le programme teste automatiquement les longueurs de clé de 2 à 10.

Pour chaque longueur :

1. Le texte est découpé en colonnes.
2. Une analyse fréquentielle est effectuée.
3. Une clé candidate est construite.
4. Le texte est déchiffré.
5. Un extrait du résultat est affiché pour vérifier sa cohérence.

Selon l'énoncé, la bonne longueur est la plus petite longueur testée qui donne un texte français lisible.

**Résultat obtenu :**

- Longueur de clé : `8`
- Clé retrouvée : `OGJLNIEP`

## 4. Résultats des challenges — Groupe 49

| Challenge | Résultat |
|---|---|
| Flag Vigenère — clé GYCHZAUW | `PBXDTGXI` |
| Flag casseur — longueur connue de 10 | `GSILPQUXGS` |
| Bonus — longueur inconnue | `OGJLNIEP` (longueur 8) |

## 5. Lancement du programme TP2

Depuis la racine du projet :

```bash
python main.py
```

Le programme affiche un menu interactif :

```text
1. Chiffrer un message
2. Dechiffrer un message
3. Casser Vigenere (longueur connue)
4. Bonus (longueur inconnue)
5. Executer les tests
6. Diagnostiquer un fichier
7. Quitter
```

### Utilisation du casseur à longueur connue

1. Choisir l'option 3.
2. Fournir le texte chiffré.
3. Indiquer la longueur de la clé.
4. Le programme analyse les colonnes et propose une clé.
5. Le message est déchiffré avec cette clé.

Pour le challenge du groupe 49, la longueur fournie est 10.

### Utilisation du bonus

1. Choisir l'option 4.
2. Fournir le chemin du fichier contenant le texte chiffré, par exemple `textes/bonus.txt`.
3. Le programme teste les longueurs de 2 à 10.
4. Comparer les textes déchiffrés pour identifier la plus petite longueur donnant un résultat lisible.

Exemple de chemin :

```text
textes/bonus.txt
```

## 6. Organisation des fichiers TP2

| Fichier | Rôle |
|---|---|
| `main.py` | Implémentation de Vigenère, cryptanalyse et menu interactif. |
| `textes/challenge1.txt` | Texte chiffré du premier challenge. |
| `textes/challenge2.txt` | Texte chiffré du deuxième challenge. |
| `textes/bonus.txt` | Texte chiffré du challenge bonus. |

---

# TP3 — RSA jouet et empreintes SHA-256

TP3 · Groupe 49 · Langage : **Python 3**.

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

### Commandes de cryptobox.py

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
- **`verifier_e(e, phi)`** : vérifie que `e` est premier avec `φ`.
- **`trouver_d(e, phi)`** : détermine `d` tel que `(e × d) mod φ = 1`.
- **`puissance_mod(m, e, n)`** : calcule la puissance modulaire avec une boucle et réduit le résultat modulo `n` à chaque étape.
- **`chiffrer` / `dechiffrer`** : utilisent respectivement `c = puissance_mod(m, e, n)` et `m = puissance_mod(c, d, n)`.
- **Mots** : A = 0 … Z = 25, chaque lettre est chiffrée séparément.

### Partie B — SHA-256 (`empreintes.py`)

On utilise `hashlib.sha256`.

- **`hash_texte`** : encode le texte en UTF-8, puis utilise `hexdigest()`.
- **`hash_fichier`** : lit le fichier en binaire par blocs de 64 Ko et appelle `update()` à chaque bloc.
- **`comparer_fichiers`** : calcule les deux empreintes et les compare.

## Comment ça fonctionne

**RSA :** la clé publique est `(n, e)` et la clé privée `(n, d)`. Comme `e × d ≡ 1 (mod φ)`, l'opération de déchiffrement permet de retrouver le message initial.

**SHA-256 :** c'est une fonction de hachage qui transforme une entrée en une empreinte de 256 bits, représentée par 64 caractères hexadécimaux. Une modification de l'entrée produit généralement une empreinte très différente. Cette propriété permet notamment de vérifier l'intégrité des fichiers.

## Tests et exemples d'exécution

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

## Résultats du sujet — Groupe 49

| Question | Résultat |
|---|---|
| Flag RSA (n = 4187, d = 1193) | `LTYNYUMK` |

---

# Environnement de développement

- **Langage :** Python 3
- **Bibliothèques :** bibliothèque standard Python
- **Interface :** terminal
- **Groupe :** 49
- **Projet :** CryptoBox
