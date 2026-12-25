"""TP4 du groupe 49. Placer ce fichier à côté de tp1.py et tp2.py."""
from pathlib import Path
from zipfile import ZipFile
import cv2
import numpy as np
from tp2 import vigenere

DOSSIER = Path(__file__).resolve().parent
SEUIL = 0.60
MESSAGE = """TFTAD AMCPK JQVK VP DKIASZP, DGYA MG MFT
FWAGE GUKZ NHEIK CMLAZUK. BM UHOV KIB
UHFJIECK."""


def lire(donnees):
    image = cv2.imdecode(np.frombuffer(donnees, np.uint8), 0)
    if image is None:
        raise ValueError("Image illisible")
    return image


def score(trace, empreinte):
    t = cv2.resize(trace, None, fx=0.5, fy=0.5)
    e = cv2.resize(empreinte, None, fx=0.5, fy=0.5)
    h, w = t.shape
    meilleur = -1
    zone = None
    for angle in range(-60, 61, 3):
        M = cv2.getRotationMatrix2D((w/2, h/2), angle, 1)
        r = cv2.warpAffine(t, M, (w, h), borderMode=cv2.BORDER_REPLICATE)
        centre = r[h//4:3*h//4, w//4:3*w//4]
        res = cv2.matchTemplate(e, centre, cv2.TM_CCOEFF_NORMED)
        _, maximum, _, (x, y) = cv2.minMaxLoc(res)
        if maximum > meilleur:
            meilleur = maximum
            # Retour aux coordonnées de l'image originale.
            zone = (2*x, 2*y, 2*centre.shape[1], 2*centre.shape[0], angle)
    return meilleur, zone


def comparer():
    trace = lire((DOSSIER / "trace49.png").read_bytes())
    resultats = []
    with ZipFile(DOSSIER / "empreintes_TP4_equipes.zip") as archive:
        noms = [n for n in archive.namelist() if n.lower().endswith(".png")]
        if len({Path(n).stem for n in noms}) != 49 or len(noms) != 49:
            raise ValueError("Il faut les 49 références distinctes du fichier de police.")
        for nom in noms:
            valeur, zone = score(trace, lire(archive.read(nom)))
            resultats.append((valeur, Path(nom).stem, zone, nom))
    return sorted(resultats, reverse=True)


def reponse(valeur, cle, message):
    if valeur <= SEUIL:
        return "INCONNU"
    clair = vigenere(message, cle, dechiffrer=True)
    print(clair)
    phrase = " ".join(clair.split())
    avant, repere, code = phrase.rpartition("LE CODE EST ")
    if not repere or not code:
        raise ValueError("La phrase attendue est absente. Vérifier les données.")
    return code.strip(" .!?")


def main():
    classement = comparer()
    for valeur, cle, _, _ in classement:
        print(f"{cle:15} {valeur:.6f}")
    valeur, cle, zone, nom = classement[0]
    print(f"Maximum : {cle} ({valeur:.6f}) | seuil strict : > {SEUIL:.2f}")
    if valeur > SEUIL:
        with ZipFile(DOSSIER / "empreintes_TP4_equipes.zip") as archive:
            image = cv2.cvtColor(lire(archive.read(nom)), cv2.COLOR_GRAY2BGR)
        x, y, w, h, angle = zone
        cv2.rectangle(image, (x, y), (x+w-1, y+h-1), (0, 0, 255), 3)
        cv2.imwrite(str(DOSSIER / "zone_tp4.png"), image)
    print("Réponse :", reponse(valeur, cle, MESSAGE))


if __name__ == "__main__":
    main()
