# L'histoire du pistolet à rayons

**Attention, spoilers** : cette page cite les papiers de l'histoire du mod Knox Visitor. Le README n'en montre que
ce que disent les objets de ce mod.

## La série Knox

Dans les années 50, les revues pulp et la télé pour enfants promettaient des pistolets à rayons, des sabres à rayons
et l'énergie sans fin. Des bricoleurs en ont monté des copies qui marchent à moitié. Le 4 juillet 1993 au soir,
quelque chose est tombé dans le comté de Knox avec les vrais. La série compte **cinq mods** ; chacun marche seul.

Les vrais objets, faits par les visiteurs, sont dans le mod **Knox Visitor**, au site du crash : ils ne s'usent pas et
se rechargent seuls. Les copies humaines n'ont pas été faites d'après eux : des bricoleurs les ont montées d'après
les mêmes promesses des années 50, bien avant le 4 juillet 1993. Elles demandent des cellules et s'usent.

| La promesse des années 50 | Le vrai objet, fait par les visiteurs (Knox Visitor) | La version humaine | Mod | Comment l'obtenir |
|---|---|---|---|---|
| le pistolet à rayons (revue pulp de 1954, télé pour enfants) | **Rayon du Visiteur** | **Pistolet à rayons rétro**, à l'émail rouge passé | **Knox Retro Ray Gun** | à trouver ou à fabriquer ; marche avec des cellules d'énergie fabriquées avec une pile ou une batterie de voiture |
| le sabre à rayons (couvertures pulp) | **Lame du Visiteur** | **Sabre à rayons**, à lame blanc chaud | **Knox Ray Saber** | à trouver ou à fabriquer ; marche avec une cellule rechargée sur le chargeur de batterie du jeu |
| l'énergie sans fin (revue de bricolage) | **Cœur du Visiteur**, un seul par monde | **Générateur à rayons**, rouge et chrome | **Knox Ray Generator** | à fabriquer (recette apprise dans une revue rare, ou d'office à Électricité 8) ; marche avec des cellules à rayons |
| — | — | **Parachute** | **Knox Parachute** | à coudre, ou à trouver dans les surplus de l'armée ; le pilote de Knox Visitor en porte un |

Les liens vers les cinq mods sont dans le bandeau de la série, en tête des README.

**Ce que les mods se donnent en jeu.** La caisse « Pièces à conviction K-7 », au site du crash de Knox Visitor, donne
un Rayon et une Lame du Visiteur par compte en multijoueur (un de chaque par monde en solo) et un seul Cœur du
Visiteur par monde. Elle contient aussi des cellules pour les autres mods de la série qui sont actifs : 3 à 5
Cellules d'énergie de ce mod, 1 à 2 Cellules de sabre à rayons de Knox Ray Saber, 1 à 2 Cellules à rayons de Knox
Ray Generator (`KV_SiteServer.lua` de Knox Visitor). Le Générateur à rayons accepte les Cellules d'énergie de ce mod
(une Cellule d'énergie compte pour une Cellule à rayons) mais refuse la cellule de Knox Ray Saber : elle se recharge
sur le chargeur de batterie du jeu, que le générateur peut alimenter, et l'accepter en ferait un générateur sans fin
(`RGEN_Core.lua` de Knox Ray Generator). Knox Parachute ne connaît pas les autres mods, mais Knox Visitor s'en sert
s'il est actif : le zombie pilote porte un Parachute, et la voile du copilote est un Parachute à replier
(`KV_PilotServer.lua`, `KV_BeaconServer.lua` de Knox Visitor).

## Le pistolet à rayons des bricoleurs

**Ce mod fait le pistolet à rayons des bricoleurs** : le Pistolet à rayons rétro, monté d'après les plans d'une revue
pulp de 1954 (son infobulle : « Monté d'après les plans d'une revue pulp de 1954. »). On le trouve aussi dans les
réserves de l'armée et aux scellés de la police. La revue, *Récits palpitants du pistolet à rayons, vol. 1*, dit :
« Ses pages centrales, signées « Docteur Mardi », expliquent comment transformer un pistolet en pistolet à rayons. En
1954, personne n'y est arrivé. »

Les visiteurs de Knox Visitor portent leur propre version, bien meilleure : le Rayon du Visiteur, qui ne se trouve
qu'au site du crash. Il tire le même rayon (son code reprend celui de ce mod, sans en dépendre), mais n'a pas de
cellules : 6 charges qui reviennent seules, et il ne s'use pas.

## Le pistolet de 1954 : « Il a attendu trente-neuf ans »

Le pistolet à rayons d'un enfant, monté en 1954 sur un jouet en tôle d'après une émission de télé, et jamais fini. Le
jouet montre lui-même ce qui lui manque : « Sur un bout de ruban adhésif, au crayon : « 2 amplis ». » Le pistolet fini
dit : « Il lui manquait deux amplis. Il a attendu trente-neuf ans. »

Il fait écho à une note de l'histoire. Dans la marge du programme télé du dimanche 14 mars 1954, un papier de Knox
Visitor, l'émission « Le Club de l'espace de l'Oncle Fusée » montre « comment construire votre pistolet à rayons
d'après les plans du mystérieux Docteur Mardi (Récits palpitants du pistolet à rayons, vol. 1, 25 cents chez votre
marchand de journaux) ». Un enfant a écrit au crayon : « Marche pas. Papa dit qu'il manque deux amplis. » Beaucoup
d'enfants ont essayé après l'émission et se sont arrêtés au même endroit. Celui qu'on trouve en 1993 attend encore ses
deux amplis. Le pistolet se comprend sans Knox Visitor : son infobulle suffit.

