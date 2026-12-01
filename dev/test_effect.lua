-- Simulation hors jeu de RRG_Effect.lua (un tir tue, squelette, désintégration, tirs ignorés).
--
-- Le jeu est remplacé par de faux objets qui reproduisent ce qui a été vérifié dans son code
-- (42.22.2) :
--   - le Lua du jeu (Kahlua) n'a pas next() ;
--   - en solo, isRemoteZombie() vaut vrai et isLocal() vaut vrai ;
--   - la santé est un float Java : 0.0001 revient en Lua comme 0.0000999999… ;
--   - l'événement de coup arrive avant les dégâts (IsoGameCharacter.Hit) ; les dégâts sont retirés
--     de la santé pendant le coup, ramenée à 0 si elle passe dessous (IsoGameCharacter.applyDamage) ;
--     un coup mortel compte le zombie dans les tués du tireur puis le tue (hitConsequences), ce qui
--     déclenche OnZombieDead tout de suite ; en multijoueur, chez un joueur, le jeu ignore les dégâts
--     d'un zombie qu'il ne contrôle pas (IsoZombie.hitConsequences) et ne tue jamais : le serveur tue
--     et envoie la mort (DeadCharacterPacket → dieNetwork → Kill, quelle que soit la santé) ;
--   - armes à feu : dégâts ×0,05 dans un bras ou une jambe, ×3 à la tête
--     (CombatManager.applyRangeHitLocationDamage), puis encore réduits (jusqu'à ×0,2 environ).
--
-- Usage (Lua 5.3 ou plus récent, pour string.pack ; par exemple « brew install lua »), depuis la racine du dépôt :
--   lua dev/test_effect.lua [mod/Contents/mods/RetroRayGun/42/media/lua/shared/RetroRayGun/RRG_Effect.lua]
-- Sans argument, le banc lit ce fichier-là.

next = nil -- absent du Lua du jeu

local handlers = {}
Events = setmetatable({}, { __index = function(t, k)
    local e = { Add = function(f) handlers[k] = f end }
    rawset(t, k, e)
    return e
end })
getDebug = function() return true end
local CLIENT, SERVER = false, false
isClient = function() return CLIENT end
isServer = function() return SERVER end
ZombRand = function(n) return 0 end
SandboxVars = { RetroRayGun = {} } -- partie d'avant la 0.2.8 : options absentes = valeurs par défaut
ScriptManager = { instance = { getItem = function() return nil end } }
instanceof = function(o, c) return type(o) == "table" and o.class == c end

local function float(v) return (string.unpack("f", string.pack("f", v))) end

local player = { class = "IsoPlayer", k = 0 }
function player:getZombieKills() return self.k end
function player:setZombieKills(v) self.k = v end

local function Zombie(health)
    local z = { class = "IsoZombie", h = float(health), dead = false, md = {} }
    function z:isDead() return self.dead end
    function z:getHealth() return self.h end
    function z:setHealth(v) self.h = float(v); self.sets = (self.sets or 0) + 1 end
    function z:getModData() return self.md end
    function z:hasModData() return true end
    function z:getOnlineID() return 7 end
    function z:isRemoteZombie() return true end -- comme dans le jeu en solo
    function z:isLocal() return not self.remote end
    -- Kill appelé par le MOD (désintégration de l'option désactivée) ou par la mort envoyée par le serveur.
    function z:Kill() self.killed = (self.killed or 0) + 1; self:die() end
    function z:die() self.h = 0; self.dead = true; handlers.OnZombieDead(self) end
    function z:releaseBallisticsTarget() end
    function z:setSkeleton(v) self.skel = v end
    function z:isSkeleton() return self.skel end
    return z
end

local ray = { getFullType = function() return "RetroRayGun.RayGun" end }
local axe = { getFullType = function() return "Base.Axe" end }

local EFFECT = arg[1] or "mod/Contents/mods/RetroRayGun/42/media/lua/shared/RetroRayGun/RRG_Effect.lua"
dofile(EFFECT)

-- Effets visuels (lua/client/RetroRayGun/RRG_ClientFX.lua) : on note seulement l'appel.
RetroRayGun.onSkeletonized = function(z, disintegrated) z.fx = disintegrated end

local WHERE = { body = 1.0, limb = 0.05, head = 3.0 }

-- Un coup, comme IsoGameCharacter.Hit : événement Lua, puis dégâts réduits et retirés de la santé,
-- puis mort par le jeu. applied = false : le jeu ignore les dégâts (jet de précision raté).
local function hit(z, damage, applied, where, weapon)
    handlers.OnWeaponHitCharacter(player, z, weapon or ray, damage)
    if not applied or z.dead then return end
    if CLIENT and z.remote then return end -- IsoZombie.hitConsequences : dégâts ignorés chez ce joueur
    local d = damage * WHERE[where or "body"] * 0.2
    z.h = float(z.h - d)
    if z.h < 0 then z.h = 0 end
    if z.h <= 0 then
        player:setZombieKills(player:getZombieKills() + 1)
        if not CLIENT then z:die() end -- en multijoueur, chez un joueur : le serveur s'en charge
    end
end
local tick = function() handlers.OnTick() end
local n = 0
local function ok(name) n = n + 1; print("  ok " .. n .. " : " .. name) end

print("== « Un tir tue un zombie » (option absente de la sauvegarde = activée par défaut)")
assert(RetroRayGun.oneHitKill() == true, "défaut")
SandboxVars.RetroRayGun.DisintegrateChance = 0

-- A. Un seul tir tue, quelle que soit la santé et l'endroit touché ; c'est le jeu qui tue.
for _, h in ipairs({ 3.8, 3.5, 1.8, 0.5 }) do
    for _, where in ipairs({ "limb", "body", "head" }) do
        local k = player.k
        local z = Zombie(h)
        hit(z, 0.9, true, where)
        tick()
        assert(z.dead and z.skel == true, "tué d'un tir " .. h .. " " .. where)
        assert(z.killed == nil, "le mod n'appelle jamais Kill")
        assert(player.k == k + 1, "compté une fois dans les tués")
        assert(z.fx == false, "pas de désintégration à 0 %")
    end
end
ok("un tir tue à 3,8 / 3,5 / 1,8 / 0,5 de santé, bras ou jambe, corps, tête ; squelette ; tué par le jeu, compté une fois")

-- A2. Même avec le multiplicateur de dégâts au minimum (0,25) et un tir dans une jambe.
local tiny = Zombie(3.8)
hit(tiny, 0.9 * 0.25, true, "limb")
assert(tiny.dead, "dégâts minuscules")
ok("dégâts minuscules (0,9 × 0,25 × 0,05 × 0,2 = 0,002) : tué quand même")

-- B. Tir ignoré par le jeu : santé rendue au tick suivant, à l'identique.
local b = Zombie(2.87)
local before = b:getHealth()
hit(b, 1.2, false)
assert(b:getHealth() < 0.001, "santé descendue pendant le coup")
tick()
assert(not b.dead and b:getHealth() == before and not b.skel, "tir ignoré : santé rendue")
assert(b.md.RRG_rayHit == true, "toujours marqué par le rayon")
tick()
assert(b:getHealth() == before, "rien au tick d'après")
ok("tir ignoré : santé rendue (2,87), zombie vivant, pas de squelette")

-- C. Deux tirs avant le tick : le premier ignoré, le second porte.
local c = Zombie(3.0)
hit(c, 1.0, false); hit(c, 1.0, true, "limb")
tick()
assert(c.dead and c.skel and c.killed == nil, "deux tirs, le second porte")
-- deux tirs ignorés : la santé d'avant le PREMIER tir revient.
local c2 = Zombie(3.3)
before = c2:getHealth()
hit(c2, 1.0, false); hit(c2, 1.0, false)
tick()
assert(not c2.dead and c2:getHealth() == before, "deux tirs ignorés : santé d'origine")
ok("deux tirs avant le tick : ignoré puis porté = mort ; deux ignorés = santé d'origine")

-- D. Un zombie déjà presque mort n'est pas « remonté ».
local d = Zombie(0.00005)
hit(d, 1.0, false)
tick()
assert(d:getHealth() == float(0.00005) and d.sets == nil, "santé déjà sous le seuil")
ok("santé déjà sous 0,0001 : le mod n'y touche pas")

-- E. Désintégration : seulement l'effet visuel, jamais de Kill du mod.
SandboxVars.RetroRayGun.DisintegrateChance = 100
local e = Zombie(3.8)
local k = player.k
hit(e, 1.0, true, "limb")
tick(); tick()
assert(e.dead and e.skel and e.fx == true and e.killed == nil and player.k == k + 1, "désintégration visuelle")
-- tir ignoré qui avait réussi le tirage : rien de désintégré, l'indicateur est effacé (solo).
local e2 = Zombie(2.0)
hit(e2, 1.0, false)
tick()
assert(not e2.dead and e2.md.RRG_disintegrated == nil, "tir ignoré : pas d'indicateur qui traîne")
-- tué ensuite par le rayon avec un tirage raté : mort sans désintégration.
SandboxVars.RetroRayGun.DisintegrateChance = 0
hit(e2, 1.0, true)
assert(e2.dead and e2.fx == false, "nouveau tirage à chaque tir")
ok("désintégration = effet visuel à la mort ; tir ignoré = rien ; tirage refait à chaque tir")

-- F. Une autre arme n'est pas touchée par le mod.
local f = Zombie(2.5)
hit(f, 1.0, false); tick() -- marqué par le rayon (tir ignoré)
local fh = f:getHealth()
local sets = f.sets
hit(f, 0.8, true, "body", axe)
assert(f.sets == sets and not f.dead, "hache : santé jamais changée par le mod")
assert(math.abs(f:getHealth() - float(fh - 0.8 * 0.2)) < 1e-6, "hache : dégâts normaux")
assert(f.md.RRG_rayHit == nil, "hache : plus marqué par le rayon")
tick()
assert(math.abs(f:getHealth() - float(fh - 0.8 * 0.2)) < 1e-6, "hache : rien au tick")
ok("autre arme : dégâts normaux, santé jamais touchée, marque du rayon effacée")

-- G. Multijoueur, chez un joueur : le jeu ignore les dégâts d'un zombie qu'il ne contrôle pas ; le mod
-- rend la santé au tick, puis la mort envoyée par le serveur le tue, avec son effet de désintégration.
CLIENT = true
SandboxVars.RetroRayGun.DisintegrateChance = 100
local g = Zombie(3.2); g.remote = true
hit(g, 1.0, true, "limb")
tick()
assert(not g.dead and math.abs(g:getHealth() - float(3.2)) < 1e-6, "client : santé rendue en attendant le serveur")
assert(g.md.RRG_disintegrated == true, "client : l'effet attend la mort envoyée par le serveur")
g:Kill() -- DeadCharacterPacket.processClient → dieNetwork → Kill
assert(g.dead and g.skel and g.fx == true, "client : squelette et désintégration à la mort réseau")
-- zombie contrôlé par ce joueur : le jeu retire les dégâts mais ne tue pas ; le mod ne rend rien.
local g2 = Zombie(3.2)
hit(g2, 1.0, true, "limb")
tick()
assert(g2:getHealth() == 0 and g2.killed == nil, "client propriétaire : rien rendu, pas de Kill")
CLIENT = false
SandboxVars.RetroRayGun.DisintegrateChance = 0
ok("multijoueur, chez un joueur : santé rendue en attendant la mort du serveur ; jamais de Kill du mod")

-- H. Sur le serveur : il applique les dégâts et tue, par le jeu.
SERVER = true
local h = Zombie(3.8)
hit(h, 1.0, true, "limb")
tick()
assert(h.dead and h.skel and h.killed == nil, "serveur : tué par le jeu")
SERVER = false
ok("serveur : tué par le jeu, squelette")

print("== Option désactivée : comportement d'avant la 0.2.8")
SandboxVars.RetroRayGun.OneHitKill = false
assert(RetroRayGun.oneHitKill() == false, "option désactivée")

-- 0. Un tir normal sans désintégration : le mod ne touche pas la santé.
local o = Zombie(3.0)
hit(o, 1.2, true, "body")
tick()
assert(not o.dead and o.sets == nil and math.abs(o:getHealth() - float(3.0 - 1.2 * 0.2)) < 1e-6, "dégâts normaux")
ok("tir normal : dégâts normaux, santé jamais touchée par le mod")

SandboxVars.RetroRayGun.DisintegrateChance = 100

-- 1. Un tir qui porte sans tuer : désintégration, squelette, compteur +1.
local a = Zombie(3.0)
k = player.k
hit(a, 1.2, true)
tick()
assert(a.killed == 1 and a.skel == true and a.fx == true and player.k == k + 1, "tir qui porte")
ok("tir qui porte : désintégré (Kill du mod), squelette, compté")

-- 2. Un tir ignoré par le jeu : rien.
local b1 = Zombie(0.87)
hit(b1, 3.03, false)
tick()
assert(b1.killed == nil and not b1.skel and b1.sets == nil, "tir ignoré")
ok("tir ignoré : rien")

-- 3. Un zombie tué par le tir lui-même : squelette, pas de deuxième mort.
local c1 = Zombie(0.77)
hit(c1, 3.43, true, "head")
tick()
assert(c1.killed == nil and c1.skel == true, "mort du tir")
ok("mort du tir : squelette, pas de deuxième mort")

-- 4. Deux tirs avant le tick : un seul Kill.
local d1 = Zombie(3.0)
hit(d1, 0.5, true); hit(d1, 0.5, true)
tick()
assert(d1.killed == 1, "deux tirs avant le tick")
ok("deux tirs avant le tick : un seul Kill")

-- 5. Zombie contrôlé par un autre joueur (multijoueur) : pas de Kill ici.
local r = Zombie(2.0); r.remote = true
hit(r, 1.0, true)
tick()
assert(r.killed == nil, "zombie contrôlé ailleurs")
ok("zombie contrôlé ailleurs : pas de Kill ici")

-- La précision de base du script (RRG_Items.txt) est celle que le mod donne aux anciens pistolets.
local items = EFFECT:gsub("lua/shared/RetroRayGun/RRG_Effect%.lua$", "scripts/RetroRayGun/RRG_Items.txt")
local fh2 = assert(io.open(items), items)
local txt = fh2:read("a"); fh2:close()
local block = assert(txt:match("item RayGun%s*{(.-)}"), "bloc RayGun")
local hc = tonumber((assert(block:match("[^%w]HitChance%s*=%s*(%d+)"), "HitChance")))
assert(hc == RetroRayGun.HIT_CHANCE, "HitChance du script " .. hc .. " ≠ RRG.HIT_CHANCE " .. RetroRayGun.HIT_CHANCE)
local gun = { hc = 50 }
function gun:getFullType() return "RetroRayGun.RayGun" end
function gun:getHitChance() return self.hc end
function gun:setHitChance(v) self.hc = v end
handlers.OnEquipPrimary(player, gun)
assert(gun.hc == hc, "ancien pistolet mis à jour")
ok("précision : script " .. hc .. " = mod ; un pistolet d'avant la 0.2.8 (50) passe à " .. hc .. " en main")

print("test_effect : " .. n .. " cas OK")
