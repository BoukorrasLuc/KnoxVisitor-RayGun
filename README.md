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
| `dev/` | outils de vérification : lecture du code du jeu, test hors jeu de l'effet du rayon, analyse des sons (voir [Sources et outils](#sources-et-outils)) |
| `reports/`, `research_notes/` | recherche sur la création de mods B42, avec ses sources web |

Les scripts Python n'utilisent que Python standard. Le test Lua demande un interpréteur Lua 5.1 ou plus récent (`brew install lua`).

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

Toutes les sources sur lesquelles le mod s'appuie. Quand elles se contredisent ou se taisent, c'est le code du jeu qui a raison.

### Documentation et API

Rangées dans `tools/`, qui n'est pas versionné : à re-télécharger sur une autre machine.

| Source | Rôle | Dans `tools/` |
|---|---|---|
| [Umbrella](https://github.com/PZ-Umbrella/Umbrella) (version 42.22.0) | API Lua du jeu pour l'éditeur : autocomplétion et erreurs dans VS Code avec l'extension EmmyLua. `.emmyrc.json` (local, non versionné) pointe dessus. Ne signale pas les fonctions Lua standard absentes du jeu (`next`). | `Umbrella/` |
| [PZ-API-Docs](https://pz-wiki-modding.github.io/PZ-API-Docs/) et ses données [pz-scripts-data](https://github.com/PZ-Wiki-Modding/pz-scripts-data) | Chaque clé de script (objets, recettes, sons, modèles…), avec les clés obsolètes ou inutiles. Données générées pour la 42.21. | `PZ-API-Docs/` |
| [ZomboidDecompiler](https://github.com/demiurgeQuantified/ZomboidDecompiler) | Transforme le Java du jeu en code lisible. Téléchargé, pas encore lancé : le code du jeu est lu avec `dev/jdis.py` à la place. | `ZomboidDecompiler/` |
| [PZwiki](https://pzwiki.net/wiki/Modding) | Guides de modding. Bloque la lecture automatique, à consulter dans le navigateur. | — |
| Rapport de recherche (`reports/`) | Création d'un mod B42 de A à Z, avec ses sources web : guides, forums de The Indie Stone, dépôts GitHub de mods. | — |

### Code du jeu (42.22.2)

Fichiers lus : scripts vanilla (`media/scripts/generated/`), Lua vanilla (`media/lua/`) et classes Java de `projectzomboid.jar`. Les classes sont lues avec `dev/jdis.py` et `dev/members.py`. Ce qui y a été vérifié :

| Comportement | Vérifié dans |
|---|---|
| Plantage en visant un squelette vivant : 35 os suivis contre 45 dans le modèle squelette | `libPZBullet` (`PZBallisticsTarget::updateSkeletonBoneTransforms`), `Male_Skeleton.x` |
| `OnWeaponHitCharacter` se déclenche avant les dégâts. Les dégâts sont retirés de la santé pendant le coup. Un coup mortel appelle aussitôt `OnZombieDead`, puis le cadavre copie l'état squelette. | `IsoGameCharacter.Hit`, `CombatManager.applyDamage`, `IsoGameCharacter.applyDamage`, `Kill`, `IsoDeadBody` |
| Dégâts ×3 à la tête et ×0,05 dans un membre, pour toute arme à feu | `CombatManager.applyRangeHitLocationDamage` |
| Tirs « ignorés » avec l'option « Les armes à feu utilisent une chance de dégâts » | `CombatManager.getHitData` |
| Une poussée utilise l'arme « mains nues » | `SwipeStatePlayer.doAttack` |
| L'événement de coup arrive aussi sur le serveur et chez les joueurs proches | `IsoGameCharacter.Hit` |
| `isRemoteZombie()` vaut vrai en solo ; `isLocal()` est la bonne fonction | `NetworkZombieComponent.isRemote`, `IsoGameCharacter.isLocal` |
| Le Lua du jeu n'a pas `next()` | `se/krka/kahlua/stdlib/BaseLib`, `TableLib` |
| Un pistolet garde ses propres dégâts dans la sauvegarde | `HandWeapon` (sauvegarde des dégâts min/max) |
| La flamme de tir utilise des textures imposées (on peut seulement la retirer) ; la couleur de la trace n'est pas modifiable | `EffectsManager` |
| Un `%` dans une traduction s'écrit `%%` | `Translator` (`String.format`) |
| Raccourcis cachés Ctrl+A, Ctrl+D… en mode `-debug` | `NetworkPlayerAI.checkDebugInput` |
| Le jeu charge les mods depuis le Workshop, les abonnements Steam et `~/Zomboid/mods` | `ZomboidFileSystem.getAllModFolders` |
| Précision de base des pistolets (`HitChance 50`), dégâts des armes | `media/scripts/generated/items/weapon.txt` |

### Mods d'autres auteurs étudiés

Lus dans le dossier du Workshop de Steam (`steamapps/workshop/content/108600/<numéro>`), sans rien en copier.

| Mod (numéro Workshop) | Ce qui a servi |
|---|---|
| Fletcher: Archery Overhaul (3813857786) | `media/registries.lua` (enregistrer un identifiant avant les scripts, B42.13+), éclair lumineux temporaire (`BlastFX.lua` : `IsoLightSource` + `addLamppost`), scripts de modèles |
| US Military Grenades [B42] (3745718141) | Éclair lumineux (`FlareHandler.lua`), scripts de modèles |
| Legendary Tactical Weapons (3689524052) | Scripts de modèles d'armes (`LTW_Models.txt`), traductions |
| ZombieBuddy (3619862853) | Lancer le jeu avec ZombieBuddy et `-debug` (son README) |
| ModTemplate (créé par le jeu dans `~/Zomboid/Workshop/ModTemplate`) | Structure d'un mod B42 et d'un élément du Workshop |

### Tests en jeu

Après chaque test, ces fichiers sont lus en lecture seule. Les résultats vont dans [CHANGELOG.md](CHANGELOG.md).

| Fichier | Ce qu'on y trouve |
|---|---|
| `~/Zomboid/console.txt` | Journal de la dernière partie, avec les lignes `[RetroRayGun]` en mode `-debug` |
| `~/Zomboid/Logs/<date>_DebugLog.txt` | Le même journal, avec l'heure de chaque ligne : sert à savoir quelle version du mod était chargée |
| `~/Zomboid/Saves/<mode>/<partie>/players.db` | Recettes connues du personnage (le jeu n'écrit rien quand on lit une revue) |
| `~/Zomboid/Saves/<mode>/<partie>/map_sand.bin` | Options de la partie |
| `~/Library/Logs/DiagnosticReports/`, `hs_err_pid*.log` | Rapports de plantage natif (macOS, Java) |

### Outils de vérification (`dev/`)

| Outil | Rôle |
|---|---|
| `dev/jdis.py` | Désassemble une méthode d'une classe du jeu : `python3 -I dev/jdis.py IsoZombie.class isRemoteZombie` |
| `dev/members.py` | Liste les champs et méthodes d'une classe du jeu |
| `dev/test_effect.lua` | Simule l'effet du rayon hors jeu (tir qui porte, tir ignoré, mort du tir, multijoueur), avec le comportement vérifié du jeu. Les bugs des 0.2.2 et 0.2.4 y échouent. |
| `dev/analyse_sons.py` | Dit si un son est une note ou un bruit (part d'énergie des bandes les plus fortes) |

Avant chaque version :
- `luac -p` sur chaque fichier Lua du mod ;
- `lua dev/test_effect.lua mod/Contents/mods/RetroRayGun/42/media/lua/shared/RetroRayGun/RRG_Effect.lua` doit passer ;
- les appels Lua sont vérifiés contre Umbrella et contre les fonctions de base de Kahlua ;
- les scripts sont vérifiés contre pz-scripts-data.

## Notes techniques

- **Jamais de squelette vivant.** Quand on vise avec une arme à feu, le moteur suit 35 os par zombie, alors que le modèle squelette du jeu en a 45. Viser un squelette vivant fait planter le jeu (`libPZBullet`). Le mod ne transforme donc les zombies qu'au moment de leur mort.
- **Désintégration.** Le tirage se fait dans `OnWeaponHitCharacter`, qui se déclenche avant l'application des dégâts. La décision attend le tick suivant :
  - si la santé du zombie a baissé, le tir a porté : `zombie:Kill(arme, tireur)` le tue comme le jeu le ferait ;
  - sinon, c'est un tir dont le jeu a ignoré les dégâts (option « Les armes à feu utilisent une chance de dégâts »), et rien ne se passe.
- **Lua du jeu.** Le jeu utilise Kahlua, un Lua 5.1 incomplet : il n'a pas la fonction standard `next()`, par exemple, et Umbrella ne le signale pas. En cas de doute, chercher le nom de la fonction dans les classes `se/krka/kahlua/stdlib/` de `projectzomboid.jar`.
- **Mode debug.** Avec `-debug`, Ctrl+A et Ctrl+D sont des raccourcis cachés du jeu : apparition d'un taureau (plante en solo) et mort instantanée. Si Ctrl sert à viser, visez au clic droit.