C'est l'étape 6 de la feuille de route de l'histoire de la série. Aspect « tôle lithographiée » : un jouet en tôle
des années 50, imprimé crème, rouge passé et gris-bleu, usé jusqu'au métal ; l'enfant a riveté deux coupelles de tôle
sur le dessus, pour les amplis. Inachevé, les deux coupelles sont vides et deux fils pendent ; sur la crosse, le bout
de ruban adhésif. Terminé, un ampli rond dans chaque coupelle, comme l'Amplificateur du jeu.

![Rendu 3D du pistolet à rayons de 1954 : à gauche inachevé (deux coupelles de tôle vides, deux fils), à droite terminé (deux amplis ronds posés dans les coupelles)](images/rendu_pistolet1954.png)

## Ce que les papiers de Knox Visitor racontent des copies

Les papiers de l'histoire, dans Knox Visitor, expliquent d'où viennent les copies : la revue de 1954 qui apprend à
monter un pistolet à rayons, le jouet rouge « de l'armée » laissé chez un prêteur sur gages, les projecteurs XM-58 de
l'armée, « copies de l'objet 57-E ».

## Ce qui a déménagé

Retro Ray Gun 0.3.0 contenait lui-même le crash de la soucoupe : le site (« Secteur 7 », devenu la « Zone
Juliette »), le pistolet d'origine (le « pistolet de politesse », devenu le Rayon du Visiteur) et les six papiers de
l'histoire. En 0.4.0 (2026-11-30), tout cela est passé dans Knox Visitor ; Retro Ray Gun garde le pistolet rouge, ses
cellules, leur boîte, la revue, les recettes, le butin et l'effet du rayon. Le dépôt s'appelle depuis
`KnoxVisitor-RayGun`. Recherches et plan de cette époque : [plan_0.3.md](plan_0.3.md), [recherche/](recherche/).

**Où sont passés le site du crash et le pistolet de politesse ?** Dans le mod Knox Visitor, depuis la 0.4.0.

## Les noms

Dans la liste des mods du jeu, les trois copies s'appellent « Knox Retro Ray Gun », « Knox Ray Saber » et « Knox Ray
Generator » (depuis le 2026-12-01, pour coller à la série). Leurs Mod ID ne changent pas (`RetroRayGun`,
`PlasmaSaber`, `RayGenerator`), ni les noms des objets : l'objet de ce mod s'appelle toujours « Pistolet à rayons
rétro » (« Retro Ray Gun » en anglais).

L'histoire est originale, dans l'esprit des films de soucoupes volantes des années 1950 : rien n'est repris d'un
film, d'une série, d'un livre ou d'un jeu.
