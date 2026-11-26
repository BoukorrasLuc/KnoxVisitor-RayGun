-- Retro Ray Gun : côté serveur (multijoueur seulement).
-- Reçoit la demande d'un joueur et change en squelette le zombie qu'il a touché.
-- Le jeu transmet ensuite cet état à tous les joueurs.
-- Le serveur ne croit pas le joueur sur parole : il vérifie l'arme tenue et la distance.

if isClient() then return end

local MAX_DISTANCE = 25 -- en cases : la portée du pistolet (18) plus une marge

local function findZombie(id)
    local zombies = getCell():getZombieList()
    for i = 0, zombies:size() - 1 do
        local zombie = zombies:get(i)
        if zombie:getOnlineID() == id then return zombie end
    end
    return nil
end

local function onClientCommand(module, command, player, args)
    if module ~= "RetroRayGun" or command ~= "zap" then return end
    if type(args) ~= "table" or type(args.zombieId) ~= "number" then return end

    local item = player:getPrimaryHandItem()
    if not item or item:getFullType() ~= RetroRayGun.WEAPON then return end

    local zombie = findZombie(args.zombieId)
    if not zombie or zombie:isSkeleton() then return end
    if player:DistTo(zombie) > MAX_DISTANCE then return end

    zombie:setSkeleton(true)
end

Events.OnClientCommand.Add(onClientCommand)
