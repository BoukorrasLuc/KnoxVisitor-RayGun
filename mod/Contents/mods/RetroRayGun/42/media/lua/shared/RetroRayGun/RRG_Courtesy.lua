-- Retro Ray Gun 0.3.0 : le pistolet de politesse (le pistolet d'origine, « pièce à conviction K-7 »).
--
-- Le même rayon que le pistolet à rayons (RRG_Effect.lua reconnaît les deux : un tir qui porte tue un zombie,
-- squelette, désintégration), mais :
--   - pas de cellules : 6 charges internes (munition RetroRayGun.CourtesyCharge, qui n'existe jamais comme objet) ;
--   - les charges reviennent seules : une toutes les CourtesyRechargeMinutes minutes de jeu (option, 20 par défaut),
--     même quand le pistolet est dans un sac ; un pistolet posé ailleurs rattrape son retard quand on le reprend ;
--   - il ne s'use pas (ConditionLowerChanceOneIn énorme dans le script, et l'état est remis au maximum).
--
-- Qui fait quoi (règles : pz-mod-docs references/multijoueur.md) :
--   - le serveur (et le jeu en solo) tient les charges : le jeu lui-même ne retire la charge d'un tir que là où
--     isClient() est faux (ISReloadWeaponAction.onShoot), puis envoie le pistolet au joueur (syncHandWeaponFields) ;
--     la recharge suit la même règle (RRG_SiteServer.lua, toutes les 10 minutes de jeu) ;
--   - décharger le pistolet ou « retirer une munition » est refusé ici, des deux côtés : sinon les charges
--     sortiraient en objets et on pourrait les entasser pendant que le pistolet se recharge.

require "TimedActions/ISUnloadBulletsFromFirearm"
require "TimedActions/ISRackFirearm"

RetroRayGun = RetroRayGun or {}
local RRG = RetroRayGun

RRG.COURTESY = RRG.COURTESY or "RetroRayGun.CourtesyRayGun"
RRG.COURTESY_CHARGE = "RetroRayGun.CourtesyCharge"
RRG.COURTESY_MAX = 6                 -- même valeur que MaxAmmo du script CourtesyRayGun (vérifié par dev/test_site.lua)

RRG.Courtesy = RRG.Courtesy or {}
local C = RRG.Courtesy

local function sandbox(name, default)
    if RRG.sandbox then return RRG.sandbox(name, default) end
    local vars = SandboxVars and SandboxVars.RetroRayGun
    if vars and vars[name] ~= nil then return vars[name] end
    return default
end

-- L'objet (ou son nom complet) est-il un pistolet de politesse ?
function C.isCourtesy(item)
    if item == nil then return false end
    if type(item) == "string" then return item == RRG.COURTESY end
    return item:getFullType() == RRG.COURTESY
end

-- Minutes de jeu pour qu'une charge revienne (option de partie, 5 à 240, 20 par défaut).
function C.intervalMinutes()
    local m = tonumber(sandbox("CourtesyRechargeMinutes", 20)) or 20
    if m < 1 then m = 1 end
    return m
end

local function maxCharges(gun)
    local m = gun:getMaxAmmo()
    if m == nil or m <= 0 then m = RRG.COURTESY_MAX end
    return m
end

-- Un pistolet neuf : plein, et l'horloge de recharge part de maintenant.
function C.prepareNew(gun, nowHours)
    gun:setCurrentAmmoCount(maxCharges(gun))
    gun:getModData().RRG_chargeT = nowHours
end

-- Recharge un pistolet selon le temps passé. nowHours = heures de jeu depuis le début du monde
-- (getGameTime():getWorldAgeHours()). Le ModData du pistolet garde l'heure de la dernière charge rendue
-- (RRG_chargeT) : un pistolet resté dans une caisse rattrape son retard, sans dépasser le maximum.
-- Retourne vrai si le nombre de charges a changé.
function C.recharge(gun, nowHours)
    local md = gun:getModData()
    local max = maxCharges(gun)
    local ammo = gun:getCurrentAmmoCount()
    local last = tonumber(md.RRG_chargeT)
    if last == nil or last > nowHours then
        -- pistolet jamais vu (créé par un admin, partie d'avant) ou horloge revenue en arrière : on part de maintenant
        md.RRG_chargeT = nowHours
        return false
    end
    if ammo >= max then
        -- plein : l'horloge repart au premier tir
        md.RRG_chargeT = nowHours
        return false
    end
    local step = C.intervalMinutes() / 60
    local n = math.floor((nowHours - last) / step + 0.000001)
    if n <= 0 then return false end
    local add = n
    if add > max - ammo then add = max - ammo end
    gun:setCurrentAmmoCount(ammo + add)
    if ammo + add >= max then
        md.RRG_chargeT = nowHours
    else
        md.RRG_chargeT = last + add * step
    end
    return true
end

-- Ne s'use pas : état remis au maximum. Retourne vrai s'il a changé.
function C.repair(gun)
    local max = gun:getConditionMax()
    if gun:getCondition() < max then
        gun:setCondition(max)
        return true
    end
    return false
end

---------------------------------------------------------------------------------------------------
-- Décharger le pistolet de politesse est refusé (les deux actions du jeu qui sortent une munition en objet :
-- « Décharger » et « Retirer une munition » / armer). isValid est aussi demandé par le serveur pour une action du
-- joueur en multijoueur : le refus vaut des deux côtés.
local function refuseForCourtesy(class)
    if class == nil or class.RRG_courtesyGuard then return end
    local original = class.isValid
    class.isValid = function(self, ...)
        if self.gun ~= nil and C.isCourtesy(self.gun) then return false end
        if original then return original(self, ...) end
        return true
    end
    class.RRG_courtesyGuard = true
end

refuseForCourtesy(ISUnloadBulletsFromFirearm)
refuseForCourtesy(ISRackFirearm)
