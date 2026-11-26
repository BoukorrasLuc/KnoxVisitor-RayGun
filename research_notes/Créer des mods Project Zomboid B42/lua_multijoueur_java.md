# Project Zomboid Build 42 (42.21+): Lua scripting, sandbox options, multiplayer, and Java mods (ZombieBuddy)

Scope note for the report writer. "Local" sources are files on this Mac, read-only, inspected on 2026-11-25. Two kinds:
- Vanilla Lua under `.../ProjectZomboid/Project Zomboid.app/Contents/Java/media/lua`.
- String/class-constant extraction from `projectzomboid.jar` with a small constant-pool parser. No decompiler was available.

The local game is **42.21.0** (revision 4a0e9546ec) ([Local version.txt](file:///Users/user/Zomboid/version.txt); [Local console.txt](file:///Users/user/Zomboid/console.txt) logs `version=42.21.0 4a0e9546ec`). **42.22.2 became the Stable build on 2026-11-09.** 42.21 stays selectable as a Steam beta branch named "42.21" ([Steam: 42.22.2 STABLE Released](https://store.steampowered.com/news/app/108600/view/1848664643355564)). So "current" means 42.22.x, while the local ground truth is 42.21.0.

Tags used below:
- **[B42]**: confirmed for Build 42.
- **[B41-only]** or **[B41-era source]**: documentation written for Build 41, not re-verified.
- **[Unverified]**: could not be confirmed.

---

## 1. Lua folder semantics, load order, `require`, and hooking vanilla code

### Takeaway
A B42 mod has a version folder (`42/`) and/or `common/`. Its Lua lives in `media/lua/shared`, `client` and `server`. They load in the order shared → client → server, alphabetically, with vanilla before mods in each folder. Mod load order does not change Lua order.

`server/` files are also loaded on MP clients, which is why vanilla server files start with `if isClient() then return end`. In single-player everything loads and both `isClient()` and `isServer()` are false.

Never overwrite vanilla files. `require` the vanilla module, keep a reference to the original function, and wrap it.

### Cited Findings
- **Version timeline [B42].**
  - MP arrived in 42.13.0 Unstable on 2025-12-11 ([Steam: Build 42.13.0 UNSTABLE Multiplayer Released](https://store.steampowered.com/news/app/108600/view/1818752592122972)).
  - Build 42.20 reached the Stable branch on 2026-07-29 with multiplayer included ([projectzomboid.com: Build 42.20 released](https://projectzomboid.com/blog/news/2026/07/project-zomboid-build-42-20-released/), via search result; the site returns 403 to fetchers; [Steam: Build 42.20.0 Stable Released](https://store.steampowered.com/news/app/108600/view/1839676055882259)).
  - 42.21 Stable followed on 2026-09-28 ([Steam: Build 42.21 Stable Released](https://store.steampowered.com/news/app/108600/view/1844751498231307)).
  - 42.22.2 Stable followed on 2026-11-09 ([Steam: 42.22.2 STABLE](https://store.steampowered.com/news/app/108600/view/1848664643355564)).
  - From 42.22, builds go to a "Pre-Release" branch before Stable "allowing server admins and modders a chance to look under the hood" ([Steam: Moving on Up: 42.22 Pre-Release](https://store.steampowered.com/news/app/108600/view/1847286114049399)).
- **Mod layout [B42].** Fletcher, a large B42 MP mod, uses `mods/Fletcher/42/{mod.info, icon.png, poster.png, media/...}` plus an empty `mods/Fletcher/common/.gitkeep` ([Local Fletcher mod folder](file:///Users/user/Library/Application%20Support/Steam/steamapps/workshop/content/108600/3813857786/mods/Fletcher/42/mod.info)).
  - ZBHelloWorld instead puts `mod.info` in `common/` and its code in `42/media/...` ([GitHub ZBHelloWorld](https://github.com/zed-0xff/ZBHelloWorld)).
  - 42.15.0: "Fixed COMMON/VERSION folders not being detected correctly in the mod directory. Game now only requires one of the two folders." The same notes add "translation support for mod.info (title, description)" ([Steam: Build 42.15.0](https://store.steampowered.com/news/app/108600/view/1826362059930323)).
  - A secondary source says the game reads `common/` first, then the version folder nearest the running build, and that a folder named `42` counts as 42.0 ([space-node.net B42 dedicated-server mods guide](https://space-node.net/blog/project-zomboid-mods-build-42-dedicated-server-2026), search snippet only, **[Unverified]**).
- **mod.info keys recognised by 42.21** (string constants in `zombie.gameStates.ChooseGameInfo*`): `name= id= author= category= description= icon= poster= url= modversion= versionMin= versionMax= require= incompatible= loadModAfter= loadModBefore= pack= tiledef= title= only_for_game_mode= demoVideo= lots= type=` ([Local projectzomboid.jar](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/projectzomboid.jar)).
  - `javaJarFile`, `javaPkgName` and `ZBVersionMin` are **not** vanilla keys; ZombieBuddy reads them (see §7).
  - Real examples: Fletcher uses `versionMin=42.20`, `modversion=0.13.0`, `pack=Fletcher`, `tiledef=fletcher 1871`. FletcherViewpoint uses `require=\ZombieBuddy,\Viewpoint,\Fletcher` (backslash-prefixed IDs, comma-separated) and `versionMin=42.21` ([Local FletcherViewpoint mod.info](file:///Users/user/Library/Application%20Support/Steam/steamapps/workshop/content/108600/3813857786/mods/FletcherViewpoint/42/mod.info)).
- **Load order.** Lua and script files load alphabetically, including folder names. "Vanilla lua and scripts always load before modded files (For lua, this is separated in each folder - e.g. vanilla shared, then modded shared)". Mod load order "has absolutely no effect" on Lua order; it only decides which mod wins a same-path file override ([demiurgeQuantified PZModdingGuides: LoadOrder.md](https://github.com/demiurgeQuantified/PZModdingGuides/blob/HEAD/guides/LoadOrder.md), community guide, date not stated).
- **Folder order and `require`.** "Files load in the order shared -> client -> server: requiring a file from a folder later in this order always fails." Paths start after `shared/client/server`, so `shared/MyMod/MyModule.lua` is `require "MyMod/MyModule"`, which returns the module table. Circular requires fail ([PZModdingGuides: Modules.md](https://github.com/demiurgeQuantified/PZModdingGuides/blob/HEAD/guides/Modules.md)).
  - The 42.21 LuaManager contains the error string `recursive require(): %s` ([Local projectzomboid.jar](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/projectzomboid.jar)).
- **`server/` runs on MP clients too, so guard it.**
  - Vanilla `server/ClientCommands.lua` line 1 is `if isClient() then return end` ([Local server/ClientCommands.lua](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/media/lua/server/ClientCommands.lua)).
  - Vanilla `client/ServerCommands.lua` line 1 is `if not isClient() then return end`, so it is skipped in SP ([Local client/ServerCommands.lua](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/media/lua/client/ServerCommands.lua)).
  - Event docs: "OnGameBoot ... For clients, lua files in lua/server/ will not have loaded by the time this event is fired. This does not apply to servers." ([PZEventStubs Events.lua](https://github.com/demiurgeQuantified/PZEventStubs), archived and "very out of date", **[B41/B42-era source]**).
- **SP versus MP predicates.** Fletcher's server file starts `if not isServer() then return F end`. Its header says "singleplayer resolves everything on the client and never sends these commands" ([Local Fletcher server/Fletcher/Server.lua](file:///Users/user/Library/Application%20Support/Steam/steamapps/workshop/content/108600/3813857786/mods/Fletcher/42/media/lua/server/Fletcher/Server.lua)).
  - Fletcher's SP-only branches test `not isServer() and not isClient()` (in `shared/Fletcher/Bowfishing.lua`). So in SP both are false, on an MP client `isClient()` is true, and on the server (dedicated or host) `isServer()` is true ([Local Fletcher shared/](file:///Users/user/Library/Application%20Support/Steam/steamapps/workshop/content/108600/3813857786/mods/Fletcher/42/media/lua/shared/Fletcher/Bowfishing.lua)).
  - The `isCoopHost` global also exists in 42.21 ([Local projectzomboid.jar](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/projectzomboid.jar)).
- **Linux case sensitivity.** Use lowercase `client`, `server`, `shared`; mixed-case folders "won't work on Linux" ([pzwiki.net/wiki/Mod](https://pzwiki.net/wiki/Mod), from a search snippet; page blocked with 403). A mis-cased `Common` folder also broke detection on Linux (Steam discussion, via search summary).
- **Hooking pattern.**
  - Do not override Lua files: "two mods that override the same file are literally guaranteed to conflict". Redefine globals in a later-loading file instead. There is also a "nuclear option": temporarily stub `Events.X.Add`, `require` the target file, then restore the original ([LoadOrder.md](https://github.com/demiurgeQuantified/PZModdingGuides/blob/HEAD/guides/LoadOrder.md)).
  - Fletcher wraps third-party functions with an idempotence guard ([Local Fletcher shared/Fletcher/Compat.lua](file:///Users/user/Library/Application%20Support/Steam/steamapps/workshop/content/108600/3813857786/mods/Fletcher/42/media/lua/shared/Fletcher/Compat.lua)):
    ```lua
    if A.fl_wrapped then return true end
    for _, name in ipairs({ "lockActionOpen", "CallAnimate", "CallSyncHandWeaponFields" }) do
        local orig = A[name]
        if type(orig) == "function" then
            A[name] = function(player, weapon, ...)
                if F.isLauncher(weapon) then return end   -- our case: skip
                return orig(player, weapon, ...)          -- everyone else: original behaviour
            end
        end
    end
    A.fl_wrapped = true
    ```
  - Fletcher also `require`s vanilla modules before touching them, for example `require "Items/ProceduralDistributions"` ([Local Fletcher server/Fletcher/Distributions.lua](file:///Users/user/Library/Application%20Support/Steam/steamapps/workshop/content/108600/3813857786/mods/Fletcher/42/media/lua/server/Fletcher/Distributions.lua)).
- **Module pattern.** Prefer `local M = {} ... return M` over globals. Globals are slower and collide between mods. There is a limit of 200 locals per scope ([Modules.md](https://github.com/demiurgeQuantified/PZModdingGuides/blob/HEAD/guides/Modules.md)).
- **B41 → B42 file moves.** Vanilla timed actions now live in `media/lua/shared/TimedActions/` (180 files define `:complete()`) ([Local shared/TimedActions](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/media/lua/shared/TimedActions/ISBaseTimedAction.lua)). 42.20 moved `gamepadBinding.lua` from `/shared` to `/client` ([Steam 42.20.0](https://store.steampowered.com/news/app/108600/view/1839676055882259)). Moves like these silently break file overrides.
- **Lua sandbox changes.** 42.20.4 disabled `loadstring`/`loadstream` for security; 42.21 re-enabled them ([Steam 42.21 Stable](https://store.steampowered.com/news/app/108600/view/1844751498231307)). 42.20 has "Fix to Modding API to restore functionality that was lost following security patch in 42.14" and "Additional Modding API documentation is planned" ([Steam 42.20.0](https://store.steampowered.com/news/app/108600/view/1839676055882259)).

### Inferences
- Recommended layout for an SP+MP mod:
  - `42/media/lua/shared/MyMod/Core.lua` for the module, constants, shared logic and custom timed actions.
  - `42/media/lua/client/MyMod/*.lua` for UI, context menus, keybinds and `sendClientCommand`.
  - `42/media/lua/server/MyMod/Server.lua` starting with `if isClient() then return end`, holding the authoritative logic, `OnClientCommand`, and loot (`OnPreDistributionMerge`).
- Prefixing every file and folder name with the mod ID avoids same-path overrides with other mods, which would replace files.
- Template for wrapping a vanilla method, built from the cited pattern and not tested. Put it in `shared/` so it also runs where B42 executes `complete()`, on the server in MP:
  ```lua
  -- shared/MyMod/HookEat.lua
  require "TimedActions/ISEatFoodAction"
  local orig_complete = ISEatFoodAction.complete
  function ISEatFoodAction:complete()
      local ok = orig_complete(self)          -- keep vanilla behaviour first
      if ok and self.item and self.item:getFullType() == "Base.MyFood" then
          -- authoritative side effect here (server in MP, local in SP)
      end
      return ok
  end
  ```

### Gaps
- I could not prove from bytecode that a dedicated server skips `media/lua/client` (without a decompiler LuaManager's `LoadDirBase` branches cannot be read). Community knowledge says it does; treat that as **[Unverified]**.
- The official B42 Mod structure page on pzwiki.net blocks automated fetches with 403, so the exact "nearest version folder" rules are secondary-source only.

---

## 2. Events: `Events.X.Add`, useful events and their arguments, custom events, full list

### Takeaway
Register a callback with `Events.<Name>.Add(fn)` and remove it with `Events.<Name>.Remove(fn)`, passing the same function reference. In 42.21 the Java `LuaEventManager` defines about 250 events (full list below).

For custom events, B42 vanilla uses `LuaEventManager.AddEvent("Name")` plus `triggerEvent("Name", ...)`. No `LuaEvents` table appears anywhere in the 42.21 vanilla Lua.

Argument signatures come from community stubs (archived, possibly out of date), so check them against the JavaDocs or Umbrella stubs.

### Cited Findings
- **Full event list in 42.21.0** (string constants of `zombie.Lua.LuaEventManager`) ([Local projectzomboid.jar](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/projectzomboid.jar)):
  AcceptedFactionInvite, AcceptedMedicalCheck, AcceptedSafehouseInvite, AcceptedTrade, AddXP, DoSpecialTooltip, EveryDays, EveryHours, EveryOneMinute, EveryTenMinutes, LevelPerk, LoadChunk, LoadGridsquare, LogLevelPerk, MngInvReceiveItems, OnAIStateChange, OnAIStateEnter, OnAIStateExecute, OnAIStateExit, OnAcceptInvite, OnAddBuilding, OnAddMessage, OnAdminMessage, OnAlertMessage, OnAmbientSound, OnAnimalTracks, OnBeingHitByZombie, OnCGlobalObjectSystemInit, OnChallengeQuery, OnChangeWeather, OnCharacterCollide, OnCharacterCreateStats, OnCharacterDeath, OnCharacterMeet, OnChatWindowInit, OnClickedAnimalForContext, OnClientCommand, OnClimateManagerInit, OnClimateTick, OnClimateTickDebug, OnClothingUpdated, OnConnectFailed, OnConnected, OnConnectionStateChanged, OnContainerUpdate, OnContextKey, OnCoopJoinFailed, OnCoopServerMessage, OnCreateLivingCharacter, OnCreatePlayer, OnCreateSurvivor, OnCreateUI, OnCustomUIKey, OnCustomUIKeyPressed, OnCustomUIKeyReleased, OnDawn, OnDeadBodySpawn, OnDestroyIsoThumpable, OnDeviceText, OnDisconnect, OnDistributionMerge, OnDoTileBuilding, OnDoTileBuilding2, OnDoTileBuilding3, OnDusk, OnDynamicMovableRecipe, OnElectricityChanged, OnEnterVehicle, OnEquipPrimary, OnEquipSecondary, OnFETick, OnFillContainer, OnFillInventoryObjectContextMenu, OnFillWorldObjectContextMenu, OnFishingActionMPUpdate, OnGameBoot, OnGameStart, OnGameStateEnter, OnGameTimeLoaded, OnGamepadConnect, OnGamepadDisconnect, OnGoogleAuthRequest, OnGridBurnt, OnHitZombie, OnInitGlobalModData, OnInitModdedWeatherStage, OnInitRecordedMedia, OnInitSeasons, OnInitWorld, OnIsoThumpableLoad, OnIsoThumpableSave, OnItemFound, OnJoypad* (Activate, ActivateUI, BeforeDeactivate, BeforeReactivate, Deactivate, DebugRenderUIOptionSet, Reactivate, RenderUI), OnKeyKeepPressed, OnKeyPressed, OnKeyStartPressed, OnLoad, OnLoadMapZones, OnLoadRadioScripts, OnLoadSoundBanks, OnLoadedMapZones, OnLoadedTileDefinitions, OnLoginState, OnLoginStateSuccess, OnMainMenuEnter, OnMakeItem, OnMapLoadCreateIsoObject, OnMechanicActionDone, OnMiniScoreboardUpdate, OnModsModified, OnMouseDown, OnMouseMove, OnMouseUp, OnMouseWheel, OnMovingObjectCrop, OnMultiTriggerNPCEvent, OnNPCSurvivorUpdate, OnNetworkUsersReceived, OnNewFire, OnNewGame, OnNewSurvivorGroup, OnObjectAboutToBeRemoved, OnObjectAdded, OnObjectCollide, OnObjectLeft/RightMouseButtonDown/Up, OnOverrideSearchManager, OnPlayerAttackFinished, OnPlayerDeath, OnPlayerGetDamage, OnPlayerMove, OnPlayerSetSafehouse, OnPlayerUpdate, OnPostCharactersSquareDraw, OnPostDistributionMerge, OnPostFloorLayerDraw, OnPostFloorSquareDraw, OnPostMapLoad, OnPostRender, OnPostSave, OnPostTileDraw, OnPostTilesSquareDraw, OnPostUIDraw, OnPostWallSquareDraw, OnPreDistributionMerge, OnPreFillInventoryObjectContextMenu, OnPreFillWorldObjectContextMenu, OnPreGameStart, OnPreMapLoad, OnPreUIDraw, OnPressRackButton, OnPressReloadButton, OnPressWalkTo, OnProcessAction, OnProcessTransaction, OnQRReceived, OnRadioInteraction, OnRainStart, OnRainStop, OnReceiveGlobalModData, OnReceiveItemListNet, OnReceiveUserlog, OnRefreshInventoryWindowContainers, OnRenderTick, OnRenderUpdate, OnResetLua, OnResolutionChange, OnRightMouseDown, OnRightMouseUp, OnRolesReceived, OnSGlobalObjectSystemInit, OnSafehousesChanged, OnSave, OnScoreboardUpdate, OnSeeNewRoom, OnServerCommand, OnServerCustomizationDataReceived, OnServerFinishSaving, OnServerStartSaving, OnServerStarted, OnServerStatisticReceived, OnServerWorkshopItems, OnSetDefaultTab, OnSleepingTick, OnSourceWindowFileReload, OnSpawnRegionsLoaded, OnSpawnVehicleEnd, OnSpawnVehicleStart, OnSteam* (GameJoin, RefreshInternetServers, RulesRefreshComplete, ServerFailedToRespond2, ServerResponded, ServerResponded2), OnTabAdded, OnTabRemoved, OnTemplateTextInit, OnThrowableExplode, OnThunderEvent, OnTick, OnTickEvenPaused, OnTileObjectAdded, OnTileRemoved, OnTriggerNPCEvent, OnUpdateModdedWeatherStage, OnVehicleDamageTexture, OnWarUpdate, OnWaterAmountChange, OnWeaponHitCharacter, OnWeaponHitThumpable, OnWeaponHitTree, OnWeaponHitXp, OnWeaponSwing, OnWeaponSwingHitPoint, OnWeatherPeriodComplete/Stage/Start/Stop, OnWorldMessage, OnWorldSound, OnZombieCreate, OnZombieDead, OnZombieUpdate, OptionControllerButtonStyleChanged, OptionGamepadBindingPresetChanged, ReceiveFactionInvite, ReceiveSafehouseInvite, RefreshCheats, RenderOpaqueObjectsInWorld, RequestMedicalCheck, RequestTrade, ReuseGridsquare, SendCustomModData, ServerPinged, SetDragItem, SwitchChatStream, SyncFaction, SyncFactionServer, TradingUIAddItem, TradingUIRemoveItem, TradingUIUpdateState, ViewBannedIPs, ViewBannedSteamIDs, ViewTickets.
  - Vanilla Lua registers more events on its own; for example, `onFillSearchIconContextMenu` appears in the stubs.
- **Where to find documented signatures:**
  - Community JavaDocs for **42.21.0**, including the `LuaEventManager` page ([albion.codeberg.page/PZ-JavaDocs](https://albion.codeberg.page/PZ-JavaDocs/)). The GitHub mirror is archived; its last version is 42.20.0 ([GitHub ProjectZomboidJavaDocs](https://github.com/demiurgeQuantified/ProjectZomboidJavaDocs)).
  - Current EmmyLua stubs ([PZ-Umbrella/Umbrella](https://github.com/PZ-Umbrella/Umbrella), pushed 2026-11-09).
  - Archived event stubs, declared "very out of date" by their author ([PZEventStubs](https://github.com/demiurgeQuantified/PZEventStubs)).
- **Signatures from PZEventStubs** **[B41/B42-era source; verify against 42.21 JavaDocs]** ([PZEventStubs Events.lua](https://github.com/demiurgeQuantified/PZEventStubs)):
  - `OnGameBoot()`; `OnGameStart()`; `OnCreatePlayer(playerNum:int, player:IsoPlayer)`.
  - `OnTick(tick:double)`, every game tick; `EveryOneMinute()` and `EveryTenMinutes()` in in-game minutes; `EveryHours()`; `EveryDays()`.
  - `OnWeaponHitCharacter(attacker:IsoGameCharacter, target:IsoGameCharacter, weapon:HandWeapon, damage:float)`.
  - `OnHitZombie(zombie:IsoZombie, attacker:IsoGameCharacter, bodyPart:BodyPartType, weapon:HandWeapon)`.
  - `OnZombieDead(zombie:IsoZombie)`: "The zombie's inventory is not filled with loot when this event fires ... The corpse does not exist until a few seconds later."
  - `OnCharacterDeath(character)`: fires for any character, zombies included; `OnPlayerDeath(player)`.
  - `OnPlayerGetDamage(character, damageType, damage)`: "Fires every time a local player takes damage ... It also fires when zombies are hit by weapons: this is the only case in which the event fires on the server."
  - `OnWeaponSwing(attacker:IsoPlayer, weapon:HandWeapon)`; `OnPlayerAttackFinished(player, weapon)`; `OnWeaponHitXp(attacker, weapon, target, damage)`.
  - `OnPlayerUpdate(player)`; `OnZombieUpdate(zombie)`, which is costly; `OnKeyPressed(key:int)`.
  - `OnFillInventoryObjectContextMenu(playerNum, context:ISContextMenu, items)`: items are "a table of ContextMenuItemStacks" when only full stacks are selected, otherwise InventoryItems.
  - `OnFillWorldObjectContextMenu(playerNum, context, worldobjects, test:boolean)`: when `test` is true, the menu is only probed and not displayed.
  - `OnPreDistributionMerge()`.
  - `OnInitGlobalModData(newGame:boolean)`: "the earliest event after Sandbox Options are loaded."
  - `OnReceiveGlobalModData(key:string, data:table|false)`.
  - `OnClientCommand(module, command, player:IsoPlayer, args:table)`, server side; `OnServerCommand(module, command, args:table)`, client side.
  - `OnContainerUpdate(object)`; `OnInitWorld()`; `OnLoad()`; `OnServerStarted()`.
- **Stack tables in inventory menus.** Vanilla unwraps stack tables via `v.items[1]` ([Local client/ISUI/ISInventoryPaneContextMenu.lua](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/media/lua/client/ISUI/ISInventoryPaneContextMenu.lua), lines 130-134).
- **Command dispatch in vanilla:**
  - Server: `ClientCommands.OnClientCommand = function(module, command, player, args) if Commands[module] and Commands[module][command] then ... Commands[module][command](player, args) end end`, then `Events.OnClientCommand.Add(ClientCommands.OnClientCommand)` ([Local server/ClientCommands.lua](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/media/lua/server/ClientCommands.lua), lines 1346-1357).
  - Client: `Events.OnServerCommand.Add(ServerCommands.OnServerCommand)`, with handlers taking `(args)` ([Local client/ServerCommands.lua](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/media/lua/client/ServerCommands.lua)).
- **Custom events [B42].** Vanilla declares and fires them like this ([Local client/Foraging/ISSearchManager.lua](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/media/lua/client/Foraging/ISSearchManager.lua), lines 34-36 and 1436):
  ```lua
  LuaEventManager.AddEvent("onToggleSearchMode")
  triggerEvent("onToggleSearchMode", self.character, self.isSearchMode)
  ```
  - No `LuaEvents` identifier exists in 42.21 vanilla Lua, in the `zombie/Lua/*.class` constants, or in any installed B42 workshop mod (local grep). `triggerEvent` is a 42.21 global ([Local projectzomboid.jar](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/projectzomboid.jar)).
- **Removing callbacks.** `Events.X.Remove(fn)` is used 15 times in vanilla Lua (local grep).
- **OnTick on the server.** Fletcher registers `Events.OnTick`, `Events.OnClientCommand` and `Events.OnZombieDead` inside its server-only block, so OnTick fires on the server ([Local Fletcher Server.lua](file:///Users/user/Library/Application%20Support/Steam/steamapps/workshop/content/108600/3813857786/mods/Fletcher/42/media/lua/server/Fletcher/Server.lua), lines 571-573).
- **Loot.** Fletcher adds items on `Events.OnPreDistributionMerge` by appending `(fullType, weight)` pairs to `ProceduralDistributions.list[<listName>].items`. It checks that each list exists first, because "an insert into a missing list vanishes silently" ([Local Fletcher Distributions.lua](file:///Users/user/Library/Application%20Support/Steam/steamapps/workshop/content/108600/3813857786/mods/Fletcher/42/media/lua/server/Fletcher/Distributions.lua)):
  ```lua
  local list = ProceduralDistributions.list["GunStoreRifles"]
  if list and list.items then
      table.insert(list.items, "MyMod.RayGun")   -- name and weight go in together
      table.insert(list.items, 2)
  end
  ```
- **42.22 moved combat damage server-side.** 42.22 "Moved damage calculations server-side to address issues where damage was not being applied correctly" ([Steam 42.22 Pre-Release](https://store.steampowered.com/news/app/108600/view/1847286114049399); [Steam 42.22.2](https://store.steampowered.com/news/app/108600/view/1848664643355564)).

### Inferences
- Since 42.22, the side on which `OnWeaponHitCharacter`, `OnHitZombie` and `OnPlayerGetDamage` fire, and whether changing damage there takes effect, may differ from 42.21 and B41. A combat mod should log `isClient()`/`isServer()` inside these callbacks on 42.22 before relying on them.
- Avoid `OnTick`, `OnPlayerUpdate` and `OnZombieUpdate` for anything heavy. Prefer `EveryOneMinute`/`EveryTenMinutes`, or throttle on `getTimestampMs()`.
- Prefix custom event names with the mod ID, for example `MyMod_OnRayFired`, to avoid collisions.

### Gaps
- Exact parameters for each event in 42.21/42.22 were not checked against the JavaDocs pages beyond confirming the pages exist. The stubs are archived.
- Whether `OnHitZombie` and `OnWeaponHitCharacter` fire on the client, the server, or both in 42.21 versus 42.22 MP is not documented in any source found.

---

## 3. Exposed Java API: classes, globals, JavaDocs, players/world/items, ModData, timers

### Takeaway
Lua can only reach classes registered in `LuaManager$Exposer`: 986 non-JDK classes in 42.21, including IsoPlayer, IsoZombie, HandWeapon, InventoryItem, ItemContainer, IsoCell, IsoGridSquare, GameTime, SandboxOptions, ModData, Role and Capability. Global functions live in `LuaManager$GlobalObject`.

The up-to-date reference is the community JavaDocs for 42.21.0 at albion.codeberg.page. Java lists are 0-indexed (`:get(i)`, `:size()`).

There is no `setTimeout`. Delays are written with `OnTick` plus `getTimestampMs()`, or with game-time events.

### Cited Findings
- **Exposed classes.** In 42.21, `zombie/Lua/LuaManager$Exposer.class` references 986 non-`java/` classes. Among them: `zombie/characters/IsoPlayer`, `IsoZombie`, `BodyDamage`, `zombie/inventory/InventoryItem`, `types/HandWeapon`, `ItemContainer`, `ItemPickerJava`, `zombie/iso/IsoCell`, `IsoGridSquare`, `zombie/GameTime`, `zombie/SandboxOptions`, `zombie/world/moddata/ModData`, `zombie/characters/Role`, `Capability`, `zombie/ui/UIElement`, `zombie/scripting/ScriptManager`, `zombie/debug/DebugLog`, `DebugType`, `zombie/core/Translator`, and many `zombie/entity/components/fluids/*` ([Local projectzomboid.jar](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/projectzomboid.jar)).
- **Global functions present in 42.21 `LuaManager$GlobalObject`:** `getPlayer getSpecificPlayer getPlayerByOnlineID getPlayerFromUsername getOnlinePlayers getCell getWorld getCore getGameTime getSandboxOptions getScriptManager getActivatedMods getServerOptions getServerSettingsManager instanceof isClient isServer isCoopHost isAdmin getAccessLevel getDebug sendClientCommand sendServerCommand sendAddItemToContainer sendRemoveItemFromContainer syncItemFields syncItemModData sendItemStats syncHandWeaponFields syncItemActivated sendObjectChange sendAttachedItem sendClothing sendHumanVisual sendVisual sendEquip sendDamage sendHitPlayer sendPlayerExtraInfo sendPlayerStatsChange sendSyncPlayerFields syncPlayerStats addXp addZombiesInOutfit createHordeFromTo setAggroTarget addSound getText getTextOrNull getFileReader getFileWriter getModFileReader getModFileWriter getTimestamp getTimestampMs getGameSpeed isGamePaused ZombRand ZombRandFloat triggerEvent reloadLuaFile reloadServerLuaFile getLuaDebuggerErrors` ([Local projectzomboid.jar](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/projectzomboid.jar)). This list was found by checking specific names; it is not exhaustive.
- **JavaDocs.**
  - Community JavaDocs show "42.21.0" on the overview and the `zombie/Lua/LuaEventManager.html` page ([albion.codeberg.page/PZ-JavaDocs](https://albion.codeberg.page/PZ-JavaDocs/)). The repository moved from GitHub because "Github pages has become too slow" ([GitHub archive notice](https://github.com/demiurgeQuantified/ProjectZomboidJavaDocs)).
  - "Unofficial documentation for Project Zomboid's Lua classes" ([demiurgequantified.github.io/ProjectZomboidLuaDocs](https://demiurgequantified.github.io/ProjectZomboidLuaDocs/md_Callbacks.html)).
  - A data-compiled API docs project ([PZ-Wiki-Modding/PZ-API-Docs](https://github.com/PZ-Wiki-Modding/PZ-API-Docs)).
  - The official `projectzomboid.com/modding/` returned a Cloudflare 403 challenge, so its version could not be checked.
- **`instanceof` and world/zombie lookups.** Vanilla uses `if instanceof(o, 'IsoThumpable') then` and `getCell():getGridSquare(args.x, args.y, args.z)` ([Local server/ClientCommands.lua](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/media/lua/server/ClientCommands.lua)).
  - Fletcher finds a zombie by its online ID ([Local Fletcher Server.lua](file:///Users/user/Library/Application%20Support/Steam/steamapps/workshop/content/108600/3813857786/mods/Fletcher/42/media/lua/server/Fletcher/Server.lua)):
    ```lua
    local sq = getCell():getGridSquare(x, y, z)
    local objs = sq and sq:getMovingObjects()
    for i = 0, (objs and objs:size() or 0) - 1 do
        local o = objs:get(i)
        if instanceof(o, "IsoZombie") and o:getOnlineID() == id then return o end
    end
    ```
  - It finds corpses with `sq:getDeadBodys()` and players with `getPlayerByOnlineID(id)`, and loops over `getOnlinePlayers()` with `:size()`/`:get(i)` to send to nearby players ([Local Fletcher shared/Fletcher/Core.lua](file:///Users/user/Library/Application%20Support/Steam/steamapps/workshop/content/108600/3813857786/mods/Fletcher/42/media/lua/shared/Fletcher/Core.lua)).
- **Items (server side in B42 MP).** `local item = player:getInventory():AddItem(args.newBag); sendAddItemToContainer(player:getInventory(), item)` ([Local server/ClientCommands.lua](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/media/lua/server/ClientCommands.lua), lines 229-230).
  - Item state is pushed with `self.petrolCan:syncItemFields(); sendItemStats(self.petrolCan)` ([Local shared/TimedActions/ISTakeFuel.lua](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/media/lua/shared/TimedActions/ISTakeFuel.lua)).
  - Fletcher calls `syncHandWeaponFields(character, weapon)` on the client after changing weapon fields, and `pcall(syncItemModData, character, item)` on the server after changing item modData ([Local Fletcher shared/Fletcher/Reload.lua](file:///Users/user/Library/Application%20Support/Steam/steamapps/workshop/content/108600/3813857786/mods/Fletcher/42/media/lua/shared/Fletcher/Reload.lua)).
  - Vanilla usage counts: `sendAddItemToContainer` 93, `sendRemoveItemFromContainer` 84, `syncItemFields` 43, `sendItemStats` 21, `syncHandWeaponFields` 13, `transmitModData` 37, `sendObjectChange` 47, `syncItemModData` 1 (local grep).
- **Global ModData.** 42.21 `ModData` methods: `add, create, exists, get, getOrCreate, getTableNames, remove, request, transmit` ([Local projectzomboid.jar](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/projectzomboid.jar)).
  - Vanilla server code: `forageData = ModData.getOrCreate("forageData")`, then after edits `ModData.transmit("forageData")` ([Local server/Foraging/forageServer.lua](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/media/lua/server/Foraging/forageServer.lua)).
  - The receiving side uses `OnReceiveGlobalModData(key, data|false)` ([PZEventStubs](https://github.com/demiurgeQuantified/PZEventStubs)).
  - Fletcher's Reload.lua mentions registering on `OnInitGlobalModData` ([Local Fletcher Reload.lua](file:///Users/user/Library/Application%20Support/Steam/steamapps/workshop/content/108600/3813857786/mods/Fletcher/42/media/lua/shared/Fletcher/Reload.lua)).
- **Object modData.** `getModData()` on items, players and IsoObjects returns a persistent Lua table. Vanilla pushes IsoObject changes with `obj:transmitModData()` (37 uses) and `obj:sendObjectChange(IsoObjectChange.DRYER_STATE)` ([Local shared/TimedActions/ISToggleClothingDryer.lua](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/media/lua/shared/TimedActions/ISToggleClothingDryer.lua)).
- **Timers.** The only timer helper in the install is `media/luaexamples/ISTimer.lua`, in an examples folder outside `media/lua` ([Local luaexamples/ISTimer.lua](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/media/luaexamples/ISTimer.lua)). `getTimestampMs` is a global ([Local projectzomboid.jar](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/projectzomboid.jar)). Fletcher times its delays in milliseconds, for example `F.SERVER_RESOLVE_MS = 300` and `entry.t = getTimestampMs()` ([Local Fletcher Server.lua](file:///Users/user/Library/Application%20Support/Steam/steamapps/workshop/content/108600/3813857786/mods/Fletcher/42/media/lua/server/Fletcher/Server.lua)).
- **Permissions [B42 change].** Vanilla B42 checks `player:getRole():hasCapability(Capability.UseBrushToolManager)` (157 `hasCapability(Capability.` uses). Legacy `getAccessLevel()`/`isAdmin()` survive in about 15 places, for example `client/DebugUIs/AdminContextMenu.lua` ([Local server/ClientCommands.lua](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/media/lua/server/ClientCommands.lua)). The Role and Capability classes are exposed.
- **Registries [B42 change].** 42.13 "Introduced a namespaced resource system (ResourceLocation, Registry)", "Refactored ItemTag from an enum to a class with registry support", refactored ItemBodyLocation and added `CharacterStat`; "Allow mods to fill registries by running + how to update mods in 42.13.0 guide". 42.13 also "Updated JRE to Java 25" ([Steam 42.13.0](https://store.steampowered.com/news/app/108600/view/1818752592122972)). The local console confirms `java.runtime.version=25.0.1+8-LTS` ([Local console.txt](file:///Users/user/Zomboid/console.txt)).

### Inferences
- `getPlayer()` returns local player 0 and `getSpecificPlayer(playerNum)` serves split-screen; both are client concepts. On the server, use the `player` argument of `OnClientCommand`, or `getOnlinePlayers()`.
- Timer template, built from the cited globals and not tested:
  ```lua
  local MyTimers = {}
  local function after(ms, fn) MyTimers[#MyTimers + 1] = { t = getTimestampMs() + ms, fn = fn } end
  Events.OnTick.Add(function()
      if #MyTimers == 0 then return end
      local now = getTimestampMs()
      for i = #MyTimers, 1, -1 do
          if now >= MyTimers[i].t then local f = table.remove(MyTimers, i).fn; f() end
      end
  end)
  ```
- Global ModData sync template, built from the cited methods and the community-standard flow (B41-documented, not re-verified on B42):
  ```lua
  -- server (or SP)
  Events.OnInitGlobalModData.Add(function(isNewGame) MyMod.data = ModData.getOrCreate("MyMod") end)
  local function save() ModData.transmit("MyMod") end        -- push to clients after changes
  -- client (MP)
  Events.OnInitGlobalModData.Add(function() if isClient() then ModData.request("MyMod") end end)
  Events.OnReceiveGlobalModData.Add(function(key, data)
      if key == "MyMod" and data then ModData.add(key, data); MyMod.data = data end
  end)
  ```

### Gaps
- `ModData.transmit` semantics when called from a client (does it upload to the server?) were not verified for B42.
- Whether `player:getModData()` edits made on the client persist or sync in B42 MP is unverified. Assume they do not, and set authoritative values on the server.
- The full GlobalObject function list was not enumerated. Use the JavaDocs `LuaManager.GlobalObject` page.

---

## 4. UI basics: ISUIElement, ISPanel, ISButton, context menus, tooltips, Mod Options

### Takeaway
Classic B42 UI is still the Lua `ISUI` framework in `client/ISUI` (ISUIElement → ISPanel/ISButton/ISCollapsableWindow...). Context menus are built in `OnFillInventoryObjectContextMenu`/`OnFillWorldObjectContextMenu` with `context:addOption(...)`, and tooltips come from `ISWorldObjectContextMenu.addToolTip()`.

B42 ships a built-in **PZAPI.ModOptions** API, which writes to `ModOptions.ini`, plus a new `PZAPI/ui` component library. Mod Options are client-local, so gameplay rules for MP belong in sandbox options.

### Cited Findings
- **Constructors in 42.21:** `ISButton:new(x, y, width, height, title, clicktarget, onclick, onmousedown, allowMouseUpProcessing)`, `ISPanel:new(x, y, width, height)`, `ISCollapsableWindow:new(x, y, width, height)`, `ISTickBox:new(x, y, width, height, name, changeOptionTarget, changeOptionMethod, arg1, arg2)`, `ISTextEntryBox:new(title, x, y, width, height)`, `ISToolTip:new()`.
  - ISUIElement methods: `initialise`, `instantiate`, `addToUIManager`, `removeFromUIManager`, `addChild`, `setVisible`. ISButton has `setEnable`. ISPanel has `initialise` and `prerender` ([Local client/ISUI/](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/media/lua/client/ISUI/ISButton.lua)).
  - 323 vanilla classes `derive` from ISPanel or ISCollapsableWindow (local grep).
- **Context menu API:** `ISContextMenu:addOption(name, target, onSelect, param1..param10)`, `addOptionOnTop(...)`, `insertOptionAfter(prevOptionName, name, target, onSelect, ...)`, `removeOptionByName(optName)`, `getOptionFromName(name)`, `addSubMenu(option, menu)`, `getNew(parentContext)`.
  - Option fields: `option.notAvailable` greys the option and blocks selection; `option.toolTip` is shown on hover ([Local client/ISUI/ISContextMenu.lua](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/media/lua/client/ISUI/ISContextMenu.lua), lines 66, 207-213 and 873-1199).
- **Tooltip pool:** `ISWorldObjectContextMenu.addToolTip = function() ... tooltip:reset() ... return tooltip end` ([Local client/ISUI/ISWorldObjectContextMenu.lua](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/media/lua/client/ISUI/ISWorldObjectContextMenu.lua), line 2631). ISToolTip exposes `description`, `setName`, `setTexture` ([Local ISToolTip.lua](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/media/lua/client/ISUI/ISToolTip.lua)).
- **PZAPI.ModOptions [B42 vanilla]** ([Local client/PZAPI/ModOptions.lua](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/media/lua/client/PZAPI/ModOptions.lua)):
  - `PZAPI.ModOptions:create(modOptionsID, name)` returns an `options` object with `addTitle(name)`, `addDescription(text)`, `addSeparator()`, `addTextEntry(id, name, value, tooltip)`, `addTickBox(id, name, value, tooltip)`, `addMultipleTickBox(id, name, tooltip)`, `addComboBox(id, name, tooltip)` (then `:addItem(name, isSelected)`), `addColorPicker(id, name, r, g, b, a, tooltip)`, `addKeyBind(id, name, key, tooltip)`, `addSlider(id, name, min, max, step, value, tooltip)`, `addButton(id, name, tooltip, onclickfunc, target, ...)`.
  - Each option has `getValue`, `setValue` and `setEnabled`, plus `onChange`/`onChangeApply` hooks. `options.apply` is a callback.
  - `PZAPI.ModOptions:getOptions(id)` looks options up. `save()`/`load()` write lines like `type|modID|optionID|value` via `getFileWriter("ModOptions.ini", true, false)`.
- **Real Mod Options example:** ZombieBuddy guards with `if not PZAPI or not PZAPI.ModOptions then return end`, calls `options:addSlider("watermarkOpacity", "UI_ZB_WatermarkOpacity", 0.0, 1.0, 0.05, 0.4)` and `options:addTickBox(...)`, sets `config.x.onChange = fn` and `options.apply = applySettings`, and adds `Events.OnMainMenuEnter.Add(applySettings)` ([Local ZombieBuddy 42/media/lua/client/ZombieBuddy_Options.lua](file:///Users/user/Library/Application%20Support/Steam/steamapps/workshop/content/108600/3619862853/mods/ZombieBuddy/42/media/lua/client/ZombieBuddy_Options.lua)).
- **Mod Options fixes in 42.13:** "Fixed Empty textEntry string in modOptions prevents menu from loading" and "Fixed Mod options passing nil as a string parameter if the field is left empty (it will re replaced by a string with a single space)" ([Steam 42.13.0](https://store.steampowered.com/news/app/108600/view/1818752592122972)).
- **New component UI library [B42].** `client/PZAPI/ui/` contains atoms (Node, Text, TextEntry, Texture), molecules (ImageButton, Panel, ScrollBarVertical, TabPanel, TextButton) and organisms (Window, Inventory, BuildUI, FishWindow, PrintMedia, TestExample) ([Local client/PZAPI/ui](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/media/lua/client/PZAPI/ui/organisms/TestExample.lua)).
- **Translations [B42 change].** 42.15 "Localization clean-up. Translation files are now in json" ([Steam 42.15.0](https://store.steampowered.com/news/app/108600/view/1826362059930323)). Vanilla ships `media/lua/shared/Translate/EN/{UI.json, ContextMenu.json, Tooltip.json, Sandbox.json, ItemName.json, ...}` ([Local Translate/EN](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/media/lua/shared/Translate/EN/UI.json)). ZombieBuddy keeps its strings in `common/media/lua/shared/Translate/EN/UI.json` as `"UI_ZB_...": "..."` ([Local ZB UI.json](file:///Users/user/Library/Application%20Support/Steam/steamapps/workshop/content/108600/3619862853/mods/ZombieBuddy/common/media/lua/shared/Translate/EN/UI.json)).

### Inferences
- Context-menu template, built from the cited APIs and not tested:
  ```lua
  -- client/MyMod/ContextMenu.lua
  local function onFillInv(playerNum, context, items)
      local player = getSpecificPlayer(playerNum)
      for _, v in ipairs(items) do
          local item = instanceof(v, "InventoryItem") and v or v.items[1]   -- stack table case
          if item and item:getFullType() == "MyMod.RayGun" then
              local opt = context:addOption(getText("ContextMenu_MyMod_Calibrate"), item, MyMod.onCalibrate, player)
              local tt = ISWorldObjectContextMenu.addToolTip()
              tt.description = getText("Tooltip_MyMod_Calibrate")
              opt.toolTip = tt
              if not MyMod.canCalibrate(player, item) then opt.notAvailable = true end
              break
          end
      end
  end
  Events.OnFillInventoryObjectContextMenu.Add(onFillInv)
  ```
  The `onSelect` handler should queue a shared-folder timed action, for example `ISTimedActionQueue.add(MyCalibrateAction:new(player, item))`, not change state directly, so that the server runs `complete()` (see §6).
- Panel template: `MyPanel = ISPanel:derive("MyPanel")`. In `MyPanel:new(x, y, w, h)`, build with `ISPanel.new(self, ...)` and add children in `createChildren()` with `ISButton:new(...)` then `:initialise()` and `self:addChild(btn)`. Show it with `panel:initialise(); panel:addToUIManager()`.
- Use Mod Options only for per-player cosmetic or client preferences such as HUD and keys. Anything that changes gameplay must be a sandbox option, which the server owns and syncs.

### Gaps
- No documentation was found on whether the `PZAPI/ui` component library is intended as a public API or is still experimental.
- The resolved on-disk path of `ModOptions.ini` was not confirmed; `~/Zomboid/Lua/` exists locally and is the likely location.

---

## 5. Sandbox options: `media/sandbox-options.txt`, translations, `SandboxVars`

### Takeaway
Declare options in `<version>/media/sandbox-options.txt` with `VERSION = 1,` and `option <Table>.<Name> { type=..., default=..., min/max, page=..., translation=... }`. Read them in Lua as `SandboxVars.<Table>.<Name>` once sandbox options are loaded; `OnInitGlobalModData` is the earliest event for that.

In B42 the translation file is JSON, `media/lua/shared/Translate/EN/Sandbox.json`, with keys `Sandbox_<page>`, `Sandbox_<translation>` and `Sandbox_<translation>_tooltip`. The B41 `Sandbox_EN.txt` Lua-table format is obsolete since 42.15.

### Cited Findings
- **Format.** The file must be named `sandbox-options.txt` and sit in the mod's `media/` folder; its first line is `VERSION = 1,`.
  - Option name syntax is `option MyMod.Name {...}`, read as `SandboxVars.MyMod.Name`. Nested tables are not allowed.
  - Types: `boolean`, `integer` and `double` (with `min`/`max`/`default`), `string`, and `enum` (`numValues`, `default`, `valueTranslation`).
  - Source: [PZModdingGuides: SandboxOptions.md](https://github.com/demiurgeQuantified/PZModdingGuides/blob/HEAD/guides/SandboxOptions.md) (format documented in the B41 era; the `.txt` translation part is **[B41-only]**).
- **Real B42 example** from Fletcher 0.13.0, `versionMin=42.20` ([Local Fletcher media/sandbox-options.txt](file:///Users/user/Library/Application%20Support/Steam/steamapps/workshop/content/108600/3813857786/mods/Fletcher/42/media/sandbox-options.txt)):
  ```
  VERSION = 1,
  option Fletcher.TrueProjectiles {
      page = Fletcher, translation = Fletcher_TrueProjectiles,
      type = boolean, default = true,
  }
  option Fletcher.ArrowSpread {
      page = Fletcher, translation = Fletcher_ArrowSpread,
      type = double, min = 0.25, max = 3.0, default = 1.0,
  }
  option Fletcher.HunterZombieBows {
      page = Fletcher, translation = Fletcher_HunterZombieBows,
      type = integer, min = 0, max = 100, default = 10,
  }
  ```
  - Comments `/* ... */` are allowed.
  - Fletcher also declares `option MultiplierConfig.Archery` (double 0-1000, default 1). Without it, "every Archery XP award threw a NullPointerException" when the global XP multiplier is off, because the game's AddXP reads `MultiplierConfig.<perk>`. This matters for mods that add a custom perk.
- **B42 JSON translations** ([Local Fletcher lua/shared/Translate/EN/Sandbox.json](file:///Users/user/Library/Application%20Support/Steam/steamapps/workshop/content/108600/3813857786/mods/Fletcher/42/media/lua/shared/Translate/EN/Sandbox.json)):
  ```json
  {
      "Sandbox_Fletcher": "Fletcher",
      "Sandbox_Fletcher_TrueProjectiles": "Arrows Fly",
      "Sandbox_Fletcher_TrueProjectiles_tooltip": "Arrows and bolts fly as real projectiles: ..."
  }
  ```
  - The vanilla `Sandbox.json` uses the same scheme, including enum values as `"Sandbox_ZombieCount_option1": "Insane"` ([Local vanilla Sandbox.json](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/media/lua/shared/Translate/EN/Sandbox.json)).
  - Other languages go in sibling folders (Fletcher ships CN, ES, ES_CL, ES_MX, PTBR, RU).
  - JSON became mandatory in 42.15: "Translation files are now in json". The same notes contain "Fixed translation loading order" ([Steam 42.15.0](https://store.steampowered.com/news/app/108600/view/1826362059930323)).
- **Enum value labels.** `valueTranslation = MyMod_X_Values` maps to `Sandbox_MyMod_X_Values_option1..N` ([SandboxOptions.md](https://github.com/demiurgeQuantified/PZModdingGuides/blob/HEAD/guides/SandboxOptions.md), B41-era). For mods under B42 JSON this is **[Unverified]**, though vanilla's `_optionN` suffix matches.
- **Timing.** "OnInitGlobalModData: ... This is the earliest event after Sandbox Options are loaded." ([PZEventStubs](https://github.com/demiurgeQuantified/PZEventStubs)). The `SandboxOptions` class and the `getSandboxOptions()` global are exposed in 42.21 ([Local projectzomboid.jar](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/projectzomboid.jar)).
- **Common pitfall.** When the mod exists both as a Workshop subscription and as a local dev copy, the game may read the wrong `sandbox-options.txt`. The fix is to unsubscribe from your own Workshop item while developing ([SandboxOptions.md](https://github.com/demiurgeQuantified/PZModdingGuides/blob/HEAD/guides/SandboxOptions.md)).
- **Patch-note context.** 42.16 changed a vanilla sandbox option from a checkbox to a drop-down. Several 42.19-42.22 fixes concern sandbox options in MP, for example "All Known On Start" not working in MP, fixed in 42.22.2 ([Steam 42.16.0](https://store.steampowered.com/news/app/108600/view/1828441623111900); [Steam 42.22.2](https://store.steampowered.com/news/app/108600/view/1848664643355564)).

### Inferences
- Read `SandboxVars.MyMod.X` inside functions at call time, or cache it in `OnInitGlobalModData`/`OnGameStart`. Never read it at file load: the main menu loads Lua before any save exists.
- Guard with defaults, for example `local v = (SandboxVars.MyMod and SandboxVars.MyMod.X) or 1.0`, so a save created before an option was added does not crash.
- In MP, sandbox values come from the server's save or preset. That is why gameplay toggles belong here rather than in Mod Options.

### Gaps
- No primary B42 documentation of `sandbox-options.txt` keys beyond the community guide was found; the official wiki page could not be fetched (403).
- How B42 MP syncs SandboxVars to clients, and when the client copy becomes valid, was not verified.

---

## 6. Multiplayer in B42: status, authority, commands, sync, anti-cheat, local testing

### Takeaway
B42 MP is in the Stable build since 42.20 (2026-07-29) and is largely server-authoritative:
- Timed actions are re-created and completed on the server through `NetTimedAction`, which calls `new`, `serverStart`, `complete` and `serverStop`.
- Since 42.22, combat damage is computed on the server.
- An anti-cheat suite (Speed, NoClip, Hit*, Capability, XP...) is active.

Gameplay changes such as spawning items, editing zombies or world objects, XP and loot should therefore happen on the server: in a shared timed action's `complete()`, or in an `OnClientCommand` handler that validates input and then calls the B42 sync functions. The client only requests, predicts visuals and shows UI.

### Cited Findings
- **Status.** 42.13.0 (2025-12-11) was an MP "stress test". TIS recommended "only playing in coop or on whitelisted servers" and "Disable Debug and Mods (even client ones)" ([Steam 42.13.0](https://store.steampowered.com/news/app/108600/view/1818752592122972); [Steam: Unstable 42 MP Released](https://store.steampowered.com/news/app/108600/view/1818752592123010); [projectzomboid.com blog](https://projectzomboid.com/blog/news/2025/12/unstable-42-mp-released/)). 42.20 Stable includes MP ([Steam 42.20.0](https://store.steampowered.com/news/app/108600/view/1839676055882259)). TIS plans "continued multiplayer and controller improvement throughout the B42 patching and support process" ([Steam: BUILD 42 STABLE PLANS](https://store.steampowered.com/news/app/108600/view/1839041357029453)).
- **Official modder migration guide.** The 42.13 notes link "FAO MODDERS ... for information on how to update your mods to work with 42.13.0 and beyond, and how to make your mods MP compatible" to [TIS forums topic 88499 "Modding Migration Guide 42.13"](https://theindiestone.com/forums/index.php?/topic/88499-modding-migration-guide-4213/). The page returned 403 to automated fetch and **was not read**.
- **Server-run timed actions [B42].**
  - In 42.21 the Java class `zombie.core.NetTimedAction` references the Lua method names `new, serverStart, complete, serverStop, animEvent, getDuration, adjustMaxTime, isUsingTimeout`.
  - The client-side `LuaTimedActionNew` references `isValid, waitToStart, start, update, perform, stop, complete, animEvent, getDeltaModifiers, ...` ([Local projectzomboid.jar](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/projectzomboid.jar)).
  - 180 vanilla timed actions in `shared/TimedActions` define `complete()` and 43 define `serverStart()`, for example `ISReadABook:serverStart()` uses `emulateAnimEvent(self.netAction, ...)` ([Local shared/TimedActions/ISReadABook.lua](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/media/lua/shared/TimedActions/ISReadABook.lua)).
  - Secondary summary of 42.20: "The inventory system and all Timed Actions have been moved to the Project Zomboid server ... Clients now only run visuals" ([BisectHosting 42.20 summary](https://www.bisecthosting.com/blog/project-zomboid-build-42-20-patch-notes-stable-version-new-features-changes-content)). This exact sentence was not found in the Steam 42.20.0 notes; when that move happened is **[Unverified]**.
- **Minimal B42 vanilla timed action** ([Local shared/TimedActions/ISToggleClothingDryer.lua](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/media/lua/shared/TimedActions/ISToggleClothingDryer.lua)):
  ```lua
  require "TimedActions/ISBaseTimedAction"
  ISToggleClothingDryer = ISBaseTimedAction:derive("ISToggleClothingDryer");
  function ISToggleClothingDryer:isValid() return self.object:getObjectIndex() ~= -1 end
  function ISToggleClothingDryer:perform() ISBaseTimedAction.perform(self) end   -- client: dequeue/visuals
  function ISToggleClothingDryer:complete()                                       -- authoritative change
      if not self.object then return false end
      self.object:setActivated(not self.object:isActivated())
      self.object:sendObjectChange(IsoObjectChange.DRYER_STATE)
      return true
  end
  function ISToggleClothingDryer:getDuration()
      if self.character:isTimedActionInstant() then return 1 end
      return 1
  end
  function ISToggleClothingDryer:new(character, object)
      local o = ISBaseTimedAction.new(self, character)
      o.object = object
      o.maxTime = o:getDuration()
      return o
  end
  ```
  - `ISUnbarricadeAction:complete()` adds items with `player:getInventory():AddItem(metal); sendAddItemToContainer(player:getInventory(), metal)` ([Local ISUnbarricadeAction.lua](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/media/lua/shared/TimedActions/ISUnbarricadeAction.lua), lines 97-127).
- **Command API shapes in vanilla:**
  - `sendClientCommand(playerObj, 'bbq', 'setFuel', args)`.
  - `sendServerCommand(playerObj, 'ui', 'dirtyUI', {})` targets one client.
  - `sendServerCommand('erosion', 'disableForSquare', args)` broadcasts to all.
  - Permission check: `if not player:getRole():hasCapability(Capability.UseBrushToolManager) then ... return end`.
  - Sources: [Local server/ClientCommands.lua](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/media/lua/server/ClientCommands.lua); [Local client/ServerCommands.lua](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/media/lua/client/ServerCommands.lua).
- **Fletcher's anti-cheat design, a real 0.13.0 B42 MP mod** ([Local Fletcher Server.lua](file:///Users/user/Library/Application%20Support/Steam/steamapps/workshop/content/108600/3813857786/mods/Fletcher/42/media/lua/server/Fletcher/Server.lua)):
  - The arrow used is "the SERVER's record of what was nocked (md.fl_nocked on its copy of the bow...) ... no record, no arrow, so a client can't conjure or upgrade arrows".
  - `F.MAX_SHOT_OFFSET = 3`: maximum tiles between the claimed shot origin and the player.
  - "shot" reports are rejected when flying arrows are on, because "a 'shot' would be a hit the server can't check".
  - Input is clamped, for example `math.max(0, math.min(75, math.floor(tonumber(args and args.d) or 0)))`.
  - Visuals are relayed only to players within N tiles via `getOnlinePlayers()` + `sendServerCommand(p, ...)` (`F.sendNear` in Core.lua).
  - Every second, bow stats are re-applied on the server's copy "in case the server's copy is what combat reads".
- **Anti-cheat [B42].**
  - 42.21 ships `zombie.network.anticheats.AntiCheat{Capability, ChecksumUpdate, HitLongDistance, HitShortDistance, HitVehicle, HitWeapon, NoClip, None, PacketException, PacketRakNet, PacketType, PlayerUpdate, Power, SafeHouseMember, SafeHouseNotMember, SafeHouseOwner, Safety, Speed, Target, VehicleEnter, XPUpdate}` ([Local projectzomboid.jar](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/projectzomboid.jar)).
  - 42.18 "Redundant XP and XPPlayer anti-cheats and unused AddXP packet are removed" ([Steam 42.18.0](https://store.steampowered.com/news/app/108600/view/1832065502820909)).
  - 42.19 "Enabled command line arg, safehouse, XP, Permission, and Player anti-cheats" ([Steam 42.19.0](https://store.steampowered.com/news/app/108600/view/1833968530897275)).
  - 42.20 "Re-Worked and Re-Enabled anti-cheats", "'antiCheatItem' removed as now server-side" ([Steam 42.20.0](https://store.steampowered.com/news/app/108600/view/1839676055882259)).
  - 42.21 "Expanded anti-cheat system" ([Steam 42.21 Unstable](https://store.steampowered.com/news/app/108600/view/1844751498218925)); 42.22 "updated anti-cheat measures" ([Steam 42.22 Pre-Release](https://store.steampowered.com/news/app/108600/view/1847286114049399)).
  - Secondary: "A full anti-cheat suite covering Speed, Hit, NoClip, Inventory, and more has been enabled" ([BisectHosting](https://www.bisecthosting.com/blog/project-zomboid-build-42-20-patch-notes-stable-version-new-features-changes-content)).
- **Server-side damage.** 42.22: "Moved damage calculations server-side" ([Steam 42.22.2](https://store.steampowered.com/news/app/108600/view/1848664643355564)).
- **Mod consistency between client and server.** 42.15 "Fixed incorrect mod file comparison between client and server", "Fixed mod translation, modID, client-server files check logic" and "Improved error message when clients are missing a mod from the server" ([Steam 42.15.0](https://store.steampowered.com/news/app/108600/view/1826362059930323)).
- **Visual sync helpers used by Fletcher:** `syncHandWeaponFields(character, weapon)` on the client, `syncItemActivated(character, bow)`, `pcall(transmitBigWaterSplash, x, y, 0, 0)`, `sendAddItemToContainer(inv, item)` on the server, and `pcall(syncItemModData, character, item)` on the server ([Local Fletcher shared/](file:///Users/user/Library/Application%20Support/Steam/steamapps/workshop/content/108600/3813857786/mods/Fletcher/42/media/lua/shared/Fletcher/Core.lua)). `syncItemModData` and `syncItemActivated` are guarded with existence checks or `pcall`, a defensive habit against API churn.
- **Connection and host events and globals in 42.21:** `OnConnected`, `OnDisconnect`, `OnConnectFailed`, `OnCoopServerMessage`, `OnCoopJoinFailed`, `OnServerStarted`, `OnRolesReceived`, `isCoopHost` ([Local projectzomboid.jar](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/projectzomboid.jar)).

### Inferences
- SP+MP-safe command template, built from the vanilla and Fletcher patterns and not tested. In SP, call the server function directly, as Fletcher does ("singleplayer resolves everything on the client and never sends these commands"):
  ```lua
  -- shared/MyMod/Net.lua
  local MyMod = require "MyMod/Core"
  MyMod.Server = MyMod.Server or {}
  function MyMod.request(player, command, args)
      if isClient() then sendClientCommand(player, "MyMod", command, args)
      else MyMod.Server[command](player, args) end          -- SP (or host-side code)
  end
  -- server/MyMod/Server.lua
  if isClient() then return end
  local MyMod = require "MyMod/Core"
  local ALLOWED = { ["MyMod.RayGunBattery"] = true }
  function MyMod.Server.giveBattery(player, args)
      if type(args) ~= "table" or not ALLOWED[args.type] then return end      -- never trust the client
      if not player:getInventory():containsTypeRecurse("MyMod.Charger") then return end  -- re-check rules server-side
      local item = player:getInventory():AddItem(args.type)
      sendAddItemToContainer(player:getInventory(), item)                      -- B42: push to the client
  end
  Events.OnClientCommand.Add(function(module, command, player, args)
      if module ~= "MyMod" then return end
      local f = MyMod.Server[command]; if f then f(player, args) end
  end)
  -- client/MyMod/Client.lua  (server -> client feedback / visuals)
  Events.OnServerCommand.Add(function(module, command, args)
      if module ~= "MyMod" then return end
      if command == "fx" then --[[ play local visual at args.x,args.y ]] end
  end)
  ```
- Rules of thumb for B42 MP:
  - Item creation, removal and edits, zombie HP and state changes, XP, and world-object edits must run on the server, inside a timed action's `complete()` or a validated `OnClientCommand`. Each change must be followed by the matching sync call: `sendAddItemToContainer`, `sendRemoveItemFromContainer`, `syncItemFields`/`sendItemStats`, `sendObjectChange`/`transmitModData`.
  - The client handles input, UI, sounds, particles and prediction.
  - Every client-sent value must be validated: type, range, distance to player, ownership, cooldown.
  - Broadcast only to nearby players.
  - Use the `player` argument as identity and never trust `args.playerId`.
- Because 42.22 moved damage server-side, client-side changes to damage in hit events will probably be ignored or overwritten in MP. Test on 42.22.
- **Local MP testing, from general knowledge and not verified here.** The in-game "Host" menu starts a co-op server on the same machine (`isCoopHost()`). A second client needs a second machine or Steam account. Test SP, host-and-join, and a dedicated server: SP hides bugs because both sides share one Lua state. TIS asks to disable Debug in MP.

### Gaps
- The official 42.13 migration guide, with exact rules for `new()` argument serialisation, `serverStart` and which functions run where, could not be fetched (403). A human should read it.
- Whether `sendClientCommand` in SP triggers `OnClientCommand` locally in B42 is unknown. The `OnClientCommand` string appears in GlobalObject's constants, which suggests a local fallback, but this is unproven. Use the explicit SP branch above.
- Dedicated server on macOS: no server launch scripts exist in the local Mac install (`Contents/MacOS` holds only `JavaAppLauncher`). The Steam "Project Zomboid Dedicated Server" tool's platform support was not verified.
- Server-side mod ownership of `player:getModData()` and the anti-cheat thresholds, which could flag a mod moving players or changing speed, were not documented.

---

## 7. Java mods via ZombieBuddy: what it is, mod.info, patches, Gradle, signing, install, risks

### Takeaway
ZombieBuddy (ZB) is a third-party Java agent built on ByteBuddy. Players must install it manually once:
- macOS/Linux: copy `ZombieBuddy.jar` into the game's Java folder and add `-javaagent:ZombieBuddy.jar --` to Steam launch options.
- Windows: run the installer, or use `zbNative.dll` with `-agentlib:zbNative --`.

It then loads a jar declared in a mod's `mod.info` (`require=\ZombieBuddy`, `javaJarFile`, `javaPkgName`, optional `ZBVersionMin/Max`). It applies `@Patch` advice and delegation on game classes and can expose Java to Lua. Every new or changed jar needs per-user approval keyed by SHA-256, and optional Ed25519 "ZBS" signatures tied to a SteamID64 can enable author trust.

TIS says Java mods are **not officially supported**, will break on updates, and carry real security risk. 42.22 added JRE integrity checks shown in the watermark. ZB lists support for "B41, B42.12-B42.21"; 42.22 is not listed.

Use Java only when no Lua hook or event exists for what you need.

### Cited Findings
- **What it is.** "A Java agent-based framework that allows modders to: Patch game classes at runtime using bytecode manipulation; Expose Java classes to Lua; Apply patches declaratively using simple annotations; Load Java code from mods". Built on ByteBuddy; "multiple mods can patch the same class without conflicts" ([Local ZombieBuddy README.md](file:///Users/user/Library/Application%20Support/Steam/steamapps/workshop/content/108600/3619862853/mods/ZombieBuddy/README.md); [GitHub zed-0xff/ZombieBuddy](https://github.com/zed-0xff/ZombieBuddy)).
- **Versions.**
  - The Workshop copy installed here is **2.3.4** ([Local java/VERSION](file:///Users/user/Library/Application%20Support/Steam/steamapps/workshop/content/108600/3619862853/mods/ZombieBuddy/java/VERSION)); the GitHub release v2.3.4 is dated 2026-10-03.
  - The GitHub master is **3.0.0-beta3** (pushed 2026-11-04). It changes the annotation import to `me.zed_0xff.zombie_buddy.annotations.Patch` (from `me.zed_0xff.zombie_buddy.Patch`), drops `static` on patch classes, and adds multiple jars per mod (`javaJarFile2` / `ZBVersionMin2`, "Since ZombieBuddy 3.0") ([GitHub master doc/ModdingGuide.md](https://github.com/zed-0xff/ZombieBuddy/blob/HEAD/doc/ModdingGuide.md)).
  - Supported game versions: "B41, B42.12-B42.21". MP: "Works on MP? Yes." ([Local ZB steam.txt](file:///Users/user/Library/Application%20Support/Steam/steamapps/workshop/content/108600/3619862853/mods/ZombieBuddy/steam.txt); same text on GitHub master).
- **Install state on this Mac.** `ZombieBuddy.jar` is already in `Project Zomboid.app/Contents/Java/`, and `console.txt` shows `[ZB] patching zombie.debug.DebugLog.log ...` and `[ZB] patching zombie.GameWindow.init ...`, so the agent is active on 42.21.0 ([Local console.txt](file:///Users/user/Zomboid/console.txt)). When the agent is missing, ZB's Lua shows a modal titled "ZombieBuddy is not installed!" or "ZombieBuddy requires manual installation" with the launch line ([Local ZB 42/media/lua/client/ZombieBuddy.lua](file:///Users/user/Library/Application%20Support/Steam/steamapps/workshop/content/108600/3619862853/mods/ZombieBuddy/42/media/lua/client/ZombieBuddy.lua)).
- **Player installation** ([Local doc/Installation.md](file:///Users/user/Library/Application%20Support/Steam/steamapps/workshop/content/108600/3619862853/mods/ZombieBuddy/doc/Installation.md); [steam.txt](file:///Users/user/Library/Application%20Support/Steam/steamapps/workshop/content/108600/3619862853/mods/ZombieBuddy/steam.txt)):
  - Subscribe on the Workshop (item 3619862853).
  - macOS: copy `libs/ZombieBuddy.jar` to `~/Library/Application Support/Steam/steamapps/common/ProjectZomboid/Project Zomboid.app/Contents/Java/` and add `-javaagent:ZombieBuddy.jar --` to the Steam launch options. "The -- at the end is mandatory."
  - Windows: `ZombieBuddyInstaller.exe` patches `ProjectZomboid64.json`, Steam launch options and/or `ProjectZomboid64.bat`. Manually, copy `ZombieBuddy.jar` + `zbNative.dll` and use `-agentlib:zbNative --`. zbNative is needed because `instrument.dll` cannot find `java.dll`/`jli.dll`.
  - Debug mode is `-javaagent:ZombieBuddy.jar -- -debug`. Game updates do not require reinstalling "if you use the default launcher and have agentlib in Steam launch options". ZB is "Safe to add or remove on existing saves."
- **mod.info for a Java mod** ([Local doc/ModdingGuide.md](file:///Users/user/Library/Application%20Support/Steam/steamapps/workshop/content/108600/3619862853/mods/ZombieBuddy/doc/ModdingGuide.md)):
  ```ini
  require=\ZombieBuddy
  javaJarFile=media/java/YourMod.jar      # relative to the mod version dir; one jar in ZB 2.x
  javaPkgName=com.yourname.yourmod        # mandatory with javaJarFile
  ZBVersionMin=1.0.0                      # optional, inclusive
  ZBVersionMax=1.5.0                      # optional, inclusive
  javaPreload=true                        # optional; jar must be signed AND have manifest "ZB-Preload: true"
  ```
  - Client and server split: "On a dedicated server: mods whose `javaJarFile` path contains `media/java/client/` are skipped (client-only). On the game client: mods whose `javaJarFile` path contains `media/java/server/` are skipped (server-only)." Use a path without either for both.
  - An optional `Main.main(String[])` runs on load; patches-only mods need no Main. Preload mods get `PreMain.premain(String[])`.
  - Real example: FletcherViewpoint declares `require=\ZombieBuddy,\Viewpoint,\Fletcher`, `javaJarFile=media/java/client/FletcherViewpoint.jar`, `javaPkgName=fletchervp`, and tells players to approve the jar ("'unsigned' is expected") ([Local FletcherViewpoint mod.info](file:///Users/user/Library/Application%20Support/Steam/steamapps/workshop/content/108600/3813857786/mods/FletcherViewpoint/42/mod.info)).
- **Patch API in ZB 2.x** ([Local ModdingGuide.md](file:///Users/user/Library/Application%20Support/Steam/steamapps/workshop/content/108600/3619862853/mods/ZombieBuddy/doc/ModdingGuide.md); [Local java/.../Patch.java](file:///Users/user/Library/Application%20Support/Steam/steamapps/workshop/content/108600/3619862853/mods/ZombieBuddy/java/src/main/java/me/zed_0xff/zombie_buddy/Patch.java)):
  ```java
  import me.zed_0xff.zombie_buddy.Patch;          // ZB 3.x: me.zed_0xff.zombie_buddy.annotations.Patch
  @Patch(className = "zombie.SomeGameClass", methodName = "someMethod", warmUp = true)
  public static class MyPatch {
      @Patch.OnEnter(skipOn = true)               // return true => original method skipped (returns default value)
      public static boolean enter() { return false; }
      @Patch.OnExit
      public static void exit() { }
  }
  ```
  - `@Patch` attributes: `isAdvice` (default true; false means MethodDelegation, a full replacement, "only one delegation per method"), `warmUp` ("mandatory for some internal classes like LuaManager$Exposer"), `IKnowWhatIAmDoing`, `strictMatch`.
  - Parameter annotations: `@Patch.This`, `@Patch.Argument(n, readOnly)`, `@Patch.AllArguments`, `@Patch.Return(readOnly=false)` to rewrite the return value, `@Patch.Thrown`, `@Patch.Local`, `@Patch.SuperCall`, `@Patch.SuperMethod`, `@Patch.RuntimeType`.
  - 3.x adds `@Patch.Field` (read and write fields, with fallback names across game versions) and `@Patch.VarHandle`/MethodHandle for private members ([GitHub master guide](https://github.com/zed-0xff/ZombieBuddy/blob/HEAD/doc/ModdingGuide.md)).
  - Real example: ZBHelloWorld patches `zombie.gameStates.MainScreenState.renderBackground` `@Patch.OnExit` to call `TextManager.instance.DrawString(...)` ([GitHub ZBHelloWorld](https://github.com/zed-0xff/ZBHelloWorld)).
- **Exposing Java to Lua.** Use `@Exposer.LuaClass` on a class, or `@LuaMethod(name = "myGlobalFunc", global = true)` on a static method (`se.krka.kahlua.integration.annotations.LuaMethod`), or call `Exposer.exposeClass(MyClass.class)` at runtime ([Local ModdingGuide.md](file:///Users/user/Library/Application%20Support/Steam/steamapps/workshop/content/108600/3619862853/mods/ZombieBuddy/doc/ModdingGuide.md)).
- **Building with Gradle.** Minimal setup: `compileOnly files("path/to/ZombieBuddy.jar")` plus `compileOnly files("path/to/ProjectZomboid/Contents/Java")`, then `gradle build` and copy the jar to `media/java/` ([Local ModdingGuide.md](file:///Users/user/Library/Application%20Support/Steam/steamapps/workshop/content/108600/3619862853/mods/ZombieBuddy/doc/ModdingGuide.md)).
  - ZBHelloWorld uses `plugins { id 'java'; id 'io.github.zed-0xff.zb-gradle-plugin' version '1.0.3' }` and `zbSigning { jarTask = 'jar' }`, compiles against `.../Project Zomboid.app/Contents/Java/ZombieBuddy.jar` and the game jar for a chosen `-PZVersion=42.x`, and ships per-ZB-version jars (`javaJarFile=media/java/client/ZBHelloWorld-2x.jar` for ZB 1.6.0-2.99.99, `javaJarFile1=...ZBHelloWorld.jar` with `ZBVersionMin1=3.0.0`) ([GitHub ZBHelloWorld](https://github.com/zed-0xff/ZBHelloWorld)).
  - The game runs Java 25 since 42.13 ([Steam 42.13.0](https://store.steampowered.com/news/app/108600/view/1818752592122972)); the ZB README still says "Java 17 (required by the game)", which is outdated.
- **ZBS signing** ([Local doc/ModSigning.md](file:///Users/user/Library/Application%20Support/Steam/steamapps/workshop/content/108600/3619862853/mods/ZombieBuddy/doc/ModSigning.md)):
  - Ed25519 key: `openssl genpkey -algorithm ed25519 -outform DER -out ~/.signing/ed25519-private.der`.
  - `~/.gradle/gradle.properties` holds `zbsSteamID64=...` and `zbsPrivateKeyFile=...`. The task `:signJarZBS` prints `Add to Steam profile: JavaModZBS:<hex>`.
  - The sidecar `YourMod.jar.zbs` contains `ZBS / SteamID64:<id> / Signature:<hex>`; the signed payload is `ZBS:<SteamID64>:<JAR_SHA256>`.
  - Checks: SHA-256 matches; the key belongs to that SteamID64, via `authors.json` (synced from GitHub, authoritative) or the `JavaModZBS:` line in the Steam profile; and "the signer Steam ID matches the Workshop item uploader" when the uploader ID is known.
  - "Signing does not prove that the mod is safe." Regenerate the `.zbs` after every rebuild.
- **Player-side approval and policy.** "Nothing is loaded until you click Yes". Decisions are stored per mod ID and SHA-256 in `~/.zombie_buddy/mod_approvals.json`. Hold Shift at load to force the prompt.
  - Policies: `policy=prompt|deny-new|allow-all`, locked at premain. `allow_unsigned_mods=false` treats unsigned jars as invalid, and "Invalid signatures ... are always blocked".
  - Debug logging: `verbosity=0|1|2` or the `ZB_VERBOSITY` env var.
  - Sources: [Local doc/Installation.md](file:///Users/user/Library/Application%20Support/Steam/steamapps/workshop/content/108600/3619862853/mods/ZombieBuddy/doc/Installation.md); [Local doc/CommandLine.md](file:///Users/user/Library/Application%20Support/Steam/steamapps/workshop/content/108600/3619862853/mods/ZombieBuddy/doc/CommandLine.md).
- **ZB Lua API.** `ZombieBuddy.getVersion()`, `getJavaModStatus(modId)` (fields `loaded`, `reason`, `sha256`, `decision`, `persisted`), `getPolicy()`, `ZombieBuddy.Events.getByName("OnCreatePlayer")` to inspect registered callbacks, `getClosureInfo(fn)`, and the experimental `ZombieBuddy.Watches.Add("zombie.iso.IsoPlayer", "addBlood")` to log Java calls ([Local doc/LuaAPI.md](file:///Users/user/Library/Application%20Support/Steam/steamapps/workshop/content/108600/3619862853/mods/ZombieBuddy/doc/LuaAPI.md)).
- **ZB's own risk statement.** "Java mods enabled through ZombieBuddy have unrestricted access to your system and can execute arbitrary code." Unlike Lua mods, "which run in a sandboxed environment", Java mods can access the file system, the network, and so on ([Local README.md](file:///Users/user/Library/Application%20Support/Steam/steamapps/workshop/content/108600/3619862853/mods/ZombieBuddy/README.md); [Local Installation.md](file:///Users/user/Library/Application%20Support/Steam/steamapps/workshop/content/108600/3619862853/mods/ZombieBuddy/doc/Installation.md)).
- **TIS official position (2026-10-21)** ([Steam: A Note on Java Mods and Modding](https://store.steampowered.com/news/app/108600/view/1847286114028340); referenced [Modding Policy](https://projectzomboid.com/blog/modding-policy/), not fetched):
  - "The Indie Stone officially supports Lua-based modding for Project Zomboid. ... Java-based mods, including third-party loaders, frameworks ... are not officially supported."
  - "When we ship new updates, Java-based mods will be fundamentally broken by those updates, without warning."
  - "Bug reports must be reproducible without mods."
  - TIS "strongly recommend[s] Java modders themselves to provide mods that are open source, or allow for their builds to be reproduced."
  - PCGamesN (2026-10-23) headlined that TIS "warns its popular new first-person mods aren't officially supported" (Steam news feed title).
- **42.22 integrity checks.** "Added JRE integrity checks to detect modifications to the Java Runtime Environment. Detected alterations will be indicated in the version watermark", plus "Fixed integrity checks incorrectly displaying 'attached' on Windows" ([Steam 42.22.2](https://store.steampowered.com/news/app/108600/view/1848664643355564)).
- **Security context in 2026.** In April 2026, 14 Workshop mods with "heavily obfuscated code" created "malicious files outside of the Project Zomboid directory", installed on 500-2,200 devices; the uploader was banned ([Steam: Patching a Zero Day Exploit](https://store.steampowered.com/news/app/108600/view/1829528821304702)). In March 2026, community-reported vulnerabilities that "only affected mods" were patched ([Steam: Important Security Updates](https://store.steampowered.com/news/app/108600/view/1827626365750608)).

### Inferences
- The 42.22 watermark message "attached" very likely refers to an attached Java agent such as ZombieBuddy. Expect a modified-build watermark for ZB users on 42.22+ and possible friction with server admins. Not verified.
- ZB has not declared 42.22 support. Because TIS says Java internals change without warning, a ZB-based mod should pin `versionMin`/`versionMax` in `mod.info` and `ZBVersionMin/Max`, and degrade gracefully when the jar is not loaded: check `ZombieBuddy and ZombieBuddy.getJavaModStatus("MyMod")` from Lua.
- **When Java is justified.** Only when there is no Lua-visible hook: engine internals, rendering, input, performance-critical loops, or private fields. For a gameplay mod such as a new weapon, Lua plus scripts, sandbox options and server-side timed actions or commands cover the need. They avoid the manual install, approval prompts, security stigma and update breakage, and stay inside TIS-supported modding.
- **MP implications of Java mods.** A gameplay patch must run where the logic runs, now often the server. That means the dedicated server JVM also needs the `-javaagent` flag and the jar in a non-`client/` path, and every client would also need ZB if client code is patched.

### Gaps
- No ZB document explains installing the agent on a dedicated server: which start script or JVM-args file, and whether the native approval dialog has a headless mode. Only the client/server jar-path rule is documented. `frontend=` exists in CommandLine.md but its values were not read.
- Whether a server can require or verify that connecting clients run the same ZB jar is undocumented.
- ZB compatibility with 42.22.x is unknown as of 2026-11-25.

---

## 8. Debugging Lua: print and console.txt, debug mode, Lua console and debugger, reloading, errors

### Takeaway
Launch with `-debug` (with ZB: `-javaagent:ZombieBuddy.jar -- -debug`) to enable the debug menu, Lua debugger, Lua console, "Lua Files" browser, which hot-reloads a file via `reloadLuaFile`, and the Errors window.

`print()` output and stack traces go to `~/Zomboid/console.txt`, and older sessions to `~/Zomboid/Logs/`. Hot-reloading re-runs a file, so event callbacks get registered twice unless guarded.

TIS asks players not to use debug in MP sessions.

### Cited Findings
- **Launch flag.** `-debug`, as in "How to start game in debug mode? -javaagent:ZombieBuddy.jar -- -debug" ([Local ZB steam.txt](file:///Users/user/Library/Application%20Support/Steam/steamapps/workshop/content/108600/3619862853/mods/ZombieBuddy/steam.txt)).
- **Logs.** `~/Zomboid/console.txt` holds the current session, for example `LOG : General f:0> version=42.21.0 4a0e9546ec`. `~/Zomboid/Logs/logs_<date>` folders hold past sessions, and `~/Zomboid/debuglog.ini` exists ([Local console.txt](file:///Users/user/Zomboid/console.txt); local `ls ~/Zomboid`).
- **Debug UIs in 42.21** `client/DebugUIs/`: `LuaDebugger.lua`, `LuaFileBrowser.lua` (title "Lua Files"; calls `reloadLuaFile(item.item)` on the chosen file), `DebugErrorsWindow.lua` (title "Errors"; lists `getLuaDebuggerErrors()`), `LuaThreadWindow.lua`, `ObjectViewer.lua`, `SourceWindow.lua`, `DebugMenu/`, `DebugLogSettings.lua` ([Local client/DebugUIs](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/media/lua/client/DebugUIs/LuaFileBrowser.lua)).
  - Keybind entries `KeybindId.TOGGLE_LUA_DEBUGGER` ("Toggle Lua Debugger") and `KeybindId.TOGGLE_LUA_CONSOLE` ("ToggleLuaConsole") live in the `[Debug]` section of `shared/keyBinding.lua`, lines 353-360 ([Local shared/keyBinding.lua](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/media/lua/shared/keyBinding.lua)).
  - The globals `reloadLuaFile` and `reloadServerLuaFile` exist ([Local projectzomboid.jar](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/projectzomboid.jar)).
- **Debugger improvements.**
  - 42.13: list and `ItemContainer.Items` display, "a line-number entry to source windows", ObjectViewer improvements, "Type" field showing e.g. "ISButton 0x12345678", a fix for wrong local values, and "Warn when you accidentally would overwrite a method using a field in the Lua Exposer" ([Steam 42.13.0](https://store.steampowered.com/news/app/108600/view/1818752592122972)).
  - 42.18: "Added new functions to the Lua debugger's source window", "Increased the Lua debugger's framerate from 30 to 60" ([Steam 42.18.0](https://store.steampowered.com/news/app/108600/view/1832065502820909)).
  - 42.20: "Fixed certain exceptions not being reported when running Lua code" ([Steam 42.20.0](https://store.steampowered.com/news/app/108600/view/1839676055882259)).
- **Debug in MP.** 42.13: "Disable Debug and Mods (even client ones)" for the MP stress test ([Steam 42.13.0](https://store.steampowered.com/news/app/108600/view/1818752592122972)). 42.22.2 fixed "Stash debugger unable to be used in MP debug" ([Steam 42.22.2](https://store.steampowered.com/news/app/108600/view/1848664643355564)), so MP debug mode exists.
- **Structured logging in vanilla.** `DebugType.ClientCommand:noise('received %s %s %s %s', module, command, player, argStr)` and `DebugType.ClientCommand:error('expected rotate-able got %s', o)`; `DebugLog` and `DebugType` are exposed classes ([Local server/ClientCommands.lua](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/media/lua/server/ClientCommands.lua)).
- **ZB helpers, optional.** `zbinspect`, `zbmethods`, `zbgrep`, `zbmap` Lua utilities ([Local doc/DevDebugFunctions.md](file:///Users/user/Library/Application%20Support/Steam/steamapps/workshop/content/108600/3619862853/mods/ZombieBuddy/doc/DevDebugFunctions.md)), `ZombieBuddy.Events.getByFile(...)` to see which callbacks a file registered, and `ZombieBuddy.Watches` to trace Java calls ([Local doc/LuaAPI.md](file:///Users/user/Library/Application%20Support/Steam/steamapps/workshop/content/108600/3619862853/mods/ZombieBuddy/doc/LuaAPI.md)).
- **Remote debugging.** A community remote-debugging guide exists ([PZModdingGuides: RemoteDebugging.md](https://github.com/demiurgeQuantified/PZModdingGuides/blob/HEAD/guides/RemoteDebugging.md)); not read.

### Inferences
- Reload-safe registration, so a hot reload does not add a second handler:
  ```lua
  MyMod = MyMod or {}
  if MyMod._onGameStart then Events.OnGameStart.Remove(MyMod._onGameStart) end
  MyMod._onGameStart = function() print("[MyMod] start, client=" .. tostring(isClient()) .. " server=" .. tostring(isServer())) end
  Events.OnGameStart.Add(MyMod._onGameStart)
  ```
- Always tag prints with `[MyMod]` and the side (`isClient()`/`isServer()`) so console.txt from SP, host and dedicated runs can be compared. Dedicated-server Lua output goes to the server's own console log, not the client's.
- The most common Lua runtime errors are indexing nil (a wrong Java method name, or a Java list indexed 1-based instead of `:get(0)`), calling a function from a folder not loaded yet (shared → client → server order), and reading `SandboxVars` before they exist. Wrapping risky calls to optional APIs in `pcall`, as Fletcher does, prevents one error from killing a whole callback chain. This list is general experience, not sourced.

### Gaps
- The default keys for the Lua debugger and Lua console were not found; they are stored as integer constants. F11 is commonly cited for the debugger but was **not verified**.
- The server-side log file name and path for dedicated servers (`server-console.txt`) were not verified locally.
- The exact 42.21 error popup behaviour (an in-game error counter or the Errors window) was not tested.
