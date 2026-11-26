-- Retro Ray Gun : identifiants déclarés avant que le jeu lise les scripts (obligatoire depuis la 42.13).
-- Ce fichier doit s'appeler exactement media/registries.lua.

-- Le type de munition du pistolet : "retroraygun:energy_cell" correspond à l'objet RetroRayGun.EnergyCell.
-- Le préfixe "retroraygun:" évite qu'un autre mod déclare le même identifiant.
AmmoType.register("retroraygun:energy_cell", "RetroRayGun.EnergyCell")
