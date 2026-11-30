-- Plan du site du crash pour le README (0.3.0), étape 1 : fait tourner la vraie construction du mod
-- (lua/server/RetroRayGun/RRG_SiteServer.lua, Site.server.build) dans un monde simulé tout plat (de l'herbe partout,
-- rien à enlever) et écrit ce qui est posé, case par case, par rapport au centre du site. Lecture seule du mod.
--   lua docs/outils/visuels/plan_site.lua <dossier media du mod> > site.txt
-- Une ligne par chose posée :
--   T dx dy <tuile>             tuile du jeu posée sur la case (IsoObject)
--   I dx dy <Module.Objet>      objet posé au sol
--   S dx dy <Module.Objet>      objet posé sur un meuble (le drap sur le brancard)
--   C dx dy <Module.Objet>      objet mis dans le conteneur de la tuile (caisses)
--   Z dx dy <tenue>             zombie (position tirée au hasard : seulement un exemple)
--   K dx dy                     la caisse « pièce à conviction K-7 »
-- Lua 5.3 ou plus récent. Le hasard (ZombRand) est rejoué avec une graine fixe : même sortie à chaque fois.

local MEDIA = (arg[1] or "mod/Contents/mods/RetroRayGun/42/media"):gsub("/$", "")
local CX, CY = 1000, 1000

local function emit(...) io.write(table.concat({ ... }, " "), "\n") end

math.randomseed(7)
function ZombRand(a, b)
    if b == nil then return math.random(0, a - 1) end
    return math.random(a, b - 1)
end
function isClient() return false end
function isServer() return false end
function instanceof() return false end
function print(...) io.stderr:write(table.concat({ ... }, " "), "\n") end

local mods = {}
ModData = { getOrCreate = function(k) mods[k] = mods[k] or {}; return mods[k] end }
Events = setmetatable({}, { __index = function() return { Add = function() end } end })
function getGameTime() return { getWorldAgeHours = function() return 0 end } end
function getScriptManager() return { FindItem = function() return true end } end
function instanceItem(fullType) return { ft = fullType } end

local function list(t)
    return { size = function() return #t end, get = function(_, i) return t[i + 1] end }
end

local function sprite(name) return { getName = function() return name end } end

local squares = {}
local function square(x, y, z)
    local key = x .. "," .. y .. "," .. z
    if squares[key] then return squares[key] end
    local floor = { getSprite = function() return sprite("blends_natural_01_16") end }
    local objs = { floor }
    local s = { dx = x - CX, dy = y - CY }
    function s:getFloor() return floor end
    function s:getObjects() return list(objs) end
    function s:isOutside() return true end
    function s:isFree() return true end
    function s:transmitRemoveItemFromSquare() end
    function s:AddTileObject(obj)
        table.insert(objs, obj)
        emit("T", self.dx, self.dy, obj.spriteName)
    end
    function s:AddWorldInventoryItem(item)
        emit("I", self.dx, self.dy, item.ft)
    end
    squares[key] = s
    return s
end

function getCell()
    return { getGridSquare = function(_, x, y, z) return square(x, y, z) end }
end

IsoObject = {}
function IsoObject.new(sq, spriteName)
    local o = { spriteName = spriteName, sq = sq, containers = {}, md = {} }
    function o:getSprite() return sprite(self.spriteName) end
    function o:getModData() return self.md end
    function o:transmitCompleteItemToClients() end
    function o:createContainersFromSpriteProperties()
        local obj = self
        local c = {}
        function c:setExplored() end
        function c:setType(t) self.kind = t end
        function c:getType() return self.kind end
        function c:AddItem(ft) emit("C", obj.sq.dx, obj.sq.dy, ft) end
        table.insert(self.containers, c)
    end
    function o:getContainerCount() return #self.containers end
    function o:getContainerByIndex(i) return self.containers[i + 1] end
    function o:getContainer() return self.containers[1] end
    function o:addItemToObjectSurface(ft) emit("S", self.sq.dx, self.sq.dy, ft) end
    return o
end

function addZombiesInOutfit(x, y, _, n, outfit)
    local t = {}
    for _ = 1, n do
        emit("Z", x - CX, y - CY, outfit)
        table.insert(t, {})
    end
    return list(t)
end

-- require du mod : seulement nos fichiers (ceux du jeu ne servent pas à la construction)
local loaded = {}
function require(name)
    local f = name:match("^RetroRayGun/(.+)$")
    if not f or loaded[f] then return end
    loaded[f] = true
    for _, side in ipairs({ "shared", "server", "client" }) do
        local p = MEDIA .. "/lua/" .. side .. "/RetroRayGun/" .. f .. ".lua"
        local h = io.open(p)
        if h then h:close(); dofile(p); return end
    end
end

require "RetroRayGun/RRG_Site"
require "RetroRayGun/RRG_Courtesy"
require "RetroRayGun/RRG_Lore"
require "RetroRayGun/RRG_SiteServer"

local d = { spot = "plan", x = CX, y = CY, z = 0, built = true, given = {} }
RetroRayGun.Site.server.build(d)
if d.k7 then emit("K", d.k7.x - CX, d.k7.y - CY) end
