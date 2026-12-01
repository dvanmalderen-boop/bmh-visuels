# -*- coding: utf-8 -*-
"""
BMH - carrousel du 1er decembre 2026, 19h00.  FORMAT TIKTOK 1080 x 1920.

MECANIQUE : L'EXPLICATION PHYSIQUE.

POURQUOI CELLE-LA
Aucune des dix mecaniques deja jouees ne l'est : ni comparaison, ni
classement, ni balayage de maison, ni mono-produit. Celle-ci explique une
chose que le client VIT en ce moment — son parfum ne porte plus — et lui
donne la raison, puis la reponse.

Derniers carrousels, pour la regle de variation :
17/11 dupe · 18/11 prix au millilitre · 19/11 quatre gestes · 20/11
mono-produit · 22/11 balayage de la maison Lattafa. Rien depuis.

⚠️ LE FAIT EST VERIFIE, PAS DEVINE
Le froid ne detruit pas le parfum : il RALENTIT son evaporation. La pression
de vapeur depend exponentiellement de la temperature. Consequence double et
contre-intuitive :
  - la tenue AUGMENTE (les molecules partent moins vite)
  - la projection BAISSE (elles ne voyagent plus)
Et l'effet est tres inegal : les notes de tete, legeres et volatiles, sont
ecrasees ; les matieres lourdes du fond — resines, bois, vanille, oud, cafe —
sont a peine touchees.
Source : premierepeau.com, « Winter Perfume: Why Cold Air Demands Weight ».
La phrase qui resume : « Cold air does not kill your perfume. It compresses
it. »

⚠️ ON N'ECRIT AUCUN CHIFFRE. L'article donne « -50 % a 5 °C » ; on ne le
reprend pas. Pas de promesse chiffree sur une image BMH.

LES CINQ
Un parfum par famille d'hiver, cinq maisons differentes, du moins cher au
plus cher. Ce ne sont pas MES familles : ce sont les collections de la
boutique. Et le plus solide — la fiche de CHACUN des cinq dit d'elle-meme
« automne et hiver ». On ne plaque pas une saison, on la lit.

⚠️ NEUF DIAPOS. L'API Instagram coupe au-dela de dix, en silence.
"""

import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from PIL import ImageDraw                                    # noqa: E402
from socle import (                                          # noqa: E402
    W, H, MARGE_G, LARGE, LANGUES, SORTIE, MAX_DIAPOS,
    CREME, OCRE, BLANC,
    inter, caps_multi, bloc_ajuste, lettrage,
    poser_signature, plein_cadre, voile,
)

LIEN = "shop.bringmedinahome.com"
SCENE_COUV = "6290360378060"      # Vulcan Sable : l'encensoir et la fumee

