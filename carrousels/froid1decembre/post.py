# -*- coding: utf-8 -*-
"""
BMH - le post image du 1er decembre 2026, 11h00.  1080 x 1920.

LE FORMAT, adjuge par Daoud le 22/11 : une image, un parfum, une belle
phrase, et BRING MEDINA HOME en grand au milieu du cadre.

LE PARFUM : Maison Alhambra Kismet for Men, 26,90 €, 20 en stock (releve en
direct dans Shopify le 01/12). C'est aussi la diapo 1/5 du carrousel de 19h :
le matin accroche, le soir developpe. La journee se tient.

LA PHRASE N'EST PAS INVENTEE. Elle est recopiee de la fiche produit :
« Avec le cafe, on obtient l'odeur d'un comptoir de torrefacteur. »
On garde le bout qui fait image. Et la scene montre exactement ca : des
feuilles de tabac sechees, du cafe moulu, des grains.
"""

import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from PIL import ImageDraw                                    # noqa: E402
from socle import (                                          # noqa: E402
    MARGE_G, LARGE, LANGUES, SORTIE, CREME, OCRE,
    inter, bloc_ajuste, lettrage, plein_cadre, voile,
)

EAN = "6291107459257"
NOM = "Maison Alhambra Kismet for Men"
PRIX = 26.90
ML = 100
STOCK = 20

LIEN = "shop.bringmedinahome.com"

#  Recopiee de la fiche, pas ecrite ici.
PHRASE = {
    "fr": "L'odeur d'un comptoir de torréfacteur.",
    "en": "The smell of a coffee roaster's counter.",
    "nl": "De geur van een koffiebranderij.",
    "de": "Der Duft einer Kaffeerösterei.",
}

SUR = {"fr": "LE CŒUR", "en": "THE HEART", "nl": "HET HART", "de": "DAS HERZ"}

#  Memes valeurs que le carrousel du jour : ces scenes sont deja sombres.
VOILE_HAUT = [(0, 206), (380, 198), (640, 105), (900, 0)]
VOILE_BAS = [(820, 0), (1000, 105), (1140, 180), (1300, 208), (1920, 214)]


def prix_affiche(p, lg):
    return ("%.2f" % p).replace(
        ".", "," if lg in ("fr", "de", "nl") else ".") + " €"


def marque_geante(d, y, bloc=820, depart=210):
    """BRING / MEDINA / HOME, trois lignes justifiees a la meme largeur.
    Regle posee par Daoud le 19/11 : le nom en grand, le bam dans la figure.
    Detail dans claude/carte-de-marque.md."""
    mots = ("BRING", "MEDINA", "HOME")
    for corps in range(depart, 60, -2):
        f = inter(corps, "Bold")
        if max(sum(d.textlength(c, font=f) for c in m) for m in mots) <= bloc:
            break
    f = inter(corps, "Bold")
    for m in mots:
        brut = sum(d.textlength(c, font=f) for c in m)
        espace = (bloc - brut) / float(len(m) - 1)
        x = MARGE_G
        for c in m:
            d.text((x, y), c, font=f, fill=CREME)
            x += d.textlength(c, font=f) + espace
        if m == "HOME":
            d.text((MARGE_G + bloc + 30, y + corps * 0.10), "®",
                   font=inter(int(corps * 0.26), "Medium"), fill=OCRE)
        y += int(corps * 1.12)
    return y, corps


def image(lg):
    img = voile(plein_cadre(EAN), haut=VOILE_HAUT, bas=VOILE_BAS)
    d = ImageDraw.Draw(img)

    #  Haut : la phrase. C'est elle qu'on lit en premier.
    lettrage(d, 252, SUR[lg], inter(28, "SemiBold"), OCRE, 7)
    bloc_ajuste(d, MARGE_G, 312, [PHRASE[lg]], 76, CREME, LARGE, 560,
                poids=500, ital=True)

    #  Milieu-bas : la marque, en grand.
    y, _ = marque_geante(d, 1012)

    #  Pied : ce qu'on voit sur l'image, puis l'adresse.
    d.line([(MARGE_G, y + 34), (MARGE_G + 820, y + 34)], fill=OCRE, width=5)
    d.text((MARGE_G, y + 78), "%s · %d ml · %s" % (NOM, ML,
           prix_affiche(PRIX, lg)), font=inter(36, "Medium"), fill=CREME)
    d.text((MARGE_G, y + 142), LIEN, font=inter(34, "SemiBold"), fill=OCRE)
    return img


def garde_fou():
    assert STOCK >= 15, "stock trop court pour pousser cette reference"
    for lg in LANGUES:
        assert PHRASE.get(lg), "phrase manquante en " + lg
        assert not re.search(r"\d+\s*(%|heures|hours|uur|Stunden)",
                             PHRASE[lg]), "aucune promesse chiffree"


def main():
    garde_fou()
    for lg in LANGUES:
        dossier = os.path.join(SORTIE, "post", lg)
        os.makedirs(dossier, exist_ok=True)
        image(lg).save(os.path.join(dossier, "p01.jpg"),
                       quality=92, subsampling=0)
    print("post : %d langues" % len(LANGUES))


if __name__ == "__main__":
    main()
