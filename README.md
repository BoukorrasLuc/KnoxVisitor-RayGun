# Retro Ray Gun

Mod pour Project Zomboid Build 42 (42.21 et plus) : un pistolet à rayons des années 50, fabricable ou à trouver sur la carte. Les zombies touchés se changent en squelettes.

Pas encore testé en jeu ni publié sur le Workshop.

## Contenu

| Chemin | Rôle |
|---|---|
| `mod/` | le mod lui-même, au format d'un élément du Workshop (`workshop.txt`, `preview.png`, `Contents/mods/RetroRayGun/42/...`) |
| `make_assets.py` | génère les icônes, l'affiche et le son du tir |
| `make_model.py` | génère le modèle 3D (`.x`) et sa texture |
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
python3 -I make_assets.py mod/Contents/mods/RetroRayGun mod
python3 -I make_model.py mod/Contents/mods/RetroRayGun/42
python3 -I preview_model.py mod/Contents/mods/RetroRayGun/42/media/models_X/RetroRayGun/RayGun.x \
    mod/Contents/mods/RetroRayGun/42/media/textures/RetroRayGun/RayGun.png preview_RayGun.png
```