CINQ = [
    dict(
        ean="6291107459257", nom="Maison Alhambra Kismet for Men",
        ml=100, prix=26.90, stock=20,
        famille={"fr": "Tabac et café", "en": "Tobacco and coffee",
                 "nl": "Tabak en koffie", "de": "Tabak und Kaffee"},
        coeur={"fr": "Café, cacao, bois de santal",
               "en": "Coffee, cocoa, sandalwood",
               "nl": "Koffie, cacao, sandelhout",
               "de": "Kaffee, Kakao, Sandelholz"},
        phrase={"fr": "Pas d'agrume, pas de fraîcheur. Il démarre directement dans le chaud.",
                "en": "No citrus, no freshness. It starts straight in the warm.",
                "nl": "Geen citrus, geen frisheid. Hij begint meteen in het warme.",
                "de": "Keine Zitrus, keine Frische. Er beginnt sofort im Warmen."},
    ),
    dict(
        ean="6291107456744", nom="Lattafa Maahir",
        ml=100, prix=34.90, stock=574,
        famille={"fr": "Cuir et miel", "en": "Leather and honey",
                 "nl": "Leer en honing", "de": "Leder und Honig"},
        coeur={"fr": "Safran, rose, cuir, ambre sec",
               "en": "Saffron, rose, leather, dry amber",
               "nl": "Saffraan, roos, leer, droge amber",
               "de": "Safran, Rose, Leder, trockener Amber"},
        phrase={"fr": "Un rose-oud, la famille où il est le plus difficile de bien faire à petit prix.",
                "en": "A rose-oud, the family hardest to do well on a small budget.",
                "nl": "Een roos-oud, de familie waarin goed werk voor weinig geld het moeilijkst is.",
                "de": "Ein Rose-Oud, die Familie, in der Gutes für wenig Geld am schwersten ist."},
    ),
    dict(
        ean="6290360378060", nom="French Avenue Vulcan Sable",
        ml=100, prix=39.90, stock=266,
        famille={"fr": "Encens et résines", "en": "Incense and resins",
                 "nl": "Wierook en harsen", "de": "Weihrauch und Harze"},
        coeur={"fr": "Benjoin, fève tonka, cachemire",
               "en": "Benzoin, tonka bean, cashmeran",
               "nl": "Benzoë, tonkaboon, cashmeran",
               "de": "Benzoe, Tonkabohne, Cashmeran"},
        phrase={"fr": "Le benjoin est annoncé deux fois, au cœur et au fond. C'est lui le parfum.",
                "en": "Benzoin is listed twice, in the heart and the base. It is the perfume.",
                "nl": "Benzoë staat twee keer vermeld, in het hart en de basis. Hij ís het parfum.",
                "de": "Benzoe steht zweimal, im Herzen und in der Basis. Sie ist der Duft."},
    ),
    dict(
        ean="6294015136470", nom="Armaf Club de Nuit Sillage",
        ml=105, prix=41.90, stock=23,
        famille={"fr": "Safran et épices du Golfe",
                 "en": "Saffron and Gulf spices",
                 "nl": "Saffraan en Golfkruiden",
                 "de": "Safran und Gewürze des Golfs"},
        coeur={"fr": "Carvi, muscade, violette, piment",
               "en": "Caraway, nutmeg, violet, chilli",
               "nl": "Karwij, nootmuskaat, viooltje, peper",
               "de": "Kümmel, Muskat, Veilchen, Chili"},
        phrase={"fr": "Le trio rose-safran-oud divise. On l'adore ou on le trouve trop marqué.",
                "en": "The rose-saffron-oud trio divides. You love it or find it too much.",
                "nl": "Het trio roos-saffraan-oud verdeelt. Je houdt ervan of vindt het te veel.",
                "de": "Das Trio Rose-Safran-Oud spaltet. Man liebt es oder findet es zu viel."},
    ),
    dict(
        ean="6295124042836", nom="Swiss Arabian Shaghaf Oud Ahmar",
        ml=75, prix=45.90, stock=58,
        famille={"fr": "Oud et bois précieux", "en": "Oud and precious woods",
                 "nl": "Oud en edele houtsoorten",
                 "de": "Oud und edle Hölzer"},
        coeur={"fr": "Fève tonka, rose, ambre, pomme",
               "en": "Tonka bean, rose, amber, apple",
               "nl": "Tonkaboon, roos, amber, appel",
               "de": "Tonkabohne, Rose, Amber, Apfel"},
        phrase={"fr": "L'oud n'arrive qu'à la fin. Il ne pique jamais, il épaissit.",
                "en": "The oud only arrives at the end. It never stings, it thickens.",
                "nl": "De oud komt pas op het einde. Hij prikt nooit, hij verdikt.",
                "de": "Das Oud kommt erst am Ende. Es sticht nie, es verdichtet."},
    ),
]

