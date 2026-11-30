-- Retro Ray Gun : où trouver le pistolet, ses cellules et la revue sur la carte.
-- Chaque ligne : { poids, "NomDeLaListe" }. Plus le poids est grand, plus l'objet est fréquent.
-- Pour comparer : dans "PawnShopGunsSpecial", les armes du jeu ont un poids de 1 à 10 ;
-- les revues d'électronique du jeu ont un poids de 1 à 2.
--
-- L'option de partie « rareté » multiplie tous ces poids (0 = jamais, 1 = normal, 5 = très fréquent).
-- Les listes sont remplies au chargement du jeu, avant que les options de la sauvegarde soient
-- connues : on les remplit à nouveau ensuite si l'option a changé (même méthode que le mod
-- Legendary Tactical Weapons).

-- Une liste de butin ne sert que si une pièce du jeu la tire (media/lua/server/Items/Distributions.lua).
-- En 42.22.2, "LaboratoryLockers" n'est tirée par aucune pièce : le mod utilise "TestingLab",
-- la liste des pièces "laboratory". "BookstoreMisc" passe après d'autres listes obligatoires et ne sort
-- presque jamais : le mod utilise "BookstoreFantasySciFi", l'étagère de science-fiction des librairies.

require "Items/ProceduralDistributions"

local LOOT = {
    ["RetroRayGun.RayGun"] = {
        { 1,   "TestingLab" },             -- laboratoires (bureaux et meubles)
        { 1,   "ArmyStorageGuns" },        -- armurerie de l'armée
        { 1,   "PawnShopGunsSpecial" },    -- prêteurs sur gages
        { 0.5, "PoliceEvidence" },         -- pièces à conviction de la police
        { 0.1, "ComicStoreCounter" },      -- clin d'œil : comptoir des magasins de BD
    },
    ["RetroRayGun.EnergyCell"] = {
        { 4, "TestingLab" },
        { 3, "ArmyStorageElectronics" },
        { 2, "RadioFactoryComponents" },
        { 1, "ElectronicStoreMisc" },
    },
    ["RetroRayGun.EnergyCellBox"] = {
        { 1, "TestingLab" },
        { 1, "ArmyStorageAmmunition" },    -- munitions de l'armée
    },
    ["RetroRayGun.RayGunMagazine"] = {
        { 2,   "ComicStoreMagazines" },    -- revues des magasins de BD
        { 0.3, "MagazineRackMixed" },      -- présentoirs à magazines
        { 2,   "BookstoreFantasySciFi" },  -- étagère de science-fiction des librairies (une par pièce)
        { 0.3, "CrateMagazines" },         -- caisses de magazines
        { 0.5, "TestingLab" },
    },
}

local touched = {}
local appliedMultiplier

local function lootMultiplier()
    local m = tonumber(RetroRayGun.sandbox("LootMultiplier", 1.0)) or 1.0
    if m < 0 then m = 0 end
    return m
end

local function insertLoot(multiplier)
    if multiplier <= 0 then return end
    for fullType, entries in pairs(LOOT) do
        for _, e in ipairs(entries) do
            local list = ProceduralDistributions.list[e[2]]
            if list and list.items then
                table.insert(list.items, fullType)
                table.insert(list.items, e[1] * multiplier)
                touched[list] = true
            else
                print("[RetroRayGun] loot list not found: " .. e[2])
            end
        end
    end
end

-- Retire seulement les objets de LOOT : les objets de l'histoire ont leur propre option (RRG_LoreLoot.lua) et
-- doivent rester dans les listes quand celle-ci change.
local function removeLoot()
    for list in pairs(touched) do
        local items = list.items
        for i = #items - 1, 1, -2 do
            if type(items[i]) == "string" and LOOT[items[i]] ~= nil then
                table.remove(items, i + 1)
                table.remove(items, i)
            end
        end
    end
    touched = {}
end

local function onPreDistributionMerge()
    appliedMultiplier = lootMultiplier()
    insertLoot(appliedMultiplier)
end

local function onInitGlobalModData()
    local m = lootMultiplier()
    if m == appliedMultiplier then return end
    removeLoot()
    appliedMultiplier = m
    insertLoot(m)
    if not isClient() then
        ItemPickerJava.Parse()
    end
    print("[RetroRayGun] loot multiplier from the save options: " .. tostring(m))
end

Events.OnPreDistributionMerge.Add(onPreDistributionMerge)
Events.OnInitGlobalModData.Add(onInitGlobalModData)
