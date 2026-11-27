-- Retro Ray Gun : l'effet du rayon et les réglages de la partie.
--
-- 1. Un zombie TUÉ par le rayon devient un squelette (son cadavre reste squelette).
-- 2. Chaque tir qui fait des dégâts a une petite chance de le désintégrer d'un coup (option de
--    partie, 10 % par défaut). Un tir dont le jeu ignore les dégâts ne désintègre rien.
--
-- Pourquoi jamais de squelette vivant : quand un joueur vise avec une arme à feu, le moteur suit
-- les os du zombie visé (35 os). Le modèle squelette du jeu en a 45 : viser un squelette vivant fait
-- lire le moteur hors de son tableau et planter le jeu. Le jeu lui-même ne crée des squelettes
-- qu'au moment de la mort. Un zombie mort n'est plus jamais visé, donc plus de plantage.
--
-- Ce fichier est dans shared/ : en multijoueur, l'événement de coup arrive chez le tireur, sur le
-- serveur et chez les joueurs proches ; chacun applique le même effet. Le cadavre garde l'état
-- squelette (le jeu le sauvegarde).

RetroRayGun = RetroRayGun or {}
local RRG = RetroRayGun

RRG.WEAPON = "RetroRayGun.RayGun"

-- Lignes de test dans ~/Zomboid/console.txt, seulement quand le jeu est lancé avec -debug.
local function debugLog(msg)
    if getDebug() then
        print("[RetroRayGun] " .. msg .. " (isClient=" .. tostring(isClient()) .. " isServer=" .. tostring(isServer()) .. ")")
    end
end

-- Lit une option de partie (page « Retro Ray Gun »), avec une valeur par défaut.
function RRG.sandbox(name, default)
    local vars = SandboxVars and SandboxVars.RetroRayGun
    if vars and vars[name] ~= nil then return vars[name] end
    return default
end

-- Tirage sur 100. En solo : vraiment au hasard. En multijoueur, chaque côté doit tomber sur le
-- même résultat : on le calcule à partir de l'identifiant réseau du zombie et des dégâts du coup,
-- qui sont les mêmes partout.
local function rollPercent(zombie, damage)
    if not isClient() and not isServer() then
        return ZombRand(100)
    end
    local id = zombie:getOnlineID() or 0
    local d = math.floor((damage or 0) * 100000)
    local h = (id * 7919 + d * 104729) % 2147483647
    h = (h * 48271) % 2147483647
    return h % 100
end

-- Zombies dont le tir a réussi le tirage de désintégration : on attend le tick suivant pour savoir
-- si le tir a vraiment fait des dégâts. Avec l'option du jeu « Les armes à feu utilisent une chance
-- de dégâts », un tir qui rate son jet de précision touche quand même à l'écran mais le jeu ignore
-- ses dégâts : ce raté ne doit pas désintégrer le zombie.
-- Le Lua du jeu (Kahlua) n'a pas la fonction next() : on tient le compte des zombies en attente.
local pending = {}
local pendingCount = 0

-- Appelé AVANT que le jeu applique les dégâts du coup.
local function onWeaponHitCharacter(attacker, target, weapon, damage)
    if not instanceof(target, "IsoZombie") or target:isDead() then return end
    local isRay = weapon ~= nil and weapon:getFullType() == RRG.WEAPON
    if not isRay then
        -- Touché ensuite par une autre arme : ce ne sera pas un « kill » du rayon.
        if target:hasModData() and target:getModData().RRG_rayHit then
            target:getModData().RRG_rayHit = nil
        end
        return
    end

    local md = target:getModData()
    md.RRG_rayHit = true

    local chance = tonumber(RRG.sandbox("DisintegrateChance", 10)) or 10
    local roll = rollPercent(target, damage)
    debugLog(string.format("hit zombie %d: health %.2f, damage %.2f, roll %d/%d",
        target:getOnlineID() or -1, target:getHealth(), damage or 0, roll, chance))
    if chance > 0 and roll < chance then
        if pending[target] == nil then pendingCount = pendingCount + 1 end
        pending[target] = { health = target:getHealth(), attacker = attacker, weapon = weapon }
    end
end