T = {
    "couv_sur": {"fr": "DÉCEMBRE", "en": "DECEMBER", "nl": "DECEMBER",
                 "de": "DEZEMBER"},
    "couv_titre": {"fr": "L'HIVER\nN'EFFACE PAS\nTON PARFUM",
                   "en": "WINTER DOES\nNOT ERASE\nYOUR PERFUME",
                   "nl": "DE WINTER WIST\nJE PARFUM\nNIET UIT",
                   "de": "DER WINTER\nLÖSCHT IHREN\nDUFT NICHT"},
    "couv_bas": {"fr": "Il l'écrase contre toi.",
                 "en": "It presses it against you.",
                 "nl": "Hij drukt het tegen je aan.",
                 "de": "Er drückt ihn an Sie."},

    "deux_sur": {"fr": "CE QUI SE PASSE", "en": "WHAT HAPPENS",
                 "nl": "WAT ER GEBEURT", "de": "WAS PASSIERT"},
    "deux_titre": {"fr": "LE FROID\nRALENTIT TOUT",
                   "en": "COLD SLOWS\nEVERYTHING",
                   "nl": "KOU VERTRAAGT\nALLES",
                   "de": "KÄLTE BREMST\nALLES"},
    "deux_bas": {
        "fr": "Ton parfum tient plus longtemps, mais il ne voyage plus. Les notes de tête, légères, ne décollent plus. Les matières lourdes du fond, elles, ne bougent pas.",
        "en": "Your perfume lasts longer but no longer travels. The light top notes never lift off. The heavy base materials barely move.",
        "nl": "Je parfum houdt langer, maar reist niet meer. De lichte kopnoten komen niet meer los. De zware basismaterialen bewegen nauwelijks.",
        "de": "Ihr Duft hält länger, reist aber nicht mehr. Die leichten Kopfnoten heben nicht mehr ab. Die schweren Basisstoffe bewegen sich kaum."},

    "trois_sur": {"fr": "CE QU'IL FAUT PORTER", "en": "WHAT TO WEAR",
                  "nl": "WAT JE DRAAGT", "de": "WAS SIE TRAGEN"},
    "le_coeur": {"fr": "LE CŒUR", "en": "THE HEART", "nl": "HET HART",
                 "de": "DAS HERZ"},

    "fin_titre": {"fr": "CINQ FAMILLES\nQUI TIENNENT\nLE FROID",
                  "en": "FIVE FAMILIES\nTHAT HOLD\nTHE COLD",
                  "nl": "VIJF FAMILIES\nDIE DE KOU\nAANKUNNEN",
                  "de": "FÜNF FAMILIEN\nDIE DER KÄLTE\nSTANDHALTEN"},
    "fin_bas": {
        "fr": "Enregistre ce carrousel. Tu en auras besoin jusqu'en mars.",
        "en": "Save this carousel. You will need it until March.",
        "nl": "Bewaar dit carrousel. Je hebt het nodig tot maart.",
        "de": "Speichern Sie diesen Beitrag. Sie brauchen ihn bis März."},

    "marque_bas": {"fr": "279 parfums · 27 maisons",
                   "en": "279 perfumes · 27 houses",
                   "nl": "279 parfums · 27 huizen",
                   "de": "279 Parfums · 27 Häuser"},
}

#  Voiles allegees le 01/12 : ces cinq scenes sont deja sombres et chaudes.
#  Avec les valeurs du carrousel Lattafa (240-250) les flacons disparaissaient
#  completement. On descend d'une quarantaine de points : le texte creme garde
#  tout son contraste, et le flacon redevient visible.
VOILE_COUV = [(0, 202), (640, 196), (980, 122), (1330, 0)]
VOILE_HAUT = [(0, 196), (420, 186), (720, 92), (1000, 0)]
VOILE_BAS = [(880, 0), (1030, 118), (1160, 182), (1300, 208), (1920, 212)]
VOILE_MARQUE = [(0, 246), (1200, 243), (1540, 140), (1830, 0)]


def prix_affiche(p, lg):
    #  Le neerlandais prend la virgule, comme le francais et l'allemand.
    return ("%.2f" % p).replace(
        ".", "," if lg in ("fr", "de", "nl") else ".") + " €"


