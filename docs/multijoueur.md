# Multijoueur : qui exécute quoi

Le résumé pour les joueurs et l'administrateur est dans « Multijoueur » du [README](../README.fr.md). Règles du jeu
suivies : celles du skill `pz-mod-docs` (`references/multijoueur.md`, jeu 42.22.2).

## État

**Jamais essayé à plusieurs** (versions 0.4.1 à 0.5.1). Le mod est écrit pour marcher sur un serveur dédié comme dans
une partie hébergée (« Héberger »), mais rien n'a encore été vérifié en jeu à plusieurs. Tous les essais en jeu du
CHANGELOG sont en solo. Hors jeu, le banc `dev/test_effect.lua` simule le côté joueur et le côté serveur d'un tir ;
`dev/test_1954.lua` simule aussi, pour les deux armes, le crépitement de la mort chez un joueur (0.5.1). Les risques
connus sont listés plus bas.

Pour les joueurs, rien ne change : tout le monde doit avoir le mod, à la même version (`modversion` dans `mod.info`).
Depuis la 0.5.1, à deux joueurs proches, chacun entend **une seule fois** le crépitement d'un zombie tué par le rayon
(avant, deux fois).

## Qui exécute quoi

| Quoi | Qui l'exécute | Ce qui se passe à plusieurs |
|---|---|---|
| Un tir tue un zombie (santé à 0,0001 au coup, rendue si le tir est ignoré) | le serveur et chaque joueur (`shared/`) : l'événement de coup arrive chez le tireur, sur le serveur et chez les joueurs proches | le serveur applique les dégâts et tue le zombie (`die()`), puis envoie sa mort aux joueurs. Chez un joueur, le jeu ignore les dégâts d'un zombie qu'il ne contrôle pas : le mod lui rend sa santé à l'image suivante, et la mort du serveur le tue quand même (vérifié : `IsoGameCharacter.hitConsequences`, `IsoZombie.hitConsequences`, `DeadCharacterPacket.processClient`, `IsoGameCharacter.dieNetwork`). ⏳ |
| Squelette à la mort | le serveur et chaque joueur (`OnZombieDead`) | le serveur pose l'état squelette, qui fait partie des variables du zombie envoyées aux joueurs (vérifié : `NetworkZombieVariables`). ⏳ |
| Tirage de la désintégration | le serveur et chaque joueur | même résultat partout : il est calculé à partir du numéro réseau du zombie et des dégâts du coup, pas au hasard |
| Modèle, texture et icônes (0.4.1) | chaque joueur, depuis ses propres fichiers du mod | chacun voit la peinture de sa version du mod : tout le monde doit avoir la même version pour voir la même chose. Rien ne passe par le réseau. ⏳ |
| Éclair vert et crépitement de la mort, éclair du tir | chaque joueur (`client/`), pour lui | lumières locales (`IsoLightSource`). Le crépitement (0.5.1) est joué par chaque joueur qui reçoit la mort du zombie, pour lui seul : un émetteur libre du monde posé sur le zombie et `playSoundImpl("RRG_Disintegrate", false, nil)` (`RRG_ClientFX.lua`, `RRG.onSkeletonized`), qui n'envoie rien sur le réseau (vérifié : `IsoWorld.getFreeEmitter`, `FMODSoundEmitter.playSoundImpl` → `playClip`). Jusqu'à la 0.5.0, `zombie:getEmitter():playSound` l'envoyait aussi aux joueurs proches (`FMODSoundEmitter.playSound` → paquet `PlaySound`, relayé par `PlaySoundPacket.processServer`), qui jouaient déjà le leur : deux crépitements à deux. Même chemin pour le pistolet de 1954 (`OnZombieDead` → `RRG.onSkeletonized`). C'est la méthode du Rayon du Visiteur de Knox Visitor et du bip de sa balise. ⏳ |
| Désintégration, option « Un tir tue un zombie » **désactivée** | le côté qui contrôle le zombie (`isLocal()`) | ⚠️ risque : voir plus bas |
| Butin (pistolet, cellules, boîte, revue, pistolet de 1954 inachevé) | le serveur (`server/`) | les meubles se remplissent sur le serveur ; le serveur seul relit le butin quand l'option de butin change (`ItemPickerJava.Parse`, pas chez un joueur ; vérifié par `dev/test_1954.lua`) ⏳ |
| Pistolet de 1954 : le rayon (0.5.0) | les mêmes chemins que le pistolet à rayons (`shared/`, `client/`) | il passe par `RRG.isRayWeapon` : un tir tue, squelette, désintégration, éclair vert, exactement comme ci-dessus. Le banc simule le côté joueur (santé rendue, puis la mort envoyée par le serveur garde l'effet) et le côté serveur (tué par le jeu) avec cette arme ⏳ |
| Finir le pistolet de 1954 (0.5.0), autres recettes, réparation | la recette du jeu (`craftRecipe`, `fixing`), comme toutes les recettes | aucun code Lua, aucune donnée de partie : la fabrication passe par le chemin normal du jeu en multijoueur ⏳ |
| Modèles, textures, icônes du pistolet de 1954 | chaque joueur, depuis ses fichiers du mod | tout le monde doit avoir la même version du mod pour voir le même jouet ⏳ |
| Multiplicateur de dégâts, précision des anciens pistolets | à la prise en main (`OnEquipPrimary`) | ⏳ le serveur calcule les dégâts depuis la 42.22 : un pistolet sauvegardé pourrait y garder ses anciennes valeurs |

## Pour l'administrateur du serveur

- `Mods=RetroRayGun` dans `Zomboid/Server/<nom du serveur>.ini` (et `WorkshopItems=` une fois le mod publié) ;
- les options de partie sont dans `Zomboid/Server/<nom du serveur>_SandboxVars.lua`, table `RetroRayGun`
  (`OneHitKill = true`, `DisintegrateChance = 10`, `DamageMultiplier = 1.0`, `LootMultiplier = 1.0`), ou dans les
  options de partie à la création du serveur ;
- anti-triche : rien à régler (le mod ne déplace pas les joueurs et ne change pas leur vitesse).

## Risques connus

Lus dans le code du jeu, ⏳ à vérifier à plusieurs :

- option « Un tir tue un zombie » **désactivée** : la désintégration appelle `Kill` du côté qui contrôle le zombie.
  Sur le serveur, `isLocal()` vaut aussi vrai pour un zombie contrôlé par un joueur
  (`NetworkZombieManager.moveZombie`) : le serveur et le joueur pourraient tous deux appeler `Kill`, et compter le
  zombie deux fois. Or le jeu ne tue jamais un zombie côté joueur en multijoueur (`die()` sur le serveur, vérifié :
  `IsoGameCharacter.hitConsequences`). Piste : ne désintégrer que sur le serveur. Avec l'option activée (par défaut),
  ce chemin ne sert plus ;
- un joueur qui contrôle le zombie retire lui aussi les dégâts de sa copie (sans la tuer). Si le serveur ignorait ce
  tir alors que ce joueur l'applique, sa copie resterait à 0 de santé, vivante, jusqu'à ce que le serveur la corrige ;
- les autres joueurs ne voient probablement pas l'éclair vert du tir (`OnWeaponSwingHitPoint` part chez le tireur) ;
- un pistolet sauvegardé avant la 0.2.8 : sa nouvelle précision et le multiplicateur de dégâts sont posés à la prise
  en main, peut-être seulement chez le joueur.

## Tester à plusieurs

1. Menu principal > **Héberger** (un vrai serveur, mais l'hôte est administrateur et l'anti-triche est coupé), avec
   le mod coché ; lancer le jeu en `-debug` pour avoir les lignes `[RetroRayGun]`.
2. Un deuxième ordinateur rejoint la partie, avec le même mod copié dans son dossier `Zomboid` (voir « Installer »
   dans le README).
3. À vérifier, pour chacun des deux joueurs (avec le pistolet à rayons, puis avec le pistolet de 1954) :
   - un tir dans un bras, une jambe, la tête tue le zombie ; le cadavre est un squelette chez les deux ; le zombie
     compte une seule fois dans les tués du tireur ;
   - avec « Chance de désintégration » à 100, l'effet se voit chez les deux ;
   - avec « Chances d'infliger des dégâts », un tir raté laisse le zombie vivant chez les deux ;
   - option désactivée : la désintégration ne compte pas le zombie deux fois ;
   - les deux joueurs côte à côte, l'un tue un zombie au rayon : chacun doit entendre le crépitement **une seule
     fois** (0.5.1), avec les deux armes, puis en inversant les joueurs ; le joueur 2 à 20 ou 30 cases l'entend une
     seule fois au plus ;
   - pistolet de 1954 : un joueur finit le jouet (le pistolet fini apparaît chez lui, une seule fois, et l'autre
     joueur le voit dans sa main et au sol) ; un joueur qui rejoint la partie après voit aussi le pistolet posé au
     sol ; le butin se remplit sur le serveur.
4. Lire `~/Zomboid/console.txt` sur chaque ordinateur, et le journal du serveur. Noter les résultats au CHANGELOG.
