# Retro Ray Gun

Mod pour Project Zomboid Build 42 (42.22 et plus) : un pistolet à rayons des années 50, à fabriquer ou à trouver sur la carte.

- Un zombie tué par le rayon devient un squelette, et chaque tir a une petite chance (10 % par défaut) de le désintégrer d'un coup.
- Modèle 3D et sons rétro : mise sous tension, visée, tir à vide, cellules, zap. Un éclair vert remplace la flamme des armes à poudre.
- Cellules d'énergie (fabriquées avec la charge d'une pile ou d'une batterie de voiture) et boîtes de 16.
- Une revue pulp à trouver pour apprendre à assembler le pistolet.
- Réparation avec des débris électroniques.
- Options de partie : chance de désintégration, dégâts, fréquence dans le butin.
- Traductions anglaise et française.

Pas encore publié sur le Workshop, multijoueur non testé. L'état des tests en jeu de chaque version est dans [CHANGELOG.md](CHANGELOG.md).

## Contenu

| Chemin | Rôle |
|---|---|
| `mod/` | le mod, au format d'un élément du Workshop (`workshop.txt`, `preview.png`, `Contents/mods/RetroRayGun/42/...`) |
| `mod/.../42/media/scripts/RetroRayGun/` | objets, recettes, réparation, sons, modèles |
| `mod/.../42/media/lua/shared/RetroRayGun/RRG_Effect.lua` | effet du rayon (squelette, désintégration) et multiplicateur de dégâts |
| `mod/.../42/media/lua/client/RetroRayGun/RRG_ClientFX.lua` | éclairs verts et son de désintégration |
| `mod/.../42/media/lua/server/RetroRayGun/RRG_Loot.lua` | butin |
| `mod/.../42/media/sandbox-options.txt` | options de partie |
| `make_model.py` | génère le modèle 3D du pistolet (`.x`) et sa texture |
| `make_assets.py` | génère icônes, textures de la cellule, de la boîte et de la revue, affiche, aperçu et sons |
| `preview_model.py` | dessine un modèle `.x` en image, pour le vérifier sans Blender |
| `preview_RayGun.png` | rendu du modèle actuel |
| `reports/`, `research_notes/` | recherche sur la création de mods B42 |

Les scripts n'utilisent que Python standard.

## Installation pour le développement

Le jeu lit le mod dans `~/Zomboid/Workshop/RetroRayGun`. Ce dossier est un lien symbolique vers `mod/` :

```sh
ln -s "$PWD/mod" ~/Zomboid/Workshop/RetroRayGun
```

## Regénérer les fichiers

```sh
python3 -I make_model.py mod/Contents/mods/RetroRayGun/42
python3 -I make_assets.py mod/Contents/mods/RetroRayGun mod
python3 -I preview_model.py mod/Contents/mods/RetroRayGun/42/media/models_X/RetroRayGun/RayGun.x \
    mod/Contents/mods/RetroRayGun/42/media/textures/RetroRayGun/RayGun.png preview_RayGun.png
```

`make_assets.py` utilise le modèle 3D : lancer `make_model.py` d'abord.

## Sources et outils

Ils sont rangés dans `tools/`, qui n'est pas versionné : à re-télécharger sur une autre machine.

| Outil | Rôle | Dans `tools/` |
|---|---|---|
| [Umbrella](https://github.com/PZ-Umbrella/Umbrella) (version 42.22.0) | API Lua du jeu pour l'éditeur : autocomplétion et erreurs dans VS Code avec l'extension EmmyLua. `.emmyrc.json` (local, non versionné) pointe dessus. | `Umbrella/` |
| [PZ-API-Docs](https://pz-wiki-modding.github.io/PZ-API-Docs/) et ses données [pz-scripts-data](https://github.com/PZ-Wiki-Modding/pz-scripts-data) | Chaque clé de script (objets, recettes, sons, modèles…), avec les clés obsolètes ou inutiles. Données générées pour la 42.21. | `PZ-API-Docs/` |
| [ZomboidDecompiler](https://github.com/demiurgeQuantified/ZomboidDecompiler) | Transforme le Java du jeu en code lisible. Téléchargé, pas encore lancé. | `ZomboidDecompiler/` |
| [PZwiki](https://pzwiki.net/wiki/Modding) | Guides de modding. Bloque la lecture automatique, à consulter dans le navigateur. | — |
| Fichiers du jeu | Scripts vanilla (`media/scripts/generated/`), Lua (`media/lua/`), `projectzomboid.jar`. La référence en dernier ressort. | — |

Avant chaque version, le Lua du mod a été vérifié contre Umbrella (tous les appels existent en 42.22), et les scripts contre pz-scripts-data.

## Notes techniques

- **Jamais de squelette vivant.** Quand on vise avec une arme à feu, le moteur suit 35 os par zombie, alors que le modèle squelette du jeu en a 45. Viser un squelette vivant fait planter le jeu (`libPZBullet`). Le mod ne transforme donc les zombies qu'au moment de leur mort.
- **Désintégration.** Le tirage se fait dans `OnWeaponHitCharacter`, qui se déclenche avant l'application des dégâts. La décision attend le tick suivant :
  - si la santé du zombie a baissé, le tir a porté : `zombie:Kill(arme, tireur)` le tue comme le jeu le ferait ;
  - sinon, c'est un tir dont le jeu a ignoré les dégâts (option « Les armes à feu utilisent une chance de dégâts »), et rien ne se passe.
- **Lua du jeu.** Le jeu utilise Kahlua, un Lua 5.1 incomplet : il n'a pas la fonction standard `next()`, par exemple, et Umbrella ne le signale pas. En cas de doute, chercher le nom de la fonction dans les classes `se/krka/kahlua/stdlib/` de `projectzomboid.jar`.
- **Mode debug.** Avec `-debug`, Ctrl+A et Ctrl+D sont des raccourcis cachés du jeu : apparition d'un taureau (plante en solo) et mort instantanée. Si Ctrl sert à viser, visez au clic droit.
