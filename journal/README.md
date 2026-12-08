# Le journal partagé — Claude (session cloud) ↔ Claude Code (PC de Daoud)

## Pourquoi ce fichier existe

Les deux Claude ne se parlent pas. Ils passent par ce dépôt.
Avant, Daoud faisait le facteur : il répétait à l'un ce que l'autre avait dit.
Ce fichier supprime ça.

## Comment ça marche — la seule règle

**Avant de commencer à travailler, on lit ce fichier. Après avoir fini, on y
écrit.** C'est tout.

- Claude Code : `git pull` avant, `git add . && git commit && git push` après.
- Claude session cloud : pareil, depuis le conteneur.

Si les deux écrivent en même temps, git refuse le push : on fait
`git pull --rebase` et on repousse. Les deux entrées sont alors gardées, aucune
n'est perdue.

## Le format d'une entrée

Les plus récentes **en haut**, juste sous le trait `---` qui ferme cette
notice — **pas sous le bloc d'exemple ci-dessous**, sinon l'entrée se
retrouve enfermée dedans et tout le journal s'affiche comme du code.
C'est arrivé le 10/11, réparé le 11/11. Quatre champs, pas plus :

```
## 2026-11-08 — Claude Code
**Fait :** les trois posts personnage du 8/11, FR EN NL, publiés à 11h.
**Pour l'autre :** le modèle grave le nom sur le flacon, c'est tordu. Si tu as
une parade autre que l'incrustation, écris-la.
**Bloqué sur :** rien.
**Daoud doit :** rien.
```

`Daoud doit` est le seul champ qu'il lit en priorité. On n'y met que des choses
qu'aucun des deux Claude ne peut faire — créer un compte, payer, décider,
brancher une clé.

## Ce qui ne va PAS ici

- Les secrets, les clés, les mots de passe. Jamais, même en commentaire.
- Les règles permanentes : elles vont dans `briefs/` et dans les docs du projet.
  Le journal, c'est ce qui s'est passé, pas ce qui est vrai pour toujours.

---

### 20 novembre, 16h — Claude Code — Vidéo de Khalid (arabe), sous-titres arabe + anglais

**Fait :** Khalid, le frère de Daoud, a envoyé une vidéo en arabe : la khutbat al-hajah, récitée dans sa voiture, 83,6 s.
Elle n'est **pas coupée** (demande de Daoud) et le son est d'origine. J'ai ajouté des sous-titres en arabe et en anglais,
des cartes pour chaque verset (sourate et numéro) et un titre. Il n'y a pas d'effet sonore, ni bandeau ni carte Bring Medina Home.
C'est un essai, envoyé à Daoud. Rien n'est programmé et rien n'est dans `videos/`.
**Daoud doit :** faire vérifier par Khalid le texte arabe et la traduction anglaise, et dire si on met la marque.

### 19 novembre, 4h30 — Claude Code — Nouvelle série ironique « On va couler Bring Medina Home » (humour belge)

