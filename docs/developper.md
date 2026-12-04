# Pour développer

Organisation du dépôt, installation pour le développement, commandes qui régénèrent les modèles, les images et les
sons. Les bancs d'essai et les contrôles avant une version sont dans [essais.md](essais.md).

## Le dépôt

| Chemin | Rôle |
|---|---|
| `mod/` | le mod, au format d'un élément du Workshop (`workshop.txt`, `preview.png`, `Contents/mods/RetroRayGun/42/...`) |
| `mod/.../42/media/registries.lua` | déclare la munition `retroraygun:energy_cell` |
| `mod/.../42/media/scripts/RetroRayGun/` | objets, recettes, réparation, sons, modèles |
| `mod/.../42/media/lua/shared/RetroRayGun/RRG_Effect.lua` | effet du rayon (un tir tue, squelette, désintégration), précision des anciens pistolets et multiplicateur de dégâts |
| `mod/.../42/media/lua/client/RetroRayGun/RRG_ClientFX.lua` | éclairs verts et son de désintégration |
| `mod/.../42/media/lua/server/RetroRayGun/RRG_Loot.lua` | butin du pistolet, des cellules, de la boîte, de la revue et du pistolet de 1954 inachevé |
| `mod/.../42/media/sandbox-options.txt` | options de partie |
| `mod/.../42/media/lua/shared/Translate/` | traductions (EN, FR, ES, ES_MX, ES_CL, PTBR, RU, CN) |
| `make_model.py` | le constructeur du pistolet : génère le modèle 3D (`.x`), sa texture peinte et les icônes du pistolet et de la cellule ; style A « émail passé » par défaut (`--style=B` ou `--style=C` pour les deux autres variantes montrées au joueur) |
| `texkit.py`, `icone.py`, `rendu3d.py` | utilisés par `make_model.py` : uv dépliées et peinture de la texture ; icônes en pixel art ; petit moteur de rendu des icônes |
| `make_assets.py` | génère les icônes de la boîte et de la revue, les textures de la cellule, de la boîte et de la revue, `icon.png`, l'affiche, l'aperçu et les sons |
| `preview_model.py` | dessine un modèle `.x` en image, texture lissée comme en jeu, pour le vérifier sans Blender |
| `preview_RayGun.png` | rendu du modèle actuel (même image que `docs/images/rendu_pistolet.png`) |
| `dev/blender/pistolet1954.py` | le constructeur du pistolet de 1954, dans Blender (0.5.0) : modèles 3D des deux états (`.x`), textures peintes, `.blend`, mesures (`pistolet1954_mesures.json`) et rendus (`dev/blender/rendus/`, non versionné) |
| `dev/blender/pistolet1954_images.py` | icônes 32 x 32 du pistolet de 1954 et ses images des README, depuis les rendus |
| `dev/blender/p1954/` | pièces du constructeur : `modele.py` (les pièces du jouet), `geo.py` (maillages low-poly), `peinture.py` (la texture), `xfile.py` (écriture du `.x` dans le repère du jeu), `pngio.py` |
| `dev/blender/pistolet1954.blend`, `pistolet1954_inacheve.blend` | les modèles dans Blender, à ouvrir ou retoucher |
| `dev/` | outils de vérification : lecture du code du jeu (`jdis.py`, `members.py`), bancs d'essai hors jeu, analyse des sons |
| `docs/` | la documentation technique, en français ([index](README.md)) |
| `docs/images/` | images des README et de `docs/` ; `docs/images/serie/` est écrit par `serie_sync.py` (bandeau de la série) |
| `docs/outils/visuels/` | historique : outils des images de la 0.3.0 (pistolet de politesse, icônes des papiers, planches de choix), passés avec le crash dans Knox Visitor ([leur README](outils/visuels/README.md)) |
| `docs/recherche/` | historique : recherches de la 0.3.0 (histoire, faisabilité du site, jeu et visuel), avec leurs croquis et leurs outils ; plan : [plan_0.3.md](plan_0.3.md) |
| `reports/`, `research_notes/` | recherche sur la création de mods B42, avec ses sources web |

Les scripts Python n'utilisent que Python standard (`python3 -I -B`). Les bancs Lua demandent un interpréteur Lua 5.3
ou plus récent (`brew install lua`), pour imiter la santé en nombre à virgule du jeu (`string.pack`).

## Installer le mod

**Pour le développement.** Le jeu lit le mod dans `~/Zomboid/Workshop/RetroRayGun`, un lien symbolique vers `mod/` :

```sh
ln -s "$PWD/mod" ~/Zomboid/Workshop/RetroRayGun
```

**Sans le Workshop, autre méthode.** Copier le dossier `mod/Contents/mods/RetroRayGun` (avec ses sous-dossiers
`common/` et `42/`) dans `Zomboid/mods/` : `C:\Users\<nom>\Zomboid\mods\` sous Windows, `~/Zomboid/mods/` sur Mac et
Linux. On doit obtenir `Zomboid/mods/RetroRayGun/42/mod.info`. Le jeu charge les mods depuis le Workshop, les
abonnements Steam et `~/Zomboid/mods` (`ZomboidFileSystem.getAllModFolders`).

## Regénérer les fichiers du pistolet à rayons

`make_assets.py` utilise le modèle 3D et l'icône du pistolet : lancer `make_model.py` d'abord.

```sh
python3 -I -B make_model.py mod/Contents/mods/RetroRayGun/42      # style A « émail passé », celui du mod
python3 -I -B make_assets.py mod/Contents/mods/RetroRayGun mod
python3 -I -B preview_model.py mod/Contents/mods/RetroRayGun/42/media/models_X/RetroRayGun/RayGun.x \
    mod/Contents/mods/RetroRayGun/42/media/textures/RetroRayGun/RayGun.png preview_RayGun.png
