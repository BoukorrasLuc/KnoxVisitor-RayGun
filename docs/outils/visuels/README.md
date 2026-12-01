# Outils des images de la 0.3.0

> **Historique.** Depuis la 0.4.0, le pistolet de politesse, les papiers et le site du crash ne sont plus dans
> Retro Ray Gun : ils sont passés dans le mod Knox Visitor (où le pistolet est devenu le Rayon du Visiteur). Ces
> outils sont gardés pour l'histoire du dépôt. Les fichiers qu'ils refont, et ceux qu'ils lisent (`RRG_SiteServer.lua`
> pour `plan_site.lua`, `CourtesyPistol.x` pour `rendu_deux_pistolets.py`), sont ceux du tag `v0.3.0`
> (`git checkout v0.3.0` dans un autre dossier avant de les lancer). Les images `plan_site.png` et
> `rendu_deux_pistolets.png` ne sont plus dans `docs/images/`.

Scripts en Python standard (aucune bibliothèque à installer), à lancer avec `python3 -I -B`, depuis la racine du
dépôt. Ils ont dessiné le pistolet de politesse (version « Goutte », V1 de la direction « Nacre et verre ») et les
icônes des six papiers de l'histoire (style C « le fil vert »), choisis par le joueur sur une page de variantes.
Chaque commande ci-dessous refait **exactement** (octet pour octet) les fichiers du mod.

| Fichier du mod (`mod/Contents/mods/RetroRayGun/42/media/`) | Commande |
|---|---|
| `models_X/RetroRayGun/CourtesyPistol.x`, `textures/RetroRayGun/CourtesyPistol.png` | `make_origin_model.py 1 <dossier 42>` |
| `textures/Item_RRG_CourtesyRayGun.png` (icône retouchée en aplats) | `make_origin_model.py 1 <tmp> IconModel --epais=2.0` puis `icone_propre.py <tmp>/media/models_X/RetroRayGun/IconModel.x <tmp>/media/textures/RetroRayGun/IconModel.png <sortie.png> v1` |
| `textures/Item_RRG_{TVListing1954,PawnTicket,ArmyMemo,Sector7Report,VisitorJournal,NameBadge}.png` | `papiers_style_c.py <dossier de sortie>` |

Le reste sert aux pages de choix : variantes 2 et 3 du pistolet (`make_origin_model.py 2|3`), icône à la manière
de `make_assets.py` (`icone_pistolet.py`), styles A et B des papiers (`papiers_style_a.py`, `papiers_style_b.py`),
planches de comparaison (`planche_pistolets.py`, `planche_icones_pistolet.py`, `apercu_papiers.py`,
`vue_icones.py`), mannequin et main du rendu « en main » (`mannequin.py`), petit moteur de rendu (`rendu3d.py`,
`toile.py`, `font5x7.py`, `pixlib.py`, `png_rw.py`) et mesures (`measure.py`, `palette.py`, `asciimap.py`).

Images du README du dépôt (`docs/images/`), refaites par :

| Image | Commande |
|---|---|
| `rendu_deux_pistolets.png` (les deux pistolets à la même échelle, fond transparent) | `rendu_deux_pistolets.py <dossier media du mod> <sortie.png>` |
| `plan_site.png` (le site vu de dessus) | `lua plan_site.lua <dossier media du mod> > site.txt` (la vraie construction du mod, dans un monde simulé tout plat), puis `plan_site.py site.txt <sortie.png>` |

Repère du modèle : celui du pistolet actuel (`make_model.py`, lui-même calé sur le pistolet 9 mm du jeu), pour
garder ses points d'attache `world` et `Bip01_Prop2` (`scripts/RetroRayGun/RRG_Models.txt`, modèle
`CourtesyRayGun`).
