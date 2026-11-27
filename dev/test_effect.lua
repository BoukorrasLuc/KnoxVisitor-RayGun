-- Simulation hors jeu de RRG_Effect.lua (squelette, désintégration, tirs ignorés).
--
-- Le jeu est remplacé par de faux objets qui reproduisent ce qui a été vérifié dans son code
-- (42.22.2) :
--   - le Lua du jeu (Kahlua) n'a pas next() ;
--   - en solo, isRemoteZombie() vaut vrai et isLocal() vaut vrai ;
--   - les dégâts d'un coup sont retirés de la santé pendant le coup, et un coup mortel déclenche
--     OnZombieDead tout de suite.
--
-- Usage (Lua 5.1 ou plus récent, par exemple « brew install lua ») :
--   lua dev/test_effect.lua mod/Contents/mods/RetroRayGun/42/media/lua/shared/RetroRayGun/RRG_Effect.lua

next = nil -- absent du Lua du jeu

local handlers = {}
Events = setmetatable({}, { __index = function(t, k)
    local e = { Add = function(f) handlers[k] = f end }
    rawset(t, k, e)
    return e
end })
getDebug = function() return true end
isClient = function() return false end
isServer = function() return false end
ZombRand = function(n) return 0 end
SandboxVars = { RetroRayGun = { DisintegrateChance = 100 } }
ScriptManager = { instance = { getItem = function() return nil end } }
instanceof = function(o, c) return o.class == c end

local function Zombie(health)
    local z = { class = "IsoZombie", h = health, dead = false, md = {} }
    function z:isDead() return self.dead end
    function z:getHealth() return self.h end
    function z:getModData() return self.md end
    function z:hasModData() return true end
    function z:getOnlineID() return -1 end
    function z:isRemoteZombie() return true end -- comme dans le jeu en solo
    function z:isLocal() return not self.remote end
    function z:Kill() self.killed = (self.killed or 0) + 1; self.dead = true; handlers.OnZombieDead(self) end
    function z:releaseBallisticsTarget() end
    function z:setSkeleton(v) self.skel = v end
    function z:isSkeleton() return self.skel end
    return z
end

local weapon = { getFullType = function() return "RetroRayGun.RayGun" end }
local player = { class = "IsoPlayer", k = 0 }
function player:getZombieKills() return self.k end
function player:setZombieKills(v) self.k = v end

dofile(arg[1])

local function hit(z, damage, applied)
    handlers.OnWeaponHitCharacter(player, z, weapon, damage)
    if applied then
        z.h = z.h - damage
        if z.h <= 0 then z.dead = true; handlers.OnZombieDead(z) end
    end
end

-- 1. Un tir qui porte sans tuer : désintégration, squelette, compteur +1.
local a = Zombie(3.0)
hit(a, 1.2, true)
handlers.OnTick()
assert(a.killed == 1 and a.skel == true and player.k == 1, "tir qui porte")

-- 2. Un tir ignoré par le jeu : rien.
local b = Zombie(0.87)
hit(b, 3.03, false)
handlers.OnTick()
assert(b.killed == nil and not b.skel, "tir ignoré")

-- 3. Un zombie tué par le tir lui-même : squelette, pas de deuxième mort.
local c = Zombie(0.77)
hit(c, 3.43, true)
handlers.OnTick()
assert(c.killed == nil and c.skel == true, "mort du tir")

-- 4. Deux tirs avant le tick : un seul Kill.
local d = Zombie(3.0)
hit(d, 0.5, true); hit(d, 0.5, true)
handlers.OnTick()
assert(d.killed == 1, "deux tirs avant le tick")

-- 5. Zombie contrôlé par un autre joueur (multijoueur) : pas de Kill ici.
local r = Zombie(2.0); r.remote = true
hit(r, 1.0, true)
handlers.OnTick()
assert(r.killed == nil, "zombie contrôlé ailleurs")

print("test_effect : 5 cas OK")