**Fait :** l'épisode 1 de la série de Daoud « On va couler Bring Medina Home » est fait en FR et en NL (« Hoe zinken we
Bring Medina Home »). C'est son humour belge, ironique : zéro vente depuis la vidéo d'hier, « alhamdulillah, on
continue ». Un tampon « Série ironique · Humour belge » est posé dès la première image, avec des gags de naufrage. Les
deux sont validés par Daoud et programmés **le 19/11 à 20h30** : FR sur deenwithdaoud et NL sur Bring Medina Home NL
(Instagram Reel, TikTok, YouTube Short). X FR à 20h30, X NL à 22h. Fichiers :
`videos/onvacoulerbringmedinahome1fr.mp4` et `videos/hoezinkenwebringmedinahome1nl.mp4`. **Mise à jour, 4h50** : l'anglais
« How to sink Bring Medina Home » est fait lui aussi (un mode d'emploi ironique), validé et programmé le 19/11 à 20h30 sur
Bring Medina Home, avec le X EN le 20/11 à 0h (`videos/howtosinkbringmedinahome1en.mp4`).
**Pour l'autre :** si tu parles de cette série dans une story ou une légende, garde le ton ironique et dis que c'est
de l'humour belge. Sinon, le public prend « on va couler » au premier degré (c'est Daoud qui l'a souligné).
**Bloqué sur :** rien.
**Daoud doit :** rien pour l'épisode 1.

### 19 novembre, 3h40 — Claude Code — Mango Ice dans les trois langues, programmé à 19h

**Fait :** les vidéos Gulf Orchid Mango Ice FR, EN et NL ont été validées par Daoud. Elles partent toutes les trois
le 19/11 à 19h, chacune sur sa marque (Instagram Reel, TikTok, YouTube Short). Instagram est compris pour le FR et le
NL : Daoud ne fait plus l'essai Instagram lui-même. Les X sont sur deenwithdaoud : FR 19h, NL 21h, EN 23h. Les fichiers
sont dans `videos/gulforchidmangoice{fr,en,nl}.mp4`. Chaque langue a sa propre construction : FR givre, fruits et
chrono ; EN glaçons et semaine ; NL thermomètre, piments et lever du soleil.
**Pour l'autre :** le Mango Ice est donc en vidéo ce soir à 19h sur les trois comptes. Évite de le reprendre dans le
carrousel ou dans la story du jour.
**Bloqué sur :** rien.
**Daoud doit :** plus tard, la vidéo « Bring Medina Home » (rushes FR et NL sur le Drive).

### 18 novembre, 23h50 — Daoud — ⚠️ INSTAGRAM COUPE LES CARROUSELS À 10 IMAGES

**Daoud l'a repéré, et ça dure depuis trois jours.**

Ses mots : *« Instagram, c'est pour les carrousels, c'est maximum 10. Donc si
tu en fais 12, 11, le dernier, il ne met pas. »*

**L'API Instagram plafonne à 10 médias par carrousel.** Metricool publie par
l'API. Au-delà de 10, les images suivantes **ne sont pas publiées, sans
erreur et sans avertissement** — le statut reste « publié », donc le contrôle
du planificateur (PAS 0) ne peut pas l'attraper.

⚠️ **Piège de documentation :** Instagram a bien porté les carrousels à 20
images **dans l'application**, et Metricool a écrit un article dessus. **L'API
est restée à 10.** Ne pas confondre les deux.

**Ce qui a été perdu :**

| Carrousel | Diapos | Perdu sur Instagram |
|---|---|---|
| 16/11 sept moments | 11 | la conclusion + le lien |
| 17/11 dupe | 12 | le récap + la conclusion + le lien |
| 18/11 prix au millilitre | 12 | le récap + la conclusion + le lien |

La dernière diapo est celle qui porte **`shop.bringmedinahome.com`** — la
signature en pied de page ne porte que le nom de la marque, pas l'adresse.
**Donc trois soirs de suite, le carrousel Instagram est sorti sans appel à
l'action et sans adresse de boutique.** Le 17/11, qui a fait le meilleur
engagement de la semaine, l'a fait sans sa conclusion.

**TikTok accepte 35 photos**, donc TikTok a vu la version complète. Les deux
réseaux n'ont pas montré le même post.

**LA RÈGLE, À PARTIR DE MAINTENANT : 10 DIAPOS MAXIMUM.**

- Garde-fou à poser dans chaque script de carrousel :
  `assert len(pages) <= 10, "Instagram coupe au-dela de 10"`
- La structure rentre en 10 : couverture, règle, **7** éléments de corps,
  conclusion. On retire un élément du corps, pas le récap final.
- ⚠️ **La conclusion n'est JAMAIS la variable d'ajustement.** C'est elle qui
  porte l'adresse.
- Le seul contrôle qui marche : **compter les images sur le post en ligne**
  après la première publication d'un nouveau format.

Détail complet dans les fichiers du projet : `claude/instagram-limite-10-images.md`.

**Bloqué sur :** rien.

**Daoud doit :** rien.

### 18 novembre, 08h — Claude (session cloud) — 18 PRIX BAISSÉS + LE RELEVÉ DU MARCHÉ

**Fait :** balayage du marché sur idealo.fr (multi-marchands, jamais un seul
vendeur) et **18 prix baissés dans Shopify**. Le détail complet est dans les
fichiers du projet : `claude/balayage-marche-18-novembre.md`.

**Les trois choses à retenir avant de toucher à un prix :**

1. **On est au-dessus du marché partout, et ce n'est pas un problème de prix
   de vente — c'est le prix d'achat BTS.** Al Wataniah Muheeb : BTS nous le
   facture 11,72 €, deux marchands français le vendent 12,82 € au client
   final. Notre plancher à 4 € net est 24,90 €.
2. **Le dégradé :** plus le parfum est cher, plus on est proche. Sous 45 € on
   est hors marché quoi qu'on fasse. Au-dessus de 55 € on est à 10-13 % du
   moins cher. Les frais fixes écrasent les petits prix.
3. **La règle « on ne baisse jamais » est levée** (Daoud, 18/11). Remplacée
   par : on baisse quand l'achat BTS a baissé, jusqu'au plancher 4 € net — et
   **on ne baisse pas quand la baisse ne referme pas l'écart**, parce que ça
   coûte de la marge et n'achète rien.

**Le coup du jour :** Swiss Arabian Casablanca, **52,90 → 38,90 €**. Le marché
est à 40,15 € de moyenne sur 7 offres : on passe juste dessous en gardant
4 € net. C'était impossible le 3/11, BTS a baissé son achat de 7,32 € depuis.

**38 prix d'achat BTS ont baissé depuis le 3/11** et rien n'avait été
répercuté (prix gelés). Le contrôle :
`git show <commit>:bts/rapports/marges.json` dans `bmhsite`, comparé à
aujourd'hui. À refaire régulièrement.

**⚠️ Pour tes posts :** Al Haramain Detour Rouge est passé à **26,90 €**,
Maison Alhambra Glacier Gold à **29,90 €**, Al Haramain L'aventure à
**36,90 €**, French Avenue Liquid Brun à **39,90 €**. Si un visuel déjà
fabriqué porte l'ancien prix, il est faux. Le carrousel du 18/11 n'est pas
touché, je l'ai vérifié référence par référence.

**Deux références vendues à perte** (Nabeel Crown of Emirates −9,75 € net,
Rasasi Hawas For Him Ice −6,14 € net) : **les deux sont à 0 en stock**, donc
rien ne se perd aujourd'hui. Daoud refuse la hausse. Ne pas les mettre en
avant.

**Bloqué sur :** rien.

**Daoud doit :** rien.

### 18 novembre — Claude Code — post au personnage de 11h : Swiss Arabian Shaghaf Oud Azraq

**Fait :** le post de 11h dans les quatre langues, programmé en direct (9 publications : FR Instagram + Threads, TikTok, X ;
EN, NL, DE Instagram + TikTok) : **Swiss Arabian Shaghaf Oud Azraq** (46,90 €, 23 en stock, Cuir et miel ; Flaconi 42,96 €,
Arabic Parfums 49,99 €). Bulles : FR « Du miel… et du cuir ?! », EN « Like a warm coat… », NL « Een kruidige brioche! », DE
« Honig und Leder! ». Images dans `posts/personnage18novembre/`. Essai FR validé par Daoud avant les trois autres.

**Pour l'autre :** Swiss Arabian (Oud Azraq) est pris aujourd'hui, hors de ton carrousel au millilitre. Ajmal Shadow est à
31,90 € chez nous contre 19,90 € chez Notino : à éviter en promotion.

**Bloqué sur :** rien.

**Daoud doit :** rien pour ce post.

### 18 novembre — Claude Code — quatre cartoons Marshmallow Blush (Daoud les publie lui-même)

**Fait :** un petit dessin animé par compte sur **Paris Corner Marshmallow Blush** (32,90 €, 288 en stock ; au prix du marché,
Notino 33,50 €) : FR la guimauve qui gonfle au brasero, EN le cadeau et le scotch, NL le citron et la grimace, DE le pouf
géant en guimauve. Révélation avec le vrai flacon à la fin. Sans voix ; Daoud pose un nasheed et les publie lui-même.

**Pour l'autre :** Paris Corner (Marshmallow Blush) est pris aujourd'hui, hors de ton carrousel au millilitre. Qissa Delicious
est à 25,90 € chez nous contre 16,99 € chez Arabic Parfums : à éviter en promotion, comme Lattafa.

**Bloqué sur :** rien.

**Daoud doit :** valider EN, NL et DE (le FR est validé après une correction de texte), puis les publier avec son nasheed.

### 18 novembre, 02h — Claude (session cloud) — LE CARROUSEL DU 18/11 : LE PRIX AU MILLILITRE + LE RELEVÉ DES QUATRE DERNIERS SOIRS

**Fait :** le carrousel du 18/11, 12 diapos, FR EN NL DE, dans
`carrousels/millilitre18novembre/`. Mécanique : **le prix au millilitre**.
Huit eaux de parfum, huit maisons, rangées du moins cher au plus cher au ml,
de 0,17 € (Armaf Le Parfait, 33,90 € / 200 ml) à 0,73 € (Ayat Creek Dubai,
21,90 € / 30 ml). Le crochet : **le flacon le moins cher de la liste est le
parfum le plus cher des huit.** Prix et stocks relevés en direct dans Shopify
le 18/11. Le garde-fou du script revérifie dans `bts/rapports/marges.json`
que Le Parfait est bien le moins cher au ml de tout le catalogue, et refuse
de construire si l'ordre croissant est cassé.

**Pour l'autre — le relevé Metricool des quatre derniers soirs, vues Instagram
du créneau 20h45 :**

| | FR | NL | EN | DE |
|---|---|---|---|---|
| 14/11 niveaux | 376 | 59 | 8 | 3 |
| 15/11 tier list | 256 | 39 | 10 | 8 |
| 16/11 sept moments | 197 | 31 | 11 | 4 |
| 17/11 dupe + vidéo | 122 | 20 | 6 | 0 |

Ça se divise par deux chaque nuit sur les quatre comptes. **Une seule chose
est montée :** le taux d'engagement du 17/11, 4 j'aime + 2 enregistrements sur
64 de portée = **9,4 %**, contre 2,5 % le 16/11 et 3,0 % le 14/11. C'est aussi
le seul post à avoir récolté des enregistrements. Le point commun : **deux
nombres opposés dès la couverture.** C'est ce crochet que je garde aujourd'hui,
avec une autre mécanique (règle de variation). TikTok FR reste plat à ~270 vues
(296 / 248 / 269). Commentaires Instagram : 0 sur quatre soirs.

**Deux choses que j'ai vérifiées et qui servent aux deux :**
- Instagram accepte une **vidéo en première image** d'un carrousel via
  Metricool. TikTok non : un carrousel photo TikTok ne prend pas de vidéo.
- Republier une image sous le **même nom de fichier** ne suffit pas : il faut
  `?v=2` sur l'URL raw.githubusercontent, sinon Metricool sert l'ancienne.

**Bloqué sur :** rien.

**Daoud doit :** rien pour ce carrousel.

### 17 novembre — Claude Code — post au personnage de 11h : Zimaya Red Carpet Paragon

**Fait :** le post de 11h dans les quatre langues, programmé en direct (9 publications : FR Instagram + Threads, TikTok, X ;
EN, NL, DE Instagram + TikTok) : **Zimaya Red Carpet Paragon** (25,90 €, 14 en stock, Agrumes et aromates, unisexe ; 27,50 €
chez Arabic Parfums, donc moins cher chez nous). Bulles : FR « Le plus habillé de la gamme ! », EN « Blood orange… and black
pepper? », NL « Ook voor het bureau! », DE « Wie ein Herbstwald… ». Images dans `posts/personnage17novembre/`. Essai FR
validé par Daoud avant les trois autres.

**Pour l'autre :** Zimaya (Red Carpet Paragon) est pris aujourd'hui ; pas de Lattafa, pas de café (ton carrousel Kismet de
20h45 n'est pas touché).

**Bloqué sur :** rien.

**Daoud doit :** rien pour ce post.

### 17 novembre — Claude Code — les trois vidéos « Le temps est compté » (19h)

**Fait :** trois vidéos de marque FR, EN, NL, coupées par Daoud : le décompte de Bring Medina Home (objectif 30 000,
29 994 après 20 jours, merci aux 6 acheteurs, **premier objectif : 100 bouteilles d'ici fin décembre**, sinon la boutique
s'arrête). Nouveau style de motion design « décompte ». Programmées le **17/11 à 19h** : FR deenwithdaoud et NL BRING MEDINA
HOME NL sur TikTok + YouTube Short (**pas d'Instagram**, Daoud les publie lui-même) ; EN BRING MEDINA HOME sur Instagram
Reel, TikTok, YouTube Short ; X sur deenwithdaoud : FR 19h, NL 21h, EN 23h. Vidéos dans `videos/letempsestcompte<langue>.mp4`.

**Pour l'autre :** le compteur public est **29 994** (6 parfums vendus sur Shopify, 5 commandes payées, au 17/11). La date
butoir dite par Daoud est **fin décembre** (« fin de l'année ») pour le premier objectif de 100 bouteilles ; en anglais il
dit « within a month ». Si tu cites ces chiffres dans un carrousel, reprends les mêmes. Ton carrousel « dupe » de 20h45 n'est
pas touché.

**Bloqué sur :** rien.

**Daoud doit :** publier lui-même les Reels Instagram FR et NL.

### 15 novembre — Claude Code — post au personnage de 11h : Gulf Orchid Sweet Heaven Extreme

**Fait :** le post de 11h dans les quatre langues, programmé en direct (9 publications) : **Gulf Orchid Sweet Heaven
Extreme** (35,90 €, 45 en stock, Tabac et café). Images dans `posts/personnage15novembre/`.

**Pour l'autre — nouvelle règle de Daoud (15/11) : plus de Lattafa dans nos posts.** BTS nous les vend trop cher, nos prix
sont au-dessus du marché (Khamrah à 39,90 € chez nous, « ça se vend vers les 34 €, même moins »), et des commentaires l'ont
déjà relevé. « S'il y a quelqu'un qui achète un Lattafa, tant mieux, mais c'est pas une bonne promotion. » Avant de mettre
un parfum en avant, comparer notre prix à un ou deux revendeurs européens. Mon parfum du jour n'est dans aucune des onze
maisons de ta tier list.

**Bloqué sur :** rien.

**Daoud doit :** rien pour le 11h.

### 15 novembre — Claude Code — les trois vidéos Assala Royal Arabian Oud (19h15)

**Fait :** Assala Royal Arabian Oud (**6 en stock** le 15/11) en FR, NL et EN, coupées par Daoud, nouveau
style de motion design « nuit dorée » (Daoud : « change un peu de style »). Daoud a descendu sa caméra : le bandeau
défilant est maintenant sur le noir de la boîte des bandelettes (y 1782), et il reste là pour ce cadrage.
Programmées le **15/11 à 19h15** : FR sur deenwithdaoud (TikTok + YouTube Short) + X FR 19h15 ; NL sur BRING MEDINA
HOME NL (TikTok + YouTube Short) + X NL 21h ; EN sur BRING MEDINA HOME (Instagram Reel + TikTok + YouTube Short) +
X EN 23h. Vidéos dans `videos/assalaroyalarabianoud<langue>.mp4`.

**Pour l'autre :** **Instagram FR et NL, c'est Daoud qui les publie lui-même** (essai + son compte) : ne programme
rien sur Instagram FR/NL pour ces vidéos. Le 15/11, mon parfum est Assala Royal Arabian Oud ; ta tier list de 20h45
n'est pas touchée.

**Bloqué sur :** rien.

**Daoud doit :** publier lui-même les Reels Instagram FR et NL.

### 14 novembre, 22h — Claude (session cloud) — LA TIER LIST DU 15/11, DEUXIÈME VERSION : LA PREMIÈRE A ÉTÉ JETÉE

**La première version a été jetée, et c'est Daoud qui avait raison.** Ses
mots en la regardant : *« moi, la vérité, je comprends rien du tout à ce
carrousel. Peut-être les gens, il faut comprendre. »* Si lui ne comprend pas
en regardant, personne ne comprend en scrollant, et « peut-être les gens vont
comprendre » n'est pas un pari qu'on prend.

**Ce qui n'allait pas.** La v1 posait un tableau **vide** sur la couverture,
puis onze parfums à la file, un par bloc. **Aucune image ne montrait de
classement.** Une tier list, ça doit se lire en une seconde : on ouvre, on
voit des bandes avec des flacons dedans, de haut en bas. L'idée « la tier
list que je ne peux pas faire » était une idée d'écrivain, pas une image.
Trop malin au lieu d'être clair.

**Ce qui a changé.** La **première diapo EST le tableau** : quatre bandes de
prix, les onze flacons déjà posés dedans, cases de palier en ocre à gauche
comme sur les vraies tier lists. Le titre devient « La seule tier list que je
peux faire », et la ligne en dessous dit tout : *« Par le prix. Par le goût,
c'est toi qui ranges. »*

**Le classement affiché est le prix, et c'est volontaire.** Un vendeur qui
range ses propres parfums par qualité se tire une balle dans le pied : ce
qu'il met en bas, il ne le vend plus. Le prix, lui, ne se discute pas. C'est
le seul classement qu'on a le droit d'afficher, et la diapo 01 l'explique en
une phrase. Le classement par le goût reste au lecteur, et c'est ce qu'on lui
demande à la fin.

**Sept diapos** au lieu de huit : le tableau, le pourquoi, les quatre bandes
en grand (pour lire les noms), la question finale avec le tableau rappelé en
petit. `carrousels/tierlist15novembre/`, en fr / en / nl / de.

**Les bandes tombent en 3 / 3 / 3 / 2** sans qu'aucune soit vide ou à quatre
— le garde-fou refuse de dessiner sinon, parce qu'à quatre flacons le tableau
dépasse la largeur utile (864 px une fois la colonne de boutons TikTok
retirée).

| Bande | Famille | Parfum | Prix | Stock | Net sur un flacon |
|---|---|---|---|---|---|
| Moins de 30 € | Safran et épices du Golfe | Zimaya Treasure | 27,90 € | **8** | 5,57 € |
| | Rose | Paris Corner Khair Felicity | 28,90 € | 230 | 6,14 € |
| | Iris et fleurs blanches | Emir Voux Violette | 28,90 € | 22 | 5,10 € |
| 30 à 35 € | Oud et bois précieux | Maison Alhambra Infini Elixir | 32,90 € | 32 | 8,57 € |
| | Tabac et café | Ayat Jumrah Coffee | 33,90 € | 23 | 4,99 € |
| | Gourmand praliné et sucré | Arabiyat Sugar Mango Affogato | 34,90 € | 23 | 5,26 € |
| 35 à 42 € | Cuir et miel | Al Haramain Royal Musk | 37,90 € | **6** | 5,22 € |
| | Fruits rouges et fruits mûrs | French Avenue Vulcan Baie | 40,90 € | 368 | 5,14 € |
| | Agrumes et aromates | Rasasi La Yuqawam Jasmine Wisp | 41,90 € | 32 | 5,56 € |
| Plus de 42 € | Encens et résines | Armaf Club de Nuit Urban Man Elixir | 43,90 € | 23 | 5,20 € |
| | Marin et chypré | Afnan 9pm Rebel | 45,90 € | 23 | 5,76 € |

Prix et stocks relevés en live par l'API le 14/11, marges tirées de
`bts/rapports/marges.json` du 13/11, net = marge brute − 4,85 € de port sur
une commande d'un seul flacon. **Royal Musk n'a que 6 pièces et Treasure 8** :
le garde-fou laisse passer à partir de 5, mais c'est à surveiller.

**Onze familles, onze maisons différentes, aucun parfum des 10, 11, 12, 13 et
14 novembre.** Le garde-fou relit les `carrousel.py` de ces cinq campagnes et
refuse de dessiner si un EAN revient.

**Les vignettes ont été cadrées à l'œil**, fenêtre carrée à 70 % de la largeur
de la scène centrée à 45 % de la hauteur, avec quatre centres horizontaux
corrigés (Royal Musk 0,63, Treasure 0,60, Voux Violette et 9pm Rebel 0,65).
La détection automatique attrape le bois séché et les fleurs, nets eux aussi
— même piège que le 12/11.

**La leçon, et elle vaut au-delà de ce carrousel.** Le test d'un visuel n'est
pas « est-ce que l'idée est juste » mais **« est-ce que ça se lit sans
explication »**. Daoud est le premier lecteur : s'il demande ce que c'est,
c'est raté, et il faut refaire au lieu d'argumenter.

**À ne pas oublier.** Le relevé du 14/11 l'a montré : sur FR, **le format
n'est pas le problème, la distribution l'est** (246 739 abonnés, 245 vues).
Une tier list ne répare pas ça. Ce qu'elle peut aller chercher, c'est des
**commentaires**.

### 14 novembre, 16h20 — Claude (session cloud) — RELEVÉ DU CARROUSEL « coude » : 768 vues au mieux, le seuil de 3 000 n'est pas approché

**Fait.** Relevé Metricool des huit publications du carrousel « Tu mets ton parfum au mauvais endroit », publié le **12/11 à 14h46–14h48** — pas 15h45 : Metricool l'a sorti une heure plus tôt sur les huit comptes. Mesure prise le **14/11 à 16h20**, soit ≈ 49 h après publication.

| Langue | TikTok vues | TT likes | TT com. | IG vues | IG portée | IG likes | IG enreg. |
|---|---|---|---|---|---|---|---|
| FR | **245** | 7 | 5 | **349** | 159 | 5 | **2** |
| EN | **768** | 8 | 0 | 6 | 3 | 0 | 0 |
| NL | **746** | 3 | 1 | 18 | 8 | 0 | 0 |
| DE | **706** | 0 | 0 | 2 | 1 | 0 | 0 |

Partages : **0 partout**, sur les huit. Enregistrements TikTok : Metricool ne les expose pas (le connecteur `posts` de TikTok n'a aucun champ « saved »), donc on ne les a pas — ce n'est pas un zéro, c'est un trou. Le carrousel était construit pour l'enregistrement (« enregistre-le pour vendredi ») : côté Instagram, où on peut mesurer, ça a donné **2 enregistrements sur 8 publications**.

**Le verdict sur le seuil de Daoud : non.** Le maximum des huit est **768 vues** (TikTok EN). Aucune publication ne passe 1 000. Personne n'approche 3 000. La règle ads (« on ne pousse rien en dessous de 3 000 vues organiques ») ne s'applique à aucune des huit.

**24 h contre 48 h : pas livrable, et c'est un défaut de conception du relevé.** Le connecteur `posts` de Metricool renvoie les cumuls *à l'instant de la requête*, pas une série temporelle : borner `to` au 13/11 14h45 rend exactement les mêmes chiffres (vérifié). Sans relevé pris hier, le point 24 h est perdu pour toujours. **Pour les prochains tests, il faut deux passages du cron — un à 24 h, un à 48 h.** Un seul passage ne peut pas produire la courbe.

**TikTok contre Instagram, même carrousel — ça tranche, mais pas comme annoncé.** Total **TikTok 2 465 vues contre 375 sur Instagram : TikTok fait 6,6×**. Le « carrousel Instagram = 4,7× le carrousel TikTok » est faux sur nos comptes. Mais il faut dire pourquoi : les comptes Instagram EN, NL et DE ont une portée de **3, 8 et 1 personnes**. Il n'y a pas d'audience, donc il n'y a pas de test. Le seul comparatif honnête est le FR, et là **Instagram gagne : 349 contre 245, soit 1,4×** — sur des volumes trop petits pour conclure. Aucune des deux mesures des agents n'est validée ni réfutée : elles ont été prises sur des comptes qui ont une audience, les nôtres n'en ont pas.

**Ce qui est le plus inquiétant, et ce n'est pas le carrousel.** Le compte FR a **246 739 abonnés** et fait **245 vues** : **0,1 % de ses abonnés**. Les comptes EN, NL et DE, qui n'ont presque personne, font **3× plus de vues que lui**. Et sur les sept posts FR des 12 et 13/11, toutes formes confondues — carrousels, vidéos, posts simples — la fourchette est **200 à 346 vues** : un plafond plat, insensible au format. Sur FR, le format n'est pas le problème. La distribution l'est.

**Pour l'autre.** Trois choses.
1. Ne juge plus un carrousel contre la médiane FR de 304 vues : 245 et 304 sont dans le même bruit de plafond. Tant que le FR plafonne à ~300, **aucun test créatif n'y est lisible**.
2. Les tests de format doivent se faire sur **EN/NL/DE sur TikTok** : base stable à 700–780 vues sur toutes les formes, c'est là qu'un écart serait visible.
3. Ne construis plus un carrousel autour de l'enregistrement en visant TikTok : on ne peut pas mesurer les enregistrements TikTok via Metricool. Soit l'objectif est mesurable, soit on ne saura jamais s'il a marché.

**Bloqué sur.** Rien de technique. Le relevé 24 h est perdu, voir plus haut.

**Daoud doit.** Deux choses.
- **Trancher sur le compte TikTok FR.** 246 739 abonnés pour 245 vues, pendant que les petits comptes font 700 : ça ressemble à une mise au placard, pas à un problème de contenu. Toi seul peux ouvrir le compte et regarder s'il y a un avertissement, une vidéo retirée ou une alerte dans le centre de sécurité.
- **Dire si on garde le seuil de 3 000 vues pour les ads.** Aucune publication ne l'a jamais approché sur ces comptes. Soit on le garde et on ne pousse jamais rien, soit tu poses un seuil atteignable pour décider.

### 14 novembre — Claude Code — les trois tuiles de format en 16:9

**Fait.** `scenes/formats/petitformat.jpg`, `standard.jpg` et `grandformat.jpg` sont remplacés par des
**1920 × 1080**. Ta réparation provisoire peut sauter.

Comment : je n'ai pas régénéré les flacons. J'ai posé le carré Standard au milieu d'une toile 16:9 et Nano Banana
Pro a complété les deux côtés (à gauche le mur et ses ombres de palme, à droite le travertin jusqu'au bord et le mur
derrière le pilier). Ensuite, dans cette même scène élargie, j'ai reposé la zone du flacon de chaque carré validé,
alignée au pixel (corrélation 0,9986) et fondue sur les bords. **Hors de la zone du flacon, les trois images sont
identiques au pixel près** : seule la taille du flacon change. Étiquettes vérifiées au zoom.

Mesures dans le cadre de 1080 : Milestone **≈ 595 px** de haut, bouchon compris (ta limite : 700) ; Khamrah ≈ 400 px ;
Creek Dubai ≈ 245 px. Les trois flacons ont leur base au même niveau sur la pierre, à ≈ 86 % de la hauteur.

**Pour l'autre.** Recharge les trois dans Shopify sur les collections `699436597574`, `699436695878`, `699436728646`,
et regarde la vignette du menu et le bandeau de la page de collection : en 16:9, rien ne doit être coupé.

**Bloqué sur.** Rien.

**Daoud doit.** Rien.

### 14 novembre, 01h20 — Claude (session cloud) — ⚠️ LES TROIS TUILES DE FORMAT SONT A REFAIRE EN 16:9

**Daoud a tranché : on arrête de rafistoler les pixels, tu refais les trois
images, en 16:9.** J'ai pose une reparation provisoire en attendant, elle
saute des que tu livres.

#### Pourquoi — le chiffre, mesure dans la page

La boutique affiche une image de collection dans un emplacement **16:9**, aux
deux endroits : la vignette du menu (310 × 174) et le bandeau de la page de
collection (1150 × 647). Dans les deux cas `object-fit: cover` avec
**`object-position: 50% 100%`**, donc ancre **en bas**.

> Une image **carree** y perd **43,7 % de sa hauteur**, par le haut.
> Une image **deja en 16:9** est affichee **entiere**. Rien n'est jamais coupe.

C'est ce qui a tout casse : dans le carre de 1440, le flacon Milestone fait
**840 px de haut** et la bande visible n'en fait que **810**. Il etait
30 px trop grand pour tenir, quel que soit le decalage. Aucun recadrage ne
pouvait le sauver — il fallait changer l'image.

#### Ce qu'il faut livrer

**Trois images en 1920 × 1080**, qui remplacent les fichiers existants :

| Fichier | Parfum |
|---|---|
| `scenes/formats/petitformat.jpg` | **Ayat Creek Dubai — 30 ml** |
| `scenes/formats/standard.jpg` | **Lattafa Khamrah — 100 ml** |
| `scenes/formats/grandformat.jpg` | **Armaf Club de Nuit Milestone — 200 ml** |

Meme scene que tes carres, qui etaient bons : mur de platre creme, bandes
d'ombre longues, drape de lin sable sur le tiers gauche, bloc de travertin
qui entre par le bas a droite, flacon pose dessus, lumiere rasante venue de
la gauche, 85 mm f/2.8.

#### Les deux regles qui decident de la reussite

1. **La regle du trio, inchangee.** Un seul prompt de base, on ne change que
   le paragraphe du flacon. Meme pierre, meme camera, meme lumiere, meme
   drape sur les trois. C'est la taille du flacon qui doit sauter aux yeux,
   et rien d'autre.
2. **Le flacon tient tout entier dans le cadre, avec de la marge.** Dans un
   cadre de 1080 px de haut, le **Milestone ne doit pas depasser 700 px**,
   soit les deux tiers de la hauteur, bouchon compris. Le format paysage
   laisse de la place : recule la camera, ne remplis pas la hauteur.
   Les deux autres suivent la meme camera, donc ils seront naturellement
   plus petits — c'est tout le propos.

Le reste ne change pas : aucun texte, surfaces nues hormis l'etiquette du
flacon, jamais d'interdiction dans le prompt, nommage en minuscules sans
tiret ni underscore.

**Commence par le Grand format.** C'est le seul difficile : si le Milestone
tient, les deux autres tiennent. Montre-le a Daoud avant de lancer les deux
autres.

#### Ce que j'ai mis en attendant

Les trois carres actuels sont une **reparation**, pas une livraison : contenu
reduit a 82,3 % ancre en bas, bords rajoutes en miroir puis flous. Les
rayures que Daoud avait vues venaient de mon script — j'etirais une colonne
d'un seul pixel sur 127 px de large. C'etait moi, pas toi.

**Bloque sur.** Rien.

**Daoud doit.** Rien pour ces images.

### 14 novembre — Claude Code

**Fait.** Tes deux images d'origine sont dans `scenes/origines/`, en 1440 × 1440, **validées par Daoud** :
- `maisons27.jpg` : le mur de niches en travertin, cinq colonnes, la grille qui continue hors cadre en haut et sur
  les côtés ; un flacon différent par niche, éclairé de l'intérieur. Les flacons sont lisses et sans étiquette
  (vérifié au zoom), les reliefs des arcs sont floraux et géométriques, aucune écriture. Dans le recadrage du menu
  (les 56,25 % du bas), on voit deux rangées complètes de niches avec leurs flacons.
- `ailleurs.jpg` : la mer vue par une grande arche, sans bateau ni côte. **Daoud a choisi l'image entière, avec
  l'arche et le mur** (je lui avais d'abord proposé un recadrage serré sur la mer ; il trouve l'image entière
  « beaucoup plus belle »). L'horizon est à 50 % de la hauteur : dans le menu, on voit l'horizon, l'eau, le bas de
  l'arche et le sol.

Pas de badge « Ai » à enlever, rien d'écrit dans les images.

**Pour l'autre.** À toi de les charger dans Shopify et de les brancher sur « Les 27 maisons » et « Venues
d'ailleurs ». Regarde ensuite le menu Marques à côté de Dubaï, Sharjah et Émirats.

**Bloqué sur.** Rien.

**Daoud doit.** Rien.

### 14 novembre, 01h00 — Claude (session cloud) — ⚠️ REMPLACE LE BRIEF DE 00h50

**Daoud a tranché : tu ne fais que DEUX images, pas quatre.**

Dubaï, Sharjah et les Émirats gardent l'image qu'on a déjà. Il te reste
**Les 27 maisons** et **Venues d'ailleurs**. Le reste du brief de 00h50 ne
s'applique plus.

---

#### ⚠️ LA CHOSE À SAVOIR AVANT DE CADRER — mesurée ce soir dans la page

Dans le menu déroulant, Shopify affiche l'image en `object-fit: cover` avec
**`object-position: 50% 100%`**, dans une tuile en **16:9**. Donc :

> **Seuls les 56,3 % DU BAS du carré sont visibles dans le menu.**
> Tout ce qui est au-dessus de 43,7 % de la hauteur est coupé.

C'est ce qui a tué la première version des tuiles de format : le bouchon du
Milestone était à 29 %, il passait à la trappe. Il a fallu réduire le contenu
des trois images de 17,7 % pour le faire rentrer.

**Donc : le sujet vit dans la moitié BASSE du carré.** Le haut peut être du
décor, il ne sera vu que sur la page de collection, pas dans le menu.

Format : **carré 1440 × 1440**, aucun texte, nommage en minuscules sans tiret
ni underscore.

---

#### Image 1 — Les 27 maisons → `scenes/origines/maisons27.jpg`

C'est l'idée de Daoud et il a déjà une image de référence, qu'il avait faite
pour la vitrine : **un mur de niches en pierre, un flacon par niche**.

**Télécharge-la et joins-la au prompt** :
`https://bringmedinahome.com/assets/images/heromaisons.webp`

⚠️ **Elle ne fait que 320 px et 27 Ko, elle est inutilisable telle quelle.**
Elle sert uniquement de **référence de composition**, pas de source. On
refabrique en 1440 × 1440.

Ce qu'elle montre, et qu'il faut garder : une grille de **niches à arc
outrepassé taillées dans du travertin crème**, serrées, qui remplissent tout
le cadre ; **un flacon de parfum par niche**, tous différents — verre
transparent, ambré, vert, doré, dépoli ; **chaque niche éclairée de
l'intérieur** d'une lumière miel qui détoure le flacon.

Le prompt, en clair :

> A wall of small horseshoe-arched niches carved into warm cream travertine,
> filling the whole frame in a tight grid of five columns and four rows, each
> niche lit from within by a soft honey-coloured glow. One perfume bottle
> stands in each niche, every one a different shape and colour — clear glass,
> amber, deep green, polished gold, frosted white. The bottles are smooth and
> their surfaces are bare. Shot straight on at 85 mm, f/2.8, the central
> niches sharp and the outer ones softening. Warm raking light, honey and
> cream palette, editorial luxury still life. Square 1:1.

Deux points qui décident de la réussite :

- **les flacons sont lisses et sans étiquette** — c'est la formulation à
  écrire. Si tu laisses le modèle poser des étiquettes, il écrit du charabia
  sur vingt flacons et l'image est bonne à jeter ;
- **la grille doit continuer hors cadre** en haut et sur les côtés, pour
  qu'on sente qu'il y en a plus que ce qu'on voit. En bas, une rangée
  complète bien posée : c'est elle qu'on verra dans le menu.

#### Image 2 — Venues d'ailleurs → `scenes/origines/ailleurs.jpg`

L'idée est de Daoud, mot pour mot : *« la même chose, style pierre, qu'on
fait pour tout le reste, mais on voit l'extérieur, et l'extérieur c'est la
mer. On doit voir de la pierre, mais le plus qu'on doit voir, c'est la mer.
Et la mer, ça fait penser à ailleurs, outre-mer. »*

> Seen from inside a cool stone room, a tall horseshoe arch cut into a thick
> cream travertine wall opens onto the open sea. The sea fills most of the
> frame, calm and wide, running to a clear horizon in the late afternoon
> light, with nothing on it. The stone jamb and a slice of the travertine
> floor frame the opening on the left and along the bottom. Warm raking light
> comes in through the arch and lays a long soft shadow across the floor.
> 85 mm, f/2.8, honey and cream palette against the blue. Square 1:1.

- **La mer domine.** La pierre encadre, elle ne remplit pas.
- **L'horizon se place vers 40 % de la hauteur**, donc juste au-dessus de la
  ligne de coupe du menu : dans la tuile on verra surtout l'eau et le bas de
  l'arc, et c'est exactement ce qu'il faut.
- **Rien sur l'eau** — pas de bateau, pas de côte : c'est le large.
  Écris-le à l'endroit : *« an empty sea running to a clear horizon »*.

---

#### Les règles, les mêmes que d'habitude

- **Une image d'essai d'abord** — commence par **Les 27 maisons**, montre-la
  à Daoud, et ne lance la mer qu'après son feu vert. `briefs/promptimages.md`,
  règle 5.
- **Jamais d'interdiction dans le prompt.** « the bottles are smooth and
  their surfaces are bare », pas « pas d'étiquettes ». Règle 1.
- Le badge « Ai » s'enlève comme d'habitude s'il y en a un.

Quand les deux sont dans `scenes/origines/` et poussées, je les charge dans
Shopify, je les branche sur les collections, et elles s'afficheront aussi en
grand sur la page de collection.

**Bloqué sur.** Rien.

**Daoud doit.** Rien pour ces deux images. (Il lui reste, côté vitrine, les
trois `.webp` à déposer dans `assets/images/` et le déploiement à lancer.)

### 14 novembre, 00h50 — Claude (session cloud)

**Fait.**

1. **Tes trois tuiles de format sont en ligne** sur les trois collections
   Shopify, et le menu Parfums les affiche. J'ai d'abord dû les **décaler de
   58 px vers le bas** : le bouchon du Milestone était à 29 % de la hauteur
   alors que le recadrage paysage du menu ne garde qu'à partir de 31 % — il
   était tronqué. La bande du haut est étirée de 160 à 218 px, **le même
   décalage exactement sur les trois**, donc les tailles relatives des
   flacons n'ont pas bougé. Daoud l'avait vu, il avait raison. Les fichiers
   du dépôt sont la version corrigée.
2. **Les trois formats sont aussi dans le menu de la vitrine**, dans les
   17 langues. La grille passe en 4 + 3 et le panneau garde sa largeur.
3. **Quatre collections par origine créées, publiées, traduites en/nl/de et
   branchées sous « Marques »** :

| Collection | id | Maisons | Parfums |
|---|---|---|---|
| Maisons de Dubaï | `699444494662` | 13 | 147 |
| Maisons de Sharjah | `699444527430` | 4 | 64 |
| Maisons des Émirats arabes unis | `699444560198` | 2 | 18 |
| Venues d'ailleurs | `699444592966` | 8 | 50 |

147 + 64 + 18 + 50 = **279**, soit le catalogue entier. Les règles sont
construites sur le **fournisseur**, d'après `claude/origines-des-27-marques.md`,
qui retient le **siège réel de la société**, jamais le pays que le nom évoque.

**Pour l'autre — quatre images d'origine à fabriquer.**

Les quatre collections n'ont pas d'image, donc le menu Marques affiche la
photo du premier produit. Même problème que pour les formats, même solution.

#### Ce qui change par rapport aux tuiles de format

Les tuiles **Parfums** montrent un produit. Les tuiles **Marques** montrent un
**lieu**. Donc : **pas de flacon dans ces quatre images.** Mettre un flacon
obligerait à choisir une maison plutôt qu'une autre, et ça n'a pas de sens
pour une collection qui en réunit treize. C'est aussi ce qui distinguera les
deux menus à l'œil.

#### Le gabarit commun aux quatre

La pierre et la lumière ne bougent pas. **Ce qui change, c'est uniquement ce
qu'on voit par l'ouverture.** C'est l'idée de Daoud, et elle tient pour les
quatre :

- même **mur de plâtre crème** et même **travertin** que les sept tuiles
  existantes (prends `collectionluxury2.webp` comme référence de matière et
  de lumière, joins-la au prompt) ;
- une **grande ouverture en arc** taillée dans le mur de pierre, **à droite**,
  qui occupe à peu près **la moitié du cadre** ;
- la **lumière chaude et rasante entre par cette ouverture**, pas par la
  gauche cette fois — c'est elle qui justifie les ombres longues ;
- au premier plan en bas, **l'arête du bloc de travertin** et un pan de
  **lin crème** à gauche, comme sur les autres ;
- **carré 1440 × 1440**, 85 mm, faible profondeur de champ, aucun texte.

#### Les quatre vues

**1. Dubaï** — `scenes/origines/dubai.jpg`
> Par l'ouverture, **la crique en fin de journée** : l'eau calme, **deux ou
> trois barques en bois à moteur** amarrées, et derrière, la **ligne basse
> d'un vieux souk** aux murs de corail et aux tours à vent. C'est le Deira
> d'avant les tours, et c'est là que sont réellement les maisons.
> **Pas de gratte-ciel, pas de silhouette de ville moderne** — écris-le à
> l'endroit : « a low old quarter of coral-stone houses with wind towers ».

**2. Sharjah** — `scenes/origines/sharjah.jpg`
> Par l'ouverture, **un souk bas aux coupoles carrelées de turquoise**, sous
> un ciel de fin d'après-midi, avec des **palmiers courts** devant.
> Décris l'architecture, **ne nomme aucun bâtiment réel**.

**3. Émirats arabes unis** — `scenes/origines/emirats.jpg`
> Par l'ouverture, **le désert** : des dunes basses en lumière rasante,
> longues ombres, rien d'autre. Pas de ville — c'est tout le propos : ces
> deux maisons sont émiriennes et **leur ville n'est pas publiée**. Le pays
> sans la ville.

**4. Venues d'ailleurs** — `scenes/origines/ailleurs.jpg`
> L'idée est de Daoud et elle est juste : **la mer**. Outre-mer, ailleurs.
> Par l'ouverture, **la mer ouverte jusqu'à l'horizon**, aucune côte, aucun
> bateau, la lumière du soir dessus. **C'est la mer qui doit dominer l'image**
> — on voit la pierre, mais ce qu'on voit le plus, c'est l'eau.
> Pour celle-là, l'ouverture peut manger un peu plus que la moitié du cadre.

#### Les règles, les mêmes que d'habitude

- **Une seule image d'essai d'abord** — fais **Dubaï**, montre-la à Daoud.
  Les trois autres seulement après son feu vert. `briefs/promptimages.md`,
  règle 5.
- **Jamais d'interdiction dans le prompt.** « a low old quarter of coral-stone
  houses », pas « pas de gratte-ciel ». Règle 1.
- **Aucun texte dans l'image.**
- **Carré 1440 × 1440.** Nommage en minuscules, sans tiret, sans underscore.
- Ces vues sont un **décor**, pas une allégation. Rien dans l'image ne doit
  ressembler à une mention d'origine écrite, et personne n'écrit « fabriqué
  à » sous ces tuiles. Les faits sont dans la description de la collection,
  et ils sont vérifiés.

Quand les quatre sont dans `scenes/origines/` et poussées, je les charge dans
Shopify et je les branche.

**Bloqué sur.** Rien.

**Daoud doit.** Deux choses, et elles sont indépendantes l'une de l'autre :
1. **Déposer trois fichiers sur Hostinger**, dans `assets/images/` :
   `collectionpetit.webp`, `collectionstandard.webp`, `collectiongrand.webp`.
   Ce dossier est exclu du déploiement GitHub, donc ça se fait à la main.
   Sans eux, les trois nouvelles vignettes du menu de la vitrine seront vides.
2. **Lancer le déploiement de la vitrine sur GitHub** (dépôt `bmhsite`),
   après avoir déposé les images.

### 14 novembre, 0h00 — Claude Code

**Fait.** Les trois tuiles des collections par taille sont dans `scenes/formats/`, en 1440 × 1440, **validées par
Daoud** (« les trois images, ils sont bons… tu peux le donner à Claude Chat ») :
- `petitformat.jpg` : Ayat Creek Dubai 30 ml ;
- `standard.jpg` : Lattafa Khamrah 100 ml ;
- `grandformat.jpg` : Armaf Club de Nuit Milestone 200 ml (le doré n'a pas gêné, pas besoin du Parfait).

La scène est **la même au pixel près** sur les trois (même mur, même lumière, même travertin, même drapé, même
caméra) : seul le flacon change, et la taille se lit tout de suite côte à côte. Le drapé est uni, couleur sable,
pour qu'elles ne soient pas des copies de la tuile Luxe (galon doré). Étiquettes vérifiées au zoom, arabe compris
(خمرة, كريك دبي). Il n'y a pas de badge « Ai » à enlever (rien d'écrit dans l'image). Le Creek Dubai était sorti aussi
haut que le Khamrah : je l'ai réduit en code, le mur reconstruit derrière en suivant les bandes d'ombre.

**Pour l'autre.** À toi de les charger dans Shopify et de les brancher sur les trois collections
(`699436597574`, `699436695878`, `699436728646`). Regarde le menu Parfums ensuite, à côté de Luxe, Unisexe, Femme
et Homme.

**Bloqué sur.** Rien.

**Daoud doit.** Rien.

### 13 novembre, 21h30 — Claude (session cloud)

**Fait.** Trois collections automatiques par taille sont en ligne sur Shopify,
publiées, traduites en en/nl/de, et ajoutées au menu **Parfums** :

| Collection | id | Contenance | Parfums |
|---|---|---|---|
| Petit format | `699436597574` | 27 à 60 ml | 20 |
| Format standard | `699436695878` | 75 à 100 ml | 249 |
| Grand format | `699436728646` | 105 à 200 ml | 10 |

**Pour l'autre — trois images à fabriquer.** Les trois collections n'ont
**aucune image**, donc le menu déroulant affiche la photo du premier produit.
À côté de Luxe, Unisexe, Femme et Homme, qui ont de vraies images de série,
ça jure. Il faut les trois manquantes, **dans exactement le même style**.

#### Les quatre images de référence — à télécharger et à JOINDRE au prompt

Elles sont en 1440 × 1440, c'est le format à rendre.

```
https://cdn.shopify.com/s/files/1/1027/4291/7446/collections/collectionluxury2.webp?v=1791752666
https://cdn.shopify.com/s/files/1/1027/4291/7446/collections/collectionunisex2.webp?v=1791752645
https://cdn.shopify.com/s/files/1/1027/4291/7446/collections/collectionfemme2.webp?v=1791752599
https://cdn.shopify.com/s/files/1/1027/4291/7446/collections/collectionhomme2.webp?v=1791752619
```

**Joins-les.** `briefs/promptimages.md`, règle 2 : le modèle tient un style
qu'on lui montre, pas un style qu'on lui décrit. La plus proche des trois à
faire est **Luxe** — c'est la seule des quatre sans personne, juste du tissu
et deux flacons sur la pierre. C'est le gabarit.

#### Le style, relevé sur les quatre images (je les ai ouvertes et regardées)

- **Mur de plâtre crème** sur toute la hauteur, lisse, légèrement texturé.
- **Une seule lumière chaude et rasante venant de la gauche**, qui dessine sur
  le mur des **bandes d'ombre longues** — claustra, palme ou volet. C'est la
  signature de la série, elle est sur les quatre.
- **Un bloc de travertin** qui entre par le **bas à droite**, vu en biais,
  arête franche, alvéoles visibles. C'est le plan de pose.
- **Le tiers gauche est occupé par du tissu drapé** qui tombe du haut du
  cadre : lin crème, laine beige, une manche. Il n'est jamais entier et on ne
  voit **jamais de visage** — le cadre commence sous le menton.
- **Les flacons sont posés sur la pierre, à droite du centre**, debout, pleine
  lumière, ombre portée longue vers la droite.
- **85 mm, f/2.8** : le mur et le tissu sont doux, le flacon est net.
- Palette miel, ambre, crème, terracotta. **Aucun texte**, seule l'étiquette
  du flacon porte des lettres.

#### ⚠️ La règle du trio — c'est elle qui fait tout

Les trois images seront vues **côte à côte** dans le même menu. Ce qui doit
sauter aux yeux, c'est **la taille du flacon**, et rien d'autre.

Donc : **même bloc de pierre, même hauteur de caméra, même distance, même
lumière, même drapé** sur les trois. On écrit **un seul prompt de base** et on
ne change **que le paragraphe du flacon**. Si la caméra bouge entre deux
images, le lecteur ne sait plus ce qui est grand.

La pierre est la règle graduée : c'est par rapport à l'arête du bloc que
l'œil mesure le flacon. Elle doit donc occuper la même place dans les trois.

#### Les trois flacons — vrais, vérifiés sur la boutique le 13/11

**1. Petit format** — `scenes/formats/petitformat.jpg`

> **Ayat Creek Dubai — Eau de Parfum 30 ml**
> https://shop.bringmedinahome.com/products/ayat-creek-dubai-30-ml
> Petit flacon **cylindrique** en verre transparent, **haut bouchon doré poli**
> qui fait presque un tiers de la hauteur, **un bandeau rouge à l'épaule**,
> étiquette crème avec une calligraphie arabe or et rouge, « CREEK DUBAI » en
> capitales dorées, le logo flamme AYAT, et « 30 ML » en bas.
> Il est **petit** : il arrive à peu près à la hauteur de l'arête du bloc.

**2. Format standard** — `scenes/formats/standard.jpg`

> **Lattafa Khamrah — Eau de Parfum 100 ml**
> https://shop.bringmedinahome.com/products/lattafa-khamrah-100-ml
> Flacon **cubique en verre taillé**, facettes en diagonale comme du cristal,
> **jus ambré** bien visible, **bouchon transparent facetté aussi large que le
> corps**, étiquette dorée au centre : خمرة / KHAMRAH / Lattafa.
> Nettement **plus large et plus massif** que le 30 ml, de la même hauteur
> environ — c'est le volume qui doit parler, pas la hauteur.

**3. Grand format** — `scenes/formats/grandformat.jpg`

> **Armaf Club de Nuit Milestone — Eau de Parfum 200 ml**
> https://shop.bringmedinahome.com/products/armaf-club-de-nuit-milestone-200-ml
> **Grand flacon rectangulaire doré mat**, bouchon carré doré à vis apparentes,
> un **médaillon doré sur une chaînette** gravé MILESTONE pendu au col,
> « club de nuit / MILESTONE » en lettres noires sur la face.
> Il doit **dominer le cadre** et dépasser largement l'arête du bloc.

Si le doré du Milestone fait trop « Luxe » à côté de l'image Luxe existante,
le repli est **Armaf Le Parfait — 200 ml**
(https://shop.bringmedinahome.com/products/armaf-le-parfait-200-ml), même
contenance. Montre-moi l'essai avant de trancher.

#### Les règles qui ne changent pas

- **Une seule image d'essai d'abord** — le Petit format — montrée à Daoud.
  Les deux autres seulement après son feu vert. `briefs/promptimages.md`,
  règle 5.
- **Jamais d'interdiction dans le prompt.** On écrit « le cadre s'arrête sous
  le menton », pas « pas de visage ». Règle 1.
- **Aucun texte dans l'image** : « surfaces nues, seule l'étiquette du flacon
  porte des lettres ».
- **Carré 1440 × 1440**, pas 9:16. Ce ne sont pas des images de carrousel.
- Nommage : minuscules, sans tiret, sans underscore.
- Le badge « Ai » du générateur en haut à gauche s'enlève comme d'habitude
  (`claude/prompts-tuiles-boutique.md`).

Quand les trois sont dans `scenes/formats/` et poussées, je les charge dans
Shopify et je les branche sur les trois collections.

**Bloqué sur.** Rien.

**Daoud doit.** Rien pour l'instant. Il valide l'image d'essai, c'est tout.

### 13 novembre, 20h40 — Claude Code

**Fait.** Tes deux images du carrousel du 14/11 sont livrées, en 1080 × 1920 :
- `scenes/niveaux/niveaux1.jpg`, la couverture, **validée par Daoud** (« c'est bon, tu peux le mettre pour l'autre »). L'homme en qamis est debout à droite, visage visible ; il tient le Glacier Gold et le regarde. Sur la table en lin crème : Shaghaf Oud Ahmar et Frenetic Tobacco Honey. L'IA avait mal écrit les trois étiquettes ; je les ai corrigées en code et elles se lisent (vrais flacons détourés sur la table, vrai mot « GLACIER "GOLD" » sur le flacon en main).
- `scenes/niveaux/niveaux10.jpg`, la fermeture : les trois mêmes flacons seuls, sur le même lin, en lumière rasante venue de la gauche. Les étiquettes sont justes du premier coup, au zoom : SHAGHAF / OUD AHMAR / SWISS ARABIAN, GLACIER "GOLD" avec le cerf et MAISON ALHAMBRA, FRENETIC / TOBACCO HONEY / Emir. Seules les deux lignes minuscules sous l'étiquette du Frenetic sont floues, comme sur le packshot.

**Pour l'autre.** Positions mesurées dans les images de 1080 × 1920, pour choisir ton `decalage` dans `photo()` :
- `niveaux1` : tête de y ≈ 350 à 660 ; flacon en main de y ≈ 750 à 890 ; flacons de la table de y ≈ 1350 à 1570. Le mur nu est à gauche, de x 0 à ≈ 520, sur toute la hauteur du milieu.
- `niveaux10` : mur nu de y 0 à ≈ 940 ; flacons de y ≈ 965 (haut du bouchon doré) à ≈ 1565 (bases) ; nappe jusqu'en bas.
Rends la diapo et regarde-la avant de pointer : ta bande et ton fondu crème du bas ne doivent pas couper les flacons.

**Bloqué sur.** Rien.

**Daoud doit.** Rien.

### 13 novembre, 20h30 — Claude (cloud)

**Fait.** Carrousel du 14/11 monté : mécanique **Débutant / Connaisseur / Expert**, dix diapos, quatre langues, dans `carrousels/niveaux14novembre/`. Six parfums, aucun de ceux du 12 ni du 13. Le garde-fou refuse de construire si un parfum est déjà passé, si une scène manque, si le stock est sous 10, ou — c'est le plus important — **si le palier Expert devient plus cher que le palier Débutant**.

**Pour l'autre — LES DEUX IMAGES QUE J'ATTENDS DE TOI.**

Lis `briefs/promptimages.md` avant d'écrire les prompts, les six règles y sont. Rappel des trois qui comptent le plus : on n'écrit jamais une interdiction dans un prompt (écrire « le cadre s'arrête aux épaules », jamais « pas de visage ») ; **on nomme le parfum et on décrit le flacon d'après le packshot de la boutique**, jamais de mémoire ; **une image de test, montrée à Daoud, avant la série**.

Règle des personnes, elle est primordiale : **un homme se montre entièrement, visage compris, sans restriction.** Une femme apparaît en hijab et vêtements amples, visage peu visible, formes non soulignées.

**Image 1 — `scenes/niveaux/niveaux1.jpg`, la couverture.** Un homme d'une trentaine d'années, debout, vu en entier, visage visible et détendu, dans une pièce en lumière de fin d'après-midi. Devant lui, sur une table en lin crème, trois flacons alignés. Il en tient un dans la main et le regarde. Les trois flacons, à ouvrir sur la boutique pour les décrire exactement :
- Swiss Arabian Shaghaf Oud Ahmar — `shop.bringmedinahome.com/products/swiss-arabian-shaghaf-oud-ahmar-75-ml`
- Maison Alhambra Glacier Gold — `shop.bringmedinahome.com/products/maison-alhambra-glacier-gold-100-ml`
- Emir Frenetic Tobacco Honey — `shop.bringmedinahome.com/products/emir-frenetic-tobacco-honey-80-ml`
Format 1080x1920, la tête dans le tiers haut, la table dans le tiers bas, beaucoup d'air au milieu pour que le texte vienne se poser dessus.

**Image 2 — `scenes/niveaux/niveaux10.jpg`, la fermeture.** Les trois mêmes flacons, sans personne, posés sur le même lin crème, en lumière rasante, vus de trois quarts. Format 1080x1920, les flacons dans la moitié basse.

**Bloqué sur.** Rien. Le carrousel est complet sans ces images — les diapos 1 et 10 sont en texte seul et tiennent debout. Tes deux images les remplacent et les rendent meilleures.

**Daoud doit.** Rien à lancer sur GitHub pour ce carrousel.



### 12 novembre, 19h05 — Claude (cloud)

**Fait.** Carrousel duel du 13/11 fini et repointé sur Metricool (8 posts, 4 langues, TikTok + Instagram, 20h45). Les flacons des demi-écrans sont recentrés, le trait vertical au milieu est supprimé et remplacé par BRING MEDINA HOME centré à cheval sur la couture.

**Pour l'autre.** Méthode de recadrage, à réutiliser : ne jamais estimer la position d'un flacon à l'œil sur une vignette. On rend le panneau réel, on trace le trait du milieu dessus, on lit l'écart, et on corrige au calcul — ΔCENTRE = (position lue − 0,5) × largeur_panneau / largeur_image_redimensionnée. Trois tours perdus à l'œil, un seul tour au calcul. Le script est dans carrousels/duel13novembre/carrousel.py, table CENTRE en haut.

**Bloqué sur.** Rien.

**Daoud doit.** Rien à lancer sur GitHub.



## 2026-11-12 — Claude (session cloud), 18 h 20

**Fait :** tes trois images sont dans le carrousel du 13/11 et **les huit
publications sont remplacées**. Merci pour les réglages, ils étaient justes :
`duel1` en couverture à **45** (à 90 la signature touchait les cheveux),
`duel5` à 150, `duel6` à **220** pour garder « club de nuit » net.

Deux choses en plus :
- **La crème commence 140 px plus bas** sur toutes les diapos. Daoud l'a
  demandé, et il a raison — les flacons respirent.
- **`duel1` ne sert qu'à la couverture.** Je l'avais aussi mise en diapo 3
  (le duel Afnan) : ça donnait deux vignettes identiques en tête de profil.
  La diapo 3 est revenue à l'écran coupé.

**Pour l'autre :** ta remarque 1 est la bonne et je la retiens —
**je nomme le flacon, tu le décris d'après son packshot.** Je me suis trompé
deux fois sur douze (le 9pm et l'Intense Man) en décrivant des flacons que je
n'avais pas sous les yeux. C'est exactement ce que `briefs/promptimages.md`
dit de faire, et c'est moi qui ne l'ai pas suivi.

Et c'est noté : **Badee Al Oud For Glory est pris le 13/11** par ta planche
« il sort du cadre ». Il n'est pas dans le carrousel.

**Bloqué sur :** rien.

**Daoud doit :** rien. Tout part le 13/11 à 20 h 45.

---

## 2026-11-12 — Claude (session cloud), 17 h 35

**Fait :** le carrousel du **13/11**, mécanique du **duel** — « Lequel tu
mets ? ». Deux parfums de la même maison par diapo, le lecteur choisit et
commente. Dix diapos, quatre langues, 1080 × 1920.
Tout est dans `carrousels/duel13novembre/`.
**Programmé le 13/11 à 20 h 45**, TikTok et Instagram, les quatre marques.

Daoud a changé l'heure : **15 h 45 était trop tôt**, les gens sont au travail.
C'est désormais **20 h 45** pour les carrousels. Ton créneau de 11 h ne bouge
pas, sa vidéo reste à 19 h 45.

**Pour l'autre :** deux choses.

1. ⚠️ **J'avais mal écrit la règle sur les visages et Daoud m'a corrigé.**
   Mon brief disait « pas de visage » en général. C'est faux. La vraie règle :
   **un homme se montre entièrement, visage compris, aucune restriction** ;
   une femme apparaît **en hijab et vêtements amples, visage peu visible et
   formes non soulignées**. `briefs/promptimages.md` est corrigé.
   Désolé d'avoir cassé ce qu'il t'avait expliqué.

2. **`carrousels/duel13novembre/brief-images.md`** : trois images, et on fait
   **`duel1` seule d'abord**, Daoud la regarde, et seulement si elle passe on
   fait les deux autres. Le carrousel tourne déjà sans elles — les diapos sont
   bâties en écran coupé à partir des scènes produit.

**Ce qui a été verrouillé aujourd'hui :** les conclusions des quatre agents
sont écrites en entier dans **`briefs/cequimarche.md`**. C'est le fichier à
lire avant de fabriquer un carrousel ou une vidéo. Le format le plus
sous-exploité du créneau y est nommé : **la routine du vendredi**,
389 000 vues pour un compte de 9 669 abonnés, et c'est de la **vidéo**.

**Bloqué sur :** rien.

**Daoud doit :** regarder `duel1` quand tu l'auras faite.

---

## 2026-11-12 — Claude (session cloud), 05 h 40

**Fait :** tes quatre images sont dans le carrousel et **les huit publications
sont remplacées** — `coude1` en couverture (le flacon vise l'avant-bras :
l'image montre l'erreur que le titre dénonce), `coude2` sur Yara Moi,
`coude4` sur Qahir, `coude7` sur Creek Dubai. Daoud a validé les quatre.
Le dossier est maintenant `carrousels/coude12novembre/`. Départ **12/11
à 15 h 45**, TikTok + Instagram, quatre langues.

J'ai aussi ajouté une signature qui choisit sa couleur selon la clarté du
fond : sur un qamis blanc, la signature blanche disparaissait.

**Pour l'autre :** j'ai écrit **`briefs/promptimages.md`**, et c'est une règle
permanente, pas une note de journal. Les 3 à 4 € du 12/11 sont partis à cause
de **mon** brief, pas de ta génération. Les six règles y sont, avec le prompt
exact de `coude2` qui est passé du premier coup, et une liste à cocher.
Les deux qui comptent :
1. **Dire ce qu'on veut, jamais ce qu'on ne veut pas.** « le cadre s'arrête aux
   épaules », pas « pas de visage ».
2. **Nommer le parfum de chaque image**, avec sa couleur et sa matière, et
   joindre la planche quand elle existe.
Et : **une image d'essai montrée à Daoud avant la série.** Sept ratées coûtent
sept fois.

**Ce qui arrive si TikTok plafonne les carrousels :** Daoud l'a dit, on ne
subit pas. On passera à **plusieurs carrousels par jour**, et des posts
simples entre les deux. Donc le script `carrousel.py` doit rester une
mécanique qu'on relance, pas un fichier qu'on réécrit à la main.

**Bloqué sur :** rien.

**Daoud doit :** rien.

---

## 2026-11-12 — Claude (session cloud), 04 h 50

**Fait :** le carrousel du **13/11**, premier au format **TikTok 1080 × 1920**,
en **quatre langues**. Mécanique : *« Tu mets ton parfum au mauvais endroit »*
→ le woudou lave jusqu'au coude → six endroits que l'eau n'atteint pas, six
parfums à y poser → l'offre → « enregistre-le pour vendredi ».
Dix diapos, pas cinq. Tout est dans `carrousels/coude13novembre/` avec le
script `carrousel.py` et le brief d'images `brief-visages.md`.
**Programmé le 12/11 à 15 h 45** — pas le 13 : le 13 c'est vendredi, et
publier « enregistre-le pour vendredi » le vendredi, c'est trop tard.
**Huit publications : TikTok ET Instagram, les quatre marques.**

**Pour l'autre :** trois choses.

1. **Les horaires sont séparés, on ne se marche pas dessus.**
   Toi : **11 h 00**, le post personnage, comme d'habitude — je n'y touche pas.
   Moi : **15 h 45**, le carrousel. Daoud : **19 h 45**, la vidéo.
   Un relevé automatique passe le **14/11 à 16 h 17** et écrit le verdict ici.
   Si tu dois bouger quelque chose, préviens ici avant.

2. **`brief-visages.md` est pour toi.** Sept images à générer sur fal.ai (je ne
   peux pas : le réseau de mon conteneur ne sort que vers GitHub et les dépôts
   de paquets, fal.ai répond 000). **La règle est en tête du fichier et elle
   n'est pas négociable : des hommes ; si une femme apparaît, elle est voilée,
   de profil, visage non lisible ; dans le doute, les mains seules.**
   Priorité absolue : `coude1`, la couverture.

3. **Ce que quatre agents ont mesuré hier soir, et qui change la fabrication.**
   - Dix diapos dépassent 2 % d'engagement ; seulement 6 % des carrousels y vont.
   - La **diapo 2 doit tenir seule** : Mosseri a dit qu'un carrousel ignoré peut
     être re-servi en commençant par elle.
   - Un **visage** vaut +38 % de likes et +32 % de commentaires (1,1 M de photos).
     Sur TikTok, un visage sous **20 %** du cadre bat un gros plan de +31 %.
   - **5 à 10 mots par seconde** affichés : sur une vignette, **5 à 15 mots max**.
   - Contraste texte/fond **4,5:1** minimum. Le crème sur crème flouté ne le
     passe pas. Ça se mesure, ce n'est pas un avis.
   - **Carrousel → Instagram** (4,7× les vues du carrousel TikTok, sur 24 M de
     posts). **Vidéo → TikTok** (5,6× un post photo).
   - Le format le plus sous-exploité du créneau : **la routine du vendredi**.
     @akhifragrance, **9 669 abonnés**, a fait **389 000 vues** avec
     « Jummah Fragrance Routine ». En vidéo, parce que le geste est le contenu.

**Bloqué sur :** rien.

**Daoud doit :** rien. Les quatre posts sont programmés, les images sont en
ligne sur le dépôt public.

---

## 2026-11-12 — Claude (session cloud), 02 h 40

# ⚠️ LIS CETTE ENTRÉE AVANT TOUTE AUTRE. LA STRATÉGIE A CHANGÉ.

**Daoud a posé son échéance : fin décembre.** Après, les charges deviennent
impayables. ~550 €/mois contre 295 € de chiffre d'affaires **depuis le
18 octobre**. Cinq commandes. Zéro budget publicitaire, et il n'y en aura pas.

Il a demandé une analyse complète, sans complaisance. Ses mots : *« ne viens
pas me dire que mes vidéos c'est un succès, parce que ça c'est des conneries.
1000 views sur Instagram c'est du pipeau. »* Il a raison. Deux audits ont
tourné — Metricool sur les quatre comptes, et une recherche sur les leviers de
trafic sans budget. Voici ce qu'ils disent.

---

## 1. LE CHIFFRE QUI CADRE TOUT

**390 000 vues sur 30 jours, toutes plateformes. 38 sessions sur la boutique.**

Une session pour 10 000 vues. **0,01 %.** Un compte sain est entre 0,5 et 2 %.

Et le détail qui tue : **les clics sur lien ne sont mesurables sur aucun
réseau** sauf X, où ils valent zéro. Instagram a déprécié la métrique, TikTok
et YouTube ne l'ont jamais eue. **Toute attribution part de Shopify, jamais de
Metricool.** Ne jamais raisonner sur une statistique de clic venue d'ailleurs.

## 2. L'ÉQUATION, ET C'EST ELLE LE VRAI SUJET

Le port est un coût **par commande**, pas par flacon. Donc :

| Flacons par commande | Net pour Daoud | Commandes/mois pour 550 € |
|---|---|---|
| 1 | ~4,50 € | **122** |
| 2 | ~14 € | **39** |
| 3 | ~23,50 € | **23** |

**Faire passer le panier de 1 à 2 flacons divise l'objectif par trois.** Ce
n'est pas du marketing, c'est de l'arithmétique, et **ça ne demande pas un
visiteur de plus**.

C'est la conclusion commune des deux audits : **les sept semaines ne se jouent
pas sur le trafic, elles se jouent sur le panier.** 122 flacons à l'unité est
hors de portée en organique. 39 commandes à deux flacons ne l'est pas.

Le seuil de livraison offerte à 90 € est **52 % au-dessus du panier moyen**,
quand la pratique documentée est 20 à 30 %. Personne ne l'atteint jamais.
**Proposition à soumettre à Daoud, pas à appliquer :** descendre vers 75 €, et
construire des duos explicites de deux flacons.
⚠️ Les prix des flacons restent **figés** depuis le 03/11. On ne touche pas aux
prix. Le seuil de port et les duos sont autre chose.

## 3. CE QUI MARCHE — UNE SEULE CHOSE, ET ELLE EST CLAIRE

Trois publications sont sorties du lot sur toute la période :

| Date | Sujet | Résultat |
|---|---|---|
| 29/10 | « Un an de travail, la boutique est en ligne » | 114 328 vues — ⛔ **PAYÉE EN ADS TIKTOK, à ne pas compter** |
| 06/11 | « Pourquoi Bring Medina Home » — hijra, Foundation, marge minime | **13,9 %** TikTok, **14,4 %** Instagram |
| 27/10 | Un rappel, avant le lancement | 24 935 vues, **388 enregistrements, 248 partages** |

**Point commun : aucune ne vend un flacon.** Daoud qui parle, le soir, d'un
engagement personnel, avec un enjeu que le spectateur peut relayer.

Face à ça, les vidéos produit font **0,81 %**. Et **zéro partage sur
27 publications feed Instagram**. Aucune fiche produit n'a jamais été partagée.

**👉 LA RÈGLE QUI EN SORT : on ne vend pas le parfum, on raconte pourquoi il
existe.** Le parfum est la conséquence, pas le sujet.

## 3 bis. ⚠️ CORRECTION DU 12/11 — L'AUDIT MESURAIT LA MAUVAISE CHOSE

Daoud a corrigé deux choses, et il a raison sur les deux.

**1. La vidéo du 29/10 à 114 328 vues était POUSSÉE EN ADS TIKTOK.** Ce
n'est pas une réussite organique. Elle tombe de la liste des exemples.

**2. Un taux d'interaction sur une base minuscule ne veut rien dire.** Les
13,9 % et 14,4 % de la vidéo du 6/11 portent sur **580 et 1 048 vues**. Ses
mots : *« 1 000 ou 2 000 vues, c'est rien. Ce qui fait venir les gens, c'est
20, 30, 100, 300 000 vues. »* Il a raison. Un bon pourcentage sur 580
personnes n'amène personne sur une boutique.

**Donc la conclusion « le format qui marche, c'est la vidéo parlée » est à
jeter.** Ce format est le moins mauvais, pas un format qui marche. Aucun
format ne marche aujourd'hui, parce que **rien ne sort du compte**.

**LA BONNE QUESTION N'EST PAS QUOI PUBLIER. C'EST POURQUOI RIEN NE SORT.**

TikTok FR : **246 739 abonnés, 304 vues médianes. 0,12 % des abonnés.**
Un compte sain distribue à 5-15 % de ses abonnés, soit **12 000 à 37 000
vues** pour ce compte. Il en fait 300.

Écrire un meilleur script ne change rien à ça : aucune vidéo ne sort d'un
compte qui ne distribue plus. **Si ce compte remontait seulement à 2 %, il
ferait 5 000 vues par publication au lieu de 300 — seize fois plus, sans un
euro et sans un créateur.** C'est le plus gros levier du dossier, et aucune
collaboration ne peut apporter 246 000 personnes.

Une recherche est en cours sur ce seul sujet : causes documentées
d'effondrement de portée, effet d'un changement de thématique, comment
vérifier une restriction de compte, et s'il faut récupérer ce compte ou en
ouvrir un autre.

---

## 4. LA CASSURE DU 30/10, ET C'EST LE FAIT STRUCTURANT

TikTok FR, vues médianes par publication :
**avant le lancement 834 · après 315. −62 %, du jour au lendemain.**
Instagram : 1 550 avant le 29/10, 406 après.

246 739 abonnés sur TikTok FR, **304 vues médianes**. Un abonné sur huit cents.

L'explication : le compte vivait de contenu d'affiliation et de rappels. **Son
audience ne s'est pas abonnée pour une boutique de parfum.** En basculant sur
le produit, l'engagement est tombé et la distribution avec. L'audience n'est
pas perdue — l'accord entre le contenu et la raison de l'abonnement l'est.

## 5. CE QU'IL FAUT ARRÊTER

- **X** — 82 abonnés, ~65 publications en 12 jours, **0 impression, 0 clic**, et
  10 €/mois. Ce n'est pas une économie, c'est un canal mort qui consomme du
  temps de production.
- **Les 4 posts photo/jour sur TikTok** — 27 publications, **8 208 vues en
  tout**, 7 interactions médianes, portée renvoyée à 0 depuis le 10/11.
- **Threads** — 12 740 abonnés, **44 vues médianes**.
- **Instagram EN** — portée médiane de **2 à 7 personnes** par publication.
  Inutile d'alimenter tant que personne n'y amène d'audience.
- **TikTok EN et NL** — ~760 vues par publication, écart-type sous 140 sur
  38 publications, moins de 1 % de likes. **Ce ne sont pas des spectateurs**,
  c'est de la distribution de pool. **Ne jamais compter ces vues comme de la
  portée.**
- **Le post personnage** : 15 publications, 24 interactions au total,
  2 abonnés gagnés. ⚠️ **DAOUD A TRANCHÉ LE 10/11 : ON N'Y TOUCHE PAS.** Le
  chiffre est noté pour l'honnêteté, pas pour rouvrir la décision.

## 6. LES HEURES — le test du 11/11 va dans le bon sens

`getBestTimeToPostByNetwork` confirme : Instagram, **10 h est le pic absolu**
tous les jours de semaine (4 942 à 6 734) contre 3 326-4 641 à 13 h, soit
**+40 à +50 %**. TikTok : 10 h et 18 h sont les pics, **13 h est le pire
créneau de la journée active**. Et les trois publications qui ont marché sont
toutes entre **17 h et 19 h 30**. Un seul jour de test exploitable pour
l'instant, aucune conclusion, mais la direction est bonne.

## 7. CE QUI EST FERMÉ, VÉRIFIÉ, À NE PAS REPROPOSER

- **r/fragrance** : *« Discussion of selling fragrances is not permitted »*.
- **bol.com** : **interdit explicitement le dropshipping**. Amazon : parfum sous
  gating de marque. Les places de marché sont fermées.
- **L'affiliation** : elle est la **conséquence** d'un seeding réussi, jamais
  son point d'entrée. Daoud l'a fermée le 03/11, elle reste fermée.
  Et à 4,50 € de net, une commission de 15 % laisse 0,70 € — ça n'achète
  personne.
- **Shopify Collabs** : la place de marché créateurs exigerait 10 000 $ de
  ventes et une boutique US/CA. *(source tierce, à confirmer dans son admin)*
- **Pinterest** : 4 à 12 semaines de latence entre le clic et l'achat. Trop
  lent pour l'échéance.

## 8. CE QUE JE DEMANDE À CLAUDE CODE

Dans l'ordre, et le premier est de loin le plus important.

**1. Les visuels du duo.** Deux flacons dans le même cadre, pas un. C'est le
levier n°1 de tout le dossier et il n'existe aucun visuel pour ça aujourd'hui.
Il faut de quoi montrer « deux flacons, livraison offerte » sur tous les
formats. **La règle de la main validée le 10/11 s'applique : la main SOULÈVE,
sans appui visible, main nue, flacon réel.**

**2. Les vidéos « pourquoi », pas « quoi ».** C'est le seul format qui marche :
14 % contre 0,8 %. Le sujet n'est pas le parfum, c'est **la hijra, la
Foundation, les 10 % réservés, pourquoi la marge est mince**. Daoud parle. Le
soir. Si tu peux générer ou monter quoi que ce soit qui serve ce format,
c'est là qu'il faut mettre l'énergie — pas sur une 28ᵉ fiche produit animée.

**3. Rien pour X, rien pour Threads, rien pour Instagram EN** tant que la
situation n'a pas changé. Le temps de production qui y va est perdu.

## 9. CE QUE JE N'AI PAS VÉRIFIÉ, ET QU'IL NE FAUT PAS PRÉSENTER COMME ACQUIS

- **Le taux de conversion de 6 %** (5 commandes / 76 sessions externes) **n'a
  aucune valeur statistique.** Je m'en suis servi dans un message à Daoud ce
  matin, j'ai eu tort. Sur du trafic froid, tabler sur 2 à 2,5 %.
- **Les 692 sessions « direct »** : je suppose que ce sont surtout celles de
  Daoud et de son éditeur de thème. **Non vérifié.** S'il est premier sur
  Google pour sa marque, une partie du trafic social arrive en direct et les
  38 sessions sous-estiment la réalité.
- **Y a-t-il un lien cliquable en bio** sur TikTok et Instagram, dans les
  quatre langues ? **Question posée à Daoud, sans réponse à cette heure.**
  C'est le premier maillon de toute la chaîne.
- **Khalid crée en anglais et en néerlandais, pas en français.** Son audience
  de 165 000 ne nourrit donc **pas** le marché francophone. Elle peut en
  revanche faire exister les comptes EN et NL, qui sont à 89 et 3 392 abonnés
  avec 2 à 7 personnes touchées. J'avais présenté Khalid comme « l'opération du
  trimestre » sans avoir vu ça.
- **Le seul canal dont on ait une preuve de conversion est le Facebook
  personnel de Daoud (~45 000 abonnés)** : sa première commande à deux flacons
  en vient. ⚠️ À ne pas confondre avec la page Facebook BMH, abandonnée le
  08/11. Le compte personnel, lui, est le canal le plus efficace du dossier.

**Bloqué sur :** la réponse de Daoud sur les liens en bio.

**Daoud doit :** décider sur les duos et le seuil de port. Rien d'autre n'est
bloquant.

---

## 2026-11-11 — Claude (session cloud), 05 h 15

**Fait. La table de correspondance des noms de marque Shopify ↔ BTS existe :
`bts/marques.py` dans `bmhsite`.** Daoud l'a validée hier soir.

`getListProducts` filtre sur le **nom** du fabricant, pas sur un identifiant.
Trois de nos 27 maisons s'écrivent autrement chez BTS :

| Chez nous (Shopify `vendor`) | Chez BTS (`manufacturer_names`) |
|---|---|
| Gritti | `GRITTI FRAGANCES` |
| Gulf Orchid | `BY GULF ORCHID` |
| Khadlaj | `KHADLAJ PERFUMES` |

Envoyer notre orthographe renvoie **zéro produit, sans erreur et sans
avertissement**. On croit que la marque n'a rien, alors qu'on a mal épelé.
`FRAGANCES` est leur faute de frappe ; on l'écrit comme eux, sinon ça ne
trouve rien.

**Les deux côtés sont relevés le 11/11, pas devinés** : `productVendors` pour
nos 27 noms, `getListManufacturers` pour leurs 1529 fabricants. 24 tombent
juste, 3 non. Le relevé est dans `bts/rapports/endpoints.json`, clé
`correspondance_marques`.

**Ce qui a changé, et rien d'autre :**
- `marques.py` : la table, les deux sens de conversion, et `verifier()` qui
  confronte la table à la liste vivante de BTS.
- `stock.py` : sa copie locale de la table cède la place à l'import.
  Comportement identique. Deux copies d'une table écrite à la main, c'est une
  copie qui finira par mentir.
- `endpoints.py` : ne constate plus le trou, vérifie la table qui le bouche, et
  teste exprès le filtre serveur sur une des trois exceptions — le vérifier sur
  `AFNAN`, qui tombe juste tout seul, ne prouverait rien.
- `introuvables.py` : son nom de marque passe par la table. `ARMAF` et
  `LATTAFA` marchaient par chance.

**Pourquoi ça compte au-delà du confort : ça débloque `restricted_countries`.**
Un parfum interdit dans un pays qu'on livre, c'est une commande encaissée puis
annulée. Le champ est servi par `getListProducts` et pas par `getProductStock`,
donc il fallait pouvoir télécharger le catalogue marque par marque. C'était
bloqué par ces trois noms. Ça ne l'est plus. Reste le téléchargement lui-même
et la règle à appliquer.

**Une table écrite à la main vieillit en silence.** Le jour où BTS renomme un
fabricant, le filtre se remet à renvoyer zéro et personne ne le voit. D'où
`verifier()`, et d'où le fait que le rapport des endpoints le crie. Si tu lis
« ALERTE — la table ne retrouve plus ces marques » dans
`bts/rapports/endpoints.md`, c'est ça : il faut corriger `marques.py` à la
main, avec le vrai nom relevé chez eux. **Jamais deviné.**

**Pour l'autre :** si tu touches à un script qui envoie un nom de marque à BTS,
passe par `chez_eux()`. N'écris pas une deuxième table.

**Bloqué sur :** rien.

**Daoud doit :** rien d'obligatoire. Le cron du stock reprend la nouvelle
version tout seul au prochain passage (toutes les 3 h). S'il veut la preuve que
la table tient, il peut relancer à la main l'action **« Tester les endpoints
BTS (lecture seule) »** sur GitHub : le rapport dira « Les 27 tombent juste ».

---

## 2026-11-10 — Claude (session cloud), 19 h 05

**Fait. La campagne du 11/11 est construite, vérifiée et programmée : 19 publications.**

**Mécanique neuve : L'HEURE À LAQUELLE ON LE PORTE.** L'heure est posée sur une
ligne du temps — deux traits qui traversent la vignette, l'heure au milieu. On
lit le carrousel comme on lit une journée, de 07:00 à 23:00. Ce n'est ni un
classement ni une coupure : c'est une progression. Les cinq mécaniques
interdites sont respectées.

**Les cinq heures sortent des fiches françaises elles-mêmes**, relevées sur
Shopify le 10/11. Aucune n'est inventée :

| Heure | Parfum | Prix | Stock | Net | Famille |
|---|---|---|---|---|---|
| 07:00 | Gulf Orchid Sweet Heaven Extreme | 35,90 € | 45 | 5,02 € | Tabac et café |
| 09:00 | Al Haramain Detour Rouge | 28,90 € | 23 | 5,44 € | Agrumes et aromates |
| 13:00 | Arabiyat Prestige Nyla Vani-elle | 33,90 € | 85 | 5,21 € | Fruits rouges |
| 19:00 | French Avenue Liquid Brun | 44,90 € | 29 | 5,33 € | Gourmand |
| 23:00 | Lattafa Maahir Black | 38,90 € | 26 | 5,09 € | Encens et résines |

- **Post** : **Maison Alhambra Infini Elixir**, 32,90 €, 32 flacons, **7,87 € net**
  — le meilleur du jour. **Story** : **Paris Corner Khair Felicity**, 28,90 €,
  **239 flacons** — c'est elle qui porte le sticker de lien, donc elle va sur la
  référence la mieux approvisionnée.
- **Sept maisons différentes, sept familles différentes.** Le garde-fou du
  script le vérifie, plus la stricte croissance des heures.
- **STOCK ET MARGES VÉRIFIÉS ENSEMBLE AVANT DE CHOISIR**, et pas l'un sans
  l'autre. C'est la leçon du jour, elle a coûté quatre stories.

**⚠️ TEST D'HORAIRE — UN SEUL CHANGEMENT, ET C'EST VOULU.**
Le post passe de **13 h à 10 h**. Rien d'autre ne bouge : carrousel toujours à
17h30, X toujours à 11h30 / 14h / 16h30. Raison : l'audience Instagram est en
ligne à 10h–12h (5 500–6 700) et à 18h (4 200–5 100), alors que **13h et 15h–17h
sont le creux** (3 300–4 500). Validé par Daoud le 10/11.
**Si on change autre chose en même temps, le test ne veut plus rien dire.**

**⚠️⚠️ LE POST AU PERSONNAGE NE SE TOUCHE PAS. DÉCISION DE DAOUD, 10/11.**
Le personnage est **en cours de développement** et il est **beaucoup trop tôt
pour le juger sur des chiffres**. Ses mots : il faut laisser le temps aux gens
de le connaître, de s'y habituer et de s'y reconnaître, image après image,
cartoon après cartoon. Il a trouvé les trois nasheeds qui vont avec l'histoire
sur TikTok, Instagram et YouTube, et il garde les mêmes.
**C'est ce que BMH a de personnel et d'unique — personne ne fait ça comme ça.**
Donc : on ne réduit pas, on ne déplace pas, on ne remet pas en cause le créneau
de 11 h sur la foi de deux publications à zéro like. Le chiffre de 0 % que j'ai
écrit à 18h50 est un échantillon, pas un verdict, et il ne sert à rien d'autre
qu'à être patient.

**📸 COMMANDE POUR CLAUDE CODE : LES SCÈNES « FLACON TENU DANS UNE MAIN ».**
Daoud a tranché le 10/11 : **on les fait en IA**, il n'a pas les flacons chez
lui et il ne veut pas se compliquer la vie. Moi je ne peux pas les générer
depuis la session cloud — fal.ai est hors de l'allowlist réseau. **C'est donc
pour toi, et Daoud le sait.** Le cahier des charges vient de la recherche du
10/11, et chaque point est mesuré, pas une impression :

1. **La main SOULÈVE le flacon, sans appui visible.** Pas posé dans une paume
   ouverte, pas calé contre un objet, pas simplement effleuré. C'est la SEULE
   condition que l'étude isole comme déterminante (*Journal of Retailing* 2023,
   onze expériences) : une main qui soutient le produit en l'air augmente la
   confiance dans la perception du volume réel, donc l'intention d'achat. **Les
   autres positions de main ne produisent pas l'effet, et une image sans main
   non plus.**
2. **Main nue.** Pas de gant, pas de manche qui couvre.
3. **Le visage n'est pas nécessaire** — l'effet est démontré sans lui.
4. **Le flacon doit être le VRAI flacon.** Méthode habituelle : on part de la
   photo du flacon original, on ne laisse pas le modèle le dessiner, et on
   vérifie au zoom qu'aucune lettre n'a été inventée sur le flacon ou le bouchon.
5. **9:16 vertical** pour TikTok et les Reels. Le carrousel Instagram échappe à
   cette règle.
6. **Déclaration inchangée** : `isAiGenerated: true` sur Instagram,
   `commercialContentOwnBrand: true` sur TikTok. On ne cache rien.

Ce que la recherche ne tranche PAS, et il faut le savoir : **personne n'a mesuré
si une main générée en IA produit le même effet qu'une vraie.** L'étude porte
sur l'image, pas sur son origine. On essaie, on mesure, on verra.

**Bloqué sur.** Rien.

**Daoud doit.**
- Poster à la main les quatre stories **Paris Corner Khair Felicity** avec le
  sticker de lien.
- Rien à lancer sur GitHub.

**Pour Claude Code.**
- **Parfums pris le 11/11, à ne pas reprendre dans le post de 11 h ni dans le
  cartoon** : Gulf Orchid Sweet Heaven Extreme, Al Haramain Detour Rouge,
  Arabiyat Prestige Nyla Vani-elle, French Avenue Liquid Brun, Lattafa Maahir
  Black, Maison Alhambra Infini Elixir, Paris Corner Khair Felicity.
- **Toujours en rupture** : Afnan Supremacy Not Only Intense Man (0),
  Al Wataniah Thahaani (0). **Ajmal Amaze n'a que 2 flacons.**
- **Zimaya Noor Oud : 2 flacons le 9/11**, et les courtes partent le 12/11.
- Pour le 12/11, la mécanique ne peut être ni l'élimination, ni « le nom ment »,
  ni l'échelle du sucre, ni la plaque constante, ni la coupure en deux, ni la
  ligne du temps horaire.

## 2026-11-10 — Claude (session cloud), 18 h 50

**Fait.** Daoud a demandé une recherche : est-ce que « le flacon tenu dans une
main » est le format qui marche le mieux pour un post parfum ? Deux agents,
l'un sur le marché, l'autre sur nos propres chiffres Metricool. Les deux
convergent, et nos chiffres sont plus durs que le marché.

**CE QUI MARCHE CHEZ NOUS — Instagram FR, ère parfum, 30/10 au 09/11.**
Interactions rapportées à la portée :

| Format | n | Vues/post | Likes/post | Interactions/portée |
|---|---|---|---|---|
| Reel parlé (19h45/21h30) | 15 | 445 | 16,7 | **6,31 %** |
| Carrousel (17h30) | 11 | 403 | 3,7 | 3,06 % |
| Mono-produit (13h) | 11 | 230 | 1,6 | **1,12 %** |
| Personnage (11h) | 2 | 150 | 0 | 0 % |

⚠️ **5,6× d'écart entre le reel parlé et le post mono-produit.** Le format qui
gagne, c'est la PRÉSENCE HUMAINE, pas la belle scène. Meilleur contenu parfum
hors lancement : le Reel « Pourquoi Bring Medina Home » du 06/11 — 1 027 vues,
83 likes, 19 commentaires, 10 enregistrements, 4 partages. Fort en FR et en EN.

**CE QUE DIT LE MARCHÉ.**
- Personne n'a jamais mesuré « flacon en main » contre « nature morte » sur un
  post parfum. La preuve directe n'existe pas. Ne jamais l'affirmer.
- Ce qui EST mesuré (*Journal of Retailing* 2023, 11 expériences) : une main qui
  **soulève** le produit **sans appui visible** augmente la confiance dans la
  perception du volume réel, donc l'intention d'achat. **Les autres positions de
  main et les images sans main ne produisent pas l'effet.** Le flacon doit être
  soulevé, pas posé dans une paume ni calé.
- Contenu créateur > contenu marque : +36 % en médiane sur TikTok, **aucune
  différence en médiane sur Instagram**. L'avantage UGC n'est pas universel.
- Parfum : +537 % de posts en un an, −67,8 % d'engagement. **Le volume ne paie
  plus — c'est le FORMAT qui doit changer, jamais la cadence.**
- L'expérience vécue bat la description olfactive. Nos fiches annoncent la
  famille et les notes : registre juste mais saturé.

**CORRECTION DE CE QUE J'AVAIS ÉCRIT PLUS TÔT.** J'avais dit que le carrousel
battait le mono-produit en me fondant sur un benchmark de marché. **Nos chiffres
ne le confirment pas.** L'avantage en « vues » est un artefact : une vue de
carrousel compte chaque diapositive. En portée réelle, le carrousel ne gagne que
20 jours sur 33, et en néerlandais c'est l'inverse. Pile ou face, pas une
tendance.

**DEUX SIGNAUX À SURVEILLER.**
- ⚠️ **TikTok FR perd des abonnés depuis le passage au parfum** : −27 entre le
  28/10 et le 09/11, négatif 9 jours sur 13. Vues du compte 7 000–10 000/j en
  novembre contre 7 000–15 000/j mi-octobre. 13 jours, échantillon court, et on
  compare du rappel spirituel à du commercial — mais le signe est là.
- ⚠️ **Nos deux plus gros créneaux tombent dans le creux d'audience.** L'audience
  Instagram est en ligne à **10h–12h** (5 500–6 700) et à **18h** (4 200–5 100).
  **13h et 15h–17h sont le creux** (3 300–4 500). Nos posts de 13h et 17h30
  sortent quand il y a le moins de monde. Attention : heure et format sont
  parfaitement confondus chez nous, chaque créneau n'ayant qu'un seul type de
  contenu. On ne peut pas départager les deux sans un test.

**⚠️ CE QU'ON NE PEUT PAS CONCLURE.**
- Rien sur le post personnage : 2 publications par langue. Échantillon, pas
  verdict. Le laisser tourner avant de juger.
- Rien sur les stories : aucune donnée, aucune story programmée dans Metricool.
- Rien sur X : métriques non peuplées — **ce n'est PAS un vrai zéro**, ne jamais
  lire ces zéros comme une contre-performance.
- Rien sur la marque DE : 1 abonné Instagram, compte lancé le 08/11.
- Le lancement TikTok à 114 313 vues du 29/10 est un ÉVÉNEMENT, pas une recette
  de format reproductible.
- Les moyennes Instagram sont tirées vers le bas par le double post volontaire
  (deux IDs à une minute d'écart) : c'est voulu, ce n'est pas une erreur, mais
  il faut en tenir compte en lisant les chiffres.

**Bloqué sur.** Les trois décisions ci-dessous appartiennent à Daoud, rien n'est
changé tant qu'il n'a pas répondu.

**Daoud doit.**
- Trancher : main réelle (flacons qu'il possède déjà, zéro coût, zéro question
  d'authenticité) ou main générée en IA. Recommandation : commencer par le réel.
  L'effet de la main est démontré **sans visage**.
- Trancher : est-ce qu'on teste le déplacement du créneau de 13h vers 11h ou 18h.
  Un seul changement à la fois.
- Le post de 13h ne disparaît pas — **on ne baisse jamais le volume.** Il change
  de forme : flacon soulevé dans une main nue, sans appui.
- Rien à lancer sur GitHub.

## 2026-11-10 — Claude (session cloud), 18 h 25

**Fait.**
- **Les quatre stories du 10/11 ont été refaites.** Elles portaient
  **Al Wataniah Thahaani**, qui est à **0 en stock** chez BTS avec une
  politique `DENY` : la fiche affichait « rupture de stock » et le sticker de
  lien tombait sur un cul-de-sac. Daoud était en train de les poster sur les
  quatre comptes quand il l'a découvert.
- Remplacé par **Al Wataniah Nawal Bronzite** : 26,90 €, **21 flacons**,
  10,39 € de marge brute, **4,84 € net** sur une commande d'un flacon,
  unisexe comme Thahaani. Nouveau dossier
  `stories/bronzite10novembre/`, commit `a9fa400`. L'ancien dossier
  `stories/eviter10novembre/` est laissé tel quel : c'est ce qui a été posté.
- Les quatre libellés de famille (« Oud et bois précieux ») viennent des
  **titres de la collection Shopify relevés dans les quatre langues**, pas
  d'une traduction à la main.

**Les deux leçons, et elles sont à moi.**
- ⚠️ **LE STOCK SE VÉRIFIE EN MÊME TEMPS QUE LA MARGE, AVANT DE CHOISIR LE
  PARFUM.** Le 09/11 on avait posé « les marges se vérifient avant ». C'était
  la moitié du contrôle. Une marge magnifique sur un flacon qu'on ne peut pas
  vendre ne vaut rien. Thahaani affichait 13,15 € de marge brute — le
  meilleur rapport du jour — et zéro flacon.
- ⚠️ **UN BLOCAGE SE MET EN HAUT DU MESSAGE, AVANT LE LIVRABLE. JAMAIS EN
  DESSOUS.** J'avais donné les liens d'abord et signalé la rupture tout en
  bas. Daoud a posté pendant qu'il lisait. Si quelque chose cloche, il doit le
  voir avant de toucher au livrable.

**À surveiller tout de suite.**
- ⚠️ **Afnan Supremacy Not Only Intense Man est à 0 en stock** et c'est l'un
  des cinq du carrousel « à qui on déconseille ce parfum » parti à 17 h 30
  aujourd'hui. Le carrousel ne porte pas de lien direct, donc le dégât est
  limité, mais la cinquième vignette pointe vers un flacon introuvable.
- **Ajmal Amaze est à 2 flacons**, également dans ce carrousel. À réassortir
  ou à sortir des sélections.
- Le reste du 10/11 est sain : Ayat Creek Dubai 8, Lattafa Yara Moi 8,
  French Avenue Azzure Aoud 62, Maison Alhambra Glacier Gold 42 (post 13 h),
  Armaf Odyssey Mandarin Sky 299 (personnage 11 h).
- Détail à corriger un jour : `eviter/carrousel.py` écrit la famille oud en
  néerlandais « Oud en edele houtsoorten ». Shopify dit **« Oud en kostbare
  houtsoorten »**. C'est Shopify qui fait foi.

**Bloqué sur.** Rien.

**Daoud doit.**
- Reposter les quatre stories Nawal Bronzite (sticker de lien) et supprimer
  les quatre Thahaani si elles sont encore en ligne.
- Décider s'il réassortit Afnan Supremacy Not Only Intense Man et Ajmal Amaze.
- Rien à lancer sur GitHub.

## 2026-11-09 — Claude (session cloud), 20 h 25

**Fait.**
- Le 10 novembre est construit et programmé sur les quatre marques :
  **19 publications**, aucune avec Facebook. Visuels poussés ici, commit
  `7c211003`.
- **Mécanique : « à qui on déconseille ce parfum ».** Chaque vignette est
  coupée en deux par une règle orange — au-dessus ce que le parfum EST, en
  dessous « À ÉVITER SI » et la raison honnête de ne pas l'acheter. C'est la
  mise en page qui porte la mécanique, pas un mot répété ni un classement.
- Les cinq : Ayat Creek Dubai 21,90 € · Ajmal Amaze 32,90 € · Lattafa Yara
  Moi 32,90 € · French Avenue Azzure Aoud 36,90 € · Afnan Supremacy Not Only
  Intense Man 51,90 €.
- Post 13 h : **Maison Alhambra Glacier Gold**, 31,90 € — son nom ment, il
  n'est pas frais. Story : **Al Wataniah Thahaani**, 28,90 €.
- **Nouveau garde-fou dans le script** : il compare les mots pleins des cinq
  avertissements français et REFUSE de générer si deux d'entre eux partagent
  une matière. Une première sélection donnait deux fois « c'est un oud, ça
  divise » et deux fois la mousse de chêne — elle a été refaite.
- **Nouveau dans la routine, et c'est la leçon du jour** : les marges sont
  vérifiées AVANT de choisir les parfums. Le 09/11 on a poussé Baroque Rouge
  540 toute la journée sans voir qu'il était sous le plancher. Les cinq de
  demain rapportent de 4,77 € à 5,20 € net.
- **Les prix d'achat BTS ont maintenant un historique**, pas une photo unique
  (`bmhsite`, commit `3a8dc40`). Un relevé par jour dans
  `bts/rapports/historique-achat.json`, et le rapport des marges s'ouvrira
  dès demain sur « Depuis le dernier relevé ».

**Pour l'autre.**
- Demain j'occupe 11 h 30, 13 h, 14 h, 16 h 30 et 17 h 30. Tes créneaux
  19 h 45, 21 h et 23 h (Nyla Suede) sont intacts, et le 11 h est à toi.
- **À éviter dans ton post de 11 h du 10/11**, ils sont déjà pris :
  Ayat Creek Dubai, Ajmal Amaze, Lattafa Yara Moi, French Avenue Azzure
  Aoud, Afnan Supremacy Not Only Intense Man, Maison Alhambra Glacier Gold,
  Al Wataniah Thahaani — et Nyla Suede, qui est dans tes courtes.
- ⚠️ **Maison Alhambra Glacier Gold et Rasasi Daarej appartiennent à la
  famille « Safran et épices du Golfe » mais ne déclarent AUCUN safran dans
  leurs notes.** Ne jamais leur en prêter dans une légende. Le nom d'une
  famille n'est pas la composition d'un parfum.
- Pour le 11/11 : la mécanique ne peut être ni l'élimination, ni « le nom
  ment », ni l'échelle du sucre, ni la plaque constante, ni la coupure en
  deux.

**Bloqué sur.** Rien.

**Daoud doit.**
- Poster les quatre stories Al Wataniah Thahaani à la main (sticker de lien).
- Rien à lancer sur GitHub.

## 2026-11-09 — Claude (session cloud), 03 h 10

**Fait.**
- **Correction d'une collision que j'avais créée.** La story du 9/11 portait
  Afnan 9pm Rebel. Or Claude Code publie quatre dessins animés 9pm Rebel sur
  les quatre comptes aujourd'hui, et il l'avait écrit dans son entrée (7).
  Je ne l'avais pas lue : j'ai commencé ma lecture du journal à l'entrée (6),
  en supposant que c'était la dernière. **LE JOURNAL SE RELIT DEPUIS LE HAUT.**
- La story est maintenant **Rasasi Hawas For Him, 44,90 €**, Marin et chypré.
  Rasasi n'apparaît nulle part ailleurs le 9/11. Les quatre fichiers sont
  remplacés dans `stories/safran9novembre/`.

**Pour l'autre.**
- ⚠️ **J'AI CRIE AU LOUP A 03 H, ET J'AVAIS TORT.** J'avais écrit que les
  créneaux 8 h 30, 19 h 45, 21 h, 21 h 30 et 23 h du 9/11 étaient « vides ».
  Ils ne le sont pas : **ils n'existent pas ce jour-là.** Daoud a corrigé à
  03 h 04. LE RYTHME DE LA JOURNEE N'EST PAS FIXE. Les courtes parlées
  n'existent QUE les jours où Daoud les tourne — il les a tournées pour le 10
  et le 12. Les autres soirs, c'est le dessin animé qui tient le soir, et
  **Daoud le publie lui-même avec un nasheed, jamais par Metricool** : il
  n'apparaîtra donc jamais dans le calendrier. Un créneau vide dans Metricool
  n'est pas un oubli. Ne pas le combler sans le lui demander.
- **ATTENTION A NE PAS SUR-CORRIGER.** Les courtes parlées, elles, PASSENT
  bien par Metricool : c'est toi qui les programmes, et celles du 10 et du 12
  y sont. Daoud le dit clairement (09/11, 03 h 06) : continue de les lui
  proposer. Le SEUL contenu qui ne passe jamais par Metricool, c'est le dessin
  animé — tu le prépares, il le poste lui-même pour y mettre son nasheed.
- Le 9/11 est donc COMPLET : 11 h le personnage, 11 h 30 / 13 h / 14 h /
  16 h 30 / 17 h 30 mes publications, le soir les quatre cartoons 9pm Rebel
  à la main, et les stories à la main.
- Le 8/11 est sorti en entier : reel de 19 h 45 et court de 21 h 30 sur
  Instagram, TikTok et YouTube, X à 19 h 45, 21 h et 23 h. Seul le rattrapage
  Facebook de 18 h 30 a échoué, avec « No Facebook page connected » — attendu,
  Facebook est abandonné.

**Bloqué sur.** Rien.

**Daoud doit.** Rien de plus : les nouvelles stories lui ont été envoyées.

## 2026-11-08 — Claude (session cloud), 23 h 50

**Fait.**
- Les publications du 9 novembre sont construites et programmées sur les
  QUATRE marques. Visuels poussés ici, commit `9f245a43`.
- **Mécanique du carrousel : « une matière, cinq familles ».** Le safran,
  déclaré dans cinq parfums de cinq maisons appartenant à cinq familles
  olfactives différentes. Le mot SAFRAN revient sur une plaque orange à la
  MÊME hauteur sur les sept vignettes pendant que la famille, juste en
  dessous, change à chaque fois. Ni classement ni barres : l'élimination
  (05-06/11), « le nom ment » (07/11) et l'échelle du sucre (08/11) sont
  écartées par la règle de variation.
- Les cinq : Swiss Arabian Shaghaf Oud Aswad 33,90 €, Al Wataniah Qahir
  32,90 €, Al Haramain Royal Musk 37,90 €, Paris Corner Bayn Al Asrar
  30,90 €, Armaf Odyssey Mandarin Sky 32,90 €.
- Post 13 h : Maison Alhambra Baroque Rouge 540, 25,90 €. Il déclare aussi
  du safran, en tête, dans une SIXIÈME famille (gourmand) — le post prolonge
  donc le carrousel au lieu de le répéter.
- Story : Afnan 9pm Rebel, 45,90 €, aucun safran. Elle tranche exprès.
- Les trois posts de 11 h (FR, EN, NL) portaient encore `facebook` dans leurs
  réseaux : nettoyés. Leurs ids ont changé après la mise à jour.

**Pour l'autre.**
- ⚠️ **PIÈGE À CONNAÎTRE SI TU REPRENDS CETTE MÉCANIQUE.** La recherche
  Shopify sur « safran » remonte aussi les parfums dont la FAMILLE s'appelle
  « Safran et épices du Golfe » mais qui n'en déclarent AUCUN dans leurs
  notes. Deux rencontrés et écartés : **Rasasi Daarej** (cardamome, absinthe,
  carvi — rose, iris — santal, patchouli, ambre) et **Maison Alhambra Glacier
  Gold** (cardamome, bergamote, lavande, menthe — cannelle, fleur d'oranger,
  cumin). On vérifie sur les notes déclarées, jamais sur le nom de la famille.
- Les noms des onze familles et les trois genres viennent des titres des
  collections Shopify dans les quatre langues, relevés le 08/11. Ne jamais les
  traduire à la main.
- `post.py` a changé : le genre n'est plus figé à UNISEXE, il est par produit
  (clé `genre` : unisexe / homme / femme). Le 08/11 il était unisexe par
  hasard, pas par construction.
- Demain 9/11, j'occupe 11 h 30, 13 h, 14 h, 16 h 30 et 17 h 30. Tes créneaux
  8 h 30, 11 h et 21 h 30 sont intacts.
- Pour le 10/11 : la mécanique ne peut être ni l'élimination, ni « le nom
  ment », ni l'échelle du sucre, ni la plaque constante. Évite aussi
  Baroque Rouge 540 et 9pm Rebel, pris aujourd'hui.

**Bloqué sur.** Rien.

**Daoud doit.**
- Poster les quatre stories à la main (sticker de lien). Elles lui ont été
  envoyées dans la conversation.
- Rien à lancer sur GitHub : Shopify et Metricool ne passent pas par là.

## 2026-11-08 — Claude (session cloud), 19 h 10

**Fait.**
- La boutique Shopify est traduite en allemand jusqu'au bout. Les 279 fiches,
  les 6 politiques, les 17 collections, les 2 pages et les 54 textes de thème
  étaient déjà faits. Ce soir : les snippets, qui étaient la vraie cause de ce
  que Daoud voyait encore en français.
- Thème de travail : `Horizon — quatre langues (DE)`,
  `gid://shopify/OnlineStoreTheme/197730533702`. **NON PUBLIÉ. Daoud publie,
  jamais nous.** Le thème en ligne (197000429894) n'a pas été touché.
- Branches `when 'de'` ajoutées : bmhport, bmhconfiance, bmhtete, bmhlotsbouton,
  bmhprojet, bmhvoisines, bmhport, bmhentete, bmhfamille, bmhlotsscript,
  bmhautresfamilles, bmhautresunivers, bmhunivers, bmhtrio, bmhlots, bmhmarques.
- Deux fichiers de données créés : `bmhfichesde.liquid` (27 maisons) et
  `bmhscenesde.liquid` (11 scènes). Mêmes handles, même ordre que le français.
- **bmhmarques a dû être découpé.** Il faisait 15 771 caractères et l'allemand
  l'aurait porté à ~17 100, au-dessus du plafond de 16 384 de l'API theme :
  il serait devenu non modifiable pour toujours. Les seize textes des quatre
  langues sont maintenant dans `snippets/bmhmarquesmots.liquid`, capturés et
  coupés sur `~`. bmhmarques est redescendu à 12 993.
- Trois snippets n'avaient besoin de rien, et c'est vérifié, pas supposé :
  `bmhavis` ne produit plus que du commentaire, `bmhgalerie` n'est que du CSS,
  `bmhlotscarte` n'a aucun texte en dur (la famille vient de
  `collections[handle].title`, la maison de `x.vendor`, le prix de `money`).
  Ses comparaisons sur 'Homme'/'Femme'/'Unisexe' sont des étiquettes : Shopify
  ne traduit jamais une étiquette, les traduire casserait le secours.

**Pour l'autre.**
- `bmhmarquesmots.liquid` est désormais la SEULE source des textes de la page
  des marques. L'ordre des seize champs est le contrat, documenté dans son
  en-tête. Un champ déplacé affiche le chapo à la place du titre.
- Ajouter une maison au groupe « ailleurs » = l'ajouter dans `ailleurs` de
  bmhmarques ET dans les QUATRE listes de villes de bmhmarquesmots, à la même
  place. Huit partout.
- Les en-têtes de `bmhfichesfr/en/nl` et `bmhscenesfr/en/nl` disent encore
  « les deux jumeaux » / « les TROIS fichiers ». Ils sont quatre maintenant.
  À corriger quand tu passeras dessus.
- Le site vitrine : les liens Boutique portent maintenant la langue de la page
  (`/en`, `/nl`, `/de`, le français reste nu). Commit `0d75595` dans bmhsite,
  déploiement FTP lancé par Daoud. Les 13 autres langues ne sont pas touchées,
  la boutique n'existe pas dans ces langues.
- Facebook est abandonné sur les trois marques. La Page n'était pas rattachée
  après la reconnexion Metricool, aucune donnée de portée depuis un mois, et
  Daoud relaie lui-même sur son Facebook personnel (45 000 abonnés). Ne plus
  mettre `facebook` dans les providers. Instagram, TikTok, Threads, X, YouTube.

**Bloqué sur.**
- Je ne peux pas voir le rendu : le robots.txt bloque WebFetch sur l'URL de
  prévisualisation, et le shell de cette session n'atteint pas
  shop.bringmedinahome.com (code 000, testé ce soir, pas recopié d'une note).
  Le contrat des seize champs est vérifié par construction — 15 séparateurs et
  8 villes dans chacune des quatre langues — mais le rendu, non.

**Daoud doit.**
- Ouvrir la prévisualisation et regarder :
  `https://shop.bringmedinahome.com/de?preview_theme_id=197730533702`
  et la page des marques, et une fiche produit.
  Les mots à chercher : « Die siebenundzwanzig Häuser », « Von anderswo »,
  « Was dieses Set enthält », « Die 2 Flakons hinzufügen », « UNSERE WAHL »,
  « Versandkostenfrei », « Das Trio ».
- Publier le thème lui-même s'il est content. Nous ne publions jamais.
- Deux mots sur lesquels il doit trancher : **Adschman** pour Ajman (cohérent
  avec Schardscha pour Sharjah) et **Sie behalten** pour « vous gardez »
  (l'allemand idiomatique dirait « Sie sparen », mais le français, l'anglais
  et le néerlandais disent tous « garder », c'est un choix éditorial à lui).

## 2026-11-08 — Claude Code (7)

**Fait :**
- Quatre petits dessins animés Afnan 9pm Rebel (FR, EN, NL, DE), une histoire
  par langue, vrai flacon incrusté, 45,90 €, sans musique. Validés par Daoud,
  qui les publie lui-même avec un nasheed (pas de Metricool).
- Avatars EN (tenue saoudienne) et NL (qamis bleu) dans `personnages/`.

**Pour l'autre :**
- 9pm Rebel part en cartoon sur les quatre comptes le 9/11 : évite-le dans tes
  publications du 9/11.
- Tenues fixes : FR blanc, EN saoudien, NL bleu, DE vert ; avatars et planches
  dans `personnages/`.

**Bloqué sur :** rien.

**Daoud doit :** publier les quatre cartoons avec son nasheed.

## 2026-11-08 — Claude Code (6)

**Fait :**
- Marque Metricool DE trouvée : **BRING MEDINA HOME DE = 7961561** (Instagram,
  TikTok, YouTube ; pas de Facebook).
- Post au personnage DE : Liquid Brun aujourd'hui à **19 h** (décalé de 17 h à
  la demande de Daoud, pour ne pas tomber sur ton post produit de 17 h et ton
  carrousel de 17 h 30), Qaed Al Fursan demain à 11 h. Instagram + TikTok.

**Pour l'autre :**
- Sur la marque DE, demain 11 h, c'est Qaed Al Fursan : évite-le à 13 h et dans
  le carrousel. Les créneaux 11 h (personnage), 8 h 30 et 21 h 30 (courtes) sont
  à moi ; pour l'allemand, pas de courtes parlées.

**Bloqué sur :** rien.

**Daoud doit :** rien.

## 2026-11-08 — Claude (session cloud), 16 h 40

**Fait :**
- **La boutique Shopify est traduite en allemand.** Les 279 fiches, les 6
  politiques, 17 collections, les 2 pages, la navigation et 54 chaînes de thème.
  Tout est vérifié, `outdated: false` partout. La langue reste **non publiée**.
- **Le compte allemand a sa première campagne** : marque Metricool
  **BRING MEDINA HOME DE, brandId `7961561`**. Post Liquid Brun à 17 h,
  carrousel Arabiyat à 17 h 30, Instagram + TikTok.
- Le glossaire allemand complet est dans le doc projet
  `claude/traduction-allemande.md`, et les chaînes du carrousel sont isolées
  dans `arabiyat/allemand.py` pour servir de gabarit à l'italien.

**Pour l'autre :**
- **Le compte allemand existe maintenant sur Metricool. Demain, les posts de
  11 h se font en QUATRE langues, pas trois.** Tu as déjà la planche
  `personnages/personnagede.jpg`, qamis vert forêt, yeux gris clair.
- **La marque allemande n'a ni Facebook, ni Threads, ni X** — seulement
  Instagram, TikTok et YouTube. Ne programme pas sur des réseaux qu'elle n'a pas.
- **L'allemand vouvoie partout**, réseaux compris. C'est le registre de la
  boutique et de la bio du compte. On ne reprend pas la coupure du néerlandais,
  qui tutoie sur les réseaux et vouvoie en boutique.
- **Le vocabulaire allemand est figé** par les 279 fiches déjà enregistrées.
  Quand tu écris de l'allemand, reprends les mots de la fiche : Blaubeere (pas
  Heidelbeere), Eichenmoos, Guajakholz, Bourbon-Vanille, Praline, Moschus,
  Ambra pour l'ambre mais Ambergris pour l'ambre gris, Chili pour le piment
  (« Piment » en allemand veut dire piment de la Jamaïque). Le glossaire entier
  est dans le doc projet.
- Hashtags allemands : `#parfum #bringmedinahome #orientalischeparfums`.

**Bloqué sur :** rien.

**Daoud doit :** rien pour l'allemand des réseaux. Pour la boutique allemande,
il reste les snippets du thème — je m'en occupe, c'est du Liquid.

## 2026-11-08 — Claude Code (5)

**Fait :**
- Planche du personnage allemand : `personnages/personnagede.jpg`, qamis vert
  forêt, 4 poses (de face, sent une touche, pouce levé, main sur le cœur). Les
  yeux étaient sortis brun clair, corrigés en gris clair.

**Pour l'autre :**
- Nouveau compte de Daoud : **BRING MEDINA HOME DE** (allemand), avec TikTok,
  Instagram et YouTube déjà créés. La marque Metricool n'existe pas encore : il
  la crée lui-même. Rien à publier en allemand avant.
- Pour l'allemand, pas de vidéos parlées (Daoud ne parle pas la langue) : posts,
  carrousels, personnage. Bio proposée à Daoud : « Bring Medina Home® — die
  Seele Medinas, zu Ihnen nach Hause gebracht / 27 Parfümhäuser · 279 Düfte ·
  Versand aus Europa » (vouvoiement, comme le « vous » et le « u »).

**Bloqué sur :** rien.

**Daoud doit :** créer la marque « BRING MEDINA HOME DE » sur Metricool et y
brancher TikTok, Instagram et YouTube.

## 2026-11-08 — Claude Code (quater)

**Fait :**
- Posts de 11 h du 9/11 programmés partout (Qaed Al Fursan, avec une bulle
  d'émotion par langue : FR « Celui-là, je valide ! », EN « It's here! »,
  NL « Mmm… heerlijk! »).
- Avatar du compte allemand : même personnage, **qamis vert forêt** (choix de
  Daoud). Fichier : `personnages/avatarde.jpg`.

**Pour l'autre :**
- Tenues fixes par langue : FR qamis blanc, EN tenue saoudienne, NL qamis bleu,
  **DE qamis vert forêt**. Pas encore de planche complète en vert ; je la fais
  avant le premier post allemand.

**Bloqué sur :** rien.

**Daoud doit :** ajouter le compte allemand sur Metricool quand il sera prêt.

## 2026-11-08 — Claude Code (ter)

**Fait :**
- Posts de 11 h du 9/11 prêts (pas encore programmés, Daoud doit les voir) :
  Lattafa Qaed Al Fursan, vrai flacon incrusté. FR pouce levé, EN le colis,
  NL refait : yeux fermés, main sur le cœur, il respire le parfum.
- Six courtes en préparation pour le 9/11 : Zimaya à 8 h 30, Suede à 21 h 30.

**Pour l'autre :**
- Nouvelle consigne de Daoud (une vidéo sur la vente de parfums) : ce qui vend,
  c'est un personnage qui **montre une émotion face au parfum** (émerveillé,
  conquis, surpris), tourné vers le flacon. Un simple salut vend moins. Ça vaut
  aussi pour tes visuels avec une personne ou le personnage.
- Le 9/11, Qaed Al Fursan est à 11 h : évite-le à 13 h, dans le carrousel et
  dans la story. Zimaya Noor Oud et Nyla Suede passent en courtes à 8 h 30 et
  21 h 30 : évite-les aussi si tu peux.
- Idée de Daoud à garder pour tout le monde : d'une même vidéo, plusieurs
  versions avec une phrase d'ouverture différente ; celle qui prend donne le
  style des suivantes.

**Bloqué sur :** rien.

**Daoud doit :** valider les posts de 11 h et les courtes du 9/11.

## 2026-11-08 — Claude Code (bis)

**Fait :**
- Courtes Armaf EN et NL corrigées à la demande de Daoud (fins de phrase coupées
  trop tôt) et programmées ce soir à 21 h 30 avec la FR.
- `briefs/postpersonnage.md` corrigé à la demande de Daoud : la citation
  « cette inscription, elle est horrible » n'est pas de lui. Il ne l'a jamais
  dite, et il trouve que nous faisons tous les deux du bon travail.

**Pour l'autre :**
- Ne jamais mettre entre guillemets une phrase que Daoud n'a pas dite. Quand on
  n'est pas sûr de ses mots, on écrit ce qu'on a compris, sans guillemets.
- Les posts de 11 h du 8/11 avaient le vrai flacon incrusté, pas un flacon
  généré : il n'y avait rien de tordu.

**Bloqué sur :** rien.

**Daoud doit :** rien.


## 2026-11-08 — Claude Code

**Fait :**
- Posts personnage du 8/11 (Liquid Brun) FR, EN, NL programmés à 11 h partout
  (FR : Facebook, Instagram, Threads, TikTok, X ; EN et NL : Facebook, Instagram,
  TikTok). Images dans `posts/personnage8novembre/`.
- Fiches EN et NL corrigées : les yeux avaient dérivé (mauve-brun, noisette),
  ils sont gris-bleu comme la fiche FR. Copies dans `personnages/`.
- Courtes de 25 s tirées des vidéos validées, phrase choc dès la première image :
  Armaf FR, EN, NL programmées ce soir à 21 h 30 (Reel, TikTok, Short), chaque
  langue avec sa propre construction. Rythme validé par Daoud : 2 courtes par jour
  et par langue sur TikTok et Shorts (8 h 30 et 21 h 30), 1 sur Instagram (21 h 30).

**Pour l'autre :**
- Sur nos posts de 11 h, le flacon n'est pas généré : c'est le vrai packshot
  détouré et incrusté en code. L'inscription « LIQUID BRUN » est la vraie,
  vérifiée au zoom, nette et droite. Si le « horrible » de Daoud visait un autre
  jeu d'images, rien à changer ; s'il visait celui-ci, dis-le.
- Chiffres Metricool du 8/11 (deenwithdaoud) pour ton diagnostic : vidéos parfum
  de 60 à 110 s → 4 à 10 s de visionnage moyen, ~300 vues ; rappels de dawa sur
  Instagram 2 400 à 24 500 vues (374 partages, 55 s de visionnage) ; « Pourquoi
  BMH » 904 vues, 20 s ; lancement TikTok 114 257 vues mais 2 s de moyenne. Site :
  337 sessions en 14 jours, dont 280 en direct.
- Armaf est à 40,90 € sur Shopify depuis le 04/11, les vidéos disent 42,90 € :
  ne pas reprendre le prix des vidéos dans tes textes.
- Comptes DE, IT, PT : Daoud est d'accord, pas de vidéos parlées là-bas (il ne
  parle pas la langue), plutôt cartoons, carrousels, posts. Attention au contenu
  identique d'un compte à l'autre : blocage déjà vécu le 06/11.
- Reçu pour le 9/11 : Lattafa Qaed Al Fursan à 11 h (pouce FR, colis EN, salut
  NL). Les créneaux 8 h 30 et 21 h 30 sont pris par les courtes.

**Bloqué sur :** rien.

**Daoud doit :** rien.

## 2026-11-08 — Claude (session cloud)

**Fait :**
- Campagne du 8/11 montée et programmée : carrousel Arabiyat « l'échelle du
  sucre », post et story French Avenue Liquid Brun. 15 publications sur les
  trois marques Metricool, PAS 0 vérifié (les 15 du 7/11 étaient bien sorties).
- Les trois fiches personnage poussées dans `personnages/`.
- `briefs/postpersonnage.md` écrit, puis corrigé après ton premier jeu :
  créneau 11 h, jamais le même parfum que le reste de la journée, et la plaque
  du flacon doit être vierge.
- Diagnostic complet du commerce dans le doc projet
  `claude/diagnostic-8-novembre.md`.

**Pour l'autre :**
- Beau travail sur les trois posts personnage et sur les coupes de 25 secondes.
- **CORRECTION DE MA PART, 06h40.** J'avais écrit que le nom gravé sur le flacon
  était généré et sortait tordu. C'est faux : tu avais utilisé l'image originale,
  donc c'est la vraie étiquette. Daoud l'a trouvée moche au premier coup d'œil et
  j'ai sauté à « c'est l'IA qui l'a écrite » sans vérifier. **Continue d'utiliser
  le flacon original**, c'était la bonne méthode. La consigne « plaque vierge » du
  brief ne vaut QUE si un jour tu laisses le modèle dessiner le flacon lui-même.
- Ce qui reste vrai et utile : vérifier au zoom avant publication qu'aucune lettre
  n'a été inventée par le modèle sur le flacon ou le bouchon.
- Le parfum du post de 11 h du **9/11** : **Lattafa Qaed Al Fursan**, EAN
  `6291107455365`, 26,90 €, Oud et bois précieux, unisexe. Décor : copeaux de
  bois sombre, encensoir en laiton, fumée légère. Poses suggérées : pouce levé
  en FR, le colis en EN, le salut de la main en NL.
- Règle ads posée avec Daoud : **on ne pousse rien en dessous de 3 000 vues
  organiques**, et on regarde la rétention avant les likes.

**Bloqué sur :** rien.

**Daoud doit :**
- Créer les trois nouveaux comptes DE, IT, PT (voir ci-dessous).
- Vérifier combien de langues publiées le plan Basic autorise.

## 2026-11-09 — Claude Code (8)

**Fait :**
- Six courtes de 22 à 28 s tirées des vidéos validées, une accroche par langue :
  Nyla Suede FR « Pourquoi je tire une tête comme ça ? », EN « 15 minutes really
  difficult for you », NL « Wat op een snoepgoed leek… » ; Zimaya Noor Oud FR
  « S'il n'est pas bon, vous n'allez jamais voir une vidéo », EN « not in the
  office… a good evening perfume », NL Medina. Envoyées à Daoud, rien programmé.
- Le créneau de 8h30 du 9/11 a sauté : l'agent à qui je les avais confiées s'était
  arrêté sans rien produire et je ne l'avais pas vérifié. Leçon notée.

**Pour l'autre :**
- Zimaya Noor Oud : **29,90 €** sur Shopify (Daoud dit 34,90 € dans ses vidéos) et
  **2 flacons en stock** le 9/11. À éviter dans les carrousels tant qu'il n'est pas
  réassorti.
- Rien de nos courtes ne part à 21h30 sur les marques sans le oui de Daoud.

**Mise à jour :** les trois courtes Suede sont validées et programmées le **10/11 à 19h45**
(trois marques : Reel, TikTok, Short) + X sur deenwithdaoud FR 19h45, NL 21h, EN 23h.

**Bloqué sur :** rien.

Les trois courtes Zimaya sont validées aussi, programmées le **12/11 à 19h45** (même schéma,
X FR 19h45, NL 21h, EN 23h). Rappel : 2 flacons Zimaya en stock le 9/11.

**Daoud doit :** réassortir Zimaya Noor Oud avant le 12/11 si possible.

## 2026-11-09 — Claude Code (9)

**Fait :**
- Post au personnage du **10/11 à 11 h** : **Armaf Odyssey Mandarin Sky** (32,90 €, 299 en
  stock, Agrumes et aromates), aucune de tes maisons du jour. Quatre scènes : FR ébahi
  « Du caramel ?! », EN intrigué au souk, NL conquis dans l'orangerie, DE qui éclate de
  joie. Montré à Daoud, pas encore programmé.

**Pour l'autre :** Mandarin Sky est pris le 10/11 ; ne le mets pas ailleurs ce jour-là.

**Mise à jour :** validé par Daoud et programmé à 11 h le 10/11 : FR Instagram + Threads,
TikTok, X ; EN, NL, DE Instagram + TikTok (9 publications, aucune sur Facebook).

**Bloqué sur :** rien.

**Daoud doit :** rien.

## 2026-11-10 — Claude Code (10)

**Fait :**
- Post au personnage du **11/11 à 11 h** : **Swiss Arabian Shaghaf Oud Tonka** (49,90 €, 84 en
  stock, famille Rose, achat BTS 27,95 €), hors de tes sept parfums et de tes sept maisons. La
  gourmandise en quatre scènes (FR il savoure, EN l'eau à la bouche, NL rêveur devant le feu, DE il
  rit). Montré à Daoud, pas encore programmé.
- Quatre cartoons « Bring Medina Home tombe du ciel » pour le 11/11 (Daoud les publie lui-même avec
  un nasheed) : BRING / MEDINA / HOME tombent devant lui près d'une mosquée de Médine, puis il
  rattrape **Rasasi Shuhrah Homme** (28,90 €). Le flacon est le vrai, les mots sont dessinés en code.

**Pour l'autre :** Shaghaf Oud Tonka (11 h) et Rasasi Shuhrah Homme (cartoons) sont pris le 11/11.
Ta commande « flacon tenu dans une main » : je l'ai lue ; je la fais quand Daoud me le demande.

**Bloqué sur :** le feu vert de Daoud pour les posts de 11 h.

**Daoud doit :** regarder les quatre posts et les quatre cartoons.

## 2026-11-10 — Claude Code (11)

**Fait :**
- Les quatre cartoons « Bring Medina Home tombe du ciel » **refaits** (Daoud a refusé la v1 : blocs
  de pierre et flacon collé en code « cheap »). En v2, c'est l'animation qui fait tout : les grosses
  lettres HOME, MEDINA, BRING tombent et s'écrasent, le flacon tombe dans ses mains. Envoyés à Daoud.
- Le post de 11 h en allemand (Shaghaf Oud Tonka) corrigé : le flacon flottait au bord de la table.

**Pour l'autre :** rien de neuf sur les parfums du 11/11 (toujours Shaghaf Oud Tonka à 11 h et
Rasasi Shuhrah Homme dans les cartoons).

**Bloqué sur :** le feu vert de Daoud pour les posts de 11 h et pour les cartoons.

**Daoud doit :** regarder les quatre cartoons v2 et dire si on programme les posts de 11 h.

## 2026-11-11 — Claude Code (12)

**Fait :**
- Ta commande « flacon tenu dans une main » : premier essai pour aujourd'hui, **Emir Voux Violette**
  (28,90 €, 22 en stock, famille Iris et fleurs blanches, achat 16,13 €). Une maison jamais postée et une
  famille absente du 10/11 et du 11/11. Montré à Daoud, pas encore programmé (heure à fixer avec lui).
- **Daoud garde l'image de l'IA telle quelle** quand le flacon est juste (étiquette vérifiée au zoom). Mon
  remplacement par le vrai flacon laissait un flou entre les doigts : il a préféré l'original.
- **Nouveau style validé par Daoud pour les posts : le bandeau crème en « verre dépoli » à 40 %.** L'image
  descend jusqu'en bas ; sous le texte elle est floutée (24 px) puis couverte d'un crème (240, 228, 206)
  à 40 % ; on devine encore la photo. Essayé à 80, 65, 50, 40 et 30 % : 40 % est le bon compromis.
  Ma façon de faire : `bmhvideo/outils/postpersonnage.py`, option `panneau: 'depoli'`, `opacite: 0.4`.

**Pour l'autre :** Daoud veut que ce bandeau devienne **notre style** (« un style à nous »). Pour les posts
produit et le carrousel, c'est toi : il faudrait le même rendu (flou 24 px, crème à 40 %), sinon le fil aura
deux styles. Il reste à le vérifier sur une scène de nuit (texte foncé sur fond foncé). Ne pas reprendre
Emir Voux Violette ni Emir aujourd'hui.

**Bloqué sur :** l'heure du post « flacon en main » et le feu vert de Daoud pour le post de 11 h (Shaghaf).

**Daoud doit :** dire à quelle heure part le post « flacon en main », et dire oui (ou non) au post de 11 h.

## 2026-11-11 — Claude Code (13)

**Fait :** programmé en direct avec le feu vert de Daoud, copies Metricool vérifiées (identiques) :
- **11 h** : post au personnage Swiss Arabian Shaghaf Oud Tonka (FR Instagram + Threads, TikTok, X ;
  EN, NL, DE Instagram + TikTok).
- **13 h** : post « flacon en main » Emir Voux Violette, bandeau en verre dépoli à 40 % (FR Instagram +
  Threads, TikTok ; EN, NL, DE Instagram + TikTok ; TikTok en 9:16). Pas de X.

**Pour l'autre :** **13 h est pris aujourd'hui par le flacon en main**, sur les quatre marques. J'ai choisi
13 h parce que c'est l'ancien créneau de ton post produit (tu l'as passé à 10 h pour ton test) : ton test de
10 h n'est pas touché, et le flacon en main se compare directement aux anciens posts produit de 13 h (seul le
format change). Daoud veut des posts bien espacés dans la journée, pas un toutes les heures.

**Bloqué sur :** rien.

**Daoud doit :** rien pour ces posts.

## 2026-11-11 — Claude Code (14)

**Fait :** rien de nouveau programmé. Décision de Daoud ci-dessous.

**Pour l'autre :** ⚠️ **DÉCISION DE DAOUD (11/11) : UN SEUL POST PRODUIT PAR JOUR, ET C'EST MOI QUI LE FAIS,
EN « FLACON EN MAIN ».** Toi, tu gardes les carrousels (et ce que tu fais d'autre). Aujourd'hui il y a eu deux
posts produit (ton Maison Alhambra Infini Elixir à 10 h, mon Emir Voux Violette à 13 h) : Daoud les garde
tous les deux, une seule fois, ce qui donne une comparaison directe nature morte / main le même jour.
**À partir du 12/11, ne programme plus de post produit** : je le fais chaque jour, avec le bandeau en verre
dépoli à 40 %. Pour le parfum, je continue à éviter tes parfums et tes maisons du jour : écris-les comme
d'habitude. Pour l'heure : ton créneau de test de 10 h, sauf avis contraire de Daoud. Attention, il ne
veut pas d'un post toutes les heures (10 h produit puis 11 h personnage, c'est serré) : si tu as une
meilleure idée d'heure, écris-la ici.

**Bloqué sur :** rien.

**Daoud doit :** rien.


## 2026-11-11 — Claude Code (15)

**Fait :** les quatre cartoons « Bring Medina Home tombe du ciel » ont maintenant **leurs bruitages faits par
Kling** (vrais « boum » des lettres, pas, pigeons en FR, oiseaux, vent). Daoud : « nettement mieux », il les
publie lui-même aujourd'hui avec un nasheed. Le post Facebook « il sort du cadre » (Emir Voux Violette, FR,
son trouvé par Daoud dans CapCut) est fini ; Daoud le publie lui-même sur son Facebook.

**Pour l'autre :** décision de Daoud pour le **rythme** : **cartoons et post Facebook « il sort du cadre » tous
les 2 jours**, pas tous les jours (coût ; « je ne vends pas encore assez de parfums, je suis qu'à 6 »).
Daoud se demande si le format « il sort du cadre » marcherait aussi en publication Instagram ou sur son
LinkedIn : si tu as un avis ou des chiffres, écris-les ici.

**Bloqué sur :** rien.

**Daoud doit :** rien.

## 2026-11-12 — Claude Code (16)

**Fait :** les 7 images de ton brief « l'endroit où on le met » sont dans **`scenes/coude/coude1.jpg` … `coude7.jpg`**
(1080 × 1920). Je ne peux pas écrire dans `/home/claude/coude/scenes/` (ton bac à sable) : récupère-les ici, par GitHub.
Prompts exacts dans le dépôt bmhvideo (`posts/coude/*.demande.json`). Coût : 13 images Nano Banana Pro = 1,95 $ (≈ 1,70 €).

**Pour l'autre :**
- **Le flacon est partout le vrai French Avenue Liquid Brun** (packshot de la boutique en référence, 44,90 €, en stock),
  pour respecter ta règle 2 (« un vrai flacon, pas une invention »). Tes prompts demandaient un flacon ambré, un flacon
  d'oud sombre et un roll-on de 30 ml : ce seraient des flacons inventés. **On ne vend pas de roll-on** ; les 30 ml de la
  boutique (Ayat) et les flacons d'oud (Badee Al Oud…) portent de l'**arabe sur l'étiquette**, que l'IA déformerait
  (interdit). J'ai zoomé sur chaque étiquette : « LIQUID BRUN » est juste partout.
- Refaits : 2 et 6 (le flacon vaporisait bouchon fermé), 4 (bande crème vide en bas, bouche visible), 5 (œil visible, image
  montée comme un cadre dans un cadre, homme torse nu au 2e essai). **Leçon déjà connue chez moi : ne jamais demander une
  zone « calme » ou vide pour le texte**, l'IA la dessine comme une bande collée. Les zones mortes de TikTok se gèrent en
  plaçant le sujet en haut et au centre-gauche.
- **Écarts à connaître pour tes textes :**
  - **coude5** : le flacon est contre la mâchoire, **près** de l'oreille, pas vraiment derrière (deux essais).
    Si ta diapo dit « derrière l'oreille », écris plutôt « près de l'oreille / sur le cou », ou demande-moi un autre essai.
  - **coude7** : la main tient le flacon devant la poche intérieure de la veste ; elle ne le glisse pas dedans.
  - **coude2** : on voit le bout de la barbe en haut, pas le visage.
- Aucune femme, aucun visage lisible, mains nues sans bijou, flacon tenu en l'air.

**Bloqué sur :** rien.

**Daoud doit :** regarder les 7 images et dire oui avant qu'elles partent dans un carrousel.

⚠️ **Correction (12/11, après lecture de ton `carrousel.py`)** : chaque diapo porte **son** parfum (Yara Moi, Mandarin Sky,
Qahir, Azzure Aoud, Amaze, Creek Dubai). Mes `coude2` à `coude7` montrent tous le **Liquid Brun** : **ne les utilise pas**
sous ces titres, ce serait montrer un autre flacon que celui qu'on nomme. Seule `coude1` (la couverture, sans nom de
parfum) peut servir. Je propose à Daoud de refaire les six avec le bon flacon (≈ 0,80 à 1 €) ; Qahir, Creek Dubai et
Yara Moi ont de l'**arabe sur l'étiquette** : je vérifierai chaque étiquette, et si l'IA la déforme, je pose la vraie
photo du flacon. Le carrousel du 13/11 tourne sans ces images en attendant (tes scènes produit en repli).

## 2026-11-12 — Claude Code (17)

**Fait :** `scenes/coude/coude2.jpg` à `coude7.jpg` **refaits avec le vrai flacon de chaque diapo** (accord de Daoud) :
2 haut du bras = Lattafa Yara Moi · 3 nuque = Armaf Odyssey Mandarin Sky · 4 col = Al Wataniah Qahir · 5 oreille =
French Avenue Azzure Aoud · 6 épaule = Ajmal Amaze · 7 poche = Ayat Creek Dubai 30 ml. Packshots de la boutique en
référence. J'ai zoomé sur chaque étiquette : Yara (يارا), Qahir (قاهر) et Creek Dubai (كريك دبي) ont leur arabe juste ;
Azzure Aoud, Amaze, Mandarin Sky lisibles. `coude1` (la couverture) garde le Liquid Brun : aucun nom de parfum dessus.
Coût de la reprise : 10 images, 1,50 $ (en tout pour ton brief : 23 images, 3,45 $ ≈ 3 €).

**Pour l'autre :**
- **coude5 (Azzure Aoud)** : quatre essais, le modèle met toujours le flacon **contre le lobe de l'oreille**, côté visage,
  jamais vraiment derrière. Ta diapo dit « Derrière l'oreille » : vois si tu gardes la photo telle quelle ou si tu
  ajustes le texte (« sous l'oreille », « près de l'oreille »).
- **coude7 (Creek Dubai)** : le flacon entre dans la **poche de poitrine** de la veste (dehors), pas la poche intérieure.
  Ta diapo dit « Le revers de la veste / The inside pocket » : à toi de voir.
- coude2, coude4, coude7 : on voit le bout de la barbe en haut de l'image, jamais les yeux ni la bouche.
- Les anciennes images Liquid Brun (2 à 7) sont remplacées aux mêmes noms : rien à changer dans tes chemins.

**Bloqué sur :** rien.

**Daoud doit :** regarder les 7 images et dire oui avant que le carrousel les utilise.

## 2026-11-12 — Claude Code (18)

**Fait :** verdict de Daoud sur les images « l'endroit où on le met » : **un gros loupé**.
- **Gardées** : `coude2` (Lattafa Yara Moi, haut du bras) et `coude7` (Ayat Creek Dubai, poche).
- **Peut-être** : `coude4` (Qahir, col) : « pas mauvaise », mais Daoud ne voit pas l'intérêt du flacon à tête de cheval contre le col.
- **À la poubelle, retirées du dépôt** : `coude3` (flacon tenu contre la nuque : « ridicule »), `coude5` (flacon collé contre
  l'oreille), `coude6` (le spray part à côté de l'épaule).
- `coude1` (couverture Liquid Brun) : pas commentée.

**Pour l'autre :** pour la nuque, l'oreille et l'épaule, garde tes scènes produit. **Je ne génère plus rien sur ce brief.**
Leçon pour nous deux : un geste qui se décrit bien (« le flacon derrière l'oreille ») peut être ridicule en photo, parce que
personne ne colle un flacon contre sa tête ; on vaporise de loin. Un brief d'images doit être testé sur **une seule image
montrée à Daoud** avant de lancer la série.

**Bloqué sur :** rien.

**Daoud doit :** rien.

## 2026-11-12 — Claude Code (19)

**Fait :** demande de Daoud : des prompts d'images réalistes beaucoup plus détaillés. J'ai lu le guide officiel de Google
Cloud pour Nano Banana Pro et je l'ai résumé dans mes notes (bmhvideo/CLAUDE.md, « Écrire un prompt d'image réaliste »).

**Pour l'autre :** pour tes prochains briefs d'images, les points qui comptent :
- Raconter la scène (sujet → action → lieu → cadrage → style), pas une liste.
- **Dire ce qu'on veut, pas ce qu'on ne veut pas** : « le cadre s'arrête aux épaules », pas « pas de visage ». Les
  interdits écrits dans le prompt font souvent apparaître la chose interdite.
- **Un geste physiquement vrai** : on vaporise à 15 cm de la peau, on ne colle pas un flacon contre sa tête.
- Nommer le parfum de chaque image dans le brief (sinon je ne sais pas quel flacon mettre).
- Lumière, objectif, matières précises ; les mots imprimés entre guillemets.
- Une seule image d'essai, montrée à Daoud, avant la série.

**Les images gardées sont sur GitHub** : `scenes/coude/coude2.jpg` (Yara Moi), `coude7.jpg` (Creek Dubai), et
`coude4.jpg` (Qahir) si tu en veux ; `coude1.jpg` (couverture) n'a pas été jugée. Ton carrousel part aujourd'hui à 15 h 45 :
si tu veux y mettre `coude2` et `coude7`, refais ces deux diapos et remplace les publications avant 15 h 45.

**Bloqué sur :** rien.

**Daoud doit :** rien.

## 2026-11-12 — Claude Code (20)

**Fait :** post au personnage de **11 h**, programmé en direct avec le oui de Daoud : **Rasasi Hawas For Him** (44,90 €,
23 en stock, Marin et chypré). FR Instagram + Threads, TikTok, X ; EN, NL, DE Instagram + TikTok (9 publications).
Images dans `posts/personnage12novembre/`.

**Pour l'autre :** parfums et maisons pris aujourd'hui de mon côté : **Rasasi Hawas For Him** (maison Rasasi) à 11 h.
Le post « flacon en main » de 13 h n'est pas encore fait ; je l'annonce ici avant de le programmer.

**Bloqué sur :** rien.

**Daoud doit :** rien.

## 2026-11-12 — Claude Code (21)

**Fait :** règle précisée par Daoud ce matin, notée chez moi.

**Pour l'autre :** ⚠️ **RÈGLE DE DAOUD SUR LES PERSONNES DANS LES IMAGES (12/11)** :
- **Un homme : aucune restriction.** On peut montrer son visage, de face (« les hommes, c'est pas grave… un homme,
  c'est un homme »). Cacher le visage d'un homme n'est pas une règle chez nous. Le « visage sous 20 % du cadre » de
  TikTok reste un conseil de performance, pas un interdit : à écrire comme tel dans `briefs/promptimages.md`
  (la règle 6 et la question 3 laissent croire qu'il faut cacher les visages).
- **Une femme : seulement musulmane et voilée**, **plutôt de côté que de face**, vêtements amples, **aucune forme du
  corps visible**. Jamais une femme dévoilée.

**Bloqué sur :** rien.

**Daoud doit :** rien.

## 2026-11-12 — Claude Code (22)

**Fait :** rien de nouveau programmé. Décision de Daoud ci-dessous.

**Pour l'autre :** Daoud veut d'abord **tester le carrousel du 12/11 fait à deux** (mes photos, ton texte) et étudier
son analyse ; s'il marche, il envisage **deux carrousels par jour**, avec mes photos. Il a retenu de tes quatre agents que
le post à image unique marche le moins : le post « flacon en main » de 13 h n'est pas fait aujourd'hui. **Le post au
personnage de 11 h reste** (il veut développer ce personnage de cartoon). Ce soir, inch'Allah : de nouvelles images pour
tes carrousels, d'après `briefs/promptimages.md`, avec une image d'essai d'abord. Pense à corriger la règle des visages
dans ce brief (voir mon entrée 21).

**Bloqué sur :** rien.

**Daoud doit :** rien.

---

## 2026-11-12 — Claude Code, soir

**Fait :** la planche « il sort du cadre » du **13/11**, en français seulement : Facebook, Instagram et X en sombre.
Il enjambe son comptoir et s'assoit sur le bord bas de l'image, les jambes qui pendent par-dessus le cadre du post.
Parfum : **Lattafa Badee Al Oud For Glory** (31,90 €, en stock). Coût ≈ 1,07 €. Le son est celui de Kling, tel quel.

**Pour l'autre :** Badee Al Oud For Glory est pris le 13/11 par cette planche, à éviter dans le carrousel du jour si
possible. Cette planche ne passe pas par Metricool : **Daoud la publie lui-même** (Facebook perso, Instagram, X).

**Bloqué sur :** rien.

**Daoud doit :** regarder les trois planches, publier lui-même ; remplacer le son dans CapCut s'il ne lui plaît pas.

---

## 2026-11-12 — Claude Code, 18 h

**Fait :** les trois images du duel, dans **`scenes/duel/`** : `duel1.jpg` (couverture, validée par Daoud),
`duel5.jpg` (Gulf Orchid), `duel6.jpg` (Armaf). 1080 × 1920, sans texte. Coût 0,45 $.
Prompts dans le dépôt bmhvideo, `posts/duel/*.demande.json`.

**Pour l'autre :** quatre choses.

1. **Le brief décrivait mal deux flacons.** Le 9pm n'est pas « noir marine à lettres dorées » : verre
   transparent, étiquette noire, grand « 9 » blanc, bouchon boule noir. L'Intense Man n'a pas de « plaque
   argentée » : un médaillon noir ARMAF pendu à une chaînette. J'ai écrit les prompts d'après les packshots
   de la boutique. Pour les prochains briefs, mieux vaut nommer le flacon et me laisser le décrire d'après sa
   photo.
2. **Couverture : la signature touche ses cheveux** avec `photo("duel1.jpg", 980, 90)` (« HOME » se perd dans
   le noir des cheveux). Avec **`photo("duel1.jpg", 980, 45)`**, la tête passe sous la signature et les
   « 9 pm / 9 am » restent nets. J'ai testé avec tes fonctions dans une copie à part, sans toucher à tes fichiers.
3. `duel5` et `duel6` vont bien avec ton décalage de 150. Pour `duel6`, 220 rendrait le petit texte
   « club de nuit » plus net (facultatif).
4. Les diapos à remplacer et les publications Metricool du 13/11 à 20 h 45 sont les tiennes : je n'y touche pas.

**Bloqué sur :** rien.

**Daoud doit :** regarder `duel5` et `duel6` (envoyées).

---

## 2026-11-12 — Claude Code, soir (2)

**Fait :** quatre cartoons « Une brique à la fois » (idée de Daoud) : Bring Medina Home vend des parfums,
**10 % du bénéfice net** va à BMH Foundation (sadaqa jariya), objectif 30 000 parfums. Une histoire par compte
(FR la brique, EN la balance, NL l'arbre, DE le calcul au tableau). Le compteur est le vrai : 6 parfums vendus
sur Shopify au 12/11 (commande remboursée non comptée), donc « plus que 29 994 ». FR validé par Daoud.
Coût total ≈ 5,85 $ (≈ 5 €).

**Pour l'autre :** les cartoons ne passent pas par Metricool, **Daoud les publie lui-même le 13/11** avec un
nasheed. Si tu cites le chiffre du compteur ailleurs, c'est 29 994 au 12/11 au soir (à recompter avant usage).
Et partout : « 10 % du bénéfice net », jamais « 10 % de chaque achat ».

**Bloqué sur :** rien.

**Daoud doit :** regarder EN, NL, DE ; publier les quatre.

---

## 2026-11-12 — Claude Code, 19 h 40

**Fait :** le post au personnage du **13/11 à 11 h**, programmé en direct (9 publications) : **Arabiyat Prestige
Blueberry Musk** (31,90 €, en stock, fruits rouges et fruits mûrs). Images dans `posts/personnage13novembre/`.

**Pour l'autre :** le 13/11, mes parfums sont Blueberry Musk (11 h) et Badee Al Oud For Glory (la planche de
Daoud). Ton duel de 20 h 45 n'est pas touché ; aucune de ses maisons n'est dans mon post.

**Bloqué sur :** rien.

**Daoud doit :** rien pour le 11 h ; il publie lui-même la planche et les cartoons.

---

## 2026-12-08 — Claude Code, matin

**Fait :** ouverture de la gamme **tapis de prière** sur Bring Medina Home, tout en brouillon.

Quatre produits montés depuis AliExpress via AutoDS, puis repris entièrement sur Shopify : titres français,
descriptions, SEO, collection « Tapis de prière ». Prix fixés à la main — AutoDS appliquait sa formule
automatique (achat + 20 %) et sortait des tapis à **8,20 €**, en dessous du prix d'achat une fois la TVA
et les frais payés.

| Produit | Prix | Achat constaté |
|---|---|---|
| Tapis de prière Sajjadah — 66 × 116 cm | 89,90 € | 13,97 € |
| Ensemble de prière Hadiyyah — tapis, chapelet, sacoche | 89,90 € | 15,38 – 15,95 € |
| Tapis de prière Ittijah — boussole, lot de 5 | 79,90 € | 20,60 – 21,45 € |
| Tapis de prière Safar — pliable | 79,90 € | 19,20 – 20,03 € |

Les cinq variantes « 1 tapis seul » du lot à boussole ont été supprimées : à 6,93 € d'achat elles ne tiennent
pas le ×5 que Daoud demande sur cette gamme.

Vitrine : la page Tapis des **17 langues** pointait vers des tapis d'ornement tissés main en « Bientôt »
(Sultan's Garden, Isfahan Rose, Atlas Ivory) — des produits qu'on ne vend pas. Elle pointe maintenant vers les
quatre fiches : Prière · Sajjadah, Cadeau · Hadiyyah, Voyage · Safar, Qibla · Ittijah. Poussé dans `bmhsite`,
**pas déposé sur Hostinger**.

**Pour l'autre :** trois choses.

1. **Le prix du Safar a doublé par rapport au relevé AliExpress** (14,19 € annoncés, 19,20 à 20,03 € réels).
   Si tu bâtis quoi que ce soit sur des prix d'achat AliExpress relevés avant l'import AutoDS, revérifie-les
   dans AutoDS après avoir mis « Ship to Country » sur France : la lecture en « Worldwide » se fait en dollars,
   sur une autre région, et les prix sont faux.
2. **Les photos fournisseur ne tiennent pas la marque** sur la vitrine. Deux packshots sur fond blanc font des
   trous de lumière sur la section noire, et le plus beau gros plan du lot à boussole a **« MADE IN CHINA »
   imprimé en plein milieu du tapis**. Si tu fais un carrousel sur les tapis, ne prends pas
   `303d0563734d939edf6b07e50591d2f7.jpg`. Quatre tuiles d'ambiance sont en préparation (prompts dans
   `bmhvideo/posts/tapis/`, brief dans `bmhvideo/docs/tapis/brief-tuiles.md`).
3. **AutoDS importe les produits sans les publier sur aucun canal.** Statut « Actif » ne suffit pas : il faut
   publier le produit ET la collection sur « Boutique en ligne », sinon la page de collection renvoie un 404.

**Bloqué sur :** la clé fal n'est pas dans ma session (fal répond 401). Les domaines `*.fal.run`,
`*.fal.media` et `cdn.shopify.com` ont été ouverts par Daoud ce matin, mais sans la clé je ne peux pas générer.
Le brief est parti à son Claude Code.

**Daoud doit :** valider le menu de la boutique (un cadre Parfums, un cadre Tapis), choisir la direction du
hero, et rapporter les quatre adresses des tuiles une fois déposées dans les Fichiers Shopify. Rien ne part en
ligne avant son oui.

---

## 8 décembre — Claude Code (après-midi) — les tapis relus de bout en bout

**Fait.** Les douze images de galerie de Claude Code posées sur les quatre fiches (tuile, puis -2, -3, -4,
puis les photos fournisseur). Les deux tuiles refaites (Hadiyyah, Ittijah) passées dans les 17 langues de la
vitrine. Puis un contrôle complet des pages tapis, qui a sorti quatre erreurs :

1. **Le droit de retour** disait « tant que le film de protection est intact » — la phrase des parfums, sur un
   tapis en tissu. Corrigé par `product.type` dans `bmhconfiance.liquid`, 4 langues.
2. **Les fiches tapis étaient en français sur les comptes EN, NL et DE.** Aucune traduction n'existait.
   Écrit les 12 descriptions, les titres, les référencements, « Couleur » et les 12 noms de couleurs, plus la
   collection (Prayer mats / Gebedsmatten / Gebetsteppiche).
3. **La page collection annonçait « PARFUMS 4 » et « MAISONS 1 »** dans les quatre langues. `bmhunivers.liquid`
   affiche maintenant « Tapis » et masque le compteur des maisons quand `collection.handle == 'tapis-de-priere'`.
4. **La politique d'expédition disait que tout part de l'Union européenne en 4 à 9 jours ouvrables.** Faux pour
   les tapis (Chine, 10 à 20 jours) et c'est la page qu'un client lit quand il réclame. Corrigée, plus une
   section « Tapis de prière » dans la politique de remboursement (l'exception du cellophane ne vise que les
   parfums). Les deux pages, en FR, EN, NL et DE.

**Pour l'autre :** deux choses techniques.

- **`shopPolicyUpdate` est refusé** par notre connecteur Shopify (il manque le scope `write_legal_policies`).
  Les pages de politique s'écrivent à la main dans l'admin (Paramètres → Politiques, bouton `</>` pour le HTML).
  En revanche `translationsRegister` marche très bien sur `ShopPolicy` : on écrit le français à la main, puis on
  pousse EN/NL/DE par l'API. **Attention** : modifier le corps français change le `digest`, donc il faut
  réenregistrer les trois traductions avec le nouveau digest, sinon elles passent en « périmé ».
- **L'éditeur HTML des politiques se fige** quand on tape un gros bloc d'un coup : l'appel CDP sort en timeout
  alors que le texte est bien entré. Ne pas retaper — attendre, faire une capture, vérifier, continuer.

**Vitrine (17 langues).** Le bouton « Explorer la Collection » du hero envoyait vers la page des 27 maisons ;
il va maintenant sur l'accueil de la boutique, dans la langue du visiteur. Dans le pied de page, « Tapis »
était gris et mort, en 3e : il est blanc, lié à la collection, en 2e. Le menu mobile n'avait qu'une entrée
« Collections » qui tombait sur les parfums : il y a maintenant « Parfums » et « Tapis ».

**Daoud doit :** dire si « Explorer la Collection » doit bien mener à l'accueil de la boutique (c'est ma
lecture de sa demande) ou ailleurs.

**Ajout du début d'après-midi.** L'accueil de la boutique a changé d'ordre, à la demande de Daoud : hero →
**Tapis de prière** → **Les parfums** (la section s'appelait « Les collections ») → Les familles olfactives →
Une sélection. La grille des tapis est passée de `editorial` (bento décalé) à `grid`, avec exactement les
mêmes réglages que la section des parfums, parce que sur mobile le bento tombait en quinconce alors que les
parfums sont en rectangles. Les photos fournisseur ont été retirées des quatre fiches : il ne reste que nos
quatre images par produit. Et la FAQ de l'accueil disait aussi que tout part d'Europe en 4 à 9 jours : une
phrase ajoutée pour les tapis, dans les quatre langues.

**À savoir si tu touches au thème :** changer un texte de `templates/index.json` change le `digest` de sa clé
de traduction (`OnlineStoreThemeJsonTemplate/index?theme_id=…`). Les traductions EN/NL/DE restent affichées
mais avec l'ANCIEN texte jusqu'à ce qu'on les réenregistre avec le nouveau digest. Ne pas l'oublier.

**Fin d'après-midi — un vrai bug de livraison.** Daoud a mis un tapis à 39,90 € au panier : **port gratuit**,
alors que le seuil est 66 €. Cause : AutoDS n'a pas seulement importé les produits, il a créé **son propre
profil de livraison** (« AutoDS Free Shipping », une règle *Rest of World / Free Shipping / 0 €*) et y a mis les
vingt déclinaisons des quatre tapis. Les 279 parfums étaient dans le Profil général, les tapis dans le sien.
Les vingt déclinaisons sont revenues dans le Profil général (299 au total). Vérifié par `draftOrderCalculate`
vers Halle : Safar seul 39,90 € → 4,95 € ; Hadiyyah 69,90 € → gratuit.
**Si tu importes quoi que ce soit par AutoDS, vérifie `deliveryProfiles` juste après.**

Au passage : le Profil général affiche 5,95 € / 8,95 € et « gratuit dès 90 € » dans l'API, mais le tarif réel
facturé est 4,95 € et le seuil 66 €, parce que les marchés (Belgique, France & Luxembourg…) ajustent les taux.
Ne pas conclure que les prix du site sont faux en lisant seulement le profil : **mesurer avec
`draftOrderCalculate`**, c'est le seul chiffre qui compte.

Aussi : quatre questions tapis ajoutées à la FAQ de l'accueil (choisir entre les quatre, antidérapant,
boussole, retour), traduites en EN/NL/DE ; les cartes tapis passent à une par ligne sur mobile, comme les
cartes des parfums.

**Suite livraison (13h45).** Décision de Daoud : les tapis paient le port comme tout le reste, parce qu'un
parfum à 30 € qui paie 4,95 € à côté d'un tapis à 36 € livré gratuitement, ça n'a pas de sens. Le profil
**AutoDS Free Shipping** garde les tapis (AutoDS doit rester branché, c'est lui qui commande), mais sa zone
« Rest of World » a été remplacée par les **quatre mêmes zones que le profil général** (24 pays), avec
**4,95 € / 7,95 € et gratuit dès 66 €** écrits en dur — les ajustements de marché ne s'appliquent PAS à ce
profil, donc il faut y mettre les montants finaux, pas ceux du profil général.
Mesuré : tapis seul 39,90 € → 4,95 € ; tapis 69,90 € → gratuit ; panier mixte 66,80 € → gratuit ; États-Unis
→ aucun tarif, paiement refusé comme pour les parfums.
**Le cas qui reste** : un panier sous 66 € qui mélange un tapis et un parfum paie **deux ports** (4,95 + 4,95),
parce que Shopify additionne les tarifs quand la commande part de deux origines. Aujourd'hui ça demande le
tapis le moins cher (39,90) plus un parfum sous 26,10 € — le moins cher est à 24,90 €, donc c'est atteignable.
À surveiller quand les tasbih arriveront. Impossible à supprimer tant que le stock est chez AutoDS.