-- Au tick suivant, le jeu a fini d'appliquer le coup (les dégâts sont retirés de la santé pendant
-- le coup lui-même). Santé en baisse = le tir a porté : on désintègre le zombie avec Kill, qui fait
-- tout le travail du jeu (santé à zéro, OnZombieDead, animation de mort). Santé inchangée = tir
-- ignoré par le jeu : rien. Zombie déjà mort de ce tir : il est déjà squelette (onZombieDead).
local function onTick()
    if pendingCount == 0 then return end
    local list = {}
    for zombie, p in pairs(pending) do
        table.insert(list, { zombie = zombie, p = p })
    end
    pending = {}
    pendingCount = 0
    for _, e in ipairs(list) do
        local zombie, p = e.zombie, e.p
        local now = zombie:getHealth()
        if zombie:isDead() then
            -- mort de ce tir
        elseif now < p.health - 0.0001 then
            -- Seul le côté qui contrôle le zombie le tue : toujours en solo, et en multijoueur le
            -- propriétaire du zombie. Le jeu transmet ensuite sa mort aux autres.
            -- Pas isRemoteZombie() : il vaut vrai en solo, car un zombie n'y a pas de propriétaire réseau.
            if zombie:isLocal() then
                local md = zombie:getModData()
                md.RRG_rayHit = true
                md.RRG_disintegrated = true
                if instanceof(p.attacker, "IsoPlayer") then
                    p.attacker:setZombieKills(p.attacker:getZombieKills() + 1)
                end
                debugLog(string.format("disintegrate: health %.2f before the shot, %.2f after", p.health, now))
                zombie:Kill(p.weapon, p.attacker)
            else
                debugLog(string.format("disintegrate left to the side that controls this zombie (health %.2f before, %.2f after)", p.health, now))
            end
        else
            debugLog(string.format("disintegrate cancelled: the game ignored this shot's damage (health %.2f before, %.2f after)", p.health, now))
        end
    end
end

-- Appelé au moment où le zombie meurt, avant que son cadavre soit créé.
local function onZombieDead(zombie)
    if not zombie:hasModData() then return end
    local md = zombie:getModData()
    if not md.RRG_rayHit then return end
    local disintegrated = md.RRG_disintegrated == true
    md.RRG_rayHit = nil
    md.RRG_disintegrated = nil

    zombie:releaseBallisticsTarget()
    zombie:setSkeleton(true) -- le cadavre, créé juste après, copie cet état
    debugLog("zombie dead -> skeleton=" .. tostring(zombie:isSkeleton()) .. " disintegrated=" .. tostring(disintegrated))

    if RRG.onSkeletonized then -- effets visuels et sonores, seulement chez les joueurs
        RRG.onSkeletonized(zombie, disintegrated)
    end
end

Events.OnWeaponHitCharacter.Add(onWeaponHitCharacter)
Events.OnTick.Add(onTick)
Events.OnZombieDead.Add(onZombieDead)

---------------------------------------------------------------------------------------------------
-- Option de partie « multiplicateur de dégâts ».
-- Le script de l'arme est modifié au démarrage (pour les pistolets créés ensuite), et chaque
-- pistolet existant est mis à jour quand on le prend en main (un pistolet sauvegardé garde ses
-- propres dégâts).

local baseMin, baseMax

local function damageMultiplier()
    local m = tonumber(RRG.sandbox("DamageMultiplier", 1.0)) or 1.0
    if m < 0.1 then m = 0.1 end
    return m
end

local function applyScriptDamage()
    local item = ScriptManager.instance:getItem(RRG.WEAPON)
    if not item then return end
    if not baseMin then
        baseMin, baseMax = item:getMinDamage(), item:getMaxDamage()
    end
    local m = damageMultiplier()
    item:DoParam("MinDamage = " .. string.format("%.3f", baseMin * m))
    item:DoParam("MaxDamage = " .. string.format("%.3f", baseMax * m))
end

local function onEquipPrimary(character, item)
    if not item or item:getFullType() ~= RRG.WEAPON or not baseMin then return end
    local m = damageMultiplier()
    item:setMinDamage(baseMin * m)
    item:setMaxDamage(baseMax * m)
end

Events.OnInitGlobalModData.Add(applyScriptDamage)
Events.OnGameStart.Add(applyScriptDamage)
Events.OnEquipPrimary.Add(onEquipPrimary)