def diapo_couverture(lg):
    img = voile(plein_cadre(SCENE_COUV), haut=VOILE_COUV, bas=VOILE_BAS)
    d = ImageDraw.Draw(img)
    lettrage(d, 250, T["couv_sur"][lg], inter(28, "SemiBold"), OCRE, 7)
    y = caps_multi(d, MARGE_G, 308, T["couv_titre"][lg], 112, CREME, LARGE)
    d.line([(MARGE_G, y + 32), (MARGE_G + 560, y + 32)], fill=OCRE, width=5)
    bloc_ajuste(d, MARGE_G, y + 82, [T["couv_bas"][lg]], 62, CREME, LARGE,
                y + 230, ital=True)
    poser_signature(img, MARGE_G, 1392, CREME)
    return img


def diapo_mecanisme(lg):
    """La diapo 2 doit tenir toute seule : Instagram peut re-servir le
    carrousel en commencant par elle. Elle redit donc le fait en entier."""
    img = voile(plein_cadre(CINQ[4]["ean"]), haut=VOILE_COUV, bas=VOILE_BAS)
    d = ImageDraw.Draw(img)
    lettrage(d, 250, T["deux_sur"][lg], inter(28, "SemiBold"), OCRE, 7)
    y = caps_multi(d, MARGE_G, 308, T["deux_titre"][lg], 118, CREME, LARGE)
    d.line([(MARGE_G, y + 32), (MARGE_G + 560, y + 32)], fill=OCRE, width=5)
    bloc_ajuste(d, MARGE_G, y + 82, [T["deux_bas"][lg]], 48, CREME, LARGE,
                y + 400, ital=True)
    poser_signature(img, MARGE_G, 1392, CREME)
    return img


def diapo_parfum(p, rang, lg):
    img = voile(plein_cadre(p["ean"]), haut=VOILE_HAUT, bas=VOILE_BAS)
    d = ImageDraw.Draw(img)
    lettrage(d, 252, "%d / 5" % rang, inter(28, "SemiBold"), OCRE, 7)
    y = bloc_ajuste(d, MARGE_G, 300, [p["famille"][lg]], 58, CREME, LARGE,
                    440, poids=560)
    lettrage(d, y + 56, T["le_coeur"][lg], inter(26, "SemiBold"), OCRE, 6)
    bloc_ajuste(d, MARGE_G, y + 86, [p["coeur"][lg]], 42, CREME, LARGE,
                y + 230)

    y = bloc_ajuste(d, MARGE_G, 1010, [p["nom"]], 68, BLANC, LARGE, 1168,
                    poids=600)
    d.text((MARGE_G, y + 8), "%d ml · %s" % (p["ml"],
           prix_affiche(p["prix"], lg)), font=inter(44, "SemiBold"), fill=OCRE)
    bloc_ajuste(d, MARGE_G, y + 76, [p["phrase"][lg]], 42, CREME, LARGE,
                1348, ital=True)
    poser_signature(img, MARGE_G, 1400, CREME)
    return img


def diapo_marque(lg):
    """Carte de marque, adjugee le 19/11 : BRING / MEDINA / HOME en trois
    lignes JUSTIFIEES a la meme largeur. Voir claude/carte-de-marque.md."""
    img = voile(plein_cadre(SCENE_COUV), haut=VOILE_MARQUE)
    d = ImageDraw.Draw(img)
    mots, bloc = ("BRING", "MEDINA", "HOME"), 820
    for corps in range(200, 60, -2):
        f = inter(corps, "Bold")
        if max(sum(d.textlength(c, font=f) for c in m) for m in mots) <= bloc:
            break
    f = inter(corps, "Bold")
    y = 430
    for m in mots:
        brut = sum(d.textlength(c, font=f) for c in m)
        espace = (bloc - brut) / float(len(m) - 1)
        x = MARGE_G
        for c in m:
            d.text((x, y), c, font=f, fill=BLANC)
            x += d.textlength(c, font=f) + espace
        if m == "HOME":
            d.text((MARGE_G + bloc + 30, y + corps * 0.10), "®",
                   font=inter(int(corps * 0.26), "Medium"), fill=OCRE)
        y += int(corps * 1.12)
    d.line([(MARGE_G, y + 40), (MARGE_G + bloc, y + 40)], fill=OCRE, width=5)
    bloc_ajuste(d, MARGE_G, y + 92, [T["marque_bas"][lg]], 48, CREME, bloc,
                y + 220, ital=True)
    return img


