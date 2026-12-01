# Knox Retro Ray Gun — mod Project Zomboid (Build 42)

![Knox Retro Ray Gun : un pistolet à rayons à l'émail rouge passé et aux chromes ternis, devant une planète couleur rouille](docs/images/affiche.png)

Un pistolet à rayons des années 50, à trouver ou à fabriquer. **Un tir qui porte tue le zombie**, même dans un bras ou une jambe (option de partie, activée par défaut), et le zombie tué par le rayon tombe en squelette ; certains se désintègrent. Il se recharge avec des cellules d'énergie, fabriquées avec la charge d'une pile ou d'une batterie de voiture.

Il va avec le mod **Knox Visitor**, facultatif : dans l'histoire, c'est le pistolet à rayons des bricoleurs, monté d'après une revue pulp de 1954 ; les visiteurs de Knox Visitor portent leur propre version, bien meilleure, le Rayon du Visiteur (voir [La série Knox Visitor](#la-série-knox-visitor)).

Version **0.4.4** · jeu 42.22 et plus (testé en 42.22.2 ; le code du pistolet est celui de la 0.2.8 : la 0.4.1 a changé son aspect, la 0.4.2 son nom dans la liste des mods, la 0.4.3 ses textes d'histoire, la 0.4.4 son butin (plus de revue de 1954 sur les présentoirs) ; la 0.4.1 se charge sans erreur (01/12/2026), le pistolet repeint n'a pas encore été vu en jeu ⏳) · solo (multijoueur : prévu mais jamais testé, voir [Multijoueur](#multijoueur)).
Identifiants : Mod ID `RetroRayGun` (nom dans la liste des mods : « Knox Retro Ray Gun ») · Workshop ID : pas encore publié.
L'état des tests en jeu de chaque version est dans [CHANGELOG.md](CHANGELOG.md).

## Aperçu

| | Objet | Ce que c'est |
|---|---|---|
| <img src="docs/images/icone_pistolet.png" width="64" alt="Icône du pistolet à rayons"> | **Pistolet à rayons rétro** (`RetroRayGun.RayGun`) | L'arme. Un tir qui porte tue un zombie (option). 8 cellules, ne s'enraye jamais, plus discrète qu'une arme à feu. |
| <img src="docs/images/icone_cellule.png" width="64" alt="Icône de la cellule d'énergie"> | **Cellule d'énergie** (`RetroRayGun.EnergyCell`) | La munition. |
| <img src="docs/images/icone_boite.png" width="64" alt="Icône de la boîte de cellules"> | **Boîte de cellules d'énergie** (`RetroRayGun.EnergyCellBox`) | 16 cellules. Double-clic pour l'ouvrir. |
| <img src="docs/images/icone_revue.png" width="64" alt="Icône de la revue"> | **Récits palpitants du pistolet à rayons, vol. 1** (`RetroRayGun.RayGunMagazine`) | Revue pulp : la lire apprend à assembler le pistolet. |

**Nouvelle peinture en 0.4.1.** Le pistolet, ses cellules, leur boîte et la revue sont repeints dans l'esprit du jeu : un vieil objet des années 50, usé et sali, aux couleurs passées, sans couleur fluo. C'est la version « émail passé », choisie par le joueur le 01/12/2026 parmi trois :
- le pistolet : émail rouge passé, petits éclats aux arêtes, chromes ternis et rayés, verres verts éteints ;
- la cellule : une fiole de verre terne au liquide vert pâle, bouchons de métal sombre cerclés d'émail rouge ;
- la boîte : carton bleu marine passé, étiquette jaunie ;
- la revue : une couverture imprimée et vieillie.

![Rendu 3D du pistolet à rayons, vu de côté, de dessus et de trois quarts : émail rouge passé, chromes ternis](docs/images/rendu_pistolet.png)

*Le pistolet à rayons, peinture de la 0.4.1, rendu par `preview_model.py`. La texture est lissée, comme le jeu la lisse.*

![Photo d'écran : le personnage braque le pistolet à rayons sur un groupe de zombies](docs/images/jeu_pistolet_en_main.jpg)

*En jeu, pendant le test de la 0.2.0 (photo de l'écran prise au téléphone) : ancienne peinture (0.4.0), rouge vif et chrome.*

<details><summary>Plus d'images</summary>

<img src="docs/images/couverture_revue.png" width="192" alt="Couverture de la revue, imprimée et vieillie : THRILLING RAY GUN VOL.1, un pistolet à rayons devant une planète couleur rouille">

*La couverture de la revue, visible quand elle est posée au sol. En main, le jeu lui donne l'apparence d'une revue ordinaire.*

</details>

## La série Knox Visitor

Dans les années 50, les revues pulp et la télé pour enfants promettaient des pistolets à rayons, des sabres à rayons et l'énergie sans fin. Des bricoleurs en ont monté des copies qui marchent à moitié. Le 4 juillet 1993 au soir, quelque chose est tombé dans le comté de Knox avec les vrais. La série compte **cinq mods** ; chacun marche seul.

Les vrais objets, faits par les visiteurs, sont dans le mod **Knox Visitor** ([fb1cc8d3/KnoxVisitor](https://github.com/fb1cc8d3/KnoxVisitor)), au site du crash : ils ne s'usent pas et se rechargent seuls. Les copies humaines n'ont pas été faites d'après eux : des bricoleurs les ont montées d'après les mêmes promesses des années 50, bien avant le 4 juillet 1993. Elles demandent des cellules et s'usent.

| La promesse des années 50 | Le vrai objet, fait par les visiteurs (Knox Visitor) | La version humaine | Mod (dépôt) | Comment l'obtenir |
|---|---|---|---|---|
| le pistolet à rayons (revue pulp de 1954, télé pour enfants) | **Rayon du Visiteur** | **Pistolet à rayons rétro**, à l'émail rouge passé | **Knox Retro Ray Gun** ([fb1cc8d3/KnoxVisitor-RayGun](https://github.com/fb1cc8d3/KnoxVisitor-RayGun)) | à trouver ou à fabriquer ; marche avec des cellules d'énergie fabriquées avec une pile ou une batterie de voiture |
| le sabre à rayons (couvertures pulp) | **Lame du Visiteur** | **Sabre à rayons**, à lame blanc chaud | **Knox Ray Saber** ([fb1cc8d3/KnoxVisitor-RaySaber](https://github.com/fb1cc8d3/KnoxVisitor-RaySaber)) | à trouver ou à fabriquer ; marche avec une cellule rechargée sur le chargeur de batterie du jeu |
| l'énergie sans fin (revue de bricolage) | **Cœur du Visiteur**, un seul par monde | **Générateur à rayons**, rouge et chrome | **Knox Ray Generator** ([fb1cc8d3/KnoxVisitor-RayGenerator](https://github.com/fb1cc8d3/KnoxVisitor-RayGenerator)) | à fabriquer (recette apprise dans une revue rare, ou d'office à Électricité 8) ; marche avec des cellules à rayons |
| — | — | **Parachute** | **Knox Parachute** ([fb1cc8d3/KnoxParachute](https://github.com/fb1cc8d3/KnoxParachute)) | à coudre, ou à trouver dans les surplus de l'armée |

**Ce mod fait le pistolet à rayons des bricoleurs** : le Pistolet à rayons rétro, monté d'après les plans d'une
revue pulp de 1954 (son infobulle : « Monté d'après les plans d'une revue pulp de 1954. »). On le trouve aussi
dans les réserves de l'armée et aux scellés de la police. Les visiteurs de Knox Visitor portent leur propre
version, bien meilleure : le Rayon du Visiteur, qui ne se trouve qu'au site du crash.

Dans la liste des mods du jeu, les trois copies s'appellent « Knox Retro Ray Gun », « Knox Ray Saber » et « Knox Ray Generator » (depuis le 01/12/2026, pour coller à la série). Leurs Mod ID ne changent pas.

**Chaque mod marche seul** : Knox Retro Ray Gun n'a besoin d'aucun des quatre autres, et rien n'y manque sans eux.
En installer plusieurs ajoute des liens :
- **la caisse « pièce à conviction K-7 »** du site du crash de Knox Visitor donne un Rayon et une Lame du Visiteur
  **par compte** en multijoueur, directement dans l'inventaire (un de chaque par monde en solo), et **un seul Cœur
  par monde** ; elle donne aussi des cellules pour les autres mods de la série installés : 3 à 5 cellules
  d'énergie de Knox Retro Ray Gun (`RetroRayGun.EnergyCell`), 1 à 2 cellules de Knox Ray Saber (`PlasmaSaber.SaberCell` :
  le mod a changé de nom, pas ses objets), 1 à 2 cellules à rayons de Knox Ray Generator (`RayGenerator.RayCell`) ;
- **Knox Ray Generator accepte les cellules d'énergie de Knox Retro Ray Gun**, une cellule chacune (option
  `RayGunCells` de Knox Ray Generator, activée par défaut) ; il **refuse la cellule de Knox Ray Saber**, qui se
  recharge sur le chargeur de batterie du jeu : ce générateur peut alimenter le chargeur, et l'accepter en ferait
  un générateur sans fin ;
- **les papiers de l'histoire**, dans Knox Visitor, expliquent d'où viennent les copies : la revue de 1954 qui
  apprend à monter un pistolet à rayons, le jouet rouge « de l'armée » laissé chez un prêteur sur gages, les
  projecteurs XM-58 de l'armée, « copies de l'objet 57-E ».

Knox Parachute n'a pas encore de lien en jeu avec les autres mods.

⏳ Ces liens sont écrits dans Knox Visitor 0.1.0 et Ray Generator 0.1.0, mais pas encore essayés en jeu.

**Ce qui a déménagé.** Retro Ray Gun 0.3.0 contenait lui-même le crash de la soucoupe : le site (« Secteur 7 », devenu la « Zone Juliette »), le pistolet d'origine (le « pistolet de politesse », devenu le Rayon du Visiteur) et les six papiers de l'histoire. En 0.4.0, tout cela est passé dans Knox Visitor ; Retro Ray Gun garde le pistolet rouge, ses cellules, leur boîte, la revue, les recettes, le butin et l'effet du rayon.

L'histoire est originale, dans l'esprit des films de soucoupes volantes des années 1950 : rien n'est repris d'un
film, d'une série, d'un livre ou d'un jeu.

## Installer

1. Le mod n'est pas encore sur le Workshop. Copier le dossier `mod/Contents/mods/RetroRayGun` (avec ses sous-dossiers `common/` et `42/`) dans `Zomboid/mods/` : `C:\Users\<nom>\Zomboid\mods\` sous Windows, `~/Zomboid/mods/` sur Mac et Linux. On doit obtenir `Zomboid/mods/RetroRayGun/42/mod.info`.
2. Menu principal > **Mods** : cocher **Knox Retro Ray Gun**. Pour une partie existante : **Charger** > choisir la partie > « Choisir les mods ».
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
| **Boîte de cellules d'énergie** | À côté d'un pistolet à rayons trouvé | camp militaire ou prêteur : 1 fois sur 4 ; comptoir de BD ou laboratoire : ≈ 27 % | — |
| | Bureaux et autres meubles des laboratoires | les 13 laboratoires du pistolet | ≈ 0,8 % |
| | Réserves des camps militaires | mêmes camps que le pistolet | ≈ 0,2 % |
| **Récits palpitants du pistolet à rayons, vol. 1** | Présentoirs à magazines des magasins de BD | les 4 magasins de BD ci-dessus | ≈ 1,9 % (1er présentoir), 1,4 % (2e), 0,9 % (3e) |
| | Étagère de science-fiction des librairies : une par pièce de librairie, environ 1 étagère sur 11 | 20 librairies : Louisville (11, dont une au 7e étage de la tour du magasin de BD), Rosewood (2), Brandenburg, Fallas Lake, Muldraugh (Wilson St), Riverside, Valley Station, West Point (Main St), et une hors ville vers Valley Station | ≈ 4,7 % sur cette étagère |
| | Bureaux et autres meubles des laboratoires | les 13 laboratoires du pistolet | ≈ 0,4 % |
| | Cartons et caisses de vieux magazines des maisons (salle de bain, chambre, grenier, garde-meuble…) | partout | 0,02 à 0,25 % |

Un pistolet trouvé dans un camp militaire ou chez le prêteur est vide. Au comptoir d'un magasin de BD ou dans un laboratoire, il est parfois chargé, avec une boîte ou 1 à 4 cellules à côté. L'option « Multiplicateur de butin du pistolet à rayons » multiplie les chances des listes de butin, pas celles de la boîte ou des cellules posées à côté d'un pistolet, qui sont fixées par le jeu.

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

### Options de partie

Page **Knox Retro Ray Gun** des options de la partie (le jeu affiche aussi le minimum, le maximum et la valeur par défaut).

| Option | Par défaut | Min | Max | Effet |
|---|---|---|---|---|
| Un tir tue un zombie | activée | — | — | Un tir qui porte tue le zombie, quelle que soit sa santé, même dans un bras ou une jambe. Désactivée : dégâts normaux. Une partie créée avant la 0.2.8 la reçoit activée (⏳ pas testé en jeu). |
| Chance de désintégration (%) | 10 | 0 | 100 | Avec « Un tir tue un zombie » : part des zombies tués par le rayon qui tombent avec l'effet de désintégration. Sans : chance qu'un tir qui blesse un zombie le désintègre (le tue d'un coup). |
| Multiplicateur de dégâts du pistolet à rayons | 1,0 | 0,25 | 3,0 | Multiplie les dégâts du pistolet. Un pistolet déjà existant est mis à jour quand on le prend en main. Avec « Un tir tue un zombie », ne change rien contre les zombies. |
| Multiplicateur de butin du pistolet à rayons | 1,0 | 0 | 5,0 | Multiplie la fréquence du pistolet, des cellules, de la boîte et de la revue. 0 = jamais (⏳ pas testé en jeu). |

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
- **Précision.** La précision de départ du pistolet est 90 (script `HitChance`), sous le plafond du jeu de 95 ; s'y ajoutent la compétence Visée (+4 par niveau) et les malus de distance, de mouvement, de lumière et de panique (vérifié : `CombatManager.calculateHitChanceData`, `CombatConfigKey.MAXIMUM_START_TO_HIT_CHANCE`). Un pistolet sauvegardé garde sa propre précision (vérifié : `HandWeapon.save`, `HandWeapon.load`) : ceux d'avant la 0.2.8 ont encore 50, et le mod les passe à 90 quand on les prend en main (`OnEquipPrimary`).
- **Désintégration, option « Un tir tue un zombie » désactivée** (comme avant la 0.2.8).
  1. `OnWeaponHitCharacter` arrive avant que le jeu retire les dégâts (vérifié : `IsoGameCharacter.Hit`, 42.22.2). Le mod y fait le tirage et note la santé du zombie.
  2. À l'image suivante (`OnTick`) : si la santé a baissé, le tir a porté, et le mod appelle `zombie:Kill(arme, tireur)` puis ajoute le zombie au compteur du tireur (`Kill` ne le fait pas, vérifié : `IsoGameCharacter.Kill`). Si la santé n'a pas bougé, le jeu a ignoré le tir (vérifié : `CombatManager.getHitData`) : rien ne se passe.
  3. Seul le côté qui contrôle le zombie le tue : `zombie:isLocal()`, toujours vrai en solo. `isRemoteZombie()` ne convient pas : il vaut vrai en solo, faute de propriétaire réseau (❌ en 0.2.4, corrigé en 0.2.5 ; vérifié : `NetworkZombieComponent.isRemote`, `NetworkComponent.isLocal`).
  4. Le Lua du jeu (Kahlua) n'a pas `next()` : le mod compte lui-même les zombies en attente (❌ en 0.2.2, corrigé en 0.2.3).
- **Éclairs verts.** Une lumière `IsoLightSource` ajoutée avec `getCell():addLamppost()` puis retirée après 140 ms (tir), 220 ms (mort) ou 380 ms (désintégration). Le pistolet n'a pas de flamme de tir (pas de `MuzzleFlashModelKey`), mais le jeu ajoute toujours sa propre lumière de tir : l'éclair vert s'y ajoute (vérifié : `EffectsManager.startMuzzleFlash`).
- **Multiplicateur de dégâts.** Au démarrage, le mod change les dégâts du script de l'arme (`DoParam`). Un pistolet déjà sauvegardé garde ses propres dégâts (vérifié : `HandWeapon.save`) : le mod les met à jour quand on le prend en main (`OnEquipPrimary`). ✅ testé en 0.2.6 (pistolet à rayons). Avec « Un tir tue un zombie », il ne compte plus contre les zombies.
- **Butin.** Les objets sont ajoutés aux listes `ProceduralDistributions` à `OnPreDistributionMerge`. Quand les options de la sauvegarde sont connues (`OnInitGlobalModData`), le mod remet ses lignes avec le bon multiplicateur et relance `ItemPickerJava.Parse()` (vérifié : ordre de `IsoWorld.init`).
  - Une liste ne sert que si une pièce de la carte la tire (`Distributions.lua`). `LaboratoryLockers`, utilisée jusqu'en 0.2.6, n'est tirée par aucune pièce en 42.22.2 : les laboratoires ne donnaient rien. Depuis la 0.2.7, le mod utilise `TestingLab`, la liste des pièces `laboratory` (❌ en 0.2.6, corrigé en 0.2.7 ; vérifié : `Distributions.lua`, jar, `pz_where.py`).
  - La revue était dans `BookstoreMisc`, qui passe après onze listes obligatoires des librairies : 0 % sur les trois premières étagères. Depuis la 0.2.7, elle est sur l'étagère de science-fiction (`BookstoreFantasySciFi`, une par pièce de librairie), avec le poids des magasins de BD (2).
  - Un pistolet trouvé hors réserve d'armes (laboratoire, comptoir de BD) est chargé ou accompagné de munitions 9 fois sur 10 au plus ; en réserve d'armes (`gunStorage`), il est vide (vérifié : `ItemPickerJava.doRollItemInternal`).
- **Revue.** Comme les revues du jeu, elle appelle `ItemCodeOnCreate.onCreateRecipeMagazine` à sa création, qui note son titre (`literatureTitle`). Une fois lue, le menu propose « Relire » (« Lu(e) récemment »), et la relire ne réduit plus l'ennui ni le stress. Une revue créée avant la 0.2.7 n'a pas ce titre. La coche sur l'icône, elle, vient des recettes déjà connues (vérifié : `ISReadABook.lua`, `IsoGameCharacter.ReadLiterature`, `ISInventoryPane.lua` ; ⏳ pas testé en jeu).
- **Recettes.** Pour une entrée qui se vide (pile, batterie), le nombre compte des utilisations : `71 [Base.Battery]` = la moitié d'une pile (`UseDelta 0.007`), `2000` = 2 % d'une batterie de voiture (`UseDelta 0.00001`). Les 2 piles de l'assemblage portent `ItemCount` : ce sont des piles entières (vérifié : `InputScript.isUsesPartialItem`). Le double-clic sur la boîte demande le nom complet de la recette, `RetroRayGun.RRG_OpenEnergyCellBox` (❌ en 0.1.0, corrigé en 0.2.0).
- **Modèle 3D, texture et icônes** (refaits en 0.4.1, ⏳ pas encore vus en jeu).
  1. Le pistolet est construit par `make_model.py` dans le repère du Pistolet M9 du jeu (`M9_Pistol.x`) : la crosse est au même endroit, l'axe du canon à la même hauteur. Les points d'attache de `RRG_Models.txt` (`Bip01_Prop2` dans la main, `world` au sol, `muzzle` au bout du canon) sont donc repris tels quels. En 0.4.1, la boîte qui entoure le modèle n'a pas bougé (vérifié : même boîte au dixième de millimètre près, bout du canon toujours à 0,147 m) : les points d'attache restent bons.
  2. Avant la 0.4.1, la texture était une palette : chaque couleur dépendait seulement de l'orientation de la face. Maintenant, chaque pièce a sa propre place dans la texture, à l'échelle (`texkit.py`), soit 330 pixels par mètre dans une texture de 128 x 128. La Machette du jeu est à 294 pixels par mètre.
  3. La texture est peinte pixel par pixel :
     - la couleur de la matière ;
     - des reflets en bandes sur le métal ;
     - l'usure des arêtes, les éclats et les rayures ;
     - la crasse dans les creux, calculée par l'occlusion ambiante ;
     - un grain fin.
  4. Le maillage est allégé de 2 672 à 920 triangles :
     - 12 côtés au lieu de 16 ;
     - les faces cachées dans une autre pièce sont retirées ;
     - les bagues de la crosse et du canon, en relief de moins de 2 mm, sont maintenant peintes.

     Les armes du jeu en ont le plus souvent de 80 à 558, et 936 au plus.
  5. Les icônes du pistolet et de la cellule sont dessinées en pixel art à partir du modèle (`icone.py`) :
     - 3 ou 4 tons par matière, pris dans la texture ;
     - un contour sombre de 1 pixel ;
     - pas de pixel à moitié transparent.

     `icon.png` (64 x 64, l'image du mod dans le menu Mods) est l'icône du pistolet agrandie deux fois, sans flou.
  6. La cellule, la boîte et la revue gardent les maillages du jeu (pile, boîte de balles, magazine) ; `make_assets.py` repeint leurs textures sur la même disposition que celles du jeu. Celle de la cellule suit la disposition relevée dans le maillage de la pile du jeu (`WorldItems/Battery`) par Knox Visitor (`charge_style.py`).
  7. Chaque image est mesurée par `pz_style.py` (skill `pz-mod-docs`), qui la compare aux fichiers du jeu 42.22.2 : couleurs, pixels fluo, blanc pur, grain, aplats. Le rendu au sol passe de 70 à 100 sur 100 ; toutes les mesures sont dans le [CHANGELOG](CHANGELOG.md) de la 0.4.1.
- **Sons.** Tous synthétisés par `make_assets.py`, sans enregistrement. Les sons de rechargement n'ont aucune note de musique (refaits en 0.2.6). Plusieurs `clip` dans un son = une variante au hasard.
- **Conseil de l'écran de chargement.** Le jeu prend toutes les clés de traduction qui commencent par `UI_quick_tip` : celle du mod (`UI.json`) s'y ajoute (vérifié : `GameLoadingState.loadQuickTipList`, jar 42.22.2).

## Compatibilité

- **Multijoueur** : prévu, jamais testé : voir [Multijoueur](#multijoueur). Serveur : `Mods=RetroRayGun` dans le `.ini`.
- **Partie d'avant la 0.2.8** : elle reçoit l'option « Un tir tue un zombie » activée (le jeu donne leur valeur par défaut aux options absentes de la sauvegarde, ⏳ pas testé), et ses pistolets passent à la précision 90 quand on les prend en main.
- **Partie de la 0.3.0** : les pistolets de politesse et les papiers de l'histoire n'existent plus dans ce mod : ils disparaissent de la partie (comme les objets d'un mod retiré). Le site déjà construit, fait de tuiles du jeu, reste en place avec ses cellules ; la marque « Secteur 7 » de la carte risque d'afficher sa clé brute (`IGUI_RRG_MapNote`) : on peut l'effacer sur la carte. Les options du site et des papiers restent dans la sauvegarde sans effet. Seules les parties de test de l'auteur sont concernées. ⏳ pas testé.
- **Partie existante** : le mod peut être ajouté en cours de partie. Les recettes sont disponibles tout de suite ; le butin n'apparaît que dans les conteneurs pas encore générés (⏳ pas testé).
- **Retirer le mod** : les objets du mod disparaissent de la partie ; les cadavres squelettes restent des squelettes, car c'est un état du jeu de base (⏳ pas testé). Faire une copie de la sauvegarde avant.
- **Ce que le mod change dans le jeu de base** : aucun fichier du jeu n'est remplacé. Le mod ajoute des lignes aux listes de butin et écoute des événements ; il ne remplace aucune fonction du jeu. Ses fichiers de traduction portent les mêmes noms que ceux du jeu, mais le jeu les fusionne : le journal les signale comme « overrides » sans conséquence (vérifié : `Translator.loadFiles` → `tryFillMapFromMods`, 42.22.2).
- **Autres mods** : testé en même temps que le mod Ray Saber (alors appelé Plasma Saber), sans conflit (jusqu'à la 0.2.8). Fait pour aller avec Knox Visitor, facultatif (⏳ jamais testés ensemble). Tous les noms sont préfixés (`RetroRayGun.`, `RRG_`, `retroraygun:`).

## Multijoueur

**État : jamais testé à plusieurs** (⏳, version 0.4.1). Le mod est écrit pour marcher sur un serveur dédié comme dans une partie hébergée, mais rien n'a encore été vérifié en jeu à plusieurs. Le banc `dev/test_effect.lua` simule le côté joueur et le côté serveur d'un tir. Les risques connus sont listés plus bas.

Pour les joueurs, rien ne change : tout le monde doit avoir le mod, à la même version (`modversion` dans `mod.info`).

| Quoi | Qui l'exécute | Ce qui se passe à plusieurs |
|---|---|---|
| Un tir tue un zombie (santé à 0,0001 au coup, rendue si le tir est ignoré) | le serveur et chaque joueur (`shared/`) : l'événement de coup arrive chez le tireur, sur le serveur et chez les joueurs proches | le serveur applique les dégâts et tue le zombie (`die()`), puis envoie sa mort aux joueurs. Chez un joueur, le jeu ignore les dégâts d'un zombie qu'il ne contrôle pas : le mod lui rend sa santé à l'image suivante, et la mort du serveur le tue quand même (vérifié : `IsoGameCharacter.hitConsequences`, `IsoZombie.hitConsequences`, `DeadCharacterPacket.processClient`, `IsoGameCharacter.dieNetwork`). ⏳ |
| Squelette à la mort | le serveur et chaque joueur (`OnZombieDead`) | le serveur pose l'état squelette, qui fait partie des variables du zombie envoyées aux joueurs (vérifié : `NetworkZombieVariables`). ⏳ |
| Tirage de la désintégration | le serveur et chaque joueur | même résultat partout : il est calculé à partir du numéro réseau du zombie et des dégâts du coup, pas au hasard |
| Modèle, texture et icônes (0.4.1) | chaque joueur, depuis ses propres fichiers du mod | chacun voit la peinture de sa version du mod : tout le monde doit avoir la 0.4.1 pour voir la même chose. Rien ne passe par le réseau. ⏳ |
| Éclair vert et crépitement de la mort, éclair du tir | chaque joueur (`client/`), pour lui | lumières locales (`IsoLightSource`). ⚠️ Le son de la mort est joué par chaque joueur proche avec `getEmitter():playSound` (`RRG_ClientFX.lua:57`), que le jeu relaie aux voisins : chacun l'entendrait une fois par joueur proche (voir Limites connues) ⏳ |
| Désintégration, option « Un tir tue un zombie » **désactivée** | le côté qui contrôle le zombie (`isLocal()`) | ⚠️ risque : voir plus bas |
| Butin (pistolet, cellules, boîte, revue) | le serveur (`server/`) | les meubles se remplissent sur le serveur ⏳ |
| Multiplicateur de dégâts, précision des anciens pistolets | à la prise en main (`OnEquipPrimary`) | ⏳ le serveur calcule les dégâts depuis la 42.22 : un pistolet sauvegardé pourrait y garder ses anciennes valeurs |

**Pour l'administrateur du serveur** :
- `Mods=RetroRayGun` dans `Zomboid/Server/<nom du serveur>.ini` (et `WorkshopItems=` une fois le mod publié) ;
- les options de partie sont dans `Zomboid/Server/<nom du serveur>_SandboxVars.lua`, table `RetroRayGun` (`OneHitKill = true`, `DisintegrateChance = 10`, `DamageMultiplier = 1.0`, `LootMultiplier = 1.0`), ou dans les options de partie à la création du serveur ;
- anti-triche : rien à régler (le mod ne déplace pas les joueurs et ne change pas leur vitesse).

**Risques connus** (lus dans le code du jeu, ⏳ à vérifier à plusieurs) :
- option « Un tir tue un zombie » **désactivée** : la désintégration appelle `Kill` du côté qui contrôle le zombie. Sur le serveur, `isLocal()` vaut aussi vrai pour un zombie contrôlé par un joueur (`NetworkZombieManager.moveZombie`) : le serveur et le joueur pourraient tous deux appeler `Kill`, et compter le zombie deux fois. Or le jeu ne tue jamais un zombie côté joueur en multijoueur (`die()` sur le serveur, vérifié : `IsoGameCharacter.hitConsequences`). Piste : ne désintégrer que sur le serveur. Avec l'option activée (par défaut), ce chemin ne sert plus ;
- un joueur qui contrôle le zombie retire lui aussi les dégâts de sa copie (sans la tuer). Si le serveur ignorait ce tir alors que ce joueur l'applique, sa copie resterait à 0 de santé, vivante, jusqu'à ce que le serveur la corrige ;
- les autres joueurs ne voient probablement pas l'éclair vert du tir ;
- un pistolet sauvegardé avant la 0.2.8 : sa nouvelle précision et le multiplicateur de dégâts sont posés à la prise en main, peut-être seulement chez le joueur.

**Tester à plusieurs** :
1. Menu principal > **Héberger** (un vrai serveur, mais l'hôte est administrateur et l'anti-triche est coupé), avec le mod coché ; lancer le jeu en `-debug` pour avoir les lignes `[RetroRayGun]`.
2. Un deuxième ordinateur rejoint la partie, avec le même mod copié dans son `Zomboid/mods/`.
3. À vérifier, pour chacun des deux joueurs : un tir dans un bras, une jambe, la tête tue le zombie ; le cadavre est un squelette chez les deux ; le zombie compte une seule fois dans les tués du tireur ; avec « Chance de désintégration » à 100, l'effet se voit chez les deux ; avec « Chances d'infliger des dégâts », un tir raté laisse le zombie vivant chez les deux ; option désactivée : la désintégration ne compte pas le zombie deux fois. Le son de la mort d'un zombie tué par le rayon s'entend-il deux fois quand les deux joueurs sont proches ?
4. Lire `~/Zomboid/console.txt` sur chaque ordinateur, et le journal du serveur.

## Limites connues

- Un zombie touché par le rayon qui meurt ensuite sans nouveau coup d'arme (feu, chute…) devient quand même squelette (⏳).
- ⚠️ Multijoueur, depuis la 0.2.x : le son de la mort d'un zombie tué par le rayon est joué par chaque joueur proche avec `getEmitter():playSound` (`RRG_ClientFX.lua:57`), que le jeu relaie aux voisins (règle du skill `pz-mod-docs`, `references/multijoueur.md` § 3) : il serait entendu une fois par joueur proche. Correction à étudier : le jouer seulement en local (l'émetteur d'un personnage a `playSoundImpl(nom, objet)`, à vérifier dans le jeu). ⏳ à confirmer en jeu.
- Pas encore testé en jeu : la nouvelle peinture de la 0.4.1 (pistolet en main et au sol, tir depuis le bout du canon, cellule au sol, boîte, revue, icônes), le chargement de la 0.4.0 (mod allégé), « Un tir tue un zombie » et la précision 90 (0.2.8), les recettes d'assemblage et de cellules, la réparation, le rangement dans une boîte, le multiplicateur de butin, l'apprentissage à Électricité 8 et par recherche, le butin des laboratoires et des librairies (0.2.7), « Relire » sur la revue (0.2.7).

## Langues

| Langue | Code | Fichiers |
|---|---|---|
| Français | FR | `mod/.../42/media/lua/shared/Translate/FR/` (`ItemName`, `Recipes`, `Tooltip`, `Sandbox`, et `UI` pour l'écran de chargement) |
| Anglais | EN | `mod/.../42/media/lua/shared/Translate/EN/` (mêmes fichiers) |

## Questions fréquentes

- **Je ne trouve jamais le pistolet.** Il est rare : voir « Où le trouver ». Le plus simple est souvent de le fabriquer. L'option « Multiplicateur de butin du pistolet à rayons » le rend plus fréquent (dans une nouvelle partie, ou pour les conteneurs pas encore générés).
- **Mes tirs touchent mais le zombie ne bronche pas.** C'est l'option du jeu « Chances d'infliger des dégâts » : un tir qui rate son jet de précision touche à l'écran sans faire de dégâts, et ce tir-là ne tue pas. C'est la même chose pour toutes les armes à feu du jeu. Avec sa précision de 90, le pistolet à rayons rate rarement, sauf de loin, en courant, dans le noir ou paniqué.
- **Le pistolet est trop fort.** Désactiver « Un tir tue un zombie » dans les options de partie : il fait alors ses dégâts normaux (2 à 3 tirs au corps).
- **Je n'ai jamais vu de désintégration.** Par défaut, 1 zombie sur 10 tué par le rayon tombe avec l'effet de désintégration (éclair et crépitement plus longs). Pour la voir à coup sûr, mettre « Chance de désintégration (%) » à 100 dans une nouvelle partie.
- **Où sont passés le site du crash et le pistolet de politesse ?** Dans le mod Knox Visitor, depuis la 0.4.0 : voir [La série Knox Visitor](#la-série-knox-visitor).
- **Puis-je retirer le mod ?** Oui, mais ses objets disparaissent de la partie. Faire une copie de la sauvegarde avant.

## Signaler un bug

Donner la version du jeu, la version du mod (`modversion` dans `mod.info`), la liste des mods actifs, et les lignes autour de l'erreur dans `~/Zomboid/console.txt`. Essayer d'abord avec ce mod seul. Le mod y écrit ses propres lignes `[RetroRayGun]` : deux au chargement du butin, et, avec le jeu lancé en `-debug`, deux par coup du pistolet (« hit zombie… » puis « one-hit kill: health … -> 0.0001 »), et « one-hit kill cancelled » quand le jeu a ignoré le tir.

**Astuce pour le mode debug.** Avec `-debug`, Ctrl+A et Ctrl+D sont des raccourcis cachés du jeu : apparition d'un taureau (plante en solo) et mort instantanée. Si Ctrl sert à viser, visez au clic droit.

## Pour développer

| Chemin | Rôle |
|---|---|
| `mod/` | le mod, au format d'un élément du Workshop (`workshop.txt`, `preview.png`, `Contents/mods/RetroRayGun/42/...`) |
| `mod/.../42/media/registries.lua` | déclare la munition `retroraygun:energy_cell` |
| `mod/.../42/media/scripts/RetroRayGun/` | objets, recettes, réparation, sons, modèles |
| `mod/.../42/media/lua/shared/RetroRayGun/RRG_Effect.lua` | effet du rayon (un tir tue, squelette, désintégration), précision des anciens pistolets et multiplicateur de dégâts |
| `mod/.../42/media/lua/client/RetroRayGun/RRG_ClientFX.lua` | éclairs verts et son de désintégration |
| `mod/.../42/media/lua/server/RetroRayGun/RRG_Loot.lua` | butin du pistolet, des cellules, de la boîte et de la revue |
| `mod/.../42/media/sandbox-options.txt` | options de partie |
| `make_model.py` | le constructeur du pistolet : génère le modèle 3D (`.x`), sa texture peinte et les icônes du pistolet et de la cellule ; style A « émail passé » par défaut (`--style=B` ou `--style=C` pour les deux autres variantes montrées au joueur) |
| `texkit.py`, `icone.py`, `rendu3d.py` | utilisés par `make_model.py` : uv dépliées et peinture de la texture ; icônes en pixel art ; petit moteur de rendu des icônes |
| `make_assets.py` | génère les icônes de la boîte et de la revue, les textures de la cellule, de la boîte et de la revue, `icon.png`, l'affiche, l'aperçu et les sons |
| `preview_model.py` | dessine un modèle `.x` en image, texture lissée comme en jeu, pour le vérifier sans Blender |
| `preview_RayGun.png` | rendu du modèle actuel (même image que `docs/images/rendu_pistolet.png`) |
| `dev/` | outils de vérification : lecture du code du jeu, banc d'essai hors jeu, analyse des sons |
| `docs/outils/visuels/` | historique : outils des images de la 0.3.0 (pistolet de politesse, icônes des papiers, planches de choix), passés avec le crash dans Knox Visitor ([leur README](docs/outils/visuels/README.md)) |
| `docs/recherche/` | historique : recherches de la 0.3.0 (histoire, faisabilité du site, jeu et visuel), avec leurs croquis et leurs outils ; plan : `docs/plan_0.3.md` |
| `docs/images/` | images de ce README |
| `reports/`, `research_notes/` | recherche sur la création de mods B42, avec ses sources web |

Les scripts Python n'utilisent que Python standard (`python3 -I -B`). Le banc Lua demande un interpréteur Lua 5.3 ou plus récent (`brew install lua`), pour imiter la santé en nombre à virgule du jeu (`string.pack`).

**Installation pour le développement.** Le jeu lit le mod dans `~/Zomboid/Workshop/RetroRayGun`, un lien symbolique vers `mod/` :

```sh
ln -s "$PWD/mod" ~/Zomboid/Workshop/RetroRayGun
```

**Regénérer les fichiers** (`make_assets.py` utilise le modèle 3D et l'icône du pistolet : lancer `make_model.py` d'abord) :

```sh
python3 -I -B make_model.py mod/Contents/mods/RetroRayGun/42      # style A « émail passé », celui du mod
python3 -I -B make_assets.py mod/Contents/mods/RetroRayGun mod
python3 -I -B preview_model.py mod/Contents/mods/RetroRayGun/42/media/models_X/RetroRayGun/RayGun.x \
    mod/Contents/mods/RetroRayGun/42/media/textures/RetroRayGun/RayGun.png preview_RayGun.png
```

Options du constructeur `make_model.py` :
- `--style=A` (par défaut), `--style=B` (« tôle écaillée ») ou `--style=C` (« bakélite ») : les trois variantes montrées au joueur le 01/12/2026. Seule A est dans le mod.
- `--sortie=<dossier>` : écrit `RayGun.x` et `RayGun.png` dans ce dossier, pour un essai, sans toucher au mod ni aux icônes.
- `--sans-icones` : refait le modèle et la texture, pas les deux icônes.

Ces commandes redonnent les fichiers du mod à l'octet près (vérifié pour la 0.4.1 : 28 fichiers binaires).

Les fichiers de la 0.3.0 (pistolet de politesse, son icône, icônes des papiers) ne sont plus dans ce mod depuis la 0.4.0. Leurs outils restent dans [docs/outils/visuels/](docs/outils/visuels/README.md), pour l'historique : ils refont les fichiers du tag `v0.3.0`.

**Images de ce README** (`docs/images/`). Les icônes et la couverture sont agrandies sans flou avec `png_tools.py` du skill `pz-mod-docs` de Claude Code, le rendu avec `preview_model.py` (texture lissée), les cartes avec `pz_map.py` du même skill. La photo d'écran `jeu_pistolet_en_main.jpg` (test de la 0.2.0, ancienne peinture) n'est pas regénérée :

```sh
M=mod/Contents/mods/RetroRayGun/42/media/textures
X=mod/Contents/mods/RetroRayGun/42/media/models_X/RetroRayGun
PNG=~/.claude/skills/pz-mod-docs/scripts/png_tools.py
cp mod/Contents/mods/RetroRayGun/42/poster.png docs/images/affiche.png
for f in RayGun:pistolet EnergyCell:cellule EnergyCellBox:boite RayGunMagazine:revue; do
    python3 -I -B $PNG upscale $M/Item_RRG_${f%%:*}.png docs/images/icone_${f##*:}.png 4
done
python3 -I -B $PNG upscale $M/RetroRayGun/RayGunMagazine.png docs/images/couverture_revue.png 6
python3 -I -B preview_model.py $X/RayGun.x $M/RetroRayGun/RayGun.png docs/images/rendu_pistolet.png
```

Les cartes de « Où le trouver » (0.2.7) ont été dessinées par `pz_map.py` avec `--point x,y,z,libellé --by-label` et les coordonnées de « Coordonnées ».

**Avant chaque version :**
- `luac -p` sur chaque fichier Lua du mod ;
- `lua dev/test_effect.lua` doit passer (16 cas ; sans argument, il lit `mod/.../RRG_Effect.lua`) ;
- les appels Lua sont vérifiés contre Umbrella et contre les fonctions de base du jeu (Kahlua et `stdlib.lua`) ;
- les scripts sont vérifiés contre pz-scripts-data.

## Sources et outils

Toutes les sources du mod, vérifiées les 27 et 28/11/2026 avec le jeu 42.22.2. La 0.4.0 retire le site du crash, le pistolet de politesse et les papiers de la 0.3.0 (passés dans Knox Visitor), avec les sources qui ne servaient qu'à eux ; elle n'en ajoute aucune. La 0.4.1 ajoute les outils de la nouvelle peinture : le constructeur (`make_model.py`, `texkit.py`, `icone.py`, `rendu3d.py`) et la mesure du style (`pz_style.py`). Quand elles se contredisent ou se taisent, c'est le code du jeu qui a raison.

### Ressources de tiers

Aucune. Tout ce que contient `mod/` vient de ce dépôt :

- le modèle 3D du pistolet, sa texture et les icônes du pistolet et de la cellule sont générés par `make_model.py` (avec `texkit.py`, `icone.py` et `rendu3d.py`) ;
- les icônes de la boîte et de la revue, les textures de la cellule, de la boîte et de la revue, `icon.png`, l'affiche, l'aperçu et les 16 sons sont générés par `make_assets.py`. Les sons sont synthétisés en Python : aucun son enregistré ni importé ;
- les scripts, le Lua, les traductions, `mod.info` et `workshop.txt` sont écrits à la main.

Relancer ces scripts redonne les 28 fichiers binaires de `mod/` à l'octet près. Les images de ce README sont générées par les outils cités plus bas, sauf la photo d'écran du test de la 0.2.0, prise par l'auteur.

Le mod réutilise aussi des éléments du jeu, sans les copier. Il les désigne par leur nom, et le jeu les charge depuis ses propres fichiers :

| Élément du jeu | Sert à | Où dans le mod |
|---|---|---|
| Maillage `WorldItems/Battery` (la pile) | Cellule d'énergie, avec une texture du mod | `RRG_Models.txt` |
| Maillage `WorldItems/HandGunAmmoBox` (boîte de balles) | Boîte de 16 cellules, avec une texture du mod | `RRG_Models.txt` |
| Maillage `WorldItems/Magazine` | Revue posée au sol, avec une texture du mod | `RRG_Models.txt` |
| Modèle `Magazine` (maillage et texture du jeu) | Revue tenue en main | `RRG_Items.txt` (`StaticModel`) |
| Points d'attache `world` et `Bip01_Prop2` du pistolet M9 (modèle `Handgun03`) | Position du pistolet dans la main et au sol : valeurs recopiées | `RRG_Models.txt` |
| Sons `M9Break`, `M9Drop`, `BulletImpact`, `BoxOfRoundsPlaceAll`, `BoxOfRoundsPlaceOne` | Arme cassée, arme lâchée, impact, boîte posée | `RRG_Items.txt` |
| Disposition des textures `Battery.png`, `BoxOfRounds38Special.png`, `MagazineElectronics1.png` | Les textures du mod sont dessinées aux mêmes endroits, pour coller aux maillages du jeu. Celle de la pile a été relevée dans les uv de `models_X/WorldItems/Battery.fbx` (Knox Visitor, `docs/outils/visuels/charge_style.py`). Les images du jeu ne sont pas lues par les scripts. | `make_assets.py` |

Les recettes utilisent aussi des objets du jeu (pistolets, pièces électroniques, amplificateurs, ampoule, piles, batteries de voiture), ses actions (`MakingElectrical`, `OpenAmmoBox`, `PlaceAmmoInBox`) et ses animations (`Handgun`, `Run_Weapon2`).

### Documentation et API

Rangées dans `tools/`, qui n'est pas versionné : à re-télécharger sur une autre machine.

| Source | Rôle | Version |
|---|---|---|
| [Umbrella](https://github.com/PZ-Umbrella/Umbrella) | API Lua du jeu pour l'éditeur : autocomplétion et erreurs dans VS Code avec l'extension EmmyLua. `.emmyrc.json` (local, non versionné) pointe dessus. Ne signale pas les fonctions Lua standard absentes du jeu (`next`). | [release 42.22.2](https://github.com/PZ-Umbrella/Umbrella/releases) (tag 42.22.0, 9/11/2026), la même dans `tools/` |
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
| Conseil de l'écran de chargement : toutes les clés `UI_quick_tip*` | `GameLoadingState.loadQuickTipList` |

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

### Outils

Outils du dépôt, en Python standard (`python3 -I -B`) ou en Lua :

| Outil | Rôle |
|---|---|
| `make_model.py` | Constructeur du pistolet (0.4.1) : modèle 3D (`.x`) dans le repère du pistolet M9 du jeu, texture peinte, icônes du pistolet et de la cellule ; `--style=A` (par défaut), `B` ou `C` |
| `texkit.py` | Maillages aux uv vraiment dépliées (une place à l'échelle pour chaque pièce) et peinture de la texture texel par texel : matière, reflets, usure des arêtes, éclats, crasse par occlusion ambiante (grille de voxels), grain |
| `icone.py` | Icônes 32 x 32 en pixel art tirées du modèle : carte des matières, 3 ou 4 tons par matière pris dans la texture, contour sombre de 1 px, alpha tout ou rien (même méthode que l'icône de la Lame du Visiteur de Knox Visitor) |
| `rendu3d.py` | Petit moteur de rendu (caméra orthographique, éclairage de jour) utilisé par `icone.py` |
| `make_assets.py` | Génère les icônes de la boîte et de la revue, les textures de la cellule, de la boîte et de la revue, `icon.png`, l'affiche, l'aperçu et les sons (synthèse) |
| `preview_model.py` | Dessine un modèle `.x` texturé en image, texture lissée (bilinéaire) comme en jeu, pour le vérifier sans Blender |
| `dev/jdis.py` | Désassemble une méthode d'une classe du jeu : `python3 -I -B dev/jdis.py IsoZombie.class isRemoteZombie` |
| `dev/members.py` | Liste les champs et méthodes d'une classe du jeu |
| `dev/test_effect.lua` | Simule l'effet du rayon hors jeu, avec le comportement vérifié du jeu : un tir tue (santé 0,5 à 3,8, bras ou jambe, corps, tête, dégâts minuscules), tir ignoré, deux tirs, désintégration visuelle, autre arme, côtés joueur et serveur du multijoueur ; option désactivée (tir qui porte, tir ignoré, mort du tir, zombie contrôlé ailleurs) ; précision du script = celle du mod. Les bugs des 0.2.2 et 0.2.4 y échouent. Lua 5.3 ou plus récent. |
| `dev/analyse_sons.py` | Dit si un son est une note ou un bruit (part d'énergie des bandes les plus fortes) |
| `docs/outils/visuels/` | Historique (0.3.0, passé dans Knox Visitor en 0.4.0). Pistolet de politesse (`make_origin_model.py`, `icone_propre.py`), icônes des papiers (`papiers_style_c.py`), planches de choix montrées au joueur, petit moteur de rendu (`rendu3d.py`), images du README de la 0.3.0 (`rendu_deux_pistolets.py`, `plan_site.lua`, `plan_site.py`). Ils travaillent sur les fichiers du tag `v0.3.0`. Voir [leur README](docs/outils/visuels/README.md). |
| `docs/recherche/outils/` | Historique (0.3.0). `croquis_epave.py` et `croquis_pistolet.py` : croquis des pistes de l'épave et du pistolet d'origine pour les recherches (`docs/recherche/images/`), rendus maison, aucune image du jeu |

Outils de documentation, hors du dépôt (skill `pz-mod-docs` de Claude Code) :
- `pz_where.py` : liste de butin → pièces → villes et coordonnées, pour « Où le trouver » ;
- `loot_chance.py` : chance par meuble, calculée comme le jeu (choix de la liste, tirages, préréglage Apocalypse) ;
- `pz_map.py` : les cartes de « Où le trouver », dessinées depuis les fichiers de carte du jeu (`worldmap.xml`, `streets.xml`), avec `--point x,y,z,libellé --by-label` et les coordonnées de « Coordonnées » ;
- `pz_lotheader.py` : lecture des pièces de la carte ;
- `png_tools.py` : agrandit les icônes sans flou, planches d'images ;
- `pz_style.py` et son guide `references/style-pz.md` : mesurent l'esprit graphique du jeu (couleurs sourdes, pas de fluo ni de blanc pur, grain, usure), en comparant une texture, une icône ou un rendu aux fichiers du jeu 42.22.2. Ils ont servi à la peinture de la 0.4.1 ;
- `check_readme.py` : contrôle final du README.

### Recherches

Historique : ces recherches ont mené au site du crash de la 0.3.0, passé dans le mod Knox Visitor en 0.4.0. La 0.4.0 n'a pas suivi la suite de ce plan.

- [Plan des versions 0.3 et 0.4](docs/plan_0.3.md) : les choix du joueur (histoire, ampleur, épave, pistolet d'origine).
- [01 — Histoire du crash](docs/recherche/01_histoire_crash.md), [02 — Faisabilité du site](docs/recherche/02_faisabilite_site.md), [03 — Jeu et visuel](docs/recherche/03_jeu_et_visuel.md) (2026-11-29), avec leurs [croquis](docs/recherche/images/).
- **Histoire de la série** (01/12/2026) : la bible de l'histoire de la série Knox Visitor et sa relecture, faites
  par des agents et validées par le joueur (hors dépôt). Elles fixent la règle des textes : une seule promesse des
  années 50 et deux constructeurs (les bricoleurs et les visiteurs), rien de repris d'un film, d'une série, d'un
  livre ou d'un jeu. Les textes de la 0.4.3 en viennent.

### Tests en jeu

Après chaque test, ces fichiers sont lus en lecture seule. Les résultats vont dans [CHANGELOG.md](CHANGELOG.md).

| Fichier | Ce qu'on y trouve |
|---|---|
| `~/Zomboid/console.txt` | Journal de la dernière partie, avec les lignes `[RetroRayGun]` (celles des tirs en mode `-debug`) |
| `~/Zomboid/Logs/<date>_DebugLog.txt` | Le même journal, avec l'heure de chaque ligne : sert à savoir quelle version du mod était chargée |
| `~/Zomboid/Saves/<mode>/<partie>/players.db` | Recettes connues du personnage (le jeu n'écrit rien dans le journal quand on lit une revue) |
| `~/Zomboid/Saves/<mode>/<partie>/map_sand.bin` | Options de la partie |
| `~/Library/Logs/DiagnosticReports/`, `hs_err_pid*.log` (dossier `Contents/Java/` du jeu) | Rapports de plantage natif (macOS, Java) |

### Droits

© 2026 fb1cc8d3. Tous droits réservés (dépôt privé). Le mod ne contient aucune ressource de tiers. L'histoire, les personnages et les textes du mod sont originaux. Project Zomboid est un jeu de The Indie Stone ; ce mod n'est pas officiel.
