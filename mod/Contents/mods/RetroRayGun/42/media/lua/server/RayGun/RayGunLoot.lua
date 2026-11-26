-- Retro Ray Gun : où trouver le pistolet et ses cellules sur la carte.
-- Chaque ligne : { poids, "NomDeLaListe" }. Plus le poids est grand, plus l'objet est fréquent.
-- Pour comparer : dans "PawnShopGunsSpecial", les armes du jeu ont un poids de 1 à 10.

require "Items/ProceduralDistributions"

local LOOT = {
    ["RayGun.RayGun"] = {
        { 2,   "LaboratoryLockers" },      -- casiers des laboratoires
        { 1,   "ArmyStorageGuns" },        -- armurerie de l'armée
        { 1,   "PawnShopGunsSpecial" },    -- prêteurs sur gages
        { 0.5, "PoliceEvidence" },         -- pièces à conviction de la police
        { 0.1, "ComicStoreCounter" },      -- clin d'œil : comptoir des magasins de BD
    },
    ["RayGun.EnergyCell"] = {
        { 4, "LaboratoryLockers" },
        { 3, "ArmyStorageElectronics" },
        { 2, "RadioFactoryComponents" },
        { 1, "ElectronicStoreMisc" },
    },
    ["RayGun.EnergyCellBox"] = {
        { 1, "LaboratoryLockers" },
        { 1, "ArmyStorageAmmunition" },        -- munitions de l'armée
    },
}

local function insertLoot()
    for fullType, entries in pairs(LOOT) do
        for _, e in ipairs(entries) do
            local list = ProceduralDistributions.list[e[2]]
            if list and list.items then
                table.insert(list.items, fullType)
                table.insert(list.items, e[1])
            else
                print("[RetroRayGun] loot list not found: " .. e[2])
            end
        end
    end
end

Events.OnPreDistributionMerge.Add(insertLoot)
