-- Retro Ray Gun : l'effet du rayon et les réglages de la partie.
--
-- 1. Un zombie TUÉ par le rayon devient un squelette (son cadavre reste squelette).
-- 2. Option « Un tir tue un zombie » (activée par défaut) : un tir qui porte tue le zombie, quelle
--    que soit sa santé et l'endroit touché. La désintégration (option de partie, 10 % par défaut)
--    n'est alors plus qu'un effet visuel : le zombie tombe avec l'éclair et le son de désintégration.
-- 3. Option désactivée : comme avant la 0.2.8, chaque tir qui fait des dégâts a une petite chance de
--    désintégrer le zombie d'un coup. Un tir dont le jeu ignore les dégâts ne désintègre rien.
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
-- Le pistolet d'origine (0.3.0, pièce à conviction K-7) : même rayon, mêmes règles que le pistolet.
RRG.COURTESY = "RetroRayGun.CourtesyRayGun"
RRG.RAY_WEAPONS = { [RRG.WEAPON] = true, [RRG.COURTESY] = true }

-- Vrai pour les deux pistolets à rayons (l'objet, ou son nom complet « Module.Type »).
function RRG.isRayWeapon(item)
    if item == nil then return false end
    local fullType = item
    if type(item) ~= "string" then fullType = item:getFullType() end
    return RRG.RAY_WEAPONS[fullType] == true
end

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

-- Option « Un tir tue un zombie » (activée par défaut ; une ancienne partie, qui ne connaît pas
-- l'option, prend aussi la valeur par défaut).
function RRG.oneHitKill()
    return RRG.sandbox("OneHitKill", true) == true
end

---------------------------------------------------------------------------------------------------
-- Un tir tue un zombie.
--
-- Augmenter les dégâts de l'arme ne suffirait pas : un zombie a jusqu'à 3,8 de santé
-- (IsoZombie.resetForReuse : « Résistants » 3,5 + jusqu'à 0,3), et le jeu multiplie les dégâts de toute
-- arme à feu par 0,05 dans un bras ou une jambe (CombatManager.applyRangeHitLocationDamage), puis
-- les réduit encore (IsoGameCharacter.processHitDamage, CombatManager.applyGlobalDamageReductionMultipliers).
--
-- À la place, au moment du coup (l'événement arrive AVANT que le jeu retire les dégâts :
-- IsoGameCharacter.Hit), on descend la santé du zombie à presque rien. Les dégâts du jeu, même
-- minuscules, la font passer à zéro, et c'est le jeu lui-même qui tue le zombie, par son chemin
-- normal (IsoGameCharacter.hitConsequences) : zombie compté dans les tués du tireur, OnZombieDead
-- (donc le squelette), et en multijoueur la mort décidée par le serveur puis envoyée aux joueurs.
-- Le mod n'appelle jamais Kill lui-même pour ça : pas de risque de double mort.
--
-- Si le jeu ignore les dégâts du tir (option du jeu « Chances d'infliger des dégâts » : un tir qui
-- rate son jet de précision touche à l'écran sans dégâts ; zombie invulnérable…), la santé n'a pas
-- bougé au tick suivant : on lui rend sa santé d'avant.
--
-- Fait de tous les côtés : en multijoueur l'événement arrive chez le tireur, sur le serveur et chez
-- les joueurs proches. Le serveur applique les dégâts et tue ; chez un joueur, le jeu ignore les
-- dégâts d'un zombie qu'il ne contrôle pas (IsoZombie.hitConsequences) et rend la santé au tick
-- suivant, ce qui ne gêne pas : la mort envoyée par le serveur tue le zombie quelle que soit sa santé
-- (DeadCharacterPacket.processClient → IsoGameCharacter.dieNetwork → Kill).
RRG.KILL_HEALTH = 0.0001

-- Zombies dont la santé a été descendue : zombie → santé d'avant le tir. Pas de next() en Kahlua :
-- on tient le compte nous-mêmes.
local doomed = {}
local doomedCount = 0

local function doom(zombie)
    local health = zombie:getHealth()
    if health <= RRG.KILL_HEALTH then return end -- déjà presque mort : rien à faire
    -- Deux tirs avant le tick : on garde la santé d'avant le PREMIER tir.
    if doomed[zombie] == nil then
        doomedCount = doomedCount + 1
        doomed[zombie] = health
    end
    zombie:setHealth(RRG.KILL_HEALTH)
end

-- La santé est un nombre à virgule du jeu (float) : 0.0001 revient en Lua comme 0.0000999999…,
-- d'où la petite marge.
local function healthUnchanged(zombie)
    return math.abs(zombie:getHealth() - RRG.KILL_HEALTH) < RRG.KILL_HEALTH * 0.01
end

---------------------------------------------------------------------------------------------------
-- Option désactivée : la désintégration d'avant la 0.2.8.
-- Zombies dont le tir a réussi le tirage de désintégration : on attend le tick suivant pour savoir
-- si le tir a vraiment fait des dégâts. Avec l'option du jeu « Chances d'infliger des dégâts », un
-- tir qui rate son jet de précision touche quand même à l'écran mais le jeu ignore ses dégâts : ce
-- raté ne doit pas désintégrer le zombie.
-- Le Lua du jeu (Kahlua) n'a pas la fonction next() : on tient le compte des zombies en attente.
local pending = {}
local pendingCount = 0

-- Appelé AVANT que le jeu applique les dégâts du coup.
local function onWeaponHitCharacter(attacker, target, weapon, damage)
    if not instanceof(target, "IsoZombie") or target:isDead() then return end
    local isRay = weapon ~= nil and RRG.isRayWeapon(weapon)
    if not isRay then
        -- Touché ensuite par une autre arme : ce ne sera pas un « kill » du rayon.
        if target:hasModData() then
            local md = target:getModData()
            if md.RRG_rayHit then md.RRG_rayHit = nil end
            if md.RRG_disintegrated then md.RRG_disintegrated = nil end
        end
        return
    end

    local md = target:getModData()
    md.RRG_rayHit = true

    local chance = tonumber(RRG.sandbox("DisintegrateChance", 10)) or 10
    local roll = rollPercent(target, damage)
    local lucky = chance > 0 and roll < chance
    debugLog(string.format("hit zombie %d: health %.2f, damage %.2f, roll %d/%d",
        target:getOnlineID() or -1, target:getHealth(), damage or 0, roll, chance))

    if RRG.oneHitKill() then
        -- La désintégration n'est plus qu'un effet visuel : onZombieDead la lit à la mort.
        -- Chaque tir du rayon refait le tirage (le même de tous les côtés en multijoueur).
        md.RRG_disintegrated = lucky or nil
        local before = target:getHealth()
        doom(target)
        debugLog(string.format("one-hit kill: health %.2f -> %.4f, disintegrated=%s",
            before, target:getHealth(), tostring(lucky)))
        return
    end

    if lucky then
        if pending[target] == nil then pendingCount = pendingCount + 1 end
        pending[target] = { health = target:getHealth(), attacker = attacker, weapon = weapon }
    end
end

-- Au tick suivant, le jeu a fini d'appliquer le coup (les dégâts sont retirés de la santé pendant
-- le coup lui-même).
-- « Un tir tue un zombie » : zombie mort = le jeu l'a tué ; encore vivant avec la santé laissée par
-- le mod = le jeu a ignoré ce tir : on lui rend sa santé.
local function restoreIgnored()
    if doomedCount == 0 then return end
    local list = {}
    for zombie, health in pairs(doomed) do
        table.insert(list, { zombie = zombie, health = health })
    end
    doomed = {}
    doomedCount = 0
    for _, e in ipairs(list) do
        local zombie = e.zombie
        if not zombie:isDead() and healthUnchanged(zombie) then
            zombie:setHealth(e.health)
            -- Là où le jeu décide de la mort (solo, serveur), le tir raté n'a rien désintégré.
            -- Pas chez un joueur en multijoueur : la mort envoyée par le serveur peut arriver après
            -- ce tick, et elle doit garder son effet visuel.
            if isClient() then
                debugLog(string.format("one-hit kill: health back to %.2f on this client, the server decides", e.health))
            else
                if zombie:hasModData() then zombie:getModData().RRG_disintegrated = nil end
                debugLog(string.format("one-hit kill cancelled: the game ignored this shot's damage, health back to %.2f", e.health))
            end
        end
    end
end

-- Option désactivée. Santé en baisse = le tir a porté : on désintègre le zombie avec Kill, qui fait
-- tout le travail du jeu (santé à zéro, OnZombieDead, animation de mort). Santé inchangée = tir
-- ignoré par le jeu : rien. Zombie déjà mort de ce tir : il est déjà squelette (onZombieDead).
local function disintegratePending()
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

local function onTick()
    restoreIgnored()
    disintegratePending()
end

Events.OnWeaponHitCharacter.Add(onWeaponHitCharacter)
Events.OnTick.Add(onTick)
Events.OnZombieDead.Add(onZombieDead)

---------------------------------------------------------------------------------------------------
-- Option de partie « multiplicateur de dégâts ».
-- Le script de l'arme est modifié au démarrage (pour les pistolets créés ensuite), et chaque
-- pistolet existant est mis à jour quand on le prend en main (un pistolet sauvegardé garde ses
-- propres dégâts). Avec « Un tir tue un zombie », il ne change plus rien contre les zombies (un tir
-- qui porte tue quels que soient les dégâts) ; il compte encore contre les joueurs.

-- Dégâts de base de chaque script, lus une seule fois (avant tout changement) : type → { min, max }.
local baseDamage = {}

local function damageMultiplier()
    local m = tonumber(RRG.sandbox("DamageMultiplier", 1.0)) or 1.0
    if m < 0.1 then m = 0.1 end
    return m
end

local function applyScriptDamage()
    local m = damageMultiplier()
    for fullType in pairs(RRG.RAY_WEAPONS) do
        local item = ScriptManager.instance:getItem(fullType)
        if item then
            if not baseDamage[fullType] then
                baseDamage[fullType] = { item:getMinDamage(), item:getMaxDamage() }
            end
            local base = baseDamage[fullType]
            item:DoParam("MinDamage = " .. string.format("%.3f", base[1] * m))
            item:DoParam("MaxDamage = " .. string.format("%.3f", base[2] * m))
        end
    end
end

-- Précision de base du pistolet : même valeur que HitChance dans RRG_Items.txt (vérifié par
-- dev/test_effect.lua). Un pistolet sauvegardé garde sa propre précision (HandWeapon.save) : ceux
-- d'avant la 0.2.8 ont encore 50 et sont mis à jour quand on les prend en main.
RRG.HIT_CHANCE = 90

local function onEquipPrimary(character, item)
    if not item or not RRG.isRayWeapon(item) then return end
    if item:getHitChance() < RRG.HIT_CHANCE then
        item:setHitChance(RRG.HIT_CHANCE)
        debugLog("old ray gun: hit chance set to " .. RRG.HIT_CHANCE)
    end
    local base = baseDamage[item:getFullType()]
    if not base then return end
    local m = damageMultiplier()
    item:setMinDamage(base[1] * m)
    item:setMaxDamage(base[2] * m)
end

Events.OnInitGlobalModData.Add(applyScriptDamage)
Events.OnGameStart.Add(applyScriptDamage)
Events.OnEquipPrimary.Add(onEquipPrimary)