```

Options du constructeur `make_model.py` :
- `--style=A` (par défaut), `--style=B` (« tôle écaillée ») ou `--style=C` (« bakélite ») : les trois variantes
  montrées au joueur le 2026-12-01. Seule A est dans le mod.
- `--sortie=<dossier>` : écrit `RayGun.x` et `RayGun.png` dans ce dossier, pour un essai, sans toucher au mod ni aux
  icônes.
- `--sans-icones` : refait le modèle et la texture, pas les deux icônes.

Ces commandes redonnent les fichiers du mod à l'octet près (vérifié pour la 0.4.1 : 28 fichiers binaires).

## Regénérer le pistolet de 1954

Il se refait dans Blender 5.3, sans fenêtre (environ 1 min 30 avec les rendus), puis ses icônes et images (Blender
sert ici pour numpy) :

```sh
blender -b --factory-startup -P dev/blender/pistolet1954.py              # --rapide, --sans-rendus
blender -b --factory-startup -P dev/blender/pistolet1954_images.py
```

Le premier écrit `RayPistol1954.x`, `RayPistol1954Unfinished.x`, leurs textures, les deux `.blend` et
`pistolet1954_mesures.json` ; si une mesure change (bout du canon, pose au sol), reporter le nombre dans
`RRG_Models.txt` : le banc `dev/test_1954.lua` le vérifie. Le second écrit les deux icônes du jeu
(`Item_RRG_RayPistol1954*.png`) et les images `rendu_pistolet1954.png` et `pistolet1954_au_sol.png`. Jamais `-y` ni
`--enable-autoexec`.

Les fichiers de la 0.3.0 (pistolet de politesse, son icône, icônes des papiers) ne sont plus dans ce mod depuis la
0.4.0. Leurs outils restent dans [docs/outils/visuels/](outils/visuels/README.md), pour l'historique : ils refont les
fichiers du tag `v0.3.0`.

## Regénérer les images des README

Dans `docs/images/`. Les icônes et la couverture sont agrandies sans flou avec `png_tools.py` du skill `pz-mod-docs`
de Claude Code (outil de l'auteur, hors dépôt ; `SKILL` ci-dessous = son dossier), le rendu avec `preview_model.py`
(texture lissée), les cartes avec `pz_map.py` du même skill. La photo d'écran `jeu_pistolet_en_main.jpg` (test de la
0.2.0, ancienne peinture) n'est pas regénérée ; elle n'est plus utilisée.

```sh
M=mod/Contents/mods/RetroRayGun/42/media/textures
X=mod/Contents/mods/RetroRayGun/42/media/models_X/RetroRayGun
PNG="$SKILL/scripts/png_tools.py"
cp mod/Contents/mods/RetroRayGun/42/poster.png docs/images/affiche.png
for f in RayGun:pistolet EnergyCell:cellule EnergyCellBox:boite RayGunMagazine:revue; do
    python3 -I -B $PNG upscale $M/Item_RRG_${f%%:*}.png docs/images/icone_${f##*:}.png 4
done
python3 -I -B $PNG upscale $M/RetroRayGun/RayGunMagazine.png docs/images/couverture_revue.png 6
python3 -I -B preview_model.py $X/RayGun.x $M/RetroRayGun/RayGun.png docs/images/rendu_pistolet.png
python3 -I -B $PNG upscale $M/Item_RRG_RayPistol1954Unfinished.png docs/images/icone_pistolet1954_inacheve.png 4
python3 -I -B $PNG upscale $M/Item_RRG_RayPistol1954.png docs/images/icone_pistolet1954.png 4
```

Les cartes de « Où le trouver » (0.2.7) ont été dessinées par `pz_map.py` avec `--point x,y,z,libellé --by-label` et
les coordonnées de [ou-trouver.md](ou-trouver.md#coordonnées). Celle du pistolet de 1954 (`carte_pistolet1954.png`,
0.5.0) : `pz_map.py --overview --by-label --markdown`, avec les 8 prêteurs sur gages et les 4 magasins de BD de son
tableau de coordonnées.

Le bandeau de la série Knox (entre les marqueurs `KNOX-SERIES` des deux README) et ses vignettes
`docs/images/serie/*.png` sont écrits par `serie_sync.py` du même skill, depuis une source commune aux cinq dépôts :
ne pas les modifier à la main.

## README publics

`README.md` (anglais) et `README.fr.md` (français) ont les mêmes sections, les mêmes images et les mêmes chiffres. Le
technique va dans `docs/`, l'historique des versions et des essais au [CHANGELOG](../CHANGELOG.md). Contrôle :
`python3 -I -B "$SKILL/scripts/check_readme.py" .` puis `python3 -I -B "$SKILL/scripts/serie_sync.py" --check KnoxVisitor-RayGun`.