def diapo_fin(lg):
    """La seule diapo qui porte l'adresse. Elle ne demande pas un clic :
    un carrousel produit des enregistrements, c'est ca qu'on demande."""
    img = voile(plein_cadre(CINQ[1]["ean"]), haut=VOILE_COUV, bas=VOILE_BAS)
    d = ImageDraw.Draw(img)
    lettrage(d, 250, T["trois_sur"][lg], inter(28, "SemiBold"), OCRE, 7)
    y = caps_multi(d, MARGE_G, 308, T["fin_titre"][lg], 108, CREME, LARGE)
    d.line([(MARGE_G, y + 32), (MARGE_G + 560, y + 32)], fill=OCRE, width=5)
    bloc_ajuste(d, MARGE_G, y + 82, [T["fin_bas"][lg]], 48, CREME, LARGE,
                y + 280, ital=True)
    d.text((MARGE_G, 1300), LIEN, font=inter(50, "SemiBold"), fill=OCRE)
    poser_signature(img, MARGE_G, 1430, CREME)
    return img


def garde_fou():
    """Ce que le carrousel affirme doit etre verifiable.
    1. Cinq familles differentes — c'est tout l'interet du format.
    2. Cinq maisons differentes — sinon ca redevient un balayage de maison.
    3. Du stock reel, releve le jour meme dans Shopify.
    4. Les prix annonces dans l'ordre croissant.
    5. AUCUNE promesse chiffree : ni heures de tenue, ni pourcentage.
    """
    fam = [p["famille"]["fr"] for p in CINQ]
    assert len(set(fam)) == 5, "deux parfums dans la meme famille"
    maisons = [p["nom"].split()[0] for p in CINQ]
    assert len(set(maisons)) == 5, "deux parfums de la meme maison"
    for p in CINQ:
        assert p["stock"] >= 15, "%s : stock trop court (%d)" % (p["nom"],
                                                                p["stock"])
        for lg in LANGUES:
            for cle in ("famille", "coeur", "phrase"):
                assert p[cle].get(lg), "%s : %s manquant en %s" % (
                    p["nom"], cle, lg)
    prix = [p["prix"] for p in CINQ]
    assert prix == sorted(prix), "les cinq ne sont pas du moins cher au plus cher"
    #  Aucun chiffre promis, nulle part, dans aucune langue.
    for bloc_txt in list(T.values()):
        for lg in LANGUES:
            assert not re.search(
                r"\d+\s*(%|fois|heures|hours|uur|Stunden)", bloc_txt.get(lg, "")
            ), "promesse chiffree dans les textes"


def pages(lg):
    p = [diapo_couverture(lg), diapo_mecanisme(lg)]
    for i, parfum in enumerate(CINQ, 1):
        p.append(diapo_parfum(parfum, i, lg))
    p.append(diapo_marque(lg))
    p.append(diapo_fin(lg))
    return p


def main():
    garde_fou()
    for lg in LANGUES:
        dossier = os.path.join(SORTIE, lg)
        os.makedirs(dossier, exist_ok=True)
        p = pages(lg)
        assert len(p) <= MAX_DIAPOS, \
            "%d diapos : l'API Instagram coupe au-dela de %d" % (len(p),
                                                                 MAX_DIAPOS)
        for i, img in enumerate(p, 1):
            img.save(os.path.join(dossier, "m%02d.jpg" % i),
                     quality=92, subsampling=0)
        print("%s : %d diapos" % (lg, len(p)))


if __name__ == "__main__":
    main()
