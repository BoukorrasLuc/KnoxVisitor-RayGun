# Retro Ray Gun — mod Project Zomboid (Build 42)

![Retro Ray Gun : un pistolet à rayons rouge et chromé devant une planète rouge](docs/images/affiche.png)

Un pistolet à rayons des années 50, à trouver ou à fabriquer. **Un tir qui porte tue le zombie**, même dans un bras ou une jambe (option de partie, activée par défaut), et le zombie tué par le rayon tombe en squelette ; certains se désintègrent. Il se recharge avec des cellules d'énergie, fabriquées avec la charge d'une pile ou d'une batterie de voiture.

Depuis la 0.3.0, chaque monde cache aussi **le site d'un crash** : une petite soucoupe abattue par l'armée dans la nuit du 7 au 8 juillet 1993, sous une bâche, derrière un cordon abandonné et gardée par des zombies en tenue. Dans une caisse « pièce à conviction K-7 » attend l'arme d'origine, le **pistolet de politesse**, qui se recharge tout seul. Six papiers à lire racontent l'histoire, et l'un d'eux marque le site sur votre carte.

Version **0.3.0** · jeu 42.22 et plus (testé en 42.22.2 jusqu'à la 0.2.8 ; la 0.3.0 n'a pas encore été testée en jeu ⏳) · solo (multijoueur : prévu mais jamais testé, voir [Multijoueur](#multijoueur)).
Identifiants : Mod ID `RetroRayGun` · Workshop ID : pas encore publié.
L'état des tests en jeu de chaque version est dans [CHANGELOG.md](CHANGELOG.md).

## Aperçu

| | Objet | Ce que c'est |
|---|---|---|
| <img src="docs/images/icone_pistolet.png" width="64" alt="Icône du pistolet à rayons"> | **Pistolet à rayons rétro** (`RetroRayGun.RayGun`) | L'arme. Un tir qui porte tue un zombie (option). 8 cellules, ne s'enraye jamais, plus discrète qu'une arme à feu. |
| <img src="docs/images/icone_cellule.png" width="64" alt="Icône de la cellule d'énergie"> | **Cellule d'énergie** (`RetroRayGun.EnergyCell`) | La munition. |
| <img src="docs/images/icone_boite.png" width="64" alt="Icône de la boîte de cellules"> | **Boîte de cellules d'énergie** (`RetroRayGun.EnergyCellBox`) | 16 cellules. Double-clic pour l'ouvrir. |
| <img src="docs/images/icone_revue.png" width="64" alt="Icône de la revue"> | **Récits palpitants du pistolet à rayons, vol. 1** (`RetroRayGun.RayGunMagazine`) | Revue pulp : la lire apprend à assembler le pistolet. |
| <img src="docs/images/icone_pistolet_politesse.png" width="64" alt="Icône du pistolet de politesse"> | **Pistolet de politesse** (`RetroRayGun.CourtesyRayGun`) | Nouveau en 0.3.0. Le pistolet d'origine, trouvé seulement sur le site du crash. Même rayon, mais 6 charges qui reviennent seules et il ne s'use pas. Un par compte en multijoueur, un par monde en solo. |
| | **Charge de politesse** (`RetroRayGun.CourtesyCharge`) | La « munition » interne du pistolet de politesse. On ne la voit jamais comme objet. |

**Les papiers de l'histoire** (0.3.0). Clic droit, « Inspecter » : le jeu les ouvre dans sa fenêtre des imprimés.

| | Papier | Ce que c'est |
|---|---|---|
| <img src="docs/images/icone_programme_tele.png" width="64" alt="Icône du programme télé"> | **Programme télé du 14 mars 1954** (`RetroRayGun.TVListing1954`) | Une page de journal jaunie : l'émission qui montrait comment construire le pistolet. |
| <img src="docs/images/icone_recu_preteur.png" width="64" alt="Icône du reçu de prêteur sur gages"> | **Reçu de prêteur sur gages (1984)** (`RetroRayGun.PawnTicket1984`) | Un « jouet de l'armée » mis en gage et jamais réclamé. |
| <img src="docs/images/icone_note_armee.png" width="64" alt="Icône de la note de l'armée"> | **Note de l'armée du 8 juillet 1993** (`RetroRayGun.ArmyMemoXM58`) | Une note tapée à la machine, diffusion restreinte. |
| <img src="docs/images/icone_rapport_secteur7.png" width="64" alt="Icône du rapport du secteur 7"> | **Rapport de l'armée : secteur 7** (`RetroRayGun.Sector7Report`) | Le rapport du cordon. **Le lire marque le site du crash sur votre carte.** |
| <img src="docs/images/icone_carnet_bord.png" width="64" alt="Icône du carnet de bord miniature"> | **Carnet de bord miniature** (`RetroRayGun.MiniLogbook`) | La nuit du crash, heure par heure, écrite par un des visiteurs. |
| <img src="docs/images/icone_badge_junior.png" width="64" alt="Icône du badge Bonjour je m'appelle"> | **Badge « Bonjour, je m'appelle »** (`RetroRayGun.NameTagJunior`) | Un badge trop petit pour un adulte. |

![Rendu 3D du pistolet à rayons rouge et chromé à côté du pistolet de politesse nacré, de trois quarts, à la même échelle](docs/images/rendu_deux_pistolets.png)

*À gauche, le pistolet à rayons (la copie, montée d'après la revue) ; à droite, le pistolet de politesse (l'original), à la même échelle. Rendu par `docs/outils/visuels/rendu_deux_pistolets.py`.*

![Photo d'écran : le personnage braque le pistolet à rayons sur un groupe de zombies](docs/images/jeu_pistolet_en_main.jpg)

*En jeu, pendant le test de la 0.2.0 (photo de l'écran prise au téléphone).*

<details><summary>Plus d'images</summary>

![Rendu 3D du pistolet à rayons, vu de côté, de dessus et de trois quarts](docs/images/rendu_pistolet.png)

*Le pistolet à rayons, rendu par `preview_model.py`.*

![Rendu 3D du pistolet de politesse, vu de côté, de dessus et de trois quarts : une goutte nacrée, une fenêtre de verre verte, une crosse fine et un anneau de cuivre devant le canon](docs/images/rendu_pistolet_politesse.png)

*Le pistolet de politesse, version « Goutte », rendu par `preview_model.py`.*

<img src="docs/images/couverture_revue.png" width="192" alt="Couverture de la revue : THRILLING RAY GUN VOL.1, un pistolet à rayons devant une planète rouge">

*La couverture de la revue, visible quand elle est posée au sol. En main, le jeu lui donne l'apparence d'une revue ordinaire.*

</details>

L'histoire du mod est originale, dans l'esprit des films de soucoupes volantes des années 1950 : une revue pulp de 1954, une émission pour enfants, une armée qui garde le secret, et de tout petits visiteurs très polis.

## Installer

1. Le mod n'est pas encore sur le Workshop. Copier le dossier `mod/Contents/mods/RetroRayGun` (avec ses sous-dossiers `common/` et `42/`) dans `Zomboid/mods/` : `C:\Users\<nom>\Zomboid\mods\` sous Windows, `~/Zomboid/mods/` sur Mac et Linux. On doit obtenir `Zomboid/mods/RetroRayGun/42/mod.info`.
2. Menu principal > **Mods** : cocher **Retro Ray Gun**. Pour une partie existante : **Charger** > choisir la partie > « Choisir les mods ».
3. Dépendances : aucune. Ordre de chargement : aucun.

Pour jouer à plusieurs, tout le monde doit avoir la même version (`modversion` dans `mod.info`).

## Où le trouver

### Sur la carte

![Carte du comté : camps militaires en rouge, laboratoires en bleu, magasins de BD en violet, prêteur sur gages en orange](docs/images/carte_comte.png)

*Où chercher le pistolet à rayons : camps militaires (rouge), laboratoires (bleu ; le complexe secret, au sud-est d'Echo Creek, a aussi des réserves militaires), magasins de BD (violet) et prêteur sur gages (orange). Le centre de Louisville est serré : les plans de quartier sont sous le tableau.*

Chances par meuble, calculées avec le code du jeu pour le préréglage Apocalypse et les options du mod par défaut. Un meuble ne reçoit qu'une liste de butin parmi celles de sa pièce, d'où des chances faibles. La carte du jeu (touche M) n'affiche pas de coordonnées : cherchez la ville et la rue (option « Noms de rues » de la carte).

| Objet | Où chercher | Villes et rues | Chance |
|---|---|---|---|
| **Pistolet à rayons rétro** | Casiers militaires des réserves des camps militaires | Knox Boundary Camp (Dixie Highway, entre Louisville et Valley Station) ; camps au sud-est de Louisville et au nord de Valley Station ; camp au nord-ouest de Brandenburg (KY-60) ; petit camp à l'ouest d'Echo Creek ; complexe souterrain secret, en forêt au sud-est d'Echo Creek | ≈ 4,7 % par casier |
| | Casier à armes du bureau du prêteur sur gages | Louisville, Scholars Lane (le casier est bien là : vérifié dans les fichiers de carte en 0.3.0) | ≈ 4,7 % |
| | Bureaux et autres meubles des laboratoires | 13 bâtiments : Louisville (hôpital St. Peregrin, université sur Geoffrey R. Rogers St, Dancer St, 2nd St, W Liberty St) ; complexe souterrain secret (surface et sous-sol) ; Fallas Lake (Victoria St) ; Riverside (Idrone Lane) ; Rosewood (Frederick Lane) ; West Point (sous-sol du commissariat) ; près de l'aéroport de Louisville (Midfield Access Road) ; abattoir à l'est d'Irvington | ≈ 1,6 % par meuble |
| | Salle des scellés, archives, armurerie et réserve des commissariats | Muldraugh (Wilson St), West Point (Mulberry St), Riverside (W Main St), Louisville, Rosewood, Brandenburg (Boyd Road), Fallas Lake (Main St), Irvington (1st Ave) | ≈ 0,6 % par meuble |
| | Premier comptoir des magasins de BD | Muldraugh (Perrine St), West Point (6th St), Louisville (Fresno St, 7e étage d'une tour), au sud-ouest d'Irvington (West St) | ≈ 0,5 % |
| **Cellule d'énergie** | Caisses militaires posées dans un bureau | camps militaires (⏳ bureaux non recensés) | ≈ 7 % |
| | Tous les meubles de l'usine de radios (atelier, expédition, réserve) et des salles d'expédition de radios | usine : Louisville, Dixie Highway, près du St. Peregrin Hospital ; expédition : West Point, et près de l'aéroport de Louisville (Terminal Dr) | ≈ 4,7 % |
| | Bureaux et autres meubles des laboratoires | les 13 laboratoires du pistolet | ≈ 3,1 % |
| | Réserves des camps militaires | mêmes camps que le pistolet | ≈ 3 % |
| | Magasins d'électronique : petites boîtes, comptoirs | 13 magasins : Louisville (4, dont W Market St), Riverside (3, dont Johannes Jr St), Brandenburg, Ekron, Fallas Lake (Main St), Muldraugh, West Point (5th St), et un hors ville vers Valley Station | ≈ 2,4 % (petite boîte), ≈ 0,8 % (comptoir) |
| | Prêteurs sur gages : comptoir, étagères, bureau, réserve | Louisville (4), Rosewood (2), Brandenburg, Muldraugh | 0,25 à 1,2 % |
| | Caisse « pièce à conviction K-7 » du site du crash | voir [Le site du crash](#le-site-du-crash--secteur-7-) | 3 à 5 cellules, toujours |
| **Boîte de cellules d'énergie** | À côté d'un pistolet à rayons trouvé | camp militaire ou prêteur : 1 fois sur 4 ; comptoir de BD ou laboratoire : ≈ 27 % | — |
| | Bureaux et autres meubles des laboratoires | les 13 laboratoires du pistolet | ≈ 0,8 % |
| | Réserves des camps militaires | mêmes camps que le pistolet | ≈ 0,2 % |
| **Récits palpitants du pistolet à rayons, vol. 1** | Présentoirs à magazines des magasins de BD | les 4 magasins de BD ci-dessus | ≈ 1,9 % (1er présentoir), 1,4 % (2e), 0,9 % (3e) |
| | Étagère de science-fiction des librairies : une par pièce de librairie, environ 1 étagère sur 11 | 20 librairies : Louisville (11, dont une au 7e étage de la tour du magasin de BD), Rosewood (2), Brandenburg, Fallas Lake, Muldraugh (Wilson St), Riverside, Valley Station, West Point (Main St), et une hors ville vers Valley Station | ≈ 4,7 % sur cette étagère |
| | Bureaux et autres meubles des laboratoires | les 13 laboratoires du pistolet | ≈ 0,4 % |
| | Présentoirs à magazines des supérettes, stations-service, épiceries ; cartons des maisons | partout | 0,02 à 0,7 % |
| **Pistolet de politesse** | Seulement dans la caisse « pièce à conviction K-7 » du site du crash, un par joueur | voir [Le site du crash](#le-site-du-crash--secteur-7-) | — |

Un pistolet trouvé dans un camp militaire ou chez le prêteur est vide. Au comptoir d'un magasin de BD ou dans un laboratoire, il est parfois chargé, avec une boîte ou 1 à 4 cellules à côté. L'option « Multiplicateur de butin du pistolet à rayons » multiplie les chances des listes de butin, pas celles de la boîte ou des cellules posées à côté d'un pistolet, qui sont fixées par le jeu. Elle ne touche ni le site du crash ni les papiers de l'histoire.

<details><summary>Plans de quartier (7 cartes)</summary>

**Centre de Louisville** : magasin de BD et librairie (même tour, 7e étage), prêteur sur gages, deux laboratoires.

![Plan du centre de Louisville : magasin de BD, librairie, prêteur sur gages et deux laboratoires](docs/images/carte_louisville_centre.png)

**Sud de Louisville** : laboratoire de l'hôpital St. Peregrin, usine de radios (cellules).

![Plan du sud de Louisville : laboratoire de l'hôpital et usine de radios, de part et d'autre de la Dixie Highway](docs/images/carte_louisville_hopital.png)

**Knox Boundary Camp**, entre Louisville et Valley Station : cinq réserves militaires.

![Plan de Knox Boundary Camp : cinq réserves militaires le long de la Dixie Highway](docs/images/carte_knox_boundary_camp.png)

**West Point** : magasin de BD, librairie, magasin d'électronique, commissariat (scellés) avec un laboratoire au sous-sol.

![Plan de West Point : magasin de BD, librairie, magasin d'électronique, commissariat et laboratoire](docs/images/carte_west_point.png)

**Muldraugh** : magasin de BD, librairie, commissariat.

![Plan de Muldraugh : magasin de BD, librairie et commissariat](docs/images/carte_muldraugh.png)

**Complexe souterrain secret**, en forêt au sud-est d'Echo Creek : bâtiment de surface ; réserves militaires et laboratoires au sous-sol (étages −13 à −17).

![Plan du complexe secret : un bâtiment isolé en forêt, au bout d'une route](docs/images/carte_complexe_secret.png)

**Magasin de BD au sud-ouest d'Irvington**, West St, près de la KY-79.

![Plan du magasin de BD près d'Irvington, à l'angle de West St et de la KY-79](docs/images/carte_irvington.png)

Cartes dessinées par `pz_map.py` à partir des fichiers de carte du jeu ; nord en haut, vue de dessus. La carte du jeu (touche M) peut être en vue isométrique : bouton de perspective.

</details>

<details><summary>Coordonnées (x, y, étage) pour le mode debug ou un admin : Teleport, <code>/teleportto x,y,z</code></summary>

| Lieu | Ville | Coordonnées |
|---|---|---|
| Réserves militaires | Knox Boundary Camp | 12536,4240,0 · 12496,4318,0 · 12528,4238,0 · 12528,4348,2 · 12528,4206,2 · 12586,4242,0 |
| Réserves militaires | autres camps de Louisville et de Valley Station | 13436,4076,0 · 13618,4098,2 · 14542,4013,0 · 15588,3911,0 · 15628,3920,0 · 15650,3944,2 · 12720,3969,0 |
| Réserves militaires | Brandenburg | 1504,5524,0 · 1515,5532,0 · 1516,5622,2 |
| Réserves militaires | Echo Creek | 2618,10928,0 |
| Réserves militaires | complexe souterrain | 5529,12486,−13 · 5563,12448,−16 |
| Bureau du prêteur sur gages | Louisville | 12482,1384,0 |
| Salles des scellés | plusieurs villes | 11815,6812,1 · 6088,5258,−1 · 12464,1602,3 · 10633,10398,−1 · 10631,10418,0 |
| Magasins de BD | Muldraugh, West Point, Louisville, Irvington | 10757,10358,0 · 11786,6879,0 · 12723,1538,7 · 1764,14786,0 |
| Usine de radios | Louisville | 12552,3700,0 |
| Salles d'expédition de radios | West Point, aéroport de Louisville | 12021,7134,0 · 15595,2786,0 |
| Magasins d'électronique | Louisville, Riverside, Brandenburg, Ekron, Fallas Lake, Muldraugh, West Point | 13414,1478,0 · 6191,5359,0 · 2015,6392,0 · 442,9794,0 · 7293,8347,0 · 10617,9604,0 · 11862,6818,0 |
| Laboratoires | Louisville | 12401,3700,0 (hôpital) · 12380,2290,1 (université) · 13593,1706,3 · 12421,1755,0 · 12545,1637,0 |
| Laboratoires | ailleurs | 5547,12473,0 et 5569,12433,−17 (complexe secret) · 7148,8221,1 (Fallas Lake) · 6489,5452,2 (Riverside) · 8362,11614,0 (Rosewood) · 11801,6804,−1 (West Point) · 15397,3142,0 (aéroport) · 3802,14694,0 (Irvington) |
| Librairies | Louisville | 12738,1532,7 · 12814,1312,0 · 12536,1258,0 · 12374,1511,0 · 12562,1932,0 · 13184,1253,0 · 13349,1289,0 · 13526,1398,0 · 13241,1659,0 · 13221,2976,0 · 13382,3050,0 |
| Librairies | autres villes | 8083,11512,0 · 8127,11592,0 (Rosewood) · 2123,5782,0 (Brandenburg) · 7256,8436,0 (Fallas Lake) · 10609,10370,0 (Muldraugh) · 6430,5264,0 (Riverside) · 13606,5671,0 (Valley Station) · 11897,6881,0 (West Point) · 13926,5872,0 (hors ville) |

</details>

### Le fabriquer

Les recettes du pistolet et des cellules sont dans la catégorie « Électrique » du menu de fabrication ; celles de la boîte, dans « Emballage ».

| Recette | Compétence | Outil | Ingrédients |
|---|---|---|---|
| **Assembler un pistolet à rayons** | Électricité 4 | Tournevis (gardé) | 1 pistolet du jeu non cassé (Pistolet M9, M1911, D-E, Revolver M36, M625 ou Magnum), 10 Pièces électroniques, 2 Amplificateurs non cassés, 1 Ampoule, 2 Piles non vides |
| **Fabriquer des cellules d'énergie** → 4 cellules | Électricité 2 | Tournevis (gardé) | la moitié de la charge d'une Pile, 2 Pièces électroniques |
| **Fabriquer des cellules d'énergie (batterie de voiture)** → 4 cellules | Électricité 3 | Tournevis (gardé) | 2 % de la charge d'une Batterie de voiture, 2 Pièces électroniques |
| **Ouvrir une boîte de cellules d'énergie** → 16 cellules | — | — | 1 boîte (ou double-clic sur la boîte) |
| **Ranger des cellules d'énergie dans une boîte** | — | — | 16 cellules |

Le pistolet assemblé garde l'état du pistolet utilisé. Une batterie de voiture peut se recharger, une pile non : la batterie est la source de cellules la plus durable (⏳ recharge non vérifiée pour ce mod).

Le pistolet de politesse ne se fabrique pas : il n'a ni recette ni « Recherche d'artisanat ».

**Où trouver les ingrédients**

| Ingrédient | Endroits typiques |
|---|---|
| Pile | armoires à outils des garages et des magasins de pièces auto ; laboratoires, salles de classe, greniers ; boîtes de piles des magasins d'électronique |
| Amplificateur | étagères des magasins d'électronique ; caisses d'outils d'ingénieur (greniers, placards, garages) ; en démontant un haut-parleur, une radio ou une télévision |
| Pièces électroniques | étagères électriques des garages, magasins d'électronique, salles de sciences des écoles ; en démontant n'importe quel appareil au tournevis |
| Ampoule | locaux d'entretien, réserves des stations-service ; en démontant une radio ou une télévision |
| Batterie de voiture | magasins de pièces auto ; sous le capot de n'importe quelle voiture, au tournevis |
| Pistolet M9, M1911, D-E, Revolver M36, M625, Magnum | armureries, casiers à armes des commissariats et des postes de sécurité, casiers militaires |
| Tournevis | Tournevis, Tournevis improvisé, Couteau suisse ou Outil multifonction |

**Apprendre la recette du pistolet**, au choix :
- lire la revue *Récits palpitants du pistolet à rayons, vol. 1* (clic droit, « Lire ») ;
- atteindre **Électricité 8** : la recette s'apprend toute seule (⏳ pas testé en jeu) ;
- avec un pistolet à rayons déjà trouvé : clic droit, « Recherche d'artisanat » (⏳ pas testé en jeu).

Les recettes de cellules et de la boîte sont connues dès le départ.

### Le site du crash (« Secteur 7 »)

**Un seul site par monde.** Au début du monde, le jeu tire au hasard un endroit parmi les neuf de la carte ci-dessous ; il ne change plus jamais. Le site n'est construit que lorsqu'un joueur s'approche assez pour que le jeu charge cette partie de la carte (⏳ distance exacte non mesurée en jeu). Il n'est construit qu'une fois : rien ne se recrée si on prend ou casse tout. L'option de partie « Site du crash (secteur 7) » permet de s'en passer.

**Comment le trouver**
1. **Le rapport.** Trouvez un *Rapport de l'armée : secteur 7* (voir [Les papiers de l'histoire](#les-papiers-de-lhistoire)), clic droit, « Inspecter ». Quand la feuille s'ouvre, le site est marqué sur **votre carte du monde** (touche M) : un point d'exclamation vert et la note « Secteur 7 ». Le personnage affiche « Secteur 7 marqué sur la carte ». Relire le rapport ne pose pas de deuxième marque.
2. **Sans carte du monde** (option du jeu « Carte en jeu » > « Autoriser l'accès à la carte du monde » décochée), le personnage dit à voix haute où est le site, par exemple : « Le rapport place le secteur 7 dans les bois, à un peu plus d'un kilomètre au sud-ouest de Muldraugh, tout près d'Inferno Road. »
3. **Les autres papiers** : la note de l'armée, le carnet de bord et le badge parlent de la nuit du crash, et un conseil de l'écran de chargement des « météores » du 7 juillet, sans donner l'endroit.
4. **Sans site** (option « Site du crash (secteur 7) » coupée avant la construction), le personnage dit : « Les coordonnées de ce rapport ne mènent nulle part. »
5. **Sans rapport** : allez voir les neuf endroits possibles. Une route passe toujours à moins de 110 cases ; on finit à pied, en forêt ou au bord d'un champ.

![Carte du comté : les neuf endroits possibles du site du crash, tous hors des villes, entre Riverside, Fallas Lake, West Point, Muldraugh, Rosewood, Echo Creek et March Ridge](docs/images/carte_sites.png)

*Les neuf endroits possibles. Un seul est tiré par monde. Carte dessinée par `pz_map.py` à partir des fichiers de carte du jeu.*

| # | Endroit (description donnée par le jeu sans carte) | Route la plus proche | x, y |
|---|---|---|---|
| 1 | dans les bois, à un peu plus d'un kilomètre au sud-ouest de Muldraugh, tout près d'Inferno Road | Inferno Road, ≈ 50 cases à l'est | 9904, 10672 |
| 2 | en pleine forêt, à 1,5 km au sud de West Point, au sud de Riverside Road | Riverside Road, ≈ 95 cases au nord | 11440, 8416 |
| 3 | à la lisière d'un champ, à 1,5 km au sud-est de Fallas Lake, près de Pony Trot Road | Pony Trot Road, ≈ 95 cases à l'est | 8656, 8992 |
| 4 | dans les bois près d'un étang, à un kilomètre au nord-ouest de Fallas Lake, non loin de la KY-163 | KY-163, ≈ 90 cases à l'ouest | 6832, 7360 |
| 5 | en pleine forêt, à 2 km à l'ouest de Rosewood, près de Deer Trail Road | Deer Trail Road, ≈ 100 cases à l'ouest | 6400, 11008 |
| 6 | à la lisière d'un grand champ, à 1,5 km à l'ouest de Riverside, près de la KY-163 | KY-163, ≈ 90 cases à l'est (la route tourne et passe aussi au sud) | 4864, 5920 |
| 7 | dans les bois, à un kilomètre au sud-ouest d'Echo Creek, près d'Echo Creek Road | Echo Creek Road, ≈ 90 cases au sud | 2944, 11776 |
| 8 | en pleine forêt, à un peu plus d'un kilomètre au sud de March Ridge, au nord de la KY-79 | KY-79, ≈ 80 cases au sud | 10192, 14032 |
| 9 | au milieu d'un champ, à un kilomètre au nord-ouest de Rosewood, près de Pigeon Road | chemin de terre au nord ; Pigeon Road ≈ 240 cases au sud | 7648, 10864 |

<details><summary>Plans des neuf endroits (routes et noms de rues)</summary>

![Neuf plans locaux : chaque endroit possible du site, entouré de rouge, avec les routes proches et leur nom](docs/images/plans_sites.png)

*Un plan par endroit, 1 pixel par case, nord en haut. Les numéros sont ceux du tableau. Les coordonnées servent en mode debug (Téléporter) ou à un admin (`/teleportto x,y,0`).*

</details>

Les endroits ont été choisis à la main, puis vérifiés dans les fichiers de carte du jeu : en plein air, sur de l'herbe ou de la terre, sans eau, route ni construction, loin de tout bâtiment, à près d'un kilomètre ou plus de la ville la plus proche (détails dans [Comment ça marche](#le-site-du-crash-030)).

**Ce qu'il y a dedans**

![Plan du site vu de dessus : un cratère et un sillon brûlé venu du nord-ouest, l'épave sous des bâches au centre, un cordon de barbelés de 21 cases de côté avec une entrée au sud, trois tentes, trois caisses dont la caisse K-7, des projecteurs, un brancard et des fûts](docs/images/plan_site.png)

*Le site vu de dessus, dessiné à partir du code du mod (`docs/outils/visuels/plan_site.lua` puis `plan_site.py`). Les zombies ne sont pas dessinés : leur place est tirée au hasard.*

- **L'épave** : au centre, un cratère de cendres et des abris en bâche du jeu qui la recouvrent, entourés de sol brûlé. Un sillon brûlé arrive du nord-ouest, bordé d'arbres couchés (des bûches). Autour, des débris à ramasser : Plaque en métal, Petite plaque en métal, Ferraille, Pièces électroniques, Fil de fer, deux Bâches. Il n'y a pas encore de soucoupe en 3D : l'épave est représentée par les bâches.
- **Le cordon de l'armée**, abandonné : des barbelés tout autour (avec des trous), une entrée au sud entre deux murets de sacs de sable, un barrage routier poussé sur le côté et des cônes, un nid de sacs de sable au sud-est, des fûts verts, trois projecteurs éteints (du décor).
- **Trois tentes de l'armée**, vides, et un **brancard sous un drap** à côté de la tente médicale.
- **Trois caisses de l'armée**, entre l'épave et la tente de commandement :
  - la caisse **« Pièce à conviction K-7 »** (c'est son titre dans la fenêtre de butin) : 3 à 5 Cellules d'énergie, le *Carnet de bord miniature*, le *Badge « Bonjour, je m'appelle »*, et **un pistolet de politesse** pour chaque joueur qui arrive à 3 cases d'elle, au même étage, s'il n'en a jamais reçu et n'en porte pas déjà un : un par compte en multijoueur, un par monde en solo. Si la caisse a disparu, le pistolet est posé au sol à sa place. Si sa case est occupée (par une construction de joueur, par exemple), la caisse est posée sur une des 7 cases voisines prévues ; si aucune n'est libre, il n'y a pas de caisse K-7, donc pas de pistolet de politesse dans ce monde (le journal le signale) ;
  - une caisse de matériel : Casque militaire, Masque à gaz, 2 Filtres de masque à gaz, 3 Bandages ;
  - une caisse d'outils : Corde, 2 Fils barbelés, Duct tape, 2 Piles.
- **Des zombies en tenue**, 18 par défaut (option « Zombies du site du crash », 0 à 60), placés au hasard autour du centre quand le site est construit : la tenue est tirée au hasard pour chacun : environ 60 % de soldats en camouflage vert, 25 % en combinaison de protection, 8 % de scientifiques et 7 % de médecins.

Les caisses, les tentes et les abris en bâche sont marqués « déjà fouillés » : le jeu n'y ajoute aucun butin au hasard. Pour faire place nette, le mod n'enlève que la végétation sauvage (arbres, buissons, herbes hautes, rochers) : les constructions, cultures, plantes en pot, foin et haies d'un joueur restent, et rien n'est posé sur leur case.

Le site n'est jamais posé deux fois, même après un arrêt brutal du jeu ou du serveur : chaque objet de la scène porte une marque, et le mod reconnaît une scène déjà là.

### Les papiers de l'histoire

Cinq papiers sont dans le butin, en plus de ceux de la caisse K-7. Chances par meuble calculées avec `loot_chance.py` (code du jeu 42.22.2, préréglage Apocalypse : réglage de rareté « Littérature diverse » à 0,6) et l'option « Objets de l'histoire dans le butin » à 1. Le nombre de meubles vient des fichiers de carte du jeu.

| Papier | Où chercher | Villes et rues | Chance |
|---|---|---|---|
| **Rapport de l'armée : secteur 7** | Comptoirs des réserves militaires (au 2e étage) et des salles de contrôle : 36 cases de comptoir en tout | réserves : Knox Boundary Camp (2 bâtiments, Station Road), camp au sud-est de Louisville (Rose Dr), camp au nord de Valley Station, camp au nord-ouest de Brandenburg (KY-60) ; salles de contrôle : dépôt ferroviaire près de Knox Boundary Camp (Station Road), bâtiment isolé au sud-ouest de Riverside (Pigtail Road) | ≈ 3,5 % par comptoir |
| | Casiers des tentes de l'armée : 214 casiers dans 40 tentes | Knox Boundary Camp (30 tentes), camp de Brandenburg (6), vers Ekron (3), vers Echo Creek (1) | ≈ 1,2 % par casier |
| | Bureaux des commissariats et des inspecteurs | Louisville (4), Riverside (2), Rosewood (2), Brandenburg, Fallas Lake, Irvington, Muldraugh, West Point | ≈ 0,6 % par bureau |
| **Note de l'armée du 8 juillet 1993** | Comptoirs des réserves militaires et des salles de contrôle | comme le rapport | ≈ 2,4 % par comptoir |
| | Casiers militaires des réserves (là où dort le pistolet à rayons) | camps militaires de la carte du comté (points rouges) | ≈ 1,2 % par casier ; caisses et étagères : 0,03 à 0,05 % |
| | Casiers des tentes de l'armée | comme le rapport | ≈ 0,7 % par casier |
| **Programme télé du 14 mars 1954** | Comptoirs des cinémas | Louisville (Jackson St ; Ponderosa St, 8e étage), March Ridge (Folger St), près de Crossroads Mall au sud de Valley Station | ≈ 2,4 % (1er comptoir de la salle), ≈ 0,4 % (les suivants) |
| | Comptoirs des snacks de cinéma | Louisville (2), March Ridge, Rosewood (ciné-parc), près de Crossroads Mall | ≈ 2,4 % par comptoir |
| | Magasins de BD : vitrines, présentoirs à revues, réserve | Muldraugh (Perrine St), West Point (6th St), Louisville (Fresno St, 7e étage), au sud-ouest d'Irvington | vitrine ≈ 1,2 % ; présentoir ≈ 1 % (1er), 0,7 % (2e), 0,5 % (3e) ; réserve 0 à 0,7 % |
| | Vieilles affaires : 1re vitrine des prêteurs sur gages ; greniers, placards, salons, couloirs, garages | prêteurs : Louisville (4), Rosewood (2), Brandenburg, Muldraugh ; maisons : partout | prêteur ≈ 0,6 % ; maisons 0,01 à 0,03 % |
| **Reçu de prêteur sur gages (1984)** | Casier à armes du bureau du prêteur de Louisville (là où peut dormir le pistolet à rayons) | Louisville, Scholars Lane | ≈ 4,7 % |
| | Étagères des prêteurs sur gages | Louisville (4), Rosewood (2), Brandenburg, Muldraugh | ≈ 0,2 % par étagère |
| **Carnet de bord miniature** | Caisse K-7 du site du crash | le site | toujours 1 |
| | Bureaux et autres meubles des laboratoires | les 13 laboratoires du pistolet | ≈ 0,08 % par meuble |
| **Badge « Bonjour, je m'appelle »** | Caisse K-7 du site du crash, seulement | le site | toujours 1 |

En moyenne, un monde contient au moins 4 rapports du secteur 7 (estimation : nombre de meubles relevés sur la carte × chance par meuble), surtout à Knox Boundary Camp. La salle de contrôle au sud-ouest de Rosewood n'a pas de comptoir : aucun papier n'y sort.

**Option « Objets de l'histoire dans le butin »** (0 à 5, 1 par défaut) : elle multiplie la fréquence des cinq papiers du butin. À 2, le rapport monte à ≈ 7 % par comptoir, 2,4 % par casier de tente et 1,2 % par bureau ; à 5, à ≈ 17 %, 5,9 % et 3 %. À 0, aucun papier dans le butin. Elle ne change pas la caisse K-7. Comme tout butin, elle ne vaut que pour les meubles pas encore ouverts ni générés.

<details><summary>Coordonnées des meubles du rapport et du programme télé</summary>

| Lieu | Coordonnées (x, y, étage) |
|---|---|
| Réserves militaires avec comptoirs | 12527,4346,2 · 12527,4204,2 (Knox Boundary Camp) · 13617,4097,2 · 15649,3943,2 · 1514,5620,2 (Brandenburg) |
| Salles de contrôle avec comptoirs | 12697,4386,0 · 12708,4386,0 (dépôt ferroviaire) · 4832,6277,0 (sud-ouest de Riverside) |
| Cinémas avec comptoirs | 12330,1365,0 · 12762,1606,8 (Louisville) · 10164,12655,0 (March Ridge) · 13629,5854,0 (Crossroads Mall) |
| Snacks de cinéma | 12469,1261,0 · 12760,1609,8 (Louisville) · 10172,12657,0 (March Ridge) · 8440,12182,0 (Rosewood) · 13634,5870,0 (Crossroads Mall) |
| Bureau du prêteur sur gages | 12480,1379,0 (Louisville) |

</details>

## Dans le jeu

### Se servir du pistolet

1. **Charger** : touche « Recharger l'arme », avec des cellules d'énergie dans l'inventaire. Le pistolet prend **8 cellules**, une par une, comme un revolver. Une boîte s'ouvre par double-clic et donne 16 cellules.
2. **Tirer** : on vise et on tire comme avec une arme à feu. Un éclair vert illumine les alentours à chaque tir. À vide, le pistolet grésille. Le pistolet est précis : il rate rarement (précision de base 90, contre 50 pour les pistolets du jeu).
3. **Les zombies** :
   - **un tir qui porte tue le zombie**, quelle que soit sa santé et l'endroit touché : tête, corps, bras ou jambe. C'est l'option « Un tir tue un zombie », activée par défaut ;
   - un zombie tué par le rayon tombe en **squelette**, avec un crépitement et un éclair vert. Son cadavre reste un squelette ;
   - **10 %** (réglable) des zombies tués par le rayon se **désintègrent** : l'éclair et le crépitement durent plus longtemps ;
   - un zombie touché par le rayon puis achevé avec une autre arme laisse un cadavre normal.

   Option « Un tir tue un zombie » désactivée : le pistolet fait ses dégâts normaux (2 à 3 tirs au corps), et chaque tir qui **blesse** un zombie a 10 % de chance de le désintégrer : il tombe d'un coup en squelette. C'est le pistolet d'avant la 0.2.8.
4. **Réparer** : clic droit sur le pistolet abîmé, « Réparer », avec **3 Pièces électroniques** ou un autre pistolet à rayons. Il faut **Électricité 4** (⏳ pas testé en jeu).

Avec l'option du jeu « **Chances d'infliger des dégâts** » (réglée sur « Zombies uniquement » dans les préréglages du jeu), un tir qui rate son jet de précision touche quand même à l'écran mais ne fait aucun dégât. Ce tir-là ne tue pas et ne désintègre jamais : le zombie garde toute sa santé. C'est la règle de toutes les armes à feu du jeu. Avec sa précision de 90, le pistolet à rayons rate rarement ce jet, sauf de loin, en courant, dans le noir ou paniqué.

### Le pistolet de politesse

Le pistolet des visiteurs, saisi par l'armée. Il tire **le même rayon** que le pistolet à rayons : un tir qui porte tue, squelette, désintégration, éclair vert, mêmes options. Ce qui change :

1. **Pas de cellules** : il a **6 charges**. Il arrive plein dans la caisse K-7.
2. **Les charges reviennent seules** : une toutes les **20 minutes de jeu** (option « Recharge du pistolet de politesse (minutes) », 5 à 240), même quand le pistolet est dans un sac, jusqu'à 6. Le jeu fait le compte toutes les 10 minutes de jeu : la première charge revient 10 à 20 minutes après le premier tir. Un pistolet laissé dans un coffre ou au sol ne se recharge pas, mais il rattrape son retard quand on le reprend.
3. **Il ne s'use pas** : son état reste au maximum. Il n'y a rien à réparer.
4. **Rien à charger ni à décharger** : la touche « Recharger l'arme » ne trouve pas de munition, et « Décharger » est refusé (sinon les charges sortiraient en objets).

| | Pistolet à rayons | Pistolet de politesse |
|---|---|---|
| Où | trouvé ou fabriqué | caisse K-7 du site du crash : un par compte en multijoueur, un par monde en solo |
| Un tir qui porte | **tue le zombie** (option) | pareil |
| Dégâts, précision, portée, bruit, enrayage | 0,9 à 1,4 ; 90 ; 16 ; entendu à 50 cases ; jamais | identiques |
| Munitions | 8 cellules d'énergie, chargées une par une | **6 charges** qui reviennent seules (1 toutes les 20 minutes de jeu, option) |
| Usure | 1 chance sur 80 par tir | **aucune** |
| Réparer | 3 Pièces électroniques ou un autre pistolet à rayons | inutile |
| Fabriquer, « Recherche d'artisanat » | oui | non |
| Poids | 1,6 | 1,2 |

### Le pistolet comparé au Pistolet M9 du jeu

| | Pistolet à rayons | Pistolet M9 |
|---|---|---|
| Un tir qui porte | **tue le zombie**, où qu'il touche (option, activée par défaut) | blesse |
| Dégâts | 0,9 à 1,4 : environ 45 % de plus (comptent seulement si l'option est désactivée, ou contre un joueur) | 0,6 à 1,0 |
| Tête / bras ou jambe | ×3 / ×0,05 (règle de toutes les armes à feu ; sans effet sur un zombie avec l'option) | pareil |
| Précision de base | **90** | 50 |
| Portée | 16 | 15 |
| Munitions | 8 cellules, chargées une par une | 15 balles, chargeur |
| Bruit pour les zombies | entendu à 50 cases | 100 cases |
| Enrayage | jamais | rare |
| Usure | 1 chance sur 80 par tir : s'use environ 2,5 fois plus vite | 1 sur 200 |
| Poids | 1,6 | 1,5 |

En pratique : un tir, un zombie mort. Option désactivée : 2 à 3 tirs au corps, souvent un seul à la tête ; dans un bras ou une jambe, un tir ne fait presque rien. Un zombie a au plus 3,8 de santé (option du jeu « Résistance » : « Résistants » 3,5 à 3,8 ; « Normaux » 1,8 à 2,1 ; « Fragiles » 0,5 à 0,8 ; « Aléatoire » 0,5 à 3,8).

### Lire les papiers

Clic droit sur un papier, **« Inspecter »** : à la fin de la lecture, le jeu ouvre sa fenêtre des imprimés, comme pour ses prospectus. La feuille s'affiche ; le bouton carnet montre le texte seul. Les textes existent en français et en anglais.

- Le *Rapport de l'armée : secteur 7* marque le site sur votre carte du monde quand il s'ouvre (voir [Comment le trouver](#le-site-du-crash--secteur-7-)).
- Les autres papiers ne font que raconter. Lus dans l'ordre des dates (1954, 1984, 1993), ils expliquent d'où viennent les pistolets à rayons des magasins de BD, et pourquoi l'armée en avait.
- Lire ne donne ni recette, ni compétence, et ne change pas l'humeur. ⏳ pas testé en jeu.

### Options de partie

Page **Retro Ray Gun** des options de la partie (le jeu affiche aussi le minimum, le maximum et la valeur par défaut).

| Option | Par défaut | Min | Max | Effet |
|---|---|---|---|---|
| Un tir tue un zombie | activée | — | — | Un tir qui porte tue le zombie, quelle que soit sa santé, même dans un bras ou une jambe. Désactivée : dégâts normaux. Vaut pour les deux pistolets. Une partie créée avant la 0.2.8 la reçoit activée (⏳ pas testé en jeu). |
| Chance de désintégration (%) | 10 | 0 | 100 | Avec « Un tir tue un zombie » : part des zombies tués par le rayon qui tombent avec l'effet de désintégration. Sans : chance qu'un tir qui blesse un zombie le désintègre (le tue d'un coup). Vaut pour les deux pistolets. |
| Multiplicateur de dégâts du pistolet à rayons | 1,0 | 0,25 | 3,0 | Multiplie les dégâts des deux pistolets. Un pistolet déjà existant est mis à jour quand on le prend en main. Avec « Un tir tue un zombie », ne change rien contre les zombies. |
| Multiplicateur de butin du pistolet à rayons | 1,0 | 0 | 5,0 | Multiplie la fréquence du pistolet, des cellules, de la boîte et de la revue. 0 = jamais (⏳ pas testé en jeu). Ne touche ni le site ni les papiers. |
| Site du crash (secteur 7) | activée | — | — | Un site par monde (voir [Le site du crash](#le-site-du-crash--secteur-7-)). Désactivée avant la construction : pas de site ; lire le rapport fait dire au personnage « Les coordonnées de ce rapport ne mènent nulle part. ». Désactivée après : le site reste et marche comme avant (la caisse K-7 donne le pistolet de politesse, le rapport marque la carte). |
| Zombies du site du crash | 18 | 0 | 60 | Zombies en tenue créés autour du site, une seule fois, quand il est construit. Changer l'option ensuite ne change rien à un site déjà construit. |
| Recharge du pistolet de politesse (minutes) | 20 | 5 | 240 | Minutes de jeu pour qu'une charge revienne (6 au plus). Le jeu fait le compte toutes les 10 minutes de jeu : sous 10, plusieurs charges reviennent d'un coup. |
| Objets de l'histoire dans le butin | 1,0 | 0 | 5,0 | Multiplie la fréquence des cinq papiers du butin (programme télé, reçu, note, rapport, carnet). 0 = jamais. Ne change pas la caisse K-7. Vaut pour les meubles pas encore générés. |

## Comment ça marche

En une phrase : le mod écoute chaque coup du pistolet, descend la santé du zombie touché à presque rien juste avant que le jeu retire les dégâts (le jeu le tue alors lui-même), rend sa santé au zombie si le jeu a ignoré le tir, et change le zombie en squelette au moment de sa mort.

- **Munition déclarée avant les scripts.** `media/registries.lua` enregistre `retroraygun:energy_cell` avec `AmmoType.register`, comme le demande la B42 depuis la 42.13 (vérifié : `ModRegistries.init`, 42.22.2).
- **Squelette à la mort, jamais vivant.** Chaque coup du pistolet marque le zombie. À `OnZombieDead`, le mod libère la cible de visée (`releaseBallisticsTarget`) et appelle `setSkeleton(true)` ; le cadavre, créé ensuite, copie et sauvegarde cet état (vérifié : `IsoZombie.onKilled`, `IsoDeadBody`, 42.22.2). Pas de squelette vivant : quand on vise, le moteur suit 35 os par zombie alors que le modèle squelette en a 45, et viser un squelette vivant faisait planter le jeu (❌ en 0.1.0, corrigé en 0.2.0 ; vérifié : `libPZBullet`, `MaleBody.x`, `Male_Skeleton.x`).
- **Un tir tue un zombie** (option, depuis la 0.2.8).
  1. Monter les dégâts ne suffirait pas. Un zombie a jusqu'à 3,8 de santé (vérifié : `IsoZombie.resetForReuse`, 42.22.2). Le jeu multiplie les dégâts d'une arme à feu par 0,05 dans un bras ou une jambe (`CombatManager.applyRangeHitLocationDamage`, `CombatConfigKey`), puis les réduit encore, jusqu'à environ ×0,2 (`IsoGameCharacter.processHitDamage`, `CombatManager.applyGlobalDamageReductionMultipliers`). Un tir de 1,4 dans une jambe retire donc à peine 0,014.
  2. `OnWeaponHitCharacter` arrive avant que le jeu retire les dégâts (vérifié : `IsoGameCharacter.Hit`, puis `processHitDamage` et `hitConsequences`). Le mod y note la santé du zombie et la met à 0,0001 (`setHealth`). Le jeu retire ensuite ses dégâts, même minuscules, de la santé, la ramène à 0 et tue le zombie lui-même : il le compte dans les zombies tués du tireur, déclenche `OnZombieDead` (donc le squelette), et en multijoueur c'est le serveur qui tue (vérifié : `IsoGameCharacter.applyDamage`, `IsoGameCharacter.hitConsequences`). Le jeu ne lit pas la santé du zombie entre l'événement et ce calcul. Le mod n'appelle jamais `Kill` lui-même : pas de double mort.
  3. À l'image suivante (`OnTick`), si le zombie est encore vivant avec la santé laissée par le mod, le jeu a ignoré le tir (option « Chances d'infliger des dégâts », zombie invulnérable : vérifié : `CombatManager.getHitData`, `CombatManager.applyDamage`). Le mod lui rend la santé notée. La santé est un nombre à virgule du jeu (float) : 0,0001 revient en Lua comme 0,0000999…, d'où une petite marge dans la comparaison.
  4. Deux tirs avant l'image suivante : la santé notée reste celle d'avant le premier.
  5. Désintégration : le même tirage qu'avant, mais il ne fait plus que choisir l'effet visuel de la mort (éclair et crépitement plus longs). Il est refait à chaque tir. Un tir ignoré efface son résultat, là où le jeu décide de la mort (solo, serveur).
  6. Banc d'essai : `dev/test_effect.lua` (santé 0,5 à 3,8, bras ou jambe, corps, tête, dégâts minuscules, tirs ignorés, deux tirs, autre arme, côté joueur et côté serveur du multijoueur, option désactivée). ⏳ pas encore testé en jeu.
- **Les deux pistolets à rayons** (0.3.0). Tout ce qui précède vaut pour le pistolet de politesse : le mod reconnaît les deux armes par `RetroRayGun.isRayWeapon` (`RRG_Effect.lua:25-33`), utilisé pour les coups (`RRG_Effect.lua:130`), la précision et les dégâts (`RRG_Effect.lua:277-308`) et l'éclair du tir (`RRG_ClientFX.lua:50`). Le banc `dev/test_site.lua` vérifie que ses réglages de tir sont ceux du pistolet à rayons.
- **Précision.** La précision de départ du pistolet est 90 (script `HitChance`), sous le plafond du jeu de 95 ; s'y ajoutent la compétence Visée (+4 par niveau) et les malus de distance, de mouvement, de lumière et de panique (vérifié : `CombatManager.calculateHitChanceData`, `CombatConfigKey.MAXIMUM_START_TO_HIT_CHANCE`). Un pistolet sauvegardé garde sa propre précision (vérifié : `HandWeapon.save`, `HandWeapon.load`) : ceux d'avant la 0.2.8 ont encore 50, et le mod les passe à 90 quand on les prend en main (`OnEquipPrimary`).
- **Désintégration, option « Un tir tue un zombie » désactivée** (comme avant la 0.2.8).
  1. `OnWeaponHitCharacter` arrive avant que le jeu retire les dégâts (vérifié : `IsoGameCharacter.Hit`, 42.22.2). Le mod y fait le tirage et note la santé du zombie.
  2. À l'image suivante (`OnTick`) : si la santé a baissé, le tir a porté, et le mod appelle `zombie:Kill(arme, tireur)` puis ajoute le zombie au compteur du tireur (`Kill` ne le fait pas, vérifié : `IsoGameCharacter.Kill`). Si la santé n'a pas bougé, le jeu a ignoré le tir (vérifié : `CombatManager.getHitData`) : rien ne se passe.
  3. Seul le côté qui contrôle le zombie le tue : `zombie:isLocal()`, toujours vrai en solo. `isRemoteZombie()` ne convient pas : il vaut vrai en solo, faute de propriétaire réseau (❌ en 0.2.4, corrigé en 0.2.5 ; vérifié : `NetworkZombieComponent.isRemote`, `NetworkComponent.isLocal`).
  4. Le Lua du jeu (Kahlua) n'a pas `next()` : le mod compte lui-même les zombies en attente (❌ en 0.2.2, corrigé en 0.2.3).
- **Éclairs verts.** Une lumière `IsoLightSource` ajoutée avec `getCell():addLamppost()` puis retirée après 140 ms (tir), 220 ms (mort) ou 380 ms (désintégration). Le pistolet n'a pas de flamme de tir (pas de `MuzzleFlashModelKey`), mais le jeu ajoute toujours sa propre lumière de tir : l'éclair vert s'y ajoute (vérifié : `EffectsManager.startMuzzleFlash`).
- **Multiplicateur de dégâts.** Au démarrage, le mod change les dégâts du script des deux armes (`DoParam`). Un pistolet déjà sauvegardé garde ses propres dégâts (vérifié : `HandWeapon.save`) : le mod les met à jour quand on le prend en main (`OnEquipPrimary`). ✅ testé en 0.2.6 (pistolet à rayons). Avec « Un tir tue un zombie », il ne compte plus contre les zombies.
- **Butin.** Les objets sont ajoutés aux listes `ProceduralDistributions` à `OnPreDistributionMerge`. Quand les options de la sauvegarde sont connues (`OnInitGlobalModData`), le mod remet ses lignes avec le bon multiplicateur et relance `ItemPickerJava.Parse()` (vérifié : ordre de `IsoWorld.init`).
  - Une liste ne sert que si une pièce de la carte la tire (`Distributions.lua`). `LaboratoryLockers`, utilisée jusqu'en 0.2.6, n'est tirée par aucune pièce en 42.22.2 : les laboratoires ne donnaient rien. Depuis la 0.2.7, le mod utilise `TestingLab`, la liste des pièces `laboratory` (❌ en 0.2.6, corrigé en 0.2.7 ; vérifié : `Distributions.lua`, jar, `pz_where.py`).
  - La revue était dans `BookstoreMisc`, qui passe après onze listes obligatoires des librairies : 0 % sur les trois premières étagères. Depuis la 0.2.7, elle est sur l'étagère de science-fiction (`BookstoreFantasySciFi`, une par pièce de librairie), avec le poids des magasins de BD (2).
  - Un pistolet trouvé hors réserve d'armes (laboratoire, comptoir de BD) est chargé ou accompagné de munitions 9 fois sur 10 au plus ; en réserve d'armes (`gunStorage`), il est vide (vérifié : `ItemPickerJava.doRollItemInternal`).
  - Depuis la 0.3.0, chaque option ne retire que ses propres lignes avant de les remettre : `RRG_Loot.lua:72-83` ne touche que le pistolet, les cellules, la boîte et la revue ; `RRG_LoreLoot.lua:98-109`, que les papiers. Sans cela, changer le multiplicateur du pistolet aurait effacé les papiers des listes.
- **Revue.** Comme les revues du jeu, elle appelle `ItemCodeOnCreate.onCreateRecipeMagazine` à sa création, qui note son titre (`literatureTitle`). Une fois lue, le menu propose « Relire » (« Lu(e) récemment »), et la relire ne réduit plus l'ennui ni le stress. Une revue créée avant la 0.2.7 n'a pas ce titre. La coche sur l'icône, elle, vient des recettes déjà connues (vérifié : `ISReadABook.lua`, `IsoGameCharacter.ReadLiterature`, `ISInventoryPane.lua` ; ⏳ pas testé en jeu).
- **Recettes.** Pour une entrée qui se vide (pile, batterie), le nombre compte des utilisations : `71 [Base.Battery]` = la moitié d'une pile (`UseDelta 0.007`), `2000` = 2 % d'une batterie de voiture (`UseDelta 0.00001`). Les 2 piles de l'assemblage portent `ItemCount` : ce sont des piles entières (vérifié : `InputScript.isUsesPartialItem`). Le double-clic sur la boîte demande le nom complet de la recette, `RetroRayGun.RRG_OpenEnergyCellBox` (❌ en 0.1.0, corrigé en 0.2.0).
- **Sons.** Tous synthétisés par `make_assets.py`, sans enregistrement. Les sons de rechargement n'ont aucune note de musique (refaits en 0.2.6). Plusieurs `clip` dans un son = une variante au hasard. Le pistolet de politesse reprend les sons du pistolet à rayons, sans ceux du chargement.

### Le site du crash (0.3.0)

En une phrase : au début du monde, le serveur (ou le jeu, en solo) tire un endroit parmi neuf et le garde ; quand toute la zone est chargée, il y pose une fois pour toutes des tuiles et des objets du jeu, crée les zombies, remplit les caisses, puis met un pistolet de politesse dans la caisse K-7 pour chaque nouveau joueur qui s'en approche.

1. **L'endroit.** Les neuf endroits sont dans `RRG_Site.lua:37-47`. À `OnInitGlobalModData`, `S.choose` (`RRG_SiteServer.lua:79-89`) en tire un avec `ZombRand` et le note dans le ModData global `RetroRayGun_Site`. En multijoueur, seule la copie du serveur est sauvegardée (règle du skill `pz-mod-docs`, `references/multijoueur.md` § 3). Les endroits ont été vérifiés case par case dans les fichiers de carte du jeu 42.22.2 avec `dev/find_sites.py --mod` : 29 × 29 cases en plein air, sol naturel (herbe, terre), sans eau, route, pièce, mur, clôture ni meuble, rien aux étages ; aucun bâtiment à moins de 70 cases ; ville la plus proche de 947 cases (n° 9) à 1 876 cases (n° 5) ; zone de forêt (`Forest`, `DeepForest`) ou de champ (`FarmLand`) au centre ; route à 50 à 103 cases.
2. **Quand construire.** Chaque minute de jeu (`EveryOneMinute`), `S.tryBuild` (`RRG_SiteServer.lua:534-549`) regarde si les 29 × 29 cases du site existent sur cette machine (`S.areaLoaded`, `:493-503`, une case sur 7). Sur un serveur, `IsoCell.getGridSquare` lit la carte chargée autour des joueurs (`ServerMap.getGridSquare`) ; en solo, celle autour du personnage (vérifié : `IsoCell.getGridSquare`, jar 42.22.2). Le drapeau « construit » est posé **avant** la construction : une erreur au milieu ne la relance jamais (`:543-546`). Couper l'option « Site du crash (secteur 7) » n'empêche que cette étape (`:534`).
3. **Arrêt brutal.** Chaque objet posé porte la marque `RRG_site` dans ses données, enregistrées avec la carte (`RRG_SiteServer.lua:209`). Si le jeu ou le serveur s'arrête après avoir enregistré la carte mais avant le ModData global, ce dernier dit encore « pas construit » : `S.findBuilt` (`:509-532`) trouve alors la scène dans les 23 × 23 cases du centre, retrouve la caisse K-7 (marque `RRG_K7`), et `S.tryBuild` note le site comme construit sans rien poser ni ajouter de zombies (`:539-543`). Banc : `dev/test_site.lua`, cas 13 et 14.
4. **Faire place nette.** Dans un disque de 11 cases et sur chaque case utilisée, le mod enlève les arbres et la végétation sauvage (`vegetation_foliage`, `vegetation_groundcover`, `vegetation_trees`, `jumbo_tree`, `e_`, `f_bushes`, `d_plants`, `d_generic`, `boulders`, `crafting_ore` : `REMOVE`, `RRG_SiteServer.lua:124-163`) avec `transmitRemoveItemFromSquare`, qui prévient les joueurs. Tout le reste bloque la case : constructions et objets d'un joueur, cultures (`vegetation_farming_*`), jardin, plantes en pot, séchoirs, foin, haies. Rien n'est posé dessus.
5. **Poser la scène.** Chaque tuile est un `IsoObject.new(case, tuile)` ajouté par `AddTileObject` puis envoyé aux joueurs par `transmitCompleteItemToClients` (`RRG_SiteServer.lua:205-215`), comme le feu de camp du jeu (vérifié : `media/lua/server/Map/MapObjects/MOCampfire.lua:55-61`). Toutes les tuiles existent dans le jeu 42.22.2 (vérifié : `media/tile_definitions`, `dev/pz_tiles.py`). Les objets au sol passent par `AddWorldInventoryItem`, qui les envoie aux joueurs sur un serveur (vérifié : `IsoGridSquare.AddWorldInventoryItem`, jar 42.22.2) ; le drap passe par `addItemToObjectSurface`.
6. **Conteneurs.** Chaque tuile qui a des conteneurs (caisses, tentes, et les abris en bâche, dont les tuiles `camping_03_*` ont un conteneur « shelter ») les reçoit par `createContainersFromSpriteProperties`, puis `setExplored(true)` pour que le jeu n'y mette pas de butin au hasard (`containers`, `RRG_SiteServer.lua:191-201` ; appelé pour toute tuile posée sans contenu, `:210`), comme le jeu quand on pose un meuble (vérifié : `media/lua/shared/Moveables/ISMoveableSpriteProps.lua:2486-2488`). Les objets sont mis dans les caisses **avant** l'envoi aux joueurs. La caisse K-7 a son propre type de conteneur, `RRG_K7` : son titre « Pièce à conviction K-7 » vient de `IG_UI.json`, son icône est celle des caisses militaires (`RRG_SiteClient.lua:26-28` ; vérifié : `media/lua/shared/Definitions/ContainerButtonIcons.lua:75`).
7. **La caisse K-7** essaie, dans l'ordre, la case (4, 3) puis 7 autres cases voisines (`S.K7_SPOTS`, `RRG_SiteServer.lua:370-392`) ; si aucune n'est libre, le journal écrit `ERROR: no free square for the K-7 crate` (`:393`) et ce monde n'a pas de pistolet de politesse. Banc : cas 15.
8. **Zombies.** `addZombiesInOutfit(x, y, z, 1, tenue, chance de femme)` (`RRG_SiteServer.lua:451-465`), sur une case libre en plein air à plus de 3 cases du centre. Cette fonction crée de vrais zombies là où elle tourne : le fichier ne tourne que sur le serveur ou en solo. La tenue est tirée par `outfitFor` (`:441-449`) avec `ZombRand(100)` : 60 % soldats, 25 % combinaisons de protection, 8 % scientifiques, 7 % médecins.
9. **Le pistolet de politesse.** Chaque minute, `S.checkK7` (`RRG_SiteServer.lua:619-628`) regarde les joueurs à 3 cases ou moins de la caisse, au même étage. `S.giveCourtesy` (`:592-617`) note qui en a reçu un dans le ModData global : `user:<nom de compte>` sur un serveur, `world` en solo (`:553-556`). Avant d'en donner un, il vérifie que le joueur ne porte pas déjà le sien et que la caisse ne contient pas le sien (`alreadyHasOne` et `ownedBy`, `:573-588` ; le nom du compte est noté dans le pistolet, `RRG_owner`, `:606` ; le pistolet d'un autre ne compte pas) : dans ces deux cas, le compte est noté servi sans rien ajouter. Le pistolet est mis plein dans la caisse et envoyé aux joueurs par `sendAddItemToContainer`, qui ne fait rien en solo (vérifié : `LuaManager$GlobalObject.sendAddItemToContainer`, jar 42.22.2).
10. Le journal (`console.txt`) note chaque étape : `[RetroRayGun] site: chosen spot …`, `site: built at x,y: … objects, … items, … zombies, … squares skipped`, `site: scene already in the world …`, `site: courtesy pistol for …`, `site: courtesy pistol already there for …`, `site: siteReveal refused (no report) for …`.

### Le pistolet de politesse (0.3.0)

1. **Sa propre munition.** `registries.lua:10` déclare `retroraygun:courtesy_charge` (objet `RetroRayGun.CourtesyCharge`) : les cellules d'énergie n'y entrent jamais. Script : `RRG_Items.txt:167-235` (`MaxAmmo = 6`, `ConditionLowerChanceOneIn = 1000000`) ; modèle « Goutte » : `RRG_Models.txt:72-94`, mêmes points d'attache que le pistolet à rayons.
2. **Le tir retire une charge** comme pour toute arme à feu du jeu : `ISReloadWeaponAction.onShoot` ne la retire que là où `isClient()` est faux (serveur ou solo), puis envoie l'arme au joueur avec `syncHandWeaponFields` (vérifié : `media/lua/shared/TimedActions/ISReloadWeaponAction.lua:514-516, 527` ; `LuaManager$GlobalObject.syncHandWeaponFields` n'envoie que sur un serveur).
3. **La recharge.** Toutes les 10 minutes de jeu (`EveryTenMinutes`), `S.serviceCourtesy` (`RRG_SiteServer.lua:632-658`) passe sur chaque pistolet de politesse de l'inventaire de chaque joueur, sacs compris (`getAllTypeRecurse`). `RetroRayGun.Courtesy.recharge` (`RRG_Courtesy.lua:67-94`) compte le temps depuis la dernière charge rendue, gardé dans le ModData du pistolet (`RRG_chargeT`, en heures de monde : `getWorldAgeHours`), et ajoute les charges dues, 6 au plus. Une charge sortie par erreur en objet est remise dans un pistolet et retirée de l'inventaire (`RRG_SiteServer.lua:635-652`).
4. **Pas d'usure.** Le jeu tire 1 chance sur `ConditionLowerChanceOneIn` de perdre de l'état à chaque tir (vérifié : `InventoryItem.damageCheck`) : ici 1 sur 1 000 000. En plus, `RetroRayGun.Courtesy.repair` (`RRG_Courtesy.lua:97-104`) remet l'état au maximum toutes les 10 minutes, envoyé par `syncItemFields`.
5. **Décharger refusé.** Le mod enveloppe `isValid` des actions du jeu `ISUnloadBulletsFromFirearm` (« Décharger ») et `ISRackFirearm` : elles sont refusées pour le pistolet de politesse seulement (`RRG_Courtesy.lua:110-122`). Les autres armes passent par la fonction du jeu.

### Les papiers et la marque sur la carte (0.3.0)

1. **Le texte.** Les six objets (`RRG_Lore.txt`) ont `OnCreate = RetroRayGun.Lore.onCreate` (`RRG_Lore.lua:68-75`), qui leur pose la donnée `printMedia` (`id`, `title`, `info`, `text`), comme `RecipeCodeHelper.setPrintMediaInfo` pour les prospectus du jeu (vérifié : jar 42.22.2), et `literatureTitle`. Un objet créé sans `OnCreate` la reçoit au début de la lecture (`RRG_Lore.lua:79-88`, `RRG_LoreClient.lua:36-42`).
2. **« Inspecter ».** Un objet qui a `printMedia` reçoit le menu « Inspecter » (vérifié : `media/lua/client/ISUI/ISInventoryPaneContextMenu.lua:536-537, 1007-1017`). À la fin de la lecture, `ISReadABook:perform` appelle `displayPrintMedia`, chez le joueur qui lit (vérifié : `media/lua/shared/TimedActions/ISReadABook.lua:209-211, 252-264`).
3. **La feuille.** La mise en page (`Print_Media.json`) a un repère `{texte}`. Pour les papiers du mod seulement, `RRG_LoreClient.lua:44-62` remplace `getText` le temps de l'appel, pour y mettre le texte de `Print_Text.json`, puis le remet tel quel, même en cas d'erreur. Les imprimés du jeu et des autres mods ne passent pas par là.
4. **La marque.** Après l'affichage du rapport, `Lore.revealSite` (`RRG_Lore.lua:109-118`) appelle `RetroRayGun.Site.revealOnMap` (`RRG_Site.lua:93-117`) :
   - en solo, le jeu lit l'endroit et marque la carte tout de suite ;
   - en multijoueur, le joueur ne connaît pas l'endroit : il le demande au serveur (`sendClientCommand`, commande `siteReveal`). Le serveur ne répond que si le joueur a un `RetroRayGun.Sector7Report` dans son inventaire, sacs compris (`RRG_SiteServer.lua:676-688`), et ne répond qu'à lui (`sendServerCommand(joueur, …)`, `S.sendReveal`, `:105-114`) ; la réponse marque sa carte (`RRG_SiteClient.lua:111-121`) ;
   - le site reste marqué si l'option « Site du crash (secteur 7) » est coupée après la construction (`S.info`, `RRG_SiteServer.lua:93-101`). Sans site (option coupée avant), le serveur répond `siteNone`, ou le jeu en solo le voit tout seul, et le personnage dit « Les coordonnées de ce rapport ne mènent nulle part. » (`IGUI_RRG_SiteNone` ; `RRG_Site.lua:111-114`, `RRG_SiteClient.lua:107-115`).
5. **Le dessin.** `RetroRayGun.Site.markMap` (`RRG_SiteClient.lua:65-90`) ajoute un symbole `Exclamation` vert et la note « Secteur 7 » aux symboles de la carte du monde du joueur (`WorldMapSymbolsV2.addTexture`, `addUntranslatedText`, `:71-78`), s'il n'y a pas déjà un symbole à moins de 3 cases. La note est posée comme une clé de traduction (`IGUI_RRG_MapNote`), traduite quand la carte est dessinée, dans la langue de chaque joueur : dans le jeu, un texte « untranslated » passe par `Translator.getText` à l'affichage, un texte « translated » est montré tel quel, et un personnage illettré voit des points d'interrogation (vérifié : `WorldMapTextSymbol.getTranslatedText`, jar 42.22.2). Avec `addTranslatedText`, la carte aurait montré la clé brute. Ces symboles sont ceux de `MapItem.getSingleton()`, la carte du monde ouverte par la touche M (vérifié : `media/lua/client/ISUI/Maps/ISWorldMap.lua:269`), que le jeu sauvegarde (`MapItem.SaveWorldMap`, ⏳ sauvegarde de la marque pas vérifiée en jeu). Si la carte n'a jamais été ouverte, le mod passe par une carte cachée, jamais affichée (`RRG_SiteClient.lua:33-49`). Le symbole `Exclamation` est un symbole du jeu (vérifié : `media/lua/shared/Definitions/MapSymbolDefinitions.lua:21`).
6. **Sans carte du monde.** `ISWorldMap.IsAllowed()` lit l'option du jeu `Map.AllowWorldMap` (vérifié : `ISWorldMap.lua:1491-1494`) ; si elle est coupée, le personnage dit la description de l'endroit (`IGUI_RRG_SiteDesc_*`, `IG_UI.json`).
7. **Le butin des papiers.** Les listes et les poids sont dans `RRG_LoreLoot.lua:27-58`. Ils sont ajoutés à `OnPreDistributionMerge`, puis remis avec l'option « Objets de l'histoire dans le butin » de la sauvegarde à `OnInitGlobalModData`, et le serveur relit les listes (`ItemPickerJava.Parse`, `RRG_LoreLoot.lua:114-133`). Toutes les listes sont tirées par des pièces de la carte (vérifié : `pz_where.py`, `loot_chance.py`, `dev/test_lore.lua`). Les rayons « cinéma » des librairies ne sont pas utilisés : d'autres listes passent avant, ils ne sortiraient jamais.
8. **Conseils de l'écran de chargement.** Le jeu prend toutes les clés de traduction qui commencent par `UI_quick_tip` (et `UI_quick_tip_joke` pour les blagues) : les trois du mod (`UI.json`) s'y ajoutent (vérifié : `GameLoadingState.loadQuickTipList`, jar 42.22.2).

## Compatibilité

- **Multijoueur** : prévu, jamais testé : voir [Multijoueur](#multijoueur). Serveur : `Mods=RetroRayGun` dans le `.ini`.
- **Partie d'avant la 0.2.8** : elle reçoit l'option « Un tir tue un zombie » activée (le jeu donne leur valeur par défaut aux options absentes de la sauvegarde, ⏳ pas testé), et ses pistolets passent à la précision 90 quand on les prend en main.
- **Partie d'avant la 0.3.0** : les nouvelles options prennent leur valeur par défaut, l'endroit du site est tiré au premier chargement, et le site est construit quand un joueur s'en approche, sur ce qu'il y a à cet endroit (les constructions de joueurs restent). Les papiers n'apparaissent que dans les meubles pas encore générés. ⏳ pas testé.
- **Partie existante** : le mod peut être ajouté en cours de partie. Les recettes sont disponibles tout de suite ; le butin n'apparaît que dans les conteneurs pas encore générés (⏳ pas testé).
- **Retirer le mod** : les objets du mod disparaissent de la partie ; les cadavres squelettes restent des squelettes, car c'est un état du jeu de base (⏳ pas testé). Le site, fait de tuiles du jeu, reste probablement en place (sans les objets du mod), et la marque sur la carte aussi (⏳ pas testé). Faire une copie de la sauvegarde avant.
- **Ce que le mod change dans le jeu de base** : aucun fichier du jeu n'est remplacé. Le mod ajoute des lignes aux listes de butin et écoute des événements. Depuis la 0.3.0, il enveloppe aussi quatre fonctions du jeu, sans changer leur effet pour le reste du jeu : `ISUnloadBulletsFromFirearm.isValid` et `ISRackFirearm.isValid` (refus pour le pistolet de politesse seulement), `ISReadABook.start` et `ISReadABook.displayPrintMedia` (pour ses propres papiers seulement). Il ajoute aussi l'icône de sa caisse à `ContainerButtonIcons`. Ses fichiers de traduction portent les mêmes noms que ceux du jeu, mais le jeu les fusionne : le journal les signale comme « overrides » sans conséquence (vérifié : `Translator.loadFiles` → `tryFillMapFromMods`, 42.22.2).
- **Autres mods** : testé en même temps que le mod Plasma Saber, sans conflit (jusqu'à la 0.2.8). Un mod qui remplace lui aussi `ISReadABook.displayPrintMedia` ou les actions « Décharger » marche avec celui-ci s'il appelle la fonction d'origine (⏳). Tous les noms sont préfixés (`RetroRayGun.`, `RRG_`, `retroraygun:`).

## Multijoueur

**État : jamais testé à plusieurs** (⏳, version 0.3.0). Le mod est écrit pour marcher sur un serveur dédié comme dans une partie hébergée, mais rien n'a encore été vérifié en jeu à plusieurs. Le banc `dev/test_site.lua` sépare le serveur et deux joueurs, et vérifie hors jeu ce qui est décrit ici. Les risques connus sont listés plus bas.

Pour les joueurs, rien ne change : tout le monde doit avoir le mod, à la même version (`modversion` dans `mod.info`). Chacun a son pistolet de politesse et sa propre marque sur la carte.

| Quoi | Qui l'exécute | Ce qui se passe à plusieurs |
|---|---|---|
| Un tir tue un zombie (santé à 0,0001 au coup, rendue si le tir est ignoré) | le serveur et chaque joueur (`shared/`) : l'événement de coup arrive chez le tireur, sur le serveur et chez les joueurs proches | le serveur applique les dégâts et tue le zombie (`die()`), puis envoie sa mort aux joueurs. Chez un joueur, le jeu ignore les dégâts d'un zombie qu'il ne contrôle pas : le mod lui rend sa santé à l'image suivante, et la mort du serveur le tue quand même (vérifié : `IsoGameCharacter.hitConsequences`, `IsoZombie.hitConsequences`, `DeadCharacterPacket.processClient`, `IsoGameCharacter.dieNetwork`). ⏳ |
| Squelette à la mort | le serveur et chaque joueur (`OnZombieDead`) | le serveur pose l'état squelette, qui fait partie des variables du zombie envoyées aux joueurs (vérifié : `NetworkZombieVariables`). ⏳ |
| Tirage de la désintégration | le serveur et chaque joueur | même résultat partout : il est calculé à partir du numéro réseau du zombie et des dégâts du coup, pas au hasard |
| Éclair vert et crépitement de la mort, éclair du tir | chaque joueur (`client/`), pour lui | lumières locales (`IsoLightSource`). ⚠️ Le son de la mort est joué par chaque joueur proche avec `getEmitter():playSound` (`RRG_ClientFX.lua:57`), que le jeu relaie aux voisins : chacun l'entendrait une fois par joueur proche (voir Limites connues) ⏳ |
| Désintégration, option « Un tir tue un zombie » **désactivée** | le côté qui contrôle le zombie (`isLocal()`) | ⚠️ risque : voir plus bas |
| Butin (pistolet, cellules, revue, papiers) | le serveur (`server/`) | les meubles se remplissent sur le serveur ; le texte d'un papier lui est posé à sa création, sur le serveur, et suit l'objet ⏳ |
| Multiplicateur de dégâts, précision des anciens pistolets | à la prise en main (`OnEquipPrimary`) | ⏳ le serveur calcule les dégâts depuis la 42.22 : un pistolet sauvegardé pourrait y garder ses anciennes valeurs |
| Tirer l'endroit du site, une fois par monde | le serveur seul (`RRG_SiteServer.lua` s'arrête chez les joueurs : `if isClient() then return end`, ligne 30) | gardé dans le ModData global du serveur, le seul sauvegardé |
| Construire le site | le serveur, quand toute la zone est chargée chez lui (donc quand un joueur est proche) | tuiles envoyées par `transmitCompleteItemToClients`, végétation retirée par `transmitRemoveItemFromSquare`, objets au sol par `AddWorldInventoryItem`. Après un arrêt brutal du serveur, la scène déjà enregistrée est reconnue (`S.findBuilt`) : rien n'est reposé, aucun zombie ajouté ⏳ |
| Zombies en tenue du site | le serveur | vrais zombies du serveur, envoyés aux joueurs par le jeu ⏳ |
| Pistolet de politesse dans la caisse K-7 | le serveur, **un par compte** (nom d'utilisateur) | mis dans la caisse et envoyé par `sendAddItemToContainer`, avec le nom du compte noté dans le pistolet ; la liste des comptes servis est sauvegardée : un redémarrage du serveur n'en redonne pas, même après un arrêt brutal (le joueur en porte déjà un, ou la caisse en contient un à son nom). ⚠️ La caisse est commune : voir les risques plus bas ⏳ |
| Charges et état du pistolet de politesse | le serveur | le jeu ne retire la charge d'un tir que sur le serveur ; recharge et état envoyés au joueur par `syncHandWeaponFields` et `syncItemFields` ⏳ |
| « Décharger » le pistolet de politesse | refusé chez le joueur et, si le serveur vérifie l'action, sur le serveur (`isValid`) | ⏳ |
| Lire un papier, afficher la feuille | le joueur qui lit (`client/`) | rien n'est envoyé |
| Marque « Secteur 7 » sur la carte | le joueur qui lit le rapport : il demande l'endroit au serveur, qui ne répond qu'à lui, et seulement s'il a le rapport du secteur 7 dans son inventaire | **chacun pour soi** : la marque est sur la carte de ce joueur seulement ; un autre joueur doit lire un rapport lui aussi. La note « Secteur 7 » s'affiche dans la langue de chaque joueur ⏳ |

**Pour l'administrateur du serveur** :
- `Mods=RetroRayGun` dans `Zomboid/Server/<nom du serveur>.ini` (et `WorkshopItems=` une fois le mod publié) ;
- les options de partie sont dans `Zomboid/Server/<nom du serveur>_SandboxVars.lua`, table `RetroRayGun` (`OneHitKill = true`, `DisintegrateChance = 10`, `DamageMultiplier = 1.0`, `LootMultiplier = 1.0`, `SiteEnabled = true`, `SiteZombies = 18`, `CourtesyRechargeMinutes = 20`, `LoreLoot = 1.0`), ou dans les options de partie à la création du serveur ;
- un joueur qui a perdu son pistolet de politesse (ou à qui un autre l'a pris) n'en reçoit pas d'autre dans la caisse : le compte est noté. Un administrateur peut lui en donner un avec la liste des objets du jeu (`RetroRayGun.CourtesyRayGun`) (⏳ pas vérifié) ;
- couper l'option « Site du crash (secteur 7) » en cours de partie n'enlève pas un site déjà construit : il continue de marcher (caisse, marque sur la carte) ;
- anti-triche : rien à régler (le mod ne déplace pas les joueurs et ne change pas leur vitesse).

**Risques connus** (lus dans le code du jeu, ⏳ à vérifier à plusieurs) :
- option « Un tir tue un zombie » **désactivée** : la désintégration appelle `Kill` du côté qui contrôle le zombie. Sur le serveur, `isLocal()` vaut aussi vrai pour un zombie contrôlé par un joueur (`NetworkZombieManager.moveZombie`) : le serveur et le joueur pourraient tous deux appeler `Kill`, et compter le zombie deux fois. Or le jeu ne tue jamais un zombie côté joueur en multijoueur (`die()` sur le serveur, vérifié : `IsoGameCharacter.hitConsequences`). Piste : ne désintégrer que sur le serveur. Avec l'option activée (par défaut), ce chemin ne sert plus ;
- un joueur qui contrôle le zombie retire lui aussi les dégâts de sa copie (sans la tuer). Si le serveur ignorait ce tir alors que ce joueur l'applique, sa copie resterait à 0 de santé, vivante, jusqu'à ce que le serveur la corrige ;
- les autres joueurs ne voient probablement pas l'éclair vert du tir ;
- un pistolet sauvegardé avant la 0.2.8 : sa nouvelle précision et le multiplicateur de dégâts sont posés à la prise en main, peut-être seulement chez le joueur ;
- ⚠️ **la caisse K-7 est commune.** Quand plusieurs joueurs arrivent ensemble, chacun y reçoit son pistolet, mais rien n'empêche un joueur de prendre celui d'un autre. Le joueur volé n'en reçoit pas de nouveau : son compte est déjà noté. (Porter le pistolet d'un autre n'empêche pas de recevoir le sien : seuls comptent les pistolets à son nom, `RRG_owner`, `RRG_SiteServer.lua:573-588`.) Piste pour plus tard : mettre le pistolet directement dans l'inventaire du joueur ;
- ⚠️ **le ModData global n'est pas secret.** En multijoueur, un client capable de lancer du Lua (un jeu modifié) peut demander au serveur la table `RetroRayGun_Site` (`ModData.request` la renvoie à qui la demande) : elle contient la position du site et les noms des comptes déjà servis. Un client normal ne le fait pas. Le serveur, lui, ne donne l'endroit par la commande `siteReveal` qu'à un joueur qui a le rapport sur lui (`RRG_SiteServer.lua:676-688`).

**Tester à plusieurs** :
1. Menu principal > **Héberger** (un vrai serveur, mais l'hôte est administrateur et l'anti-triche est coupé), avec le mod coché ; lancer le jeu en `-debug` pour avoir les lignes `[RetroRayGun]`.
2. Un deuxième ordinateur rejoint la partie, avec le même mod copié dans son `Zomboid/mods/`.
3. À vérifier, pour chacun des deux joueurs : un tir dans un bras, une jambe, la tête tue le zombie ; le cadavre est un squelette chez les deux ; le zombie compte une seule fois dans les tués du tireur ; avec « Chance de désintégration » à 100, l'effet se voit chez les deux ; avec « Chances d'infliger des dégâts », un tir raté laisse le zombie vivant chez les deux ; option désactivée : la désintégration ne compte pas le zombie deux fois.
4. Pour la 0.3.0 : le joueur A lit un rapport du secteur 7 : la marque n'apparaît que sur sa carte, avec la note dans sa langue ; B en lit un autre : la marque apparaît sur la sienne. Les deux voient le même site, les mêmes tentes et les mêmes zombies. A puis B arrivent à la caisse K-7 : chacun y trouve un pistolet de politesse, pas deux ; après un redémarrage du serveur, aucun nouveau ; après un arrêt brutal du serveur (processus tué), rien n'est posé deux fois. Tirer : la charge baisse chez le tireur ; attendre 20 minutes de jeu : elle revient. « Décharger » est refusé. Le son de la mort d'un zombie tué par le rayon s'entend-il deux fois quand les deux joueurs sont proches ?
5. Lire `~/Zomboid/console.txt` sur chaque ordinateur, et le journal du serveur.

## Limites connues

- Un zombie touché par le rayon qui meurt ensuite sans nouveau coup d'arme (feu, chute…) devient quand même squelette (⏳).
- ⚠️ Multijoueur : la caisse K-7 est commune, un joueur peut prendre le pistolet de politesse d'un autre, qui n'en recevra pas de nouveau. Et un jeu modifié peut lire la position du site dans le ModData global. Voir [Multijoueur](#multijoueur), risques connus.
- ⚠️ Multijoueur, depuis la 0.2.x : le son de la mort d'un zombie tué par le rayon est joué par chaque joueur proche avec `getEmitter():playSound` (`RRG_ClientFX.lua:57`), que le jeu relaie aux voisins (règle du skill `pz-mod-docs`, `references/multijoueur.md` § 3) : il serait entendu une fois par joueur proche. Correction à étudier : le jouer seulement en local (l'émetteur d'un personnage a `playSoundImpl(nom, objet)`, à vérifier dans le jeu). ⏳ à confirmer en jeu.
- Le site est construit une seule fois. Désactiver l'option « Site du crash (secteur 7) » ensuite ne le retire pas : sa caisse K-7 donne toujours le pistolet de politesse à un nouveau joueur, et le rapport marque toujours la carte.
- Si les 8 cases prévues pour la caisse K-7 sont toutes occupées (constructions de joueurs), le site n'a pas de caisse K-7, donc pas de pistolet de politesse ; le journal du jeu ou du serveur le signale (`ERROR: no free square for the K-7 crate`).
- Le pistolet de politesse ne se recharge que dans l'inventaire d'un joueur (sacs compris). Un seul par compte (multijoueur) ou par monde (solo) : un personnage mort ne le retrouve que sur son corps. En solo avec plusieurs joueurs sur le même écran, il n'y en a qu'un pour tous.
- L'infobulle du pistolet de politesse dit toujours « une toutes les 20 minutes de jeu, par défaut », même si l'option est changée.
- Le site n'a pas encore de soucoupe en 3D : l'épave est représentée par des abris en bâche du jeu.
- Pas encore testé en jeu : **toute la 0.3.0** (site, construction, zombies, caisse K-7, pistolet de politesse, recharge, papiers, marque sur la carte, options), « Un tir tue un zombie » et la précision 90 (0.2.8), les recettes d'assemblage et de cellules, la réparation, le rangement dans une boîte, le multiplicateur de butin, l'apprentissage à Électricité 8 et par recherche, le butin des laboratoires et des librairies (0.2.7), « Relire » sur la revue (0.2.7).

## Langues

| Langue | Code | Fichiers |
|---|---|---|
| Français | FR | `mod/.../42/media/lua/shared/Translate/FR/` (`ItemName`, `Recipes`, `Tooltip`, `Sandbox`, et depuis la 0.3.0 `Print_Media`, `Print_Text` pour les papiers, `IG_UI` pour la caisse et la carte, `UI` pour l'écran de chargement) |
| Anglais | EN | `mod/.../42/media/lua/shared/Translate/EN/` (mêmes fichiers) |

## Questions fréquentes

- **Je ne trouve jamais le pistolet.** Il est rare : voir « Où le trouver ». Le plus simple est souvent de le fabriquer. L'option « Multiplicateur de butin du pistolet à rayons » le rend plus fréquent (dans une nouvelle partie, ou pour les conteneurs pas encore générés). Et chaque joueur peut aller chercher le pistolet de politesse sur le site du crash.
- **Où est le site du crash ?** À l'un des neuf endroits de la [carte](#le-site-du-crash--secteur-7-), tiré au début du monde. Le plus simple : trouver un *Rapport de l'armée : secteur 7* (comptoirs des réserves militaires et casiers des tentes de Knox Boundary Camp) et l'inspecter. Le site n'apparaît qu'une fois un joueur assez proche.
- **J'ai lu le rapport, mais je ne vois rien sur la carte.** Ouvrez la carte du monde (touche M) et cherchez un point d'exclamation vert marqué « Secteur 7 ». Si la carte du monde est désactivée dans les options, le personnage dit l'endroit à voix haute. S'il dit « Les coordonnées de ce rapport ne mènent nulle part. », c'est que l'option « Site du crash (secteur 7) » a été coupée avant la construction du site : ce monde n'en a pas.
- **La caisse K-7 ne m'a pas donné de pistolet de politesse.** Approchez-vous à 3 cases de la caisse, au même étage, et attendez une minute de jeu. Il n'y en a qu'un par compte en multijoueur et un par monde en solo : si quelqu'un l'a déjà pris en solo, si votre compte en a déjà reçu un, ou si vous portez déjà un pistolet de politesse (même celui d'un autre joueur), il n'y en aura pas d'autre. En multijoueur, la caisse est commune : prenez le vôtre tout de suite.
- **Mes tirs touchent mais le zombie ne bronche pas.** C'est l'option du jeu « Chances d'infliger des dégâts » : un tir qui rate son jet de précision touche à l'écran sans faire de dégâts, et ce tir-là ne tue pas. C'est la même chose pour toutes les armes à feu du jeu. Avec sa précision de 90, le pistolet à rayons rate rarement, sauf de loin, en courant, dans le noir ou paniqué.
- **Le pistolet est trop fort.** Désactiver « Un tir tue un zombie » dans les options de partie : il fait alors ses dégâts normaux (2 à 3 tirs au corps). Pour le pistolet de politesse, on peut aussi allonger « Recharge du pistolet de politesse (minutes) ».
- **Je n'ai jamais vu de désintégration.** Par défaut, 1 zombie sur 10 tué par le rayon tombe avec l'effet de désintégration (éclair et crépitement plus longs). Pour la voir à coup sûr, mettre « Chance de désintégration (%) » à 100 dans une nouvelle partie.
- **Puis-je retirer le mod ?** Oui, mais ses objets disparaissent de la partie. Faire une copie de la sauvegarde avant.

## Signaler un bug

Donner la version du jeu, la version du mod (`modversion` dans `mod.info`), la liste des mods actifs, et les lignes autour de l'erreur dans `~/Zomboid/console.txt`. Essayer d'abord avec ce mod seul. Le mod y écrit ses propres lignes `[RetroRayGun]` : deux au chargement du butin, une pour le multiplicateur des papiers (`lore loot multiplier from the save options`), celles du site (`site: chosen spot`, `site: built at`, `site: scene already in the world`, `site: courtesy pistol for`, `site: courtesy pistol already there for`, `site: siteReveal refused (no report)`, et `site: ERROR: no free square for the K-7 crate` si la caisse n'a pas pu être posée), et, avec le jeu lancé en `-debug`, deux par coup du pistolet (« hit zombie… » puis « one-hit kill: health … -> 0.0001 »), et « one-hit kill cancelled » quand le jeu a ignoré le tir.

**Astuce pour le mode debug.** Avec `-debug`, Ctrl+A et Ctrl+D sont des raccourcis cachés du jeu : apparition d'un taureau (plante en solo) et mort instantanée. Si Ctrl sert à viser, visez au clic droit. Pour aller au site : coordonnées du tableau [des neuf endroits](#le-site-du-crash--secteur-7-), outil « Téléporter » du mode debug.

## Pour développer

| Chemin | Rôle |
|---|---|
| `mod/` | le mod, au format d'un élément du Workshop (`workshop.txt`, `preview.png`, `Contents/mods/RetroRayGun/42/...`) |
| `mod/.../42/media/registries.lua` | déclare les munitions `retroraygun:energy_cell` et `retroraygun:courtesy_charge` |
| `mod/.../42/media/scripts/RetroRayGun/` | objets, recettes, réparation, sons, modèles ; `RRG_Lore.txt` : les six papiers |
| `mod/.../42/media/lua/shared/RetroRayGun/RRG_Effect.lua` | effet du rayon (un tir tue, squelette, désintégration) pour les deux pistolets, précision des anciens pistolets et multiplicateur de dégâts |
| `mod/.../42/media/lua/shared/RetroRayGun/RRG_Site.lua` | les neuf endroits du site, ses options, la marque sur la carte (`revealOnMap`) |
| `mod/.../42/media/lua/shared/RetroRayGun/RRG_Courtesy.lua` | pistolet de politesse : recharge, état, « Décharger » refusé |
| `mod/.../42/media/lua/shared/RetroRayGun/RRG_Lore.lua` | papiers : identifiants, texte posé à la création, objets de la caisse K-7 |
| `mod/.../42/media/lua/client/RetroRayGun/RRG_ClientFX.lua` | éclairs verts et son de désintégration |
| `mod/.../42/media/lua/client/RetroRayGun/RRG_SiteClient.lua` | dessin de la marque sur la carte, réponse du serveur, titre et icône de la caisse K-7 |
| `mod/.../42/media/lua/client/RetroRayGun/RRG_LoreClient.lua` | affichage des papiers, marque après le rapport |
| `mod/.../42/media/lua/server/RetroRayGun/RRG_Loot.lua` | butin du pistolet, des cellules, de la boîte et de la revue |
| `mod/.../42/media/lua/server/RetroRayGun/RRG_LoreLoot.lua` | butin des papiers |
| `mod/.../42/media/lua/server/RetroRayGun/RRG_SiteServer.lua` | le site : tirage, construction, zombies, caisses, pistolet de politesse et ses charges |
| `mod/.../42/media/sandbox-options.txt` | options de partie |
| `make_model.py` | génère le modèle 3D du pistolet à rayons (`.x`) et sa texture |
| `make_assets.py` | génère icônes, textures de la cellule, de la boîte et de la revue, affiche, aperçu et sons |
| `preview_model.py` | dessine un modèle `.x` en image, pour le vérifier sans Blender |
| `preview_RayGun.png` | rendu du modèle actuel (même image que `docs/images/rendu_pistolet.png`) |
| `dev/` | outils de vérification : lecture du code du jeu, bancs d'essai hors jeu, recherche des endroits du site, lecture des tuiles, analyse des sons |
| `docs/outils/visuels/` | outils des images de la 0.3.0 : pistolet de politesse, icônes des papiers, planches de choix, images du README ([leur README](docs/outils/visuels/README.md)) |
| `docs/recherche/` | recherches de la 0.3.0 (histoire, faisabilité du site, jeu et visuel), avec leurs croquis et leurs outils ; plan : `docs/plan_0.3.md` |
| `docs/images/` | images de ce README |
| `reports/`, `research_notes/` | recherche sur la création de mods B42, avec ses sources web |

Les scripts Python n'utilisent que Python standard (`python3 -I -B`). Les bancs Lua demandent un interpréteur Lua 5.3 ou plus récent (`brew install lua`), pour imiter la santé en nombre à virgule du jeu (`string.pack`).

**Installation pour le développement.** Le jeu lit le mod dans `~/Zomboid/Workshop/RetroRayGun`, un lien symbolique vers `mod/` :

```sh
ln -s "$PWD/mod" ~/Zomboid/Workshop/RetroRayGun
```

**Regénérer les fichiers** (`make_assets.py` utilise le modèle 3D : lancer `make_model.py` d'abord) :

```sh
python3 -I -B make_model.py mod/Contents/mods/RetroRayGun/42
python3 -I -B make_assets.py mod/Contents/mods/RetroRayGun mod
python3 -I -B preview_model.py mod/Contents/mods/RetroRayGun/42/media/models_X/RetroRayGun/RayGun.x \
    mod/Contents/mods/RetroRayGun/42/media/textures/RetroRayGun/RayGun.png preview_RayGun.png
```

Fichiers de la 0.3.0 (pistolet de politesse, son icône, icônes des papiers) : commandes dans [docs/outils/visuels/README.md](docs/outils/visuels/README.md). Elles refont les fichiers du mod à l'octet près (vérifié pour les 9 fichiers binaires ajoutés en 0.3.0).

**Images de ce README** (`docs/images/`). Les icônes et la couverture sont agrandies sans flou avec `png_tools.py` du skill `pz-mod-docs` de Claude Code, les rendus avec `preview_model.py` et `rendu_deux_pistolets.py`, les cartes avec `pz_map.py` du même skill :

```sh
M=mod/Contents/mods/RetroRayGun/42/media/textures
X=mod/Contents/mods/RetroRayGun/42/media/models_X/RetroRayGun
PNG=~/.claude/skills/pz-mod-docs/scripts/png_tools.py
MAP=~/.claude/skills/pz-mod-docs/scripts/pz_map.py
cp mod/Contents/mods/RetroRayGun/42/poster.png docs/images/affiche.png
for f in RayGun:pistolet EnergyCell:cellule EnergyCellBox:boite RayGunMagazine:revue \
         CourtesyRayGun:pistolet_politesse TVListing1954:programme_tele PawnTicket:recu_preteur \
         ArmyMemo:note_armee Sector7Report:rapport_secteur7 VisitorJournal:carnet_bord NameBadge:badge_junior; do
    python3 -I -B $PNG upscale $M/Item_RRG_${f%%:*}.png docs/images/icone_${f##*:}.png 4
done
python3 -I -B $PNG upscale $M/RetroRayGun/RayGunMagazine.png docs/images/couverture_revue.png 6
python3 -I -B preview_model.py $X/RayGun.x $M/RetroRayGun/RayGun.png docs/images/rendu_pistolet.png
python3 -I -B preview_model.py $X/CourtesyPistol.x $M/RetroRayGun/CourtesyPistol.png docs/images/rendu_pistolet_politesse.png
python3 -I -B docs/outils/visuels/rendu_deux_pistolets.py mod/Contents/mods/RetroRayGun/42/media docs/images/rendu_deux_pistolets.png
# plan du site : la vraie construction du mod, dans un monde simulé, puis le dessin
lua docs/outils/visuels/plan_site.lua mod/Contents/mods/RetroRayGun/42/media > /tmp/site.txt
python3 -I -B docs/outils/visuels/plan_site.py /tmp/site.txt docs/images/plan_site.png
# carte des neuf endroits (carte_sites.png) et plans locaux (carte_sites_1.png à _9.png, puis la planche)
python3 -I -B $MAP --point "9904,10672,0,Foret, Inferno Road" --point "11440,8416,0,Foret profonde, Riverside Road" \
    --point "8656,8992,0,Foret, Pony Trot Road" --point "6832,7360,0,Bois et etang, KY-163" \
    --point "6400,11008,0,Foret profonde, Deer Trail Road" --point "4864,5920,0,Bord d'un champ, KY-163" \
    --point "2944,11776,0,Foret, Echo Creek Road" --point "10192,14032,0,Foret profonde, KY-79" \
    --point "7648,10864,0,Champ, Pigeon Road au sud" --both --scale 1 --span 480x400 --inset 0 --out /tmp/carte_sites.png
cp /tmp/carte_sites.png docs/images/carte_sites.png
python3 -I -B $PNG sheet docs/images/plans_sites.png /tmp/carte_sites_{1,2,3,4,5,6,7,8,9}.png --scale 1 --gap 8 --bg f5f2ea --cols 3
```

Les cartes de « Où le trouver » (0.2.7) ont été dessinées par `pz_map.py` avec `--point x,y,z,libellé --by-label` et les coordonnées de « Coordonnées ».

**Avant chaque version :**
- `luac -p` sur chaque fichier Lua du mod ;
- `lua dev/test_effect.lua mod/Contents/mods/RetroRayGun/42/media/lua/shared/RetroRayGun/RRG_Effect.lua` doit passer (16 cas) ;
- `lua dev/test_site.lua mod/Contents/mods/RetroRayGun/42/media` doit passer (20 cas : site, construction, zombies (les quatre tenues), caisse K-7, pistolet de politesse, carte, multijoueur, arrêt brutal, case de la caisse occupée, option coupée avant ou après la construction, options, traductions, syntaxe Kahlua) ; avec `--mutations`, chacune des 42 versions cassées du mod doit le faire échouer ;
- `lua dev/test_lore.lua mod/Contents/mods/RetroRayGun/42/media` doit passer (papiers : scripts, traductions FR/EN, listes de butin vraiment tirées, affichage, marque du site, options) ;
- `python3 -I -B dev/find_sites.py --mod` : les neuf endroits du site sont toujours bons sur la carte du jeu installé (à refaire après une mise à jour du jeu) ;
- les appels Lua sont vérifiés contre Umbrella et contre les fonctions de base du jeu (Kahlua et `stdlib.lua`) ;
- les scripts sont vérifiés contre pz-scripts-data.

## Sources et outils

Toutes les sources du mod, vérifiées les 27 et 28/11/2026 avec le jeu 42.22.2, et les 29 et 30/11/2026 pour la 0.3.0. Quand elles se contredisent ou se taisent, c'est le code du jeu qui a raison.

### Ressources de tiers

Aucune. Tout ce que contient `mod/` vient de ce dépôt :

- le modèle 3D du pistolet et sa texture sont générés par `make_model.py` ;
- les icônes, les textures de la cellule, de la boîte et de la revue, l'affiche, l'aperçu et les 16 sons sont générés par `make_assets.py`. Les sons sont synthétisés en Python : aucun son enregistré ni importé ;
- 0.3.0 : le modèle du pistolet de politesse et sa texture (`make_origin_model.py`), son icône (`icone_propre.py`) et les icônes des six papiers (`papiers_style_c.py`) sont générés par les scripts de `docs/outils/visuels/`, sans aucune image du jeu. Aucun son n'a été ajouté ;
- les scripts, le Lua, les traductions, `mod.info` et `workshop.txt` sont écrits à la main.

Relancer ces scripts redonne les 37 fichiers binaires de `mod/` à l'octet près (28 jusqu'à la 0.2.8, 9 en 0.3.0 ; vérifié le 30/11/2026 pour ceux de la 0.3.0). Les images de ce README sont générées par les outils cités plus bas, sauf la photo d'écran du test de la 0.2.0, prise par l'auteur.

Le mod réutilise aussi des éléments du jeu, sans les copier. Il les désigne par leur nom, et le jeu les charge depuis ses propres fichiers :

| Élément du jeu | Sert à | Où dans le mod |
|---|---|---|
| Maillage `WorldItems/Battery` (la pile) | Cellule d'énergie, avec une texture du mod | `RRG_Models.txt` |
| Maillage `WorldItems/HandGunAmmoBox` (boîte de balles) | Boîte de 16 cellules, avec une texture du mod | `RRG_Models.txt` |
| Maillage `WorldItems/Magazine` | Revue posée au sol, avec une texture du mod | `RRG_Models.txt` |
| Modèle `Magazine` (maillage et texture du jeu) | Revue tenue en main | `RRG_Items.txt` (`StaticModel`) |
| Points d'attache `world` et `Bip01_Prop2` du pistolet M9 (modèle `Handgun03`) | Position des deux pistolets dans la main et au sol : valeurs recopiées | `RRG_Models.txt` |
| Sons `M9Break`, `M9Drop`, `BulletImpact`, `BoxOfRoundsPlaceAll`, `BoxOfRoundsPlaceOne` | Arme cassée, arme lâchée, impact, boîte posée | `RRG_Items.txt` |
| Disposition des textures `Battery.png`, `BoxOfRounds38Special.png`, `MagazineElectronics1.png` | Les textures du mod sont dessinées aux mêmes endroits, pour coller aux maillages du jeu. Les images du jeu ne sont pas lues. | `make_assets.py` |
| Modèles `RecipeClipping`, `Receipt`, `Paperwork1`, `SheetOfPaper`, `Diary1_Open`, `Diary2`, `BusinessCard` | Les six papiers, en main et au sol | `RRG_Lore.txt` |
| Textures de papier `printMedia/NewspaperPics/paper_stains_1.png`, `paperwrinkle.png`, `paper_wrinkles_1.png` et polices `SdfOldRegular`, `SdfOldBold`, `SdfCaveat` | Fond et écriture des feuilles dans la fenêtre des imprimés | `Translate/*/Print_Media.json` |
| Symbole de carte `Exclamation` | Marque du site sur la carte du monde | `RRG_Site.lua`, `RRG_SiteClient.lua` |
| Tuiles du jeu : abris en bâche (`camping_03_*`), tente verte (`camping_04_96` à `camping_04_103`), barbelés (`fencing_01_20`, `fencing_01_21`), sacs de sable (`carpentry_02_12` à `carpentry_02_15`), caisses et fûts de l'armée (`location_military_generic_01_*`), projecteurs (`lighting_outdoor_01_49`, `_51`), brancard (`location_community_medical_01_72`, `_73`), barrage et cônes, sol brûlé (`floors_burnt_01_*`) | Le site du crash | `RRG_SiteServer.lua` |
| Tenues de zombies `ArmyCamoGreen`, `HazardSuit`, `MadScientist`, `Doctor` et objets du jeu (débris, bûches, matériel des caisses) | Le site du crash | `RRG_SiteServer.lua` |

Les recettes utilisent aussi des objets du jeu (pistolets, pièces électroniques, amplificateurs, ampoule, piles, batteries de voiture), ses actions (`MakingElectrical`, `OpenAmmoBox`, `PlaceAmmoInBox`) et ses animations (`Handgun`, `Run_Weapon2`).

### Documentation et API

Rangées dans `tools/`, qui n'est pas versionné : à re-télécharger sur une autre machine.

| Source | Rôle | Version |
|---|---|---|
| [Umbrella](https://github.com/PZ-Umbrella/Umbrella) | API Lua du jeu pour l'éditeur : autocomplétion et erreurs dans VS Code avec l'extension EmmyLua. `.emmyrc.json` (local, non versionné) pointe dessus. Ne signale pas les fonctions Lua standard absentes du jeu (`next`). En 0.3.0, il a servi à vérifier les appels du site, de la carte et du pistolet de politesse (`WorldMapSymbolsV2`, `UIWorldMapV1`–`V3`, `MapItem`, `addZombiesInOutfit`, `sendAddItemToContainer`…). | [release 42.22.2](https://github.com/PZ-Umbrella/Umbrella/releases) (tag 42.22.0, 9/11/2026), la même dans `tools/` |
| [PZ-API-Docs](https://pz-wiki-modding.github.io/PZ-API-Docs/) et ses données [pz-scripts-data](https://github.com/PZ-Wiki-Modding/pz-scripts-data) | Chaque clé de script (objets, recettes, sons, modèles…), avec les clés obsolètes ou inutiles | Site en ligne : 42.22.2. Copie dans `tools/` : données de la 42.21.0 |
| [ZomboidDecompiler](https://github.com/demiurgeQuantified/ZomboidDecompiler) | Transforme le Java du jeu en code lisible. Dépôt archivé par son auteur. Téléchargé, jamais lancé : le code du jeu est lu avec `dev/jdis.py`. | — |
| PZwiki (pzwiki.net) | Guides de modding. Bloque la lecture automatique (erreur 403) : à consulter dans le navigateur | — |
| Rapport de recherche (`reports/`, notes dans `research_notes/`) | Création d'un mod B42 de A à Z, écrit pendant la 0.1.0 avec le jeu 42.21 (voir « Sources web du rapport ») | — |

### Code du jeu (42.22.2)

Fichiers lus : scripts vanilla (`media/scripts/generated/`), Lua vanilla (`media/lua/`), `stdlib.lua`, fichiers de carte et de tuiles (`media/maps/Muldraugh, KY/`, `media/tile_definitions/`) et les classes Java de `projectzomboid.jar`, lues avec `dev/jdis.py` et `dev/members.py`.

| Comportement | Vérifié dans |
|---|---|
| Viser un squelette vivant fait planter le jeu : le modèle squelette a 45 os, le moteur en suit 35 | `libPZBullet` (`PZBallisticsTarget::updateSkeletonBoneTransforms`), `models_X/Skinned/Male_Skeleton.x` |
| `OnWeaponHitCharacter` se déclenche avant le calcul des dégâts (`processHitDamage`, qui ne lit pas la santé, puis `hitConsequences`) | `IsoGameCharacter.Hit`, `IsoZombie.Hit`, `IsoGameCharacter.processHitDamage` |
| Les dégâts sont encore réduits, puis retirés de la santé pendant le coup ; une santé qui passe sous 0 est ramenée à 0 ; un zombie invulnérable ne perd rien | `IsoGameCharacter.hitConsequences`, `CombatManager.applyGlobalDamageReductionMultipliers`, `CombatManager.applyDamage`, `IsoGameCharacter.applyDamage` |
| Santé d'un zombie : « Résistants » 3,5 à 3,8, « Normaux » 1,8 à 2,1, « Fragiles » 0,5 à 0,8, « Aléatoire » 0,5 à 3,8 | `IsoZombie.resetForReuse` |
| La santé se change depuis le Lua (`setHealth`, `getHealth`) ; un personnage est mort quand sa santé est à 0 ou moins | `IsoGameCharacter.setHealth`, `IsoGameCharacter.isDead` ; Umbrella (`IsoGameCharacter.lua`) |
| Un coup mortel compte le zombie tué, puis le tue : `Kill` en solo, `die()` sur un serveur, rien chez un joueur en multijoueur. `OnZombieDead` arrive avant la création du cadavre. | `IsoGameCharacter.hitConsequences`, `IsoGameCharacter.Kill`, `IsoZombie.onKilled` |
| En multijoueur, chez un joueur, les dégâts d'un zombie qu'il ne contrôle pas sont ignorés ; la mort envoyée par le serveur tue le zombie quelle que soit sa santé | `IsoZombie.hitConsequences`, `DeadCharacterPacket.processClient`, `IsoGameCharacter.dieNetwork` |
| L'état squelette fait partie des variables d'un zombie envoyées aux joueurs | `NetworkZombieVariables` |
| Précision : `HitChance` du script plafonné à 95 au départ, + Visée × `AimingPerkHitChanceModifier`, puis malus ; la précision d'un pistolet est sauvegardée avec lui | `CombatManager.calculateHitChanceData`, `CombatConfigKey` (`MAXIMUM_START_TO_HIT_CHANCE`), `HandWeapon.save`, `HandWeapon.load` |
| Le cadavre copie l'état squelette du zombie et le sauvegarde | `IsoDeadBody` (constructeur, `save`, `load`) |
| Dégâts ×3 à la tête, ×0,05 dans un bras ou une jambe, pour toute arme à feu | `CombatManager.applyRangeHitLocationDamage`, `CombatConfigKey` |
| Tirs « ignorés » avec l'option « Chances d'infliger des dégâts » (« Zombies uniquement » ou « Toutes les cibles ») : ils ne tuent pas | `CombatManager.getHitData`, `IsoGameCharacter.hitConsequences` |
| Une poussée utilise l'arme « mains nues » | `SwipeStatePlayer.doAttack` |
| L'événement de coup part aussi quand un coup arrive par le réseau (multijoueur pas encore testé) | `IsoGameCharacter.Hit`, `zombie/network/fields/hit/Hit.process` |
| `isRemoteZombie()` vaut vrai quand le zombie n'a pas de propriétaire réseau, donc en solo ; `isLocal()` est la bonne fonction en solo. En multijoueur, le serveur reçoit aussi le propriétaire du zombie, donc `isLocal()` y vaut vrai (⏳ voir « Limites connues ») | `IsoZombie.isRemoteZombie`, `NetworkZombieComponent.isRemote`, `NetworkComponent.isLocal`, `NetworkZombieManager.moveZombie` |
| Le Lua du jeu n'a pas `next()` | `se/krka/kahlua/stdlib/BaseLib`, `TableLib`, `stdlib.lua` |
| Un pistolet garde ses propres dégâts dans la sauvegarde | `HandWeapon.save`, `HandWeapon.load` |
| `KnockdownMod`, `MultipleHitConditionAffected` et `ToHitModifier` sont lus mais jamais utilisés | `HandWeapon`, `Item` ; pz-scripts-data (`deprecated`) |
| La flamme de tir dépend de `MuzzleFlashModelKey` (on peut seulement la retirer) ; le jeu ajoute toujours sa propre lumière de tir ; la couleur de la trace n'est pas modifiable | `EffectsManager.startMuzzleFlash`, `CombatManager.attackCollisionCheck` |
| Un `%` dans une traduction s'écrit `%%` | `Translator` (`String.format`) |
| Une valeur hors limites tapée dans les options de partie est refusée et notée dans le journal | `DoubleConfigOption.setValue` |
| Un nom de recette sans module est cherché dans `Base` (d'où `RetroRayGun.RRG_OpenEnergyCellBox` pour le double-clic) | `ScriptBucketCollection.getScript`, `Item.DoParam`, `ISInventoryPane.lua` |
| Raccourcis cachés Ctrl+A, Ctrl+D… en mode `-debug` | `NetworkPlayerAI.checkDebugInput` |
| Le jeu charge les mods depuis le Workshop, les abonnements Steam et `~/Zomboid/mods` | `ZomboidFileSystem.getAllModFolders` |
| Déclarer la munition avant les scripts | `AmmoType.register` |
| Relire le butin après un changement d'option | `ItemPickerJava.Parse` |
| Éclairs de lumière | `IsoLightSource`, `IsoCell.addLamppost`, `IsoCell.removeLamppost` |
| `OnWeaponSwingHitPoint` part à chaque attaque | `CombatManager.attackCollisionCheck` |
| Précision de base des pistolets du jeu (`HitChance 50`, le pistolet à rayons : 90), dégâts des armes (revolver de patrouille, modèle M625 : 0,95 à 1,4) | `media/scripts/generated/items/weapon.txt`, `models_weapons.txt` |
| Repère et points d'attache du pistolet M9 (`Handgun03`, fichier `M9_Pistol.x`) | `models_weapons.txt`, `models_X/weapons/firearm/M9_Pistol.x` |
| Recette apprise d'office à Électricité 8, comme la radio HAM de fortune | `recipes/recipes_radio.txt` |
| Charge d'une pile (`UseDelta 0.007`) et d'une batterie de voiture (`0.00001`) | `items/drainable.txt` |
| Réparations déclarées dans le module `Base` | `fixing.txt` |
| Poids du butin à comparer (armes des prêteurs sur gages : 1 à 10) | `media/lua/server/Items/ProceduralDistributions.lua` |
| Listes tirées par les pièces : `TestingLab` par `laboratory` (bureaux et autres meubles), `BookstoreFantasySciFi` par `bookstore` (une étagère, `min=1, max=1`) ; `LaboratoryLockers` par aucune, ni dans le Lua ni dans le jar | `media/lua/server/Items/Distributions.lua`, `ProceduralDistributions.lua`, `projectzomboid.jar` |
| Un pistolet trouvé hors réserve d'armes est chargé ou accompagné de munitions 9 fois sur 10 au plus ; vide en réserve d'armes (`gunStorage`) | `ItemPickerJava.doRollItemInternal`, `ItemPickerJava.doGunStorageContainer`, `HandWeapon.randomizeFirearmAsLoot` |
| Revue : titre noté à la création, « Relire », pas de nouvelle baisse d'ennui à la relecture | `ItemCodeOnCreate.onCreateRecipeMagazine`, `ISReadABook.lua` (`perform`, `complete`), `IsoGameCharacter.ReadLiterature`, `ISInventoryPaneContextMenu.lua`, `ISInventoryPane.lua` |
| Noms anglais des objets et de l'option du jeu, pour la description Workshop (« Scrap Electronics », « Patrol Revolver », « Firearms Use Damage Chance ») ; noms français des options « Résistance » et « Chances d'infliger des dégâts » | `media/lua/shared/Translate/EN/ItemName.json`, `Sandbox.json`, `media/lua/shared/Translate/FR/Sandbox.json` |
| Au chargement d'une sauvegarde, le jeu ne change que les options qu'elle contient : une option ajoutée depuis garde sa valeur par défaut (⏳ pas testé en jeu pour ce mod ; le mod prend aussi « activée » si la valeur manque) | `SandboxOptions.load` |
| **0.3.0** — Sur un serveur, `getCell():getGridSquare` lit la carte chargée par le serveur (`ServerMap`) ; en solo, celle autour du joueur | `IsoCell.getGridSquare` |
| Poser une tuile et l'envoyer aux joueurs : `IsoObject.new`, `AddTileObject`, `transmitCompleteItemToClients` | `media/lua/server/Map/MapObjects/MOCampfire.lua:55-61` |
| Créer les conteneurs d'une tuile et les marquer « fouillés » | `media/lua/shared/Moveables/ISMoveableSpriteProps.lua:2486-2488` |
| `addZombiesInOutfit(x, y, z, nombre, tenue, chance de femme)` ; les tenues `ArmyCamoGreen`, `HazardSuit`, `MadScientist`, `Doctor` existent | `LuaManager$GlobalObject.addZombiesInOutfit`, `media/clothing/clothing.xml` |
| `sendAddItemToContainer` et `syncHandWeaponFields` n'envoient rien hors d'un serveur | `LuaManager$GlobalObject.sendAddItemToContainer`, `LuaManager$GlobalObject.syncHandWeaponFields` |
| Le tir d'une arme à feu ne retire la munition que là où `isClient()` est faux, puis envoie l'arme | `media/lua/shared/TimedActions/ISReloadWeaponAction.lua:470-528` |
| Perte d'état d'une arme : 1 chance sur `ConditionLowerChanceOneIn` à chaque usage | `InventoryItem.damageCheck` |
| Un objet avec `printMedia` reçoit « Inspecter » ; la fenêtre des imprimés s'ouvre à la fin de la lecture, chez le lecteur | `media/lua/client/ISUI/ISInventoryPaneContextMenu.lua:536-537, 1007-1017`, `media/lua/shared/TimedActions/ISReadABook.lua:193-264` |
| Donnée `printMedia` des prospectus du jeu | `RecipeCodeHelper.setPrintMediaInfo` |
| Carte du monde : symboles de `MapItem.getSingleton()`, sauvegardés par `MapItem.SaveWorldMap` ; option `Map.AllowWorldMap` (« Autoriser l'accès à la carte du monde ») | `media/lua/client/ISUI/Maps/ISWorldMap.lua:269, 1491-1494`, `MapItem`, `WorldMapSymbolsV2` (Umbrella), `media/lua/shared/Translate/FR/Sandbox.json` |
| Texte d'un symbole de carte : « untranslated » = clé traduite à l'affichage (`Translator.getText`), « translated » = montré tel quel ; un personnage illettré voit des `?` | `WorldMapTextSymbol.getTranslatedText` |
| Un objet posé au sol par `AddWorldInventoryItem(objet, x, y, z)` est envoyé aux joueurs sur un serveur | `IsoGridSquare.AddWorldInventoryItem` |
| Symbole `Exclamation` ; icône des caisses militaires dans la fenêtre de butin | `media/lua/shared/Definitions/MapSymbolDefinitions.lua:21`, `media/lua/shared/Definitions/ContainerButtonIcons.lua:75` |
| Conseils de l'écran de chargement : toutes les clés `UI_quick_tip*` (et `UI_quick_tip_joke*`) | `GameLoadingState.loadQuickTipList` |
| Les tuiles du site existent ; conteneurs : caisses militaires (`militarycrate`), case `camping_04_100` de la tente (`tent`), abris en bâche `camping_03_*` (`shelter`) | `media/tile_definitions/*.tiles.txt` (`dev/pz_tiles.py`) |
| Les neuf endroits du site : 29 × 29 cases libres en plein air, sans bâtiment à moins de 70 cases, en zone de forêt ou de champ | `media/maps/Muldraugh, KY/` (`.lotheader`, `.lotpack`, `objects.lua`, `worldmap-annotations.lua`), `dev/find_sites.py --mod` |
| Meubles des pièces où sortent les papiers (comptoirs des réserves militaires et des salles de contrôle, casiers des tentes, casier du prêteur de Louisville) | `.lotheader` et `.lotpack` de la carte, `dev/pz_tiles.py` (relevé fait pour ce README) |
| Listes de butin des papiers : toutes tirées par des pièces ; chance par meuble | `media/lua/server/Items/Distributions.lua`, `ProceduralDistributions.lua` ; `pz_where.py`, `loot_chance.py` |

### Sources web du rapport

Le rapport de recherche (`reports/`) cite ces pages, ouvertes le 27/11/2026.

| Source | Sur quoi |
|---|---|
| Notes de version de The Indie Stone sur Steam : [42.13.0](https://store.steampowered.com/news/app/108600/view/1818752592122972), [42.15.0](https://store.steampowered.com/news/app/108600/view/1826362059930323), [42.17.0](https://steamcommunity.com/games/108600/announcements/detail/573787410484167427), [42.18.0](https://store.steampowered.com/news/app/108600/view/1832065502820909), [42.20.0](https://store.steampowered.com/news/app/108600/view/1839676055882259), [42.20.1](https://steamcommunity.com/games/108600/announcements/detail/676254354515165255), [42.20.4](https://steamcommunity.com/games/108600/announcements/detail/715662120170029188), [42.21 Unstable](https://store.steampowered.com/news/app/108600/view/1844751498218925), [42.21 Stable](https://store.steampowered.com/news/app/108600/view/1844751498231307), [42.22 Pre-Release](https://store.steampowered.com/news/app/108600/view/1847286114049399), [42.22.2](https://store.steampowered.com/news/app/108600/view/1848664643355564) | Ce qui a changé pour les mods à chaque version : registres (42.13), traductions JSON (42.15), `%%` (42.20.1), dégâts calculés par le serveur (42.22) |
| [Plans de la B42 Stable](https://store.steampowered.com/news/app/108600/view/1839041357029453), [Patching a Zero Day Exploit](https://store.steampowered.com/news/app/108600/view/1829528821304702), [A Note on Java Mods and Modding](https://store.steampowered.com/news/app/108600/view/1847286114028340) | Branches du jeu, sécurité, position de The Indie Stone sur les mods Java |
| [PZ-API-Docs](https://pz-wiki-modding.github.io/PZ-API-Docs/) : [item](https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html), [craftRecipe](https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/craftrecipe.html), [model](https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/model.html), [sound](https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/sound.html), [traductions](https://pz-wiki-modding.github.io/PZ-API-Docs/translations/translation_files.html), [butin](https://pz-wiki-modding.github.io/PZ-API-Docs/mapping/procedural_distributions.html) | Clés des scripts, traductions, butin |
| [PZ-JavaDocs](https://albion.codeberg.page/PZ-JavaDocs/) | Classes Java du jeu |
| Guides de demiurgeQuantified : [Modules](https://github.com/demiurgeQuantified/PZModdingGuides/blob/main/guides/Modules.md), [SandboxOptions](https://github.com/demiurgeQuantified/PZModdingGuides/blob/main/guides/SandboxOptions.md), [LoadOrder](https://github.com/demiurgeQuantified/PZModdingGuides/blob/main/guides/LoadOrder.md), [Optimisation](https://github.com/demiurgeQuantified/PZModdingGuides/blob/main/guides/Optimisation.md), [RemoteDebugging](https://github.com/demiurgeQuantified/PZModdingGuides/blob/main/guides/RemoteDebugging.md) (dépôt archivé) ; [PZEventStubs](https://github.com/demiurgeQuantified/PZEventStubs) (archivé, ancien) | Modules, options de partie, ordre de chargement, performances, débogage Java, événements |
| [pz-modding-guide](https://github.com/gotmayonase/pz-modding-guide) (gotmayonase) ; [guide Supercraft](https://wiki.supercraft.host/wiki/project-zomboid/build_a_project_zomboid_mod/) | Guides de modding B42 (avec quelques erreurs, relevées dans le rapport) |
| [Guide de ZombieBuddy](https://github.com/zed-0xff/ZombieBuddy/blob/master/doc/ModdingGuide.md), [ZBHelloWorld](https://github.com/zed-0xff/ZBHelloWorld) | Mods Java (non utilisés par ce mod) |
| [io_directx_x](https://github.com/SaintBaron/io_directx_x) | Module Blender pour les fichiers `.x` (non utilisé : le modèle est généré sans Blender) |
| Discussions Steam : [formats 3D](https://steamcommunity.com/workshop/discussions/18446744073709551615/4699034922677165346/?appid=108600), [[B42] Homemade Things](https://steamcommunity.com/workshop/filedetails/discussion/3391325510/592888305856614524), [Starlit Library, notes de version](https://steamcommunity.com/sharedfiles/filedetails/changelog/3378285185), [accord légal du Workshop](https://steamcommunity.com/sharedfiles/workshoplegalagreement) | Import des modèles, validation des recettes, mods cassés par la 42.13, publication |

Sept autres adresses du rapport n'ont pas pu être lues. Six sont sur des sites qui bloquent la lecture automatique : 2 pages PZwiki, un sujet du forum de The Indie Stone, la page « modding policy » de projectzomboid.com et 2 pages de catalogue.smods.ru. La septième est une discussion Steam supprimée. Elles ne sont pas reprises ici.

### Mods d'autres auteurs étudiés

Lus dans le dossier du Workshop de Steam (`steamapps/workshop/content/108600/<numéro>`). Rien n'en est copié : les seules lignes communes avec le mod sont des clés de script ou des tournures Lua courantes.

| Mod (auteur) | Ce qui a servi |
|---|---|
| [Fletcher: Archery Overhaul](https://steamcommunity.com/sharedfiles/filedetails/?id=3813857786) (Fletcher team) | `media/registries.lua` (enregistrer un identifiant avant les scripts, B42.13+), éclair lumineux temporaire (`BlastFX.lua` : `IsoLightSource` + `addLamppost`), scripts de modèles |
| [US Military Grenades [B42]](https://steamcommunity.com/sharedfiles/filedetails/?id=3745718141) (Corvus) | Éclair lumineux (`FlareHandler.lua`), scripts de modèles |
| [Legendary Tactical Weapons](https://steamcommunity.com/sharedfiles/filedetails/?id=3689524052) | Scripts de modèles d'armes (`LTW_Models.txt`), traductions, butin relu après le chargement des options (`LTW_sandbox.lua`) |
| [ZombieBuddy](https://steamcommunity.com/sharedfiles/filedetails/?id=3619862853) (Zed, [GitHub](https://github.com/zed-0xff/ZombieBuddy)) | Lancer le jeu avec ZombieBuddy et `-debug` (son README) |
| ModTemplate (livré avec le jeu dans `Contents/Java/Workshop/`, copié dans `~/Zomboid/Workshop/`) | Structure d'un élément du Workshop (`workshop.txt`, `preview.png`, `Contents/mods/`). C'est un modèle de mod de carte, sans dossier `42/` ni `common/`. |

Pour la 0.3.0, l'affichage des papiers reprend la méthode du mod Dragon Bloodline, du même auteur (`DBL_Lore.lua`, `DBL_LoreClient.lua`).

### Outils

Outils du dépôt, en Python standard (`python3 -I -B`) ou en Lua :

| Outil | Rôle |
|---|---|
| `make_model.py` | Génère le modèle 3D du pistolet (`.x`) et sa texture, dans le repère du pistolet M9 du jeu |
| `make_assets.py` | Génère icônes, textures, affiche, aperçu et sons (synthèse) |
| `preview_model.py` | Dessine un modèle `.x` texturé en image, pour le vérifier sans Blender |
| `dev/jdis.py` | Désassemble une méthode d'une classe du jeu : `python3 -I -B dev/jdis.py IsoZombie.class isRemoteZombie` |
| `dev/members.py` | Liste les champs et méthodes d'une classe du jeu |
| `dev/test_effect.lua` | Simule l'effet du rayon hors jeu, avec le comportement vérifié du jeu : un tir tue (santé 0,5 à 3,8, bras ou jambe, corps, tête, dégâts minuscules), tir ignoré, deux tirs, désintégration visuelle, autre arme, côtés joueur et serveur du multijoueur ; option désactivée (tir qui porte, tir ignoré, mort du tir, zombie contrôlé ailleurs) ; précision du script = celle du mod. Les bugs des 0.2.2 et 0.2.4 y échouent. Lua 5.3 ou plus récent. |
| `dev/test_site.lua` | 0.3.0. Banc du site : un jeu simulé avec des processus séparés (solo, serveur, deux joueurs), chacun son Lua comme Kahlua, son ModData, sa carte et son réseau ; le site tiré et construit une fois, les zombies, la caisse K-7, le pistolet de politesse (un par compte, charges, recharge, pas d'usure, « Décharger » refusé), la marque sur la carte (avec le rapport exigé par le serveur), l'arrêt brutal, la case de la caisse K-7 occupée, l'option coupée avant ou après la construction, les quatre tenues des zombies, les options, les traductions, la syntaxe Kahlua : 20 cas. `--mutations` : 42 versions cassées du mod, toutes doivent échouer. |
| `dev/test_lore.lua` | 0.3.0. Banc des papiers : scripts, traductions FR/EN, icônes et modèles du jeu, listes de butin vraiment tirées (avec `loot_chance.py`), affichage dans un monde simulé, marque du site, option, caisse du site, chaînes ASCII. |
| `dev/find_sites.py` | 0.3.0. Cherche ou vérifie les endroits du site dans les fichiers de carte du jeu (cases libres, sol naturel, zones, bâtiments, villes, routes) : `--mod` vérifie les neuf endroits du mod |
| `dev/pz_tiles.py` | 0.3.0. Lit les définitions de tuiles du jeu (nom → propriétés), pour `find_sites.py` et pour vérifier les tuiles du site |
| `dev/analyse_sons.py` | Dit si un son est une note ou un bruit (part d'énergie des bandes les plus fortes) |
| `docs/outils/visuels/` | 0.3.0. Pistolet de politesse (`make_origin_model.py`, `icone_propre.py`), icônes des papiers (`papiers_style_c.py`), planches de choix montrées au joueur, petit moteur de rendu (`rendu3d.py`) ; pour ce README : `rendu_deux_pistolets.py`, `plan_site.lua` et `plan_site.py`. Voir [leur README](docs/outils/visuels/README.md). |
| `docs/recherche/outils/` | 0.3.0. `croquis_epave.py` et `croquis_pistolet.py` : croquis des pistes de l'épave et du pistolet d'origine pour les recherches (`docs/recherche/images/`), rendus maison, aucune image du jeu |

Outils de documentation, hors du dépôt (skill `pz-mod-docs` de Claude Code) :
- `pz_where.py` : liste de butin → pièces → villes et coordonnées, pour « Où le trouver » ;
- `loot_chance.py` : chance par meuble, calculée comme le jeu (choix de la liste, tirages, préréglage Apocalypse) ;
- `pz_map.py` : les cartes de « Où le trouver », dessinées depuis les fichiers de carte du jeu (`worldmap.xml`, `streets.xml`), avec `--point x,y,z,libellé --by-label` et les coordonnées de « Coordonnées » ; en 0.3.0, la carte et les plans des neuf endroits du site ;
- `pz_lotheader.py` : lecture des pièces de la carte (utilisé par `dev/find_sites.py` et pour compter les meubles des pièces des papiers) ;
- `png_tools.py` : agrandit les icônes sans flou, planches d'images ;
- `check_readme.py` : contrôle final du README.

### Recherches

- [Plan des versions 0.3 et 0.4](docs/plan_0.3.md) : les choix du joueur (histoire, ampleur, épave, pistolet d'origine).
- [01 — Histoire du crash](docs/recherche/01_histoire_crash.md), [02 — Faisabilité du site](docs/recherche/02_faisabilite_site.md), [03 — Jeu et visuel](docs/recherche/03_jeu_et_visuel.md) (2026-11-29), avec leurs [croquis](docs/recherche/images/).

### Tests en jeu

Après chaque test, ces fichiers sont lus en lecture seule. Les résultats vont dans [CHANGELOG.md](CHANGELOG.md).

| Fichier | Ce qu'on y trouve |
|---|---|
| `~/Zomboid/console.txt` | Journal de la dernière partie, avec les lignes `[RetroRayGun]` (celles des tirs en mode `-debug`, celles du site toujours) |
| `~/Zomboid/Logs/<date>_DebugLog.txt` | Le même journal, avec l'heure de chaque ligne : sert à savoir quelle version du mod était chargée |
| `~/Zomboid/Saves/<mode>/<partie>/players.db` | Recettes connues du personnage (le jeu n'écrit rien dans le journal quand on lit une revue) |
| `~/Zomboid/Saves/<mode>/<partie>/map_sand.bin` | Options de la partie |
| `~/Library/Logs/DiagnosticReports/`, `hs_err_pid*.log` (dossier `Contents/Java/` du jeu) | Rapports de plantage natif (macOS, Java) |

### Droits

© 2026 fb1cc8d3. Tous droits réservés (dépôt privé). Le mod ne contient aucune ressource de tiers. L'histoire, les personnages et les textes du mod sont originaux. Project Zomboid est un jeu de The Indie Stone ; ce mod n'est pas officiel.
