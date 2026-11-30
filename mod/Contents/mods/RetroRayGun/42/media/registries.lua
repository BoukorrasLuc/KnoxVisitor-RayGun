-- Retro Ray Gun : identifiants déclarés avant que le jeu lise les scripts (obligatoire depuis la 42.13).
-- Ce fichier doit s'appeler exactement media/registries.lua.

-- Le type de munition du pistolet : "retroraygun:energy_cell" correspond à l'objet RetroRayGun.EnergyCell.
-- Le préfixe "retroraygun:" évite qu'un autre mod déclare le même identifiant.
AmmoType.register("retroraygun:energy_cell", "RetroRayGun.EnergyCell")

-- 0.3.0 : la charge interne du pistolet de politesse (RetroRayGun.CourtesyRayGun). Un type à part, pour que
-- les cellules d'énergie n'entrent jamais dans ce pistolet.
AmmoType.register("retroraygun:courtesy_charge", "RetroRayGun.CourtesyCharge")
