-- Retro Ray Gun : l'histoire de la 0.3 (fichier partagé : serveur, joueurs, solo).
--
-- L'histoire (docs/plan_0.3.md ; docs/recherche/01_histoire_crash.md § 4 B et § 6) : B « Quarante ans de retard »
-- sur le fond de A. En 1954, une revue pulp de Louisville publie le plan d'un pistolet à rayons, et l'Oncle Fusée
-- le montre à la télé ; personne n'y arrive (il manque deux amplis). L'armée connaît ce pistolet depuis 1957
-- (objet 57-E, copies XM-58) ; essai n° 14 de 1962 : rien sur les vivants, la chair morte se défait ; classé. Dans
-- la nuit du 7 au 8 juillet 1993, de petits visiteurs habillés comme dans nos séries des années 50, avec une tarte
-- et des « pistolets de politesse » construits d'après l'émission, sont abattus au-dessus de la zone d'exclusion :
-- officiellement, une pluie de météores. Les pistolets des magasins de BD sont des copies montées d'après la revue.
--
-- Ce fichier :
--   - les identifiants des objets à lire (scripts/RetroRayGun/RRG_Lore.txt) et de leurs textes ;
--   - Lore.onCreate : la fonction OnCreate de ces objets. Elle leur pose la donnée « printMedia » que le jeu lit
--     pour ouvrir sa fenêtre des imprimés (menu « Inspecter ») : comme le jeu pour ses prospectus
--     (RecipeCodeHelper.setPrintMediaInfo : {id, title, info, text} et literatureTitle = title) et comme le mod
--     Dragon Bloodline du même auteur (DBL_Lore.lua) ;
--   - RetroRayGun.SITE_LORE_ITEMS : les objets à mettre dans la caisse « pièces à conviction K-7 » du site de
--     l'épave (lue par le code du site, qui crée les objets sur le serveur) ;
--   - Lore.revealSite : la marque du site sur la carte du lecteur du rapport du secteur 7, par
--     RetroRayGun.Site.revealOnMap(player) (code du site), appelée seulement si elle existe, sans jamais planter.
-- Le serveur met les objets dans le butin (server/RetroRayGun/RRG_LoreLoot.lua) ; chaque joueur affiche les
-- textes (client/RetroRayGun/RRG_LoreClient.lua).
--
-- Règle de ce mod : aucune lettre accentuée dans les chaînes du code (elle s'afficherait « ? » en jeu) ; tout
-- texte affiché passe par les traductions (Translate/FR et Translate/EN).

RetroRayGun = RetroRayGun or {}
local RRG = RetroRayGun
RRG.Lore = RRG.Lore or {}
local Lore = RRG.Lore

Lore.MODULE = "RetroRayGun"

-- Les objets à lire : type de l'objet -> identifiant de l'imprimé. Clés de texte, comme celles du jeu :
--   Print_Media_<id>_title (titre), Print_Media_<id>_info (mise en page, Print_Media.json),
--   Print_Text_<id>_info (texte, Print_Text.json ; « \n » = retour à la ligne).
Lore.MEDIA = {
    TVListing1954 = "RRG_TVListing1954",    -- Programme télé du 14 mars 1954 (l'Oncle Fusée)
    PawnTicket1984 = "RRG_PawnTicket1984",  -- Reçu du prêteur sur gages, 12 mars 1984
    ArmyMemoXM58 = "RRG_ArmyMemoXM58",      -- Note de l'armée du 8 juillet 1993 (« ressortez les XM-58 »)
    Sector7Report = "RRG_Sector7Report",    -- Rapport du cordon, secteur 7 (marque le site sur la carte)
    MiniLogbook = "RRG_MiniLogbook",        -- Carnet de bord miniature d'un des visiteurs
    NameTagJunior = "RRG_NameTagJunior",    -- Badge « Bonjour, je m'appelle : Junior »
}
local OUR_IDS = {}
for _, id in pairs(Lore.MEDIA) do OUR_IDS[id] = true end

-- L'imprimé qui marque le site de l'épave sur la carte de celui qui le lit.
Lore.REPORT_ID = "RRG_Sector7Report"

-- Les objets de l'histoire à mettre dans la caisse « pièces à conviction K-7 » du site (noms complets, pour
-- container:AddItem). Le code du site les crée sur le serveur ; OnCreate leur pose leur texte.
RRG.SITE_LORE_ITEMS = { "RetroRayGun.MiniLogbook", "RetroRayGun.NameTagJunior" }

-- Est-ce un imprimé de ce mod ? (id = item:getModData().printMedia.id)
function Lore.isOurMedia(id)
    return type(id) == "string" and OUR_IDS[id] == true
end

-- Les clés de texte d'un imprimé.
function Lore.mediaKeys(id)
    return { id = id, title = "Print_Media_" .. id .. "_title", info = "Print_Media_" .. id .. "_info",
             text = "Print_Text_" .. id .. "_info" }
end

-- OnCreate des objets à lire (champ OnCreate des scripts) : le jeu l'appelle à la création de l'objet, sur la
-- machine qui le crée (le serveur pour le butin et la caisse du site). La donnée suit l'objet (sauvegarde, réseau).
function Lore.onCreate(item)
    if item == nil then return end
    local id = Lore.MEDIA[item:getType()]
    if not id then return end
    local md = item:getModData()
    md.printMedia = Lore.mediaKeys(id)
    md.literatureTitle = md.printMedia.title     -- « Relire » et « Lu(e) récemment », comme les imprimés du jeu
end

-- Pose la donnée si elle manque (objet créé sans passer par OnCreate) : appelée au début de la lecture, chez le
-- lecteur, pour que la fenêtre s'ouvre quand même. Rend vrai si l'objet est un de nos imprimés.
function Lore.ensureMedia(item)
    if item == nil or item.getType == nil then return false end
    local id = Lore.MEDIA[item:getType()]
    if not id then return false end
    local md = item:getModData()
    if type(md.printMedia) ~= "table" or md.printMedia.id ~= id then
        Lore.onCreate(item)
    end
    return true
end

-- ---------------------------------------------------------------- textes à afficher
-- Dans string.gsub, « % » est spécial dans le texte de remplacement : on le double.
local function literal(s)
    return (string.gsub(s, "%%", "%%%%"))
end

-- La mise en page d'un imprimé (Print_Media_<id>_info) avec son texte à la place de {texte} : dans la mise en
-- page du jeu, « ^ » est le retour à la ligne et < > séparent les éléments (PZAPI/ui/organisms/PrintMedia.lua).
function Lore.fillLayout(layout, text)
    local body = string.gsub(text, "\\n", "^")
    body = string.gsub(body, "[<>]", "")
    return (string.gsub(layout, "{texte}", literal(body)))
end

-- ---------------------------------------------------------------- la marque du site sur la carte
-- Appelée chez le lecteur à la fin de la lecture du rapport du secteur 7 (client/RetroRayGun/RRG_LoreClient.lua).
-- RetroRayGun.Site.revealOnMap(player) appartient au code du site de l'épave : si elle n'existe pas (site absent,
-- ou version sans site), rien ne se passe ; une erreur dedans est notée dans le journal, sans planter la lecture.
-- Rend vrai si la fonction a été appelée sans erreur.
function Lore.revealSite(player)
    local site = RetroRayGun and RetroRayGun.Site      -- lu au moment de l'appel : le code du site se charge après
    if type(site) ~= "table" or type(site.revealOnMap) ~= "function" then return false end
    local ok, err = pcall(site.revealOnMap, player)
    if not ok then
        print("[RetroRayGun] lore: Site.revealOnMap error: " .. tostring(err))
        return false
    end
    return true
end
