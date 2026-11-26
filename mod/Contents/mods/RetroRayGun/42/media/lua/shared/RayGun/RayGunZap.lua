-- Retro Ray Gun : l'effet du rayon.
-- Quand le pistolet à rayons touche un zombie, le zombie devient un squelette.
--
-- Ce fichier est dans shared/ pour s'exécuter partout :
-- - en solo, il applique l'effet directement ;
-- - sur un serveur multijoueur, il applique l'effet, puis le jeu transmet lui-même
--   l'état squelette du zombie à tous les joueurs ;
-- - chez un joueur en multijoueur, il affiche l'effet tout de suite et demande au
--   serveur de l'appliquer pour de bon (voir server/RayGun/RayGunServer.lua).

RetroRayGun = RetroRayGun or {}
RetroRayGun.WEAPON = "RayGun.RayGun"

local sideLogged = false

local function onWeaponHitCharacter(attacker, target, weapon, damage)
    if not weapon or weapon:getFullType() ~= RetroRayGun.WEAPON then return end
    if not instanceof(target, "IsoZombie") or target:isSkeleton() then return end

    -- Pour les tests : note une fois dans console.txt de quel côté l'événement arrive.
    if not sideLogged then
        sideLogged = true
        print("[RetroRayGun] zap: isClient=" .. tostring(isClient()) .. " isServer=" .. tostring(isServer()))
    end

    target:setSkeleton(true)

    if isClient() and instanceof(attacker, "IsoPlayer") and attacker:isLocalPlayer() then
        sendClientCommand(attacker, "RetroRayGun", "zap", { zombieId = target:getOnlineID() })
    end
end

Events.OnWeaponHitCharacter.Add(onWeaponHitCharacter)
