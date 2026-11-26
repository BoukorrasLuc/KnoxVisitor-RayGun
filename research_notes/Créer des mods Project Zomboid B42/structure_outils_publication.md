# Project Zomboid Build 42 mods (42.21+, late 2026): structure, workflow tooling, Steam Workshop publishing

Research date: 2026-11-25. How the sources are labelled:
- **[Local: game]** means files in the local install, read without modifying them (`~/Library/Application Support/Steam/steamapps/common/ProjectZomboid/Project Zomboid.app/Contents/Java/`). The local install reports `42.21.0 4a0e9546ec` in `~/Zomboid/version.txt`.
- **[Local: jar]** means strings taken from the constant pools of `projectzomboid.jar` classes. These are string constants only, not decompiled logic.
- **[Local: workshop]** means the user's subscribed Workshop items (`.../steamapps/workshop/content/108600/`, 160 items, 483 `mod.info` files).
- **[Local: ~/Zomboid]** means the user data folder.
- Patch notes come from the official Steam announcements, retrieved through the Steam News API.
- PZwiki, The Indie Stone forums and projectzomboid.com (JavaDocs, modding policy) all returned Cloudflare 403 pages to automated fetches. Anything attributed to them below comes from search-engine snippets of those pages and is labelled that way.
- **Version context:** Build 42 went to the Stable branch with 42.20.0 on 2026-07-29. 42.21 became Stable on 2026-09-28 and 42.22.2 on 2026-11-09. The local install is still on 42.21.0, one minor version behind current Stable ([42.22.2 STABLE notes](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1848664643355564); [42.21 Stable notes](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1844751498231307); [B42 Stable plans](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1839041357029453)).

## 1. Exact folder layout of a B42 mod (Workshop item, Contents/mods/<ModId>/, common/, version folders, version selection)

### Takeaway
- **Workshop item:** `~/Zomboid/Workshop/<ItemFolder>/` contains `workshop.txt`, `preview.png` and `Contents/mods/<ModFolder>/`.
- **Inside a mod folder:**
  - B42 reads `common/` plus a version folder such as `42/`, `42.13/` or `42.20/`. It picks the highest version folder that is not newer than the running game, and that folder's files override `common/`.
  - Root-level `media/` and `mod.info` are the Build 41 fallback.
- **Is `common/` required?** Since 42.15 only one of `common/` or a version folder is required. Before that both were needed, which is why many mods ship an empty or placeholder `common/`. The placeholder (for example `.gitkeep`) mostly survives because git and some packaging tools drop empty folders.

### Cited Findings
**Workshop item layout and what upload accepts**
- The official template shipped with the game is laid out as `Workshop/ModTemplate/{workshop.txt, preview.png, Contents/mods/ModTemplate/{mod.info, poster.png, media/maps/...}}` — [Local: game Workshop/ModTemplate](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/Workshop/ModTemplate). This template is a **map** mod in the old flat layout, with no `common/` or `42/`. It is outdated as a B42 code-mod example.
- The same template is copied to the user's Workshop staging folder, `~/Zomboid/Workshop/ModTemplate/`. The user's own staging folder `~/Zomboid/Workshop/RetroRayGun/` sits next to it — [Local: ~/Zomboid/Workshop](file:///Users/user/Zomboid/Workshop).
- Upload validation in 42.21, from the `SteamWorkshopItem` class and its EN UI strings:
  - `Contents/` may contain only the folders `buildings/ creative/ mods/`. Files directly in `Contents/` are rejected: "Only folders are allowed in Contents/".
  - `Contents/mods/` may contain only mod folders, and at least one is required: "Files are not allowed in the Contents/mods/ folder".
  - An empty `Contents/` gives `EmptyContentsFolder`, and an empty `mods/` gives `EmptyModsFolder`.
  - A missing `Contents/` gives "All the files and folders to upload must be inside a folder called Contents/".
  - Sources: [Local: jar zombie/core/znet/SteamWorkshopItem.class](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/projectzomboid.jar) and [Local: game Translate/EN/UI.json](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/media/lua/shared/Translate/EN).

**Where installed mods live**
- Downloaded Workshop items have the `Contents/` level stripped: `workshop/content/108600/<WorkshopID>/mods/<ModFolder>/...`. `workshop.txt` and `preview.png` are not present. Example: `3813857786/mods/Fletcher/42/...` — [Local: workshop 3813857786](file:///Users/user/Library/Application%20Support/Steam/steamapps/workshop/content/108600/3813857786/mods).
- The mod folder name need not equal the `id`. Example: folder `Yaki's Hair Salon - BASE` in item 2761200458 — [Local: workshop 2761200458](file:///Users/user/Library/Application%20Support/Steam/steamapps/workshop/content/108600/2761200458/mods).
- The game searches mod folders in the default order `workshop,steam,mods`. That is the `ZomboidFileSystem.setModFoldersOrder` default string, and `-modfolders` is a recognised launch option — [Local: jar ZomboidFileSystem / MainScreenState](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/projectzomboid.jar).
- Mods for local testing go in `~/Zomboid/mods/<ModFolder>/` with the same inner structure — [gotmayonase pz-modding-guide, mod-structure.md](https://github.com/gotmayonase/pz-modding-guide).

**`common/` and version folders in the parser**
- The mod descriptor class (`ChooseGameInfo$Mod`) holds `dir`, `commonDir` and `versionDir`, built with `Paths.resolve("common")` and `ZomboidFileSystem.getModVersionDirName`. It reads `mod.info` and media from them. Strings `versionSubdir` and `commonSubdir` appear in the parser — [Local: jar ChooseGameInfo$Mod.class](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/projectzomboid.jar).
- `GameVersion` is parsed as `major.minor` plus an optional suffix, formatted `%d.%d%s`. Its validation messages are "major version must be greater than zero" and "minor version must be from 0 to 999" — [Local: jar zombie/core/GameVersion.class](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/projectzomboid.jar).

**How the version folder is chosen (PZwiki snippets only)**
- The game picks the newest compatible directory. Its examples: a game running 42.1 uses the `42` folder, and 42.25 would use `42.21`.
- Patch numbers are not supported in folder names, so `42.1.5` is treated as `42.1`.
- `common/` is loaded first and the closest version folder overwrites files that also exist in `common/`.
- A folder named `42` counts as 42.0.
- Root-level files are the Build 41 fallback and are ignored by B42 when a usable B42 directory exists.
- Source for all of the above: [PZwiki Mod structure](https://pzwiki.net/wiki/Mod_structure) (search snippets only).

**Is `common/` required?**
- 42.15.0 notes: "Fixed COMMON/VERSION folders not being detected correctly in the mod directory. Game now only requires one of the two folders" — [42.15.0 notes](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1826362059930323).
- Earlier forum posts said both folders were needed and `common/` could be empty — [search summary of Steam discussions](https://steamcommunity.com/app/108600/discussions/1/695371826099002754/).
- A user found a mod failed on Steam Deck (Linux) until "Common" was renamed to lowercase "common" — [Steam discussion (search snippet)](https://steamcommunity.com/workshop/filedetails/discussion/2335368829/595136999981122571).

**What real mods ship (local survey)**
- Version folder names under mod folders: `common` 189, root `media` (B41 fallback) 132, `42.0` 108, `42.13` 99, `42` 55, `42.20` 54, `42.15` 7, `42.17` 6, `42.19` 5, `42.12` 5. A few use `42.16`, `42.16.0`, `42.20.4`, `42.1`, `42.0.0` or `41` — [Local: workshop](file:///Users/user/Library/Application%20Support/Steam/steamapps/workshop/content/108600).
- Contents of `common/` folders:
  - 48 arrive completely empty, with no files at all.
  - The rest carry placeholders or real content: Fletcher has `common/.gitkeep`; others have `readme.txt`, `README.txt`, `ChangeLog.txt`, `mod.info`, `poster.png` or `icon.png`.
  - Some put real shared assets in `common/media/`: `registries.lua`, `sandbox-options.txt`, `fileGuidTable.xml`, `.tiles` files.
  - Source: [Local: workshop](file:///Users/user/Library/Application%20Support/Steam/steamapps/workshop/content/108600).
- Two common patterns:
  - **KI5 vehicle mods** (e.g. 2409333430 `91range`): root `mod.info` + `media/` (B41), then `common/media`, then `42.0/`, `42.13/` and `42.20/`, each with its own `mod.info`, `icon.png`, `preview.png` and `media/`.
  - **Fletcher** (3813857786): everything in `42/` (`mod.info`, `icon.png`, `poster.png`, `media/`) plus `common/.gitkeep`.
  - Source: [Local: workshop 2409333430 and 3813857786](file:///Users/user/Library/Application%20Support/Steam/steamapps/workshop/content/108600).
- Fletcher's `42/media/` holds `lua/{client,server,shared}`, `scripts/`, `textures/`, `models_X/`, `anims_X/`, `AnimSets/`, `clothing/`, `ui/`, `texturepacks/`, `registries.lua`, `sandbox-options.txt`, `perks.txt`, `fileGuidTable.xml`, `fletcher.tiles`. Translations are in `lua/shared/Translate/<LANG>/*.json` — [Local: workshop Fletcher/42/media](file:///Users/user/Library/Application%20Support/Steam/steamapps/workshop/content/108600/3813857786/mods/Fletcher/42/media).
- PZwiki describes `common/` as the place for large files (models, textures, animations) that do not change between versions, to keep mod size down — [PZwiki Mod structure (search snippet)](https://pzwiki.net/wiki/Mod_structure).

**Conflicting claims in community guides**
- One guide says "if you only have `media/` at the root, your mod will not load in B42".
- The same guide says `common/` is "loaded by both builds" (B41 and B42). This conflicts with the evidence that B41 reads the root `media/`: KI5 mods keep a root `media/` + `mod.info` specifically for B41.
- Source: [gotmayonase b42-changes.md](https://github.com/gotmayonase/pz-modding-guide).

### Inferences
- **Recommended skeleton for a B42-only mod** in late 2026:
  ```
  Workshop/<Item>/workshop.txt
  Workshop/<Item>/preview.png
  Workshop/<Item>/Contents/mods/<ModFolder>/common/            (optional since 42.15; keep a .gitkeep if under git)
  Workshop/<Item>/Contents/mods/<ModFolder>/42/mod.info
  Workshop/<Item>/Contents/mods/<ModFolder>/42/media/...
  ```
  - Add `42.NN/` folders only when a patch forces a divergent implementation, for example `42.13/` for registries or `42.15/` for JSON translations.
  - Put version-agnostic heavy assets in `common/media/`.
- **Why the placeholder?** Before 42.15 both folders were apparently required. Git cannot commit an empty folder, so `.gitkeep` and `readme.txt` placeholders exist mainly for source control and zip tooling. Steam evidently preserves empty folders, since 48 downloaded items have an empty `common/`.
- Because `GameVersion` parses major and minor as integers, `42.13` sorts above `42.2`. The comparison is numeric, not alphabetical.
- Mods that support several 42.x lines replicate `mod.info` in every version folder. Each copy can set its own `versionMin`.

### Gaps
- The exact `getModVersionDirName`/`bestVersion` algorithm was not decompiled. Unconfirmed: whether a version folder newer than the game is ignored, tie-breaking between `42` and `42.0`, and how `42.20.4` is truncated. The rule above comes from PZwiki snippets only.
- Unconfirmed: whether `mod.info` in `common/` is read when a version folder also has one, and which takes precedence.
- Whether Steam's uploader keeps empty folders in every case. Indirect evidence says yes.

## 2. All mod.info fields in B42 and their exact syntax

### Takeaway
The 42.21 parser recognises these keys, one per line in `key=value` form:

| Key | Notes |
|---|---|
| `name` | Display name |
| `id` | Mod ID |
| `description` | |
| `poster` | Repeatable |
| `icon` | |
| `author` | |
| `modversion` | Lowercase key |
| `versionMin`, `versionMax` | |
| `require`, `incompatible`, `loadModAfter`, `loadModBefore` | Comma-separated lists; entries may carry a leading `\` |
| `pack` | |
| `tiledef` | Name plus a file number |
| `url` | |
| `category` | |

Other keys seen in the wild are ignored by vanilla: `authors`, `pzversion`, `tags`, `modVersion`, `minVersion`, `loadAfter`, plus the ZombieBuddy-only `javaJarFile`, `javaPkgName` and `ZBVersionMin`/`ZBVersionMax`.

### Cited Findings
**Recognised keys and parser behaviour**
- Prefix strings in the 42.21 mod.info parser (`ChooseGameInfo`): `name=`, `poster=`, `require=`, `incompatible=`, `loadModAfter=`, `loadModBefore=`, `id=`, `author=`, `modversion=`, `icon=`, `category=`, `url=`, `pack=`, `tiledef=`, `versionMax=`, `versionMin=`, plus `description=` — [Local: jar ChooseGameInfo.class](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/projectzomboid.jar).
  - Other constants near these keys: `\`, `,`, `split`, `asList`, `setRequire`, `setIncompatible`, `setLoadAfter`, `setLoadBefore`.
  - Error messages: "pack= line requires a file name", "unknown pack type=", "tiledef= line requires file name and file number", "tiledef=%s %d file number must be from %d to %d", "invalid versionMin: ", "invalid versionMax: ", "can't find mod.info in mod dir".
  - Pack-related strings: `useCompressionOption`, `type=`, `ui`, `.floor`.
- The `Mod` object stores a `posters` ArrayList, so several `poster=` lines are allowed. It also stores `workshopId`, `url` (with a call to `LuaManager.isIndieStoneUrl`), `author`, `modVersion`, `icon`, `category`, `versionMin`/`versionMax` (as `GameVersion`), `packs` and `tileDefs` — [Local: jar ChooseGameInfo$Mod.class](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/projectzomboid.jar).
- Availability checks compare `getGameVersion()` against `versionMin` with `isGreaterThan` and against `versionMax` with `isLessThan`, inside `isAvailableSelf` and `isAvailableRequired` — [Local: jar ChooseGameInfo$Mod.class](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/projectzomboid.jar).

**Key usage across 483 local `mod.info` files**

| Key | Count |
|---|---|
| `description` | 720 |
| `id` | 481 |
| `poster` | 476 |
| `require` | 408 |
| `icon` | 322 |
| `versionMin` | 317 |
| `author` | 299 |
| `category` | 247 |
| `name` | 208 |
| `modversion` | 68 |
| `tiledef` | 33 |
| `javaPkgName` | 32 |
| `javaJarFile` | 32 |
| `pack` | 30 |
| `ZBVersionMin` | 28 |
| `authors` | 20 |
| `url` | 17 |
| `loadModAfter` | 16 |
| `pzversion` | 14 |
| `versionMax` | 13 |
| `incompatible` | 7 |
| `modVersion` | 6 |
| `minVersion` | 2 |
| `tags` | 1 |
| `loadAfter` | 1 |

Source: [Local: workshop](file:///Users/user/Library/Application%20Support/Steam/steamapps/workshop/content/108600).

**The backslash in `require=` and similar lists**
- Both list syntaxes appear in working mods: `require=\59meteor` (287 lines use a leading backslash) and `require=59meteor` (121 plain lines).
- Multiple entries are comma-separated, e.g. `require=\ZombieBuddy,\Viewpoint,\Fletcher` and `incompatible=\TombBodyTexDOLL,\TombBodyTex`.
- `loadModAfter=` shows both forms too: `Viewpoint,ProjectViewpointADS` and `\ZombieBuddy,\Viewpoint`.
- Source: [Local: workshop](file:///Users/user/Library/Application%20Support/Steam/steamapps/workshop/content/108600).
- The active-mods file parser (`ActiveModsFile`) also contains a `\` constant, next to `VERSION`, `mods`, `mod` and `modID`. The local `~/Zomboid/mods/default.txt` uses `VERSION = 1, mods { mod = ZombieBuddy, ... }` — [Local: jar ActiveModsFile.class](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/projectzomboid.jar); [Local: ~/Zomboid/mods/default.txt](file:///Users/user/Zomboid/mods/default.txt).
- For dedicated servers, hosting guides describe B42 `Mods=\ModA;\ModB` with a backslash prefix next to `WorkshopItems=`. Other sources say current B42 no longer requires the backslash. The sources conflict — [low.ms B42 mods guide](https://low.ms/knowledgebase/project-zomboid-install-mods-build-42); [Supercraft: mods installed but not loading](https://wiki.supercraft.host/wiki/project-zomboid/pz_mods_installed_but_not_loading/).
- A 42.20 bug report says the manual `Mods=` order is not respected on dedicated MP servers, with `loadAfter=` needed as a workaround. In that report the directive silently failed until a backslash was added before each mod name — [TIS bug report 97781 (search snippet)](https://theindiestone.com/forums/topic/97781-title-manual-mod-load-order-mods-line-not-respected-in-dedicated-mp-servers-loadafter-required-as-a-workaround-build-4220/).
- A 42.11 bug report says the mod-order auto-sort fails when mods use `loadModAfter` — [TIS bug report 86573 (search snippet)](https://theindiestone.com/forums/topic/86573-4211-rev30715-mod-order-auto-sort-function-fails-if-mods-are-using-loadmodafter-in-modinfo/).
- A Steam discussion about a third-party load-order sorter mod claims that for a `mod.info` in a version-number folder, "only the following rules will be read: loadModAfter, loadModBefore and incompatible" — [Steam discussion, Mod Load Order Sorter (search snippet)](https://steamcommunity.com/workshop/filedetails/discussion/3423660713/592888629473368243/). This is unverified and may describe that sorter mod, not vanilla.

**Real examples and value conventions**
- Fletcher's `42/mod.info`:
  ```
  name=Fletcher: Archery Overhaul
  id=Fletcher
  author=...
  description=...
  poster=poster.png
  icon=icon.png
  modversion=0.13.0
  versionMin=42.20
  pack=Fletcher
  tiledef=fletcher 1871
  ```
  Its bridge sub-mod adds `require=\ZombieBuddy,\Viewpoint,\Fletcher`, `versionMin=42.21`, `javaJarFile=media/java/client/FletcherViewpoint.jar` and `javaPkgName=fletchervp` — [Local: workshop Fletcher mod.info](file:///Users/user/Library/Application%20Support/Steam/steamapps/workshop/content/108600/3813857786/mods).
- `versionMin` values in the wild: `42.21` (19), `42.0.0` (14), `42.22` (13), `42.20` (6), `42.13.0` (5), `42.19` (4), `42.0` (3), `41.0.0` (3) — [Local: workshop](file:///Users/user/Library/Application%20Support/Steam/steamapps/workshop/content/108600).
- `category` values in the wild: `vehicle` (238, the KI5 vehicle family), `Vehicles` (6), `features` (2) — [Local: workshop](file:///Users/user/Library/Application%20Support/Steam/steamapps/workshop/content/108600).
- The official template's `mod.info` has only `name=`, `id=`, `description=`, `poster=poster.png`. Its `poster.png` is 512x512 — [Local: game ModTemplate mod.info](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/Workshop/ModTemplate/Contents/mods/ModTemplate/mod.info).
- `name` and `id` are described as required, everything else optional — [gotmayonase mod-structure.md](https://github.com/gotmayonase/pz-modding-guide).

**Translating `name` and `description` (42.15+)**
- 42.15.0 added "translation support for mod.info (title, description)" — [42.15.0 notes](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1826362059930323).
- Observed implementation in 3 mods: `media/lua/shared/Translate/<LANG>/Mod.json` containing `{"name": "...", "description": "..."}`. Example: SeedSeasonIndicator `42/media/lua/shared/Translate/EN/Mod.json` — [Local: workshop 3734639991](file:///Users/user/Library/Application%20Support/Steam/steamapps/workshop/content/108600/3734639991/mods/SeedSeasonIndicator/42/media/lua/shared/Translate/EN/Mod.json).

**ZombieBuddy keys are third-party**
- `javaJarFile`, `javaPkgName` and `ZBVersionMin` belong to ZombieBuddy, a third-party Java mod loader. It is installed locally as `ZombieBuddy.jar` in the game's Java folder.
- `console.txt` shows `[ZB] patching zombie.debug.DebugLog...` and `[ZB] Java mod approvals read from ~/.zombie_buddy/mod_approvals.json`.
- Source: [Local: ~/Zomboid/console.txt](file:///Users/user/Zomboid/console.txt).
- The Indie Stone states that Java-based mods and third-party loaders "are not officially supported" — [A Note on Java Mods and Modding, 2026-10-21](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1847286114028340).

### Inferences
- **Recommended minimal B42 `mod.info`:**
  ```
  name=...
  id=UniqueId
  author=...
  description=...
  poster=poster.png
  icon=icon.png
  modversion=1.0.0
  versionMin=42.21
  ```
  Add `require=\OtherId` for hard dependencies and `loadModAfter=\OtherId` for ordering.
  - The parser has both a `\` and a `,` constant, and both syntaxes are used by many working mods. The vanilla parser therefore probably strips the leading backslash. Use the backslash form for consistency with B42 tooling.
- `url=` is probably filtered to Indie Stone URLs because `isIndieStoneUrl` appears in the Mod class. Do not rely on it for external links.
- `modVersion=` (camelCase) and `minVersion=` are probably ignored, since the parser matches `modversion=` and `versionMin=`. Whether matching is case-insensitive is not confirmed.
- **`versionMin` vs version folders:** `versionMin` and `versionMax` gate whether the mod shows as available for this game version. Version folders choose which content variant loads. They are complementary.

### Gaps
- PZwiki's `Mod.info` page could not be read: Cloudflare blocked it, and the Wayback Machine snapshot from 2026-11-22 rate-limited me with 429 errors. Not confirmed:
  - the valid `category=` values and what the UI does with them;
  - the icon and poster size requirements;
  - the `tiledef` file-number range (the min/max constants are numeric and not visible as strings);
  - the full semantics of `pack= ... type=ui`.
- The exact semantics of the leading `\`: the plausible reading is `[WorkshopID]\ModID` addressing, but that is not verified from code.

## 3. media/registries.lua (introduced 42.13): what can be registered, namespaces, what broke

### Takeaway
- 42.13.0 (2025-12-11) introduced a namespaced `ResourceLocation`/`Registry` system.
- Mods declare new identifiers in `media/registries.lua` (exact name). It runs per mod, from the version folder and/or `common/`, before other Lua and scripts.
- It covers about 33 registries, including ItemType, ItemTag, AmmoType, ItemBodyLocation, CharacterTrait, CharacterProfession, MoodleType, WeaponCategory, ContainerType and KeybindId.
- IDs are `namespace:path`, lowercased, with default namespace `base`.
- What broke: enum-based code for ItemTag and ItemBodyLocation, the trait and profession APIs, and un-namespaced tags. Many mods stayed on 42.12 until updated.

### Cited Findings
**What 42.13.0 changed**
- From the "FAO MODDERS" section of the 42.13.0 notes (2025-12-11) — [42.13.0 notes](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1818752592122972):
  - It links a migration guide at `theindiestone.com/forums/index.php?/topic/88499-modding-migration-guide-4213/`, "for information on how to update your mods to work with 42.13.0 and beyond, and how to make your mods MP compatible".
  - General changes: "Allow mods to fill registries by running + how to update mods in 42.13.0 guide".
  - Technical changes:
    - "Introduced a namespaced resource system (ResourceLocation, Registry) to unify resource management. Over time, more internal enums and classes will adopt this system, allowing mods to register entries with their own namespaces and improving mod compatibility."
    - "ResourceLocation represents namespace identifiers (namespace:path)".
    - "Registry<T> is a generic, namespace-aware registry system supporting registration via ResourceLocation IDs, lookup by ID or string".
    - "ResourceLocationPanel is a debug ImGui panel for viewing registry entries".
    - "Refactored ItemTag from an enum to a class with registry support".
    - "Refactored ItemBodyLocation to include registry support".
    - "Converted ItemBodyLocation enum to class".
    - "Added ConcurrentHashMap to support mods adding custom ItemBodyLocations".
    - "All the setExclusive() and setAltModel() calls in BodyLocations.lua should also use the ItemBodyLocation enum".
    - "Added back BodyLocationGroup.getOrCreateLocation(String) which is needed by clothing mods".
    - "Added CharacterStat class ... uses a registry".
    - "Fixed issues with the new CharacterProfession class".
    - "Fixed some things for new ItemTags".
    - "Allow 'Sew Bear' to accept ItemTag.Button instead of Base.Button".
- The migration guide thread "Modding Migration Guide (42.13)" covers moving mods to the new identifier and registry system. It ships with a PDF guide, an example test mod and an API document for inventory items — [TIS forum topic 88499 (search snippet)](https://theindiestone.com/forums/index.php?%2Ftopic%2F88499-modding-migration-guide-4213%2F=).

**Where the file goes and when it runs**
- PZwiki says the file "should be located in media/registries.lua", is "loaded before all Lua files and scripts", and must have exactly that name. Its examples: `ItemTag.register("testmod:bobbypin")`, `CharacterTrait.register("testmod:nimblefingers")`, `ItemType.register("testmod:gamedev")`. Identifiers listed include CharacterTrait, CharacterProfession, ItemTag, Flier and ItemType — [PZwiki Registries (search snippets)](https://pzwiki.net/wiki/Registries).
- In 42.21, `ModRegistries.init` iterates the active mod IDs. For each mod it checks `getVersionDir()` and `getCommonDir()` for `<dir>/media/registries.lua`, using the string recipe `\u0001/media/registries.lua`, and runs it through `LuaManager.RunLua` — [Local: jar zombie/scripting/objects/ModRegistries.class](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/projectzomboid.jar).

**What can be registered and the ID rules**
- Registry constants in the 42.21 `Registries` class: AMMO_TYPE, BOOK, BOOK_SUBJECT, BROCHURE, BUSINESS, CATALOGUE, CHARACTER_PROFESSION, CHARACTER_TRAIT, COMIC_BOOK, CONTAINER_TYPE, DOODLE, DOODLE_KIDS, FLIER, GAME_MODE, ITEM_BODY_LOCATION, ITEM_TAG, ITEM_TYPE, JOB, KEYBIND_ID, MAGAZINE, MAGAZINE_SUBJECT, MOODLE_TYPE, NEWSPAPER, OLD_NEWSPAPER, PET_NAME, PHOTO, POSTCARD, RPG_MANUAL, SEASON_RECIPE, SOUND_KEY, SURVIVAL_GUIDE_ENTRY, TILE_PROPERTY_KEY, WEAPON_CATEGORY.
  - Each matching class (`zombie/scripting/objects/AmmoType`, `ItemTag`, `ItemType`, `CharacterTrait`, `CharacterProfession`, `ItemBodyLocation`, `MoodleType`, `WeaponCategory`, `ContainerType`, `Flier`, ..., `zombie/input/KeybindId`, `zombie/core/properties/TilePropertyKey`, `zombie/core/SurvivalGuideEntry`) has a `register` method.
  - There is also a debug window class `zombie/debug/debugWindows/RegistriesViewer`.
  - Source: [Local: jar](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/projectzomboid.jar).
- `ResourceLocation` behaviour in 42.21:
  - splits on `:`;
  - lowercases with `toLowerCase(Locale.ENGLISH)`;
  - has `DEFAULT_NAMESPACE` = `base`;
  - throws "Namespace cannot be null or empty", "Path cannot be null or empty" and "Identifier cannot be null or empty".
  - `AmmoType` has `itemKey`, `register`, `registerBase` and `getByItemKey`.
  - Source: [Local: jar ResourceLocation.class, AmmoType.class](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/projectzomboid.jar).
- The official JavaDoc lists `public static ItemTag register(String id)` — [projectzomboid.com JavaDoc ItemTag (search snippet)](https://projectzomboid.com/modding/zombie/scripting/objects/ItemTag.html).

**What mods actually register**
- Across the 27 `registries.lua` files in local Workshop mods: `ItemBodyLocation.register(` 98 times, `ItemTag.register(` 31, `AmmoType.register(` 30, `CharacterTrait.register(` 3. The files sit in `42/media/`, `42.13/media/`, `42.15/media/`, `42.17/media/`, `42.19/media/`, `42.20/media/`, `42.16.0/media/` and `common/media/` — [Local: workshop](file:///Users/user/Library/Application%20Support/Steam/steamapps/workshop/content/108600).
- Fletcher's `42/media/registries.lua` (header: "identifiers registered before scripts load (Build 42.13+). Must live at media/registries.lua with exactly this name") — [Local: Fletcher registries.lua](file:///Users/user/Library/Application%20Support/Steam/steamapps/workshop/content/108600/3813857786/mods/Fletcher/42/media/registries.lua):
  ```lua
  ItemBodyLocation.register("fletcher:bow")
  CharacterTrait.register("fletcher:archer")
  ItemTag.register("fletcher:fletching")
  AmmoType.register("fletcher:arrow_wood", "Fletcher.WoodenArrow")  -- second argument = item full type
  ```
- How Fletcher's scripts consume those IDs — [Local: Fletcher scripts](file:///Users/user/Library/Application%20Support/Steam/steamapps/workshop/content/108600/3813857786/mods/Fletcher/42/media/scripts/Fletcher):
  - Items use `ItemType = base:weapon`, `Tags = fletcher:launcher`, `AmmoType = fletcher:arrow_wood`.
  - Recipes use `item 1 tags[base:longstick] flags[Prop2]` and `item 1 tags[fletcher:fletching]`.
  - The trait is `character_trait_definition fletcher:archer { CharacterTrait = fletcher:archer, Cost = 6, UIName = ..., XPBoosts = Archery=2;Carving=1, Texture = media/ui/Traits/trait_fletcher_archer.png }`.
- A forum user's migration pitfall: writing tags as `tags[tags:TagName]` instead of their own mod namespace — [search summary of TIS 42.13 guide thread](https://theindiestone.com/forums/index.php?%2Ftopic%2F88499-modding-migration-guide-4213%2F=).

**Mods lagging behind 42.13**
- A popular NPC mod page said it was not updated for 42.13 and works only on 42.12, selectable in the beta menu — [search result summary, Steam workshop pages](https://steamcommunity.com/sharedfiles/filedetails/changelog/3378285185).
- One modder called 42.13.0 a breaking change — [same search summary](https://steamcommunity.com/workshop/filedetails/discussion/3397198968/510696183800319118).

### Inferences
- **What to put in `registries.lua`:** register every custom tag, body location, ammo type, trait or profession under your own lowercase namespace, e.g. `retroraygun:...`. Then reference it from scripts as `namespace:id`.
- Vanilla IDs keep `base:`. Omitting the namespace silently means `base`, which risks collisions.
- Registry IDs are lowercased, but script item full types (`Module.Item`) are a separate system and keep their case.
- **What breaks from pre-42.13 code:**
  - Lua that compares tags or body locations as plain strings or old enum constants;
  - B41-style traits built with Lua `TraitFactory`/`ProfessionFactory` calls. Vanilla 42.21 Lua contains no `TraitFactory.addTrait` calls, and traits and professions are now `character_trait_definition`/`character_profession_definition` script blocks with `base:` IDs (see section 4).
- Because each mod's file is run from both version and common dirs, avoid registering the same ID in both places. Whether duplicates error out is unverified.

### Gaps
- The official 42.13 migration guide (PDF and test mod) and its 42.15 counterpart could not be read because of Cloudflare. Their exact content and list of breakages are not captured here.
- Not verified that every registry listed above is exposed to Lua with a working `X.register` global. Only ItemBodyLocation, ItemTag, AmmoType and CharacterTrait were seen in real mods, plus ItemType and CharacterProfession on PZwiki.
- The order in which version and common `registries.lua` run, and duplicate-ID behaviour, are not confirmed.

## 4. Other major B41 → B42 changes for modders

### Takeaway
- **Biggest breaks:**
  - versioned folders;
  - `ItemType = base:xxx` replacing B41 `Type = X`;
  - the old `recipe {}` system replaced by `craftRecipe { inputs{} outputs{} }`;
  - namespaced tags and registries (42.13);
  - translations moved from `.txt` to `.json` (42.15);
  - traits and professions defined as scripts.
- **Later 42.x changes worth knowing:**
  - 42.14 security work broke parts of the modding API, restored in 42.20.0;
  - `loadstring`/`loadstream` were removed in 42.20.4 and re-enabled in 42.21;
  - `%%` escaping in translations (42.20.1);
  - mods can write `.json` files (42.20.1);
  - Java mods are explicitly unsupported (Oct 2026).

### Cited Findings
**Item types and crafting**
- B41 `Type = Container` becomes B42 `ItemType = base:container`. Common values: `base:container`, `base:normal`, `base:food`, `base:weapon`, `base:clothing` — [gotmayonase b42-changes.md](https://github.com/gotmayonase/pz-modding-guide).
- `ItemType` values in vanilla 42.21 scripts: clothing 1395, normal 1099, food 722, literature 561, weapon 409, moveable 393, container 308, drainable 150, radio 17, alarmclockclothing 16, map 15, weaponpart 11, key 6, alarmclock 2, animal 1 — [Local: game media/scripts](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/media/scripts).
- Vanilla 42.21 scripts contain about 936–965 `craftRecipe` blocks and no legacy `recipe` blocks. Other block types include `evolvedrecipe` (50), `entity`, `xuiSkin`, `timedAction`, `fluid`, `character_trait_definition` (91) and `character_profession_definition` (25) — [Local: game media/scripts](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/media/scripts).
- The old B41 `recipe Make Wooden Plank { TreeBranch=2, keep Saw, Result:WoodenPlank, ... }` "will not work in B42". The B42 form is `craftRecipe MakeWoodenPlank { timedAction = Making, Time = 50, category = Carpentry, SkillRequired = Woodwork:2, inputs { item 2 [Base.TreeBranch], item 1 tags[base:saw] mode:keep, } outputs { item 1 Base.WoodenPlank, } }` — [gotmayonase b42-changes.md](https://github.com/gotmayonase/pz-modding-guide).
- A real input line: `item 1 tags[base:sharpknife] mode:keep flags[Prop1;IsNotDull;MayDegradeLight]`. Modules use `imports { Base }` — [Local: Fletcher_Recipes.txt](file:///Users/user/Library/Application%20Support/Steam/steamapps/workshop/content/108600/3813857786/mods/Fletcher/42/media/scripts/Fletcher).

**Traits and professions as scripts**
- Vanilla traits: `media/scripts/generated/characters/character_traits.txt` with `character_trait_definition base:adrenalinejunkie { CharacterTrait = base:adrenalinejunkie, Cost = 4, UIName = UI_trait_AdrenalineJunkie, MutuallyExclusiveTraits = base:agoraphobic;... }`.
- Vanilla professions: `character_profession_definition base:burglar { CharacterProfession = base:burglar, Cost = -6, GrantedTraits = base:burglar, XPBoosts = Nimble=2;..., GrantedRecipes = ... }`.
- Vanilla Lua contains zero `TraitFactory.addTrait` or `ProfessionFactory.addProfession` calls.
- Source: [Local: game scripts/generated/characters](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/media/scripts/generated/characters/character_traits.txt).

**Translations (42.15+)**
- 42.15.0 (2026-03-09) notes — [42.15.0 notes](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1826362059930323):
  - "Localization clean-up. Translation files are now in json".
  - The MODS section links a "New modding guide/changelog" (TIS topic 92433).
  - It also lists "Fixed translation loading order", "Fixed mod translation, modID, client-server files check logic", "Fixed icon/poster file path for mods on Linux" and "Improved error message when clients are missing a mod from the server".
- The old format was `.txt` files with the language code in the filename (e.g. `ItemName_EN.txt`). The new format is `.json` files without the language code (`ItemName.json`), UTF-8 encoded. Mods using the old format have broken translations in 42.15+ — [gotmayonase version-changelog.md](https://github.com/gotmayonase/pz-modding-guide).
- The vanilla EN folder contains only JSON (`ItemName.json`, `IG_UI.json`, `Recipes.json`, `Sandbox.json`, `Tooltip.json`, `UI.json`, `ContextMenu.json`, `Moveables.json`, ...). The key format is `"Base.3030Box": "Box of .30-30 Rounds"` — [Local: game Translate/EN](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/media/lua/shared/Translate/EN).
- In local mods, translation files under version folders `42.15`, `42.16`, `42.17`, `42.20`, `42` and `common` are mostly `.json`. Those under `42.0`, `42.12`, `42.13` and root `media` are mostly `.txt` — [Local: workshop](file:///Users/user/Library/Application%20Support/Steam/steamapps/workshop/content/108600).
- New JSON translation files cannot be used on older versions of PZ — [Nexus mods page, German B42 translation (search snippet)](https://www.nexusmods.com/projectzomboid/mods/259).
- 42.20.1: "Added the ability for mods to write .json files", "Fixed percent symbol handling in translation files", "Mod translations should use %% to display % characters" — [42.20.1 notes](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1840310314338766).
- 42.20.2: a temporary workaround allows both methods, "however mod makers should update their mods to use %% ... as this workaround will be removed in a future unstable update". Error logs flag the offending strings — [42.20.2 notes](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1840310314339441).

**Lua and API changes, 42.14 to 42.22**
- 42.14 security patch: 42.20.0 notes "Fix to Modding API to restore functionality that was lost following security patch in 42.14 ... Additional Modding API documentation is planned in the future". 42.20.0 also carries a security fix with "a small chance this change may affect some mods", with issues to be reported "in the mod_portal channel on our Discord" — [42.20.0 Stable notes](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1839676055882259).
- `loadstring`/`loadstream` — 42.20.4: "the loadstring and loadstream methods have been removed. If your mods used these methods you will need to update your mods. If you were using these methods to execute code sent from the server, then you will need to create the necessary methods and call them by sending the appropriate commands" — [42.20.4 hotfix notes](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1842212951296601).
  - 42.21 re-enabled them: "we've decided to re-enable those commands. Sorry for the disruption, modders/server admins!" — [42.21 Stable notes](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1844751498231307).
- 42.18.0 "MODDING" section — [42.18.0 notes](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1832065502820909):
  - "Non-base Module Recipes now work in MP";
  - "Added getModTags(), setTags() for CraftRecipe. Added getItems() for InputScript";
  - "Added Texture field for Trait Script";
  - "Now it possible to collect mod items by Foraging";
  - new zombie speed methods;
  - Lua debugger source-window functions and 60 fps.
- 42.13.0 also changed: a new body location "satchel"; `KahluaTableImpl.toString()` prints the `Type` field (e.g. "ISButton 0x..."); a Lua debugger line-number entry; `nonPerishable` flag for Food items verified by `VerifyScriptItemVariables` — [42.13.0 notes](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1818752592122972).
- 42.16.0 changed the character creation screen, sandbox option types (`FirearmsUseDamageChance` became a dropdown) and display names of some professions and traits. 42.16.0 also had a regression where mods did not load at all, fixed in 42.16.1 — [gotmayonase version-changelog.md](https://github.com/gotmayonase/pz-modding-guide). This is community-compiled, not the official changelog.
- 42.22.2 Stable (2026-11-09), "Modding" section: "Custom maps can now include Town Preview videos" — [42.22.2 notes](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1848664643355564).

**Java mods and security**
- The Indie Stone "officially supports Lua-based modding". Java-based mods, including third-party loaders and frameworks, "are not officially supported". It recommends Java modders publish open-source or reproducible builds, and bug reports must be reproducible without mods — [A Note on Java Mods and Modding](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1847286114028340).
- In March 2026, vulnerabilities reported by modders "only affected mods". Legacy branches were temporarily pulled and current versions patched — [Important Security Updates](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1827626365750608).
- In April 2026, 14 Workshop mods by one uploader with obfuscated code that created malicious files outside the PZ directory were removed and the user banned. The issue affected B42 only — [Patching a Zero Day Exploit](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1829528821304702).

**Branches**
- 42.22 introduced a "Pre-Release" branch replacing "Unstable". Builds will stay there "for at least one week" before Stable, explicitly to give "server admins and modders a chance to look under the hood" — [Moving on Up: 42.22 Pre-Release](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1847286114049399).
- B41 stays available on the `legacy41` beta branch, and B41 saves are not compatible with B42 — [B42 Stable plans](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1839041357029453).

### Inferences
- **Translations:** a mod that must support 42.13 and 42.15+ at once needs a `42.13/` folder with `.txt` translations and a `42.15/` (or later) folder with `.json` translations, plus registries from 42.13.
- **Simplest target:** since B42 is Stable at 42.22.2, a new mod can target `versionMin=42.21` or `42.22` with a single `42/` folder, JSON translations, `%%` escaping and `registries.lua`.
- **Avoid fragile Lua APIs:** avoid relying on `loadstring` (it was removed once) and on Java-level hooks, which are unsupported. Network logic should use explicit client/server commands.

### Gaps
- The full official 42.13 and 42.15 migration guides (TIS topics 88499 and 92433) could not be read. Some per-version breakages may be missing.
- Exact Lua API removals between 42.0 and 42.12 were not compiled. Those patch notes exist in the Steam feed but were not mined in detail.
- Whether the temporary `%` workaround has been removed by 42.22 was not checked.

## 5. Workflow tools: debug mode, Lua console, logs, hot reload, IDE typings, decompiling, JavaDocs, tests

### Takeaway
- **Debug mode:** launch with `-debug`. F11 toggles the Lua debugger and the backtick key toggles the Lua console (local keybinds file).
- **Logs:** `~/Zomboid/console.txt` (Windows `%UserProfile%\Zomboid\console.txt`), with dated archives in `~/Zomboid/Logs/`.
- **Reloading:** Lua can be reloaded in-game from the debug Lua file browser (`reloadLuaFile`). The game also runs a mod file watcher.
- **IDE setup:** Umbrella stubs (PZ-Umbrella, EmmyLua recommended, releases tagged per game version up to 42.22).
- **Reading the Java side:** ZomboidDecompiler (Vineflower, supports 42.13+) with optional JDWP remote debugging.

### Cited Findings
**Launch options and keybinds**
- Launch options recognised by 42.21 (`MainScreenState`): `-debug`, `-cachedir=`, `-modfolders`, `-nosteam`, `-debuglog=`, `-debugLogFile=`, `-debugcfg=`, `-debugtranslation`, `-imgui`, `-imguidebugviewports` — [Local: jar MainScreenState.class](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/projectzomboid.jar).
- To set them: Steam > Project Zomboid > Properties > General > Launch Options > `-debug` — [pzfans debug guide (search snippet)](https://pzfans.com/taking_control_of_project_zomboid_b42_console_commands__debug_power/).
- `~/Zomboid/Lua/keysB42.ini` `[Debug]` section: `Toggle Lua Debugger=key:87` (LWJGL code 87 = F11) and `ToggleLuaConsole=key:41` (code 41 = grave/backtick). These are bound through `KeybindId.TOGGLE_LUA_DEBUGGER` / `TOGGLE_LUA_CONSOLE` in `media/lua/shared/keyBinding.lua` — [Local: ~/Zomboid/Lua/keysB42.ini](file:///Users/user/Zomboid/Lua/keysB42.ini); [Local: game keyBinding.lua](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/media/lua/shared/keyBinding.lua).
- The community guide matches: launch with `-debug`, F11 for the debug panel, and the `` ` `` key for the console — [gotmayonase testing.md](https://github.com/gotmayonase/pz-modding-guide).

**Debug UIs and reloading**
- Vanilla debug UIs live in `media/lua/client/DebugUIs/`:
  - `LuaDebugger.lua`, `LuaFileBrowser.lua` (calls `reloadLuaFile(item.item)`), `SourceWindow.lua`, `ObjectViewer.lua`, `DebugErrorsWindow.lua`, `DebugLogSettings.lua`;
  - spawn tools: `ISSpawnHordeUI`, `ISSpawnVehicleUI`, `ISTeleportDebugUI`, `ISRemoveItemTool`;
  - `DebugMenu/` with tabs `Scripts/ISScriptsDebugWindow.lua`, `Entity/ISEntityInstancesPanel.lua` (has a "reload scripts" button), `Recipes`, `Xui`, `UnitTests/UnitTestsDebug.lua`, `UnitTestsTimedActionsPanel.lua`, and others.
  - Lua calls found: `reloadLuaFile(`, `reloadScripts(`, `reloadEntityScripts(`, `reloadXui(`.
  - Source: [Local: game media/lua/client/DebugUIs](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/media/lua/client/DebugUIs).
- `ZomboidFileSystem` has `modFileWatcher` and `watchedModFolders` fields — [Local: jar ZomboidFileSystem.class](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/projectzomboid.jar).
- 42.15 added `.glb` model support to "the mod watcher" — [gotmayonase version-changelog.md](https://github.com/gotmayonase/pz-modding-guide).
- The same guide claims Lua reloads without a restart via `/reloadlua` in the debug console, and that "item script and recipe changes do require a full restart" — [gotmayonase testing.md](https://github.com/gotmayonase/pz-modding-guide). Hosting guides describe `/reloadlua "filename"` as a **server** command — [BisectHosting console commands (search snippet)](https://www.bisecthosting.com/blog/project-zomboid-console-commands-cheats-god-mode-invisibility-spawn-items-move-player). Treat `/reloadlua` in single-player as unverified.

**Logs**
- macOS (verified locally): `~/Zomboid/console.txt`, plus `~/Zomboid/Logs/` with dated folders like `logs_2026-11-06_18-53` and per-session `*_DebugLog.txt`, plus `~/Zomboid/debuglog.ini`. The ini sets per-category levels, e.g. `Lua=General`, `Mod=Debug`, `Network=General`, `Combat=Debug` — [Local: ~/Zomboid](file:///Users/user/Zomboid).
- Lines in `console.txt` confirm mod loading and file overrides: `LOG : Mod f:0> loading Viewpoint` and `mod "ZombieBuddy" overrides media/lua/shared/translate/en/ui.json`. The header shows the JVM (Azul Java 25.0.1) and OS — [Local: ~/Zomboid/console.txt](file:///Users/user/Zomboid/console.txt).
- Windows `%UserProfile%\Zomboid\console.txt`; macOS and Linux `~/Zomboid/console.txt` (Linux paths case-sensitive); co-op host `coop-console.txt`; dedicated server `server-console.txt`; archives under `Zomboid/Logs/`. One source instead places the Windows log in `Zomboid\Logs\console.txt`, which is a conflict — [Supercraft check logs](https://supercraft.host/wiki/project_zomboid/check_logs/).
- `-cachedir=` relocates the whole user folder, logs included — [Supercraft logs (search snippet)](https://supercraft.host/wiki/project-zomboid/logs/). The option name is confirmed locally in `MainScreenState`.

**JVM and game files**
- The game runs on a bundled JRE (Java 25; `jre-aarch64`/`jre-x86_64` in `Contents/PlugIns`). `Info.plist` JVM options include `-Xmx3072m`, `-XX:+UseZGC` and `-Dzomboid.steam=1` — [Local: game Info.plist](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Info.plist).
- The game's own Lua is shipped readable in `Contents/Java/media/lua/{client,server,shared}` and makes the best reference for vanilla behaviour. `media/luaexamples/` contains `ISTimer.lua`, `testtimed.lua` and `ui/` — [Local: game media](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/media).

**IDE typings: Umbrella**
- Umbrella is "a collection of EmmyLua type stubs for Project Zomboid's Lua API" — [PZ-Umbrella/Umbrella README](https://github.com/PZ-Umbrella/Umbrella).
  - EmmyLua is recommended. In VS Code, install the EmmyLua extension (tangzx.emmylua), download a release and add `.emmyrc.json` with `{"workspace": {"library": ["PATH_TO_UMBRELLA/library"]}}`.
  - LuaLS is supported but "by far the inferior language server for use with Umbrella". In VS Code use Lua: Open Addon Manager, search "Umbrella" or "Umbrella (Unstable)", and enable it per project. Git is required.
  - Other IDEs use `.luarc.json` with `workspace.library`.
- Latest Umbrella releases: `42.22.0` (published 2026-11-09, named "42.22.2"), `42.21.0` (2026-09-28), `42.20.0` (2026-07-29) — [GitHub API releases PZ-Umbrella/Umbrella](https://github.com/PZ-Umbrella/Umbrella/releases).
- Umbrella's typings were built with PZ-Rosetta from the JavaDocs, and its event typings come from PZEventStubs. An older note says IntelliJ use needs a pre-2023 EmmyLua build because modern EmmyLua does not support indexing — [search summary of Umbrella pages](https://www.Github.com/asledgehammer/Umbrella). That IntelliJ caveat may be outdated.
- PZEventStubs: "Lua stubs for Project Zomboid events, to enable intellisense", last push 2025-10-22 — [demiurgeQuantified/PZEventStubs](https://github.com/demiurgeQuantified/PZEventStubs). Event signature reference: [ProjectZomboidLuaDocs Events](https://demiurgequantified.github.io/ProjectZomboidLuaDocs/md_Events.html), as listed by [gotmayonase resources.md](https://github.com/gotmayonase/pz-modding-guide).

**Decompiling and remote debugging**
- ZomboidDecompiler: "Decompilation tool specialised for Project Zomboid using Vineflower" — [demiurgeQuantified/ZomboidDecompiler](https://github.com/demiurgeQuantified/ZomboidDecompiler).
  - Needs Java 17+. Run `bin/ZomboidDecompiler [PATH-to-ProjectZomboid]`; output goes to `output/`.
  - Adds doc comments from the JavaDocs and Rosetta, and supports line-number remapping.
  - Version chart: "42.13.0–latest: latest"; v0.2.3 for ≤42.12.3. Last push 2026-09-29.
- Remote debugging — [PZModdingGuides RemoteDebugging.md](https://github.com/demiurgeQuantified/PZModdingGuides/blob/main/guides/RemoteDebugging.md):
  1. Decompile with `--remap-line-numbers`.
  2. Create an IntelliJ "Remote JVM Debug" configuration.
  3. Launch the game with `-agentlib:jdwp=transport=dt_socket,server=y,suspend=n,address=*:5005 -- -debug`. JVM args go first and `--` separates them from game args.
  4. Play windowed so a breakpoint freeze does not trap you.

**JavaDocs**
- Official JavaDocs at `projectzomboid.com/modding/` are "the closest thing to an official API doc". Unofficial B42 JavaDocs are at `pzwijava.bountiful-games.com/b42/` (PZwiki "Unofficial JavaDocs (Build 42)") — [gotmayonase resources.md](https://github.com/gotmayonase/pz-modding-guide); [JBD-Mods awesome list](https://github.com/JBD-Mods/awesome-project-zomboid-build42-resources).
- 42.20.0 says "Additional Modding API documentation is planned in the future" — [42.20.0 notes](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1839676055882259).

**Testing aids**
- A community-suggested setup: put the mod in `~/Zomboid/mods/`, enable it in the Mods menu, and test on a Sandbox save with high XP. In debug mode the item tooltip shows the full `Module.ItemID` — [gotmayonase testing.md](https://github.com/gotmayonase/pz-modding-guide).
- The game ships unit-test debug panels: `DebugMenu/UnitTests/UnitTestsDebug.lua` and `UnitTestsTimedActionsPanel.lua` — [Local: game DebugUIs/DebugMenu/UnitTests](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/media/lua/client/DebugUIs/DebugMenu/UnitTests).
- Other tools: PZ Log Analyzer (github.com/Calvy/PZ-Log-Analyzer) and KnoxKit instance manager (github.com/cursey/KnoxKit-App) — [JBD-Mods awesome list](https://github.com/JBD-Mods/awesome-project-zomboid-build42-resources).

### Inferences
- **Practical loop on macOS:**
  1. Develop in `~/Zomboid/Workshop/<Item>/Contents/mods/<Mod>/` or `~/Zomboid/mods/<Mod>/`. Both are scanned, so do not keep two copies with the same `id` enabled.
  2. Launch with `-debug`, use F11 for breakpoints and the backtick console for one-liners.
  3. Reload Lua through the debug Lua file browser.
  4. Restart, or use the debug reload buttons, after script `.txt` changes.
  5. Watch `tail -f ~/Zomboid/console.txt` for `loading <ModId>`, `overrides`, and Lua stack traces.
- **Pin your tooling to the game version:** pick the Umbrella release matching the installed game (42.21.0 locally, 42.22 on current Stable). Re-run ZomboidDecompiler after each game update, since line numbers and API change.
- `ZombieBuddy.jar` is installed locally, and `console.txt` starts with `[ZB]` patch lines. Remember this when reading logs: Java mods are unsupported, and TIS only accepts bug reports reproduced without mods.

### Gaps
- No primary source was read for exactly which debug-menu entries exist in 42.21 (item list or spawner, "Reload Lua", "Reload scripts"). The file list above is from local Lua; the UI labels were not checked in-game.
- Whether the mod file watcher auto-reloads changed Lua files in debug mode is unconfirmed. The fields exist, but the behaviour was not tested.
- No community Lua unit-test harness for B42 (busted-style, CI) was found.

## 6. Steam Workshop publishing from inside the game

### Takeaway
- **Where:** main menu > Workshop > "Create and update items".
- **`workshop.txt` keys:** `version=1`, `id=<PublishedFileId>` (written automatically after the first upload), `title=`, `description=` (one line each, repeatable), `tags=` (semicolon-separated, from `media/WorkshopTags.txt`) and `visibility=` (`public`, `friendsOnly`, `private` or `unlisted`).
- **`preview.png`:** required, at most 1000 KB and, per the 42.21 strings, exactly 256x256. 42.15 notes mention 512x512 support, so this conflicts.
- **What gets uploaded:** only `Contents/` with `buildings/`, `creative/` and `mods/`. These file types are rejected: `.exe`, `.dll`, `.bat`, `.app`, `.dylib`, `.sh`, `.so`, `.zip` (except `pyramid.zip`).
- **Updates:** reuse the stored `id` and add change notes.
- **Steps the game adds:** a confirmation popup (security, 42.17+) and a link to the Steam Workshop legal agreement.

### Cited Findings
**workshop.txt**
- `SteamWorkshopItem` 42.21 strings: `version=`, `id=`, `title=`, `description=`, `tags=` (split on `;`), `visibility=`, with values `public`, `friendsOnly`, `private` and `unlisted`. Also `changeNote`, `publishedFileId`, `#` and `version=1` (written) — [Local: jar SteamWorkshopItem.class](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/projectzomboid.jar).
  - It contains `CreateWorkshopItem`, `SubmitWorkshopItem` and `GetItemUpdateProgress`.
  - It reads `WorkshopTags.txt` through `getMediaFile`.
- Template `workshop.txt`:
  ```
  version=1
  title=Mod Template
  description=This is an example mod with two worlds...
  description=
  description=The first world has a single 300x300-tile cell.
  description=The second world adds cells all around the first world.
  tags=
  visibility=public
  ```
  Source: [Local: game ModTemplate/workshop.txt](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/Workshop/ModTemplate/workshop.txt).
- Submit screen flow in `WorkshopSubmitScreen.lua` (42.21) — [Local: game WorkshopSubmitScreen.lua](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/media/lua/client/OptionScreens/WorkshopSubmitScreen.lua):
  - Tags come from `SteamWorkshopItem.getAllowedTags()` and are shown as checkboxes.
  - Visibility is set with `setVisibilityInteger(self.visibility.selected - 1)`, then `writeWorkshopTxt()`.
  - After creation, `OnSteamWorkshopItemCreated(itemID, bUserNeedsToAcceptWorkshopLegalAgreement)` calls `self.item:setID(itemID)` and `self.item:writeWorkshopTxt()`. This is how the `id=` line gets added.
  - For updates the user picks "This is an existing workshop item I want to update. Let me enter the workshop ID". Change notes are set via `setChangeNote(text)` from "Edit Change Notes".
- UI strings: Visibility "Public / Friends Only / Hidden / Unlisted", where "Hidden" is `private`; "Put your content for each item in a separate directory here:"; "Upload to Steam Workshop now!"; "Create and update items" — [Local: game Translate/EN UI.json](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/media/lua/shared/Translate/EN).
- Contradicting community example: `workshop.txt` with `workshopid=0` "until you've published" and `tags=Build 42;Items;Recipes` — [gotmayonase mod-structure.md](https://github.com/gotmayonase/pz-modding-guide). The 42.21 parser only has `id=`, not `workshopid=`.

**Valid tags**
- The tag list in 42.21 `media/WorkshopTags.txt`: Build 40, Build 41, Build 42, Animals, Audio, Balance, Building, Clothing/Armor, Farming, Food, Framework, Hardmode, Interface, Items, Language/Translation, Literature, Map, Military, Misc, Models, Multiplayer, Pop Culture, Realistic, Silly/Fun, Skills, Textures, Traits, Vehicles, QoL, WIP, Weapons — [Local: game media/WorkshopTags.txt](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/media/WorkshopTags.txt).

**preview.png**
- 42.21 error strings: "A 256x256 PNG preview image is required for all workshop items"; "The preview.png file must be no larger than 1000KB"; "The preview.png file must be exactly 256x256 pixels in size"; and "could not be read. The format appears to be invalid" — [Local: game Translate/EN](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/media/lua/shared/Translate/EN).
- The template `preview.png` is a 256x256 RGB PNG of 38 KB — [Local: game ModTemplate/preview.png](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/Workshop/ModTemplate/preview.png).
- Possible conflict: 42.15.0 says "Fixed WorkshopItem description generation, added support for 512x512 mod image preview" — [42.15.0 notes](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1826362059930323). The `SteamWorkshopItem` bytecode contains `sipush 256` ten times and `sipush 512` once, which does not settle it.

**Validation errors**
- The full list in 42.21 — [Local: jar + Translate/EN](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/media/lua/shared/Translate/EN):
  - `MissingContents`
  - `FolderNotAllowedInContents` (only `buildings/ creative/ mods/`)
  - `FileNotAllowedInContents`
  - `EmptyContentsFolder`
  - `FileNotAllowedInMods`
  - `EmptyModsFolder`
  - `MissingModDotInfo`
  - `InvalidModDotInfo`
  - `MissingMapDotInfo`
  - `InvalidMapDotInfo`
  - `FileTypeNotAllowed` ("The following file extensions are not permitted: *.exe *.dll *.bat *.app *.dylib *.sh *.so *.zip"; `pyramid.zip` is special-cased)
  - `PreviewNotFound`
  - `PreviewFileSize`
  - `PreviewDimensions`
  - `PreviewFormat`
  - `IOError` ("An unexpected I/O error has occured.")
- The validator walks each mod folder for `mod.info`, `common`, `media` and versioned dirs (`validateModFolder`, `validateMediaFolder`, `validateModDotInfo`, `getGameVersionIntFromName`) — [Local: jar SteamWorkshopItem.class](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/projectzomboid.jar).
- `.jar` is not in the forbidden list. FletcherViewpoint ships `42/media/java/client/FletcherViewpoint.jar` on the Workshop — [Local: workshop 3813857786](file:///Users/user/Library/Application%20Support/Steam/steamapps/workshop/content/108600/3813857786/mods/FletcherViewpoint/42).

**Security popup and legal agreement**
- 42.17.0 TECHNICAL: "Added additional security validation" and "Added a warning to the SteamWorkshopItem Submit screen for the new popup" — [42.17.0 notes](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1830163047266254).
- The 42.21 class contains the confirmation text: "WARNING: Steam Workshop upload requested! Please confirm you want to upload this mod to the Steam Workshop: %s%s If you did not request this, click Cancel." — [Local: jar SteamWorkshopItem.class](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/projectzomboid.jar).
- Legal agreement: the publish page shows "By submitting this item, you agree to the workshop terms of service". The link opens `https://steamcommunity.com/sharedfiles/workshoplegalagreement` in the Steam overlay or browser. The create/update callbacks log "user must agree to the Workshop legal agreement" when Steam reports `bUserNeedsToAcceptWorkshopLegalAgreement` — [Local: game WorkshopSubmitScreen.lua lines ~754–827, 1155–1178](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/media/lua/client/OptionScreens/WorkshopSubmitScreen.lua); [Steam Workshop legal agreement](https://steamcommunity.com/sharedfiles/workshoplegalagreement).

**What subscribers receive**
- Subscribers receive `content/108600/<id>/mods/...`: the `Contents/` children only, without `workshop.txt` or `preview.png` — [Local: workshop](file:///Users/user/Library/Application%20Support/Steam/steamapps/workshop/content/108600).
- Uploading through Main Menu > Workshop with a `workshop.txt` is the standard route — [Supercraft build-a-mod guide (search snippet)](https://supercraft.host/wiki/project-zomboid/build_a_project_zomboid_mod/).

### Inferences
- **Publishing checklist:**
  1. `~/Zomboid/Workshop/<Item>/` holds `workshop.txt`, a 256x256 PNG under 1000 KB named `preview.png`, and `Contents/mods/<Mod>/...`.
  2. No stray files in `Contents/` or `Contents/mods/`, and none of the forbidden extensions. That includes `.zip` archives and `.sh` build scripts, so keep build tooling outside `Contents/`.
  3. Tick the "Build 42" tag plus relevant categories.
  4. Start as `unlisted` or `private` to test the subscription.
  5. After the first upload, commit the rewritten `workshop.txt` that now holds `id=`.
- **Updates:** re-run the same screen. The stored `id=` targets the existing item, and change notes appear on the Workshop "Change Notes" tab.
- **Legal agreement:** if the uploader has never accepted it, Steam typically keeps the item hidden until it is accepted on the website. This is standard Steamworks UGC behaviour, not verified here.
- **Description formatting:** `description=` lines become the Workshop description. Steam BBCode can probably be used. 42.15 "fixed description generation", but the details were not checked.

### Gaps
- PZwiki's Workshop.txt and Uploading_mods pages (archived 2026-02-22 and 2026-10-16) could not be read because of 429 and 403 errors.
- Which preview size 42.21+ really enforces (256 only, or 256 and 512) is unresolved.
- No reliable list of Steam-side upload error codes (EResult) as they appear in PZ was found. Search turned up only download-side `result=2` threads.
- Size limits for Workshop items and per-file limits were not found.
- Whether `#` starts a comment line in `workshop.txt` is not confirmed. The string is present, but its use is unknown.

## 7. Best practices: naming, not overwriting vanilla, load order and conflicts, compatibility patches, versioning, performance, licensing and trademarks

### Takeaway
- **Naming:** use a unique mod `id`, a custom script `module` (not `Base`) and your own registry namespace.
- **Never override vanilla files:** in PZ, load order mainly decides which duplicate file wins, so overriding guarantees conflicts. Wrap or patch globals instead.
- **Compatibility patches:** ship them as separate sub-mods with `require=` and `loadModAfter=`.
- **Version spread:** handle it with version folders plus `versionMin`, and test on the Pre-Release branch.
- **Performance:** cache locals, avoid globals, `ipairs` and excess Java calls.
- **Legal:** respect TIS's modding policy (no paid or donor-only mods without approval). Java mods are unsupported and should be open source.

### Cited Findings
**Naming**
- Use a custom module (`module MyMod { imports { Base } ... }`) so items become `MyMod.MyItem`. `module Base` risks ID collisions — [gotmayonase mod-structure.md](https://github.com/gotmayonase/pz-modding-guide).
- 42.18 made "Non-base Module Recipes now work in MP" — [42.18.0 notes](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1832065502820909).
- A server mismatch between the Mod ID it lists and the actual `id` in `mod.info` is called "the single most common Project Zomboid server problem" — [Supercraft (search snippet)](https://supercraft.host/wiki/project-zomboid/build_a_project_zomboid_mod/).
- Registry namespaces are meant to let "mods register entries with their own namespaces and improving mod compatibility" — [42.13.0 notes](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1818752592122972).

**Load order and overrides** — all from [PZModdingGuides LoadOrder.md](https://github.com/demiurgeQuantified/PZModdingGuides/blob/main/guides/LoadOrder.md):
- "Load order does almost nothing". Its only purpose is file overrides: the file from the mod latest in the order wins.
- Lua and script file overrides "are generally frowned upon". Two mods overriding the same file "are literally guaranteed to conflict".
- Lua and scripts load alphabetically, including folder names. Vanilla loads before mods in each folder (vanilla shared, then modded shared). Script files prefixed `template_` load first.
- Redefine globals, or hook modules, from a file that loads later. For locals, use the "nuclear option" of temporarily stubbing `Events.X.Add` around a `require`.
- Maps use a separate order where earlier maps win per 300x300 cell.
- The game logs overrides: `mod "ZombieBuddy" overrides media/lua/shared/translate/en/ui.json` — [Local: ~/Zomboid/console.txt](file:///Users/user/Zomboid/console.txt).

**Compatibility patches**
- Real example: Fletcher ships an optional `FletcherViewpoint` sub-mod in the same Workshop item, with `require=\ZombieBuddy,\Viewpoint,\Fletcher` — [Local: workshop 3813857786](file:///Users/user/Library/Application%20Support/Steam/steamapps/workshop/content/108600/3813857786/mods).
- Translation patch mods advise loading after the original, and two alternative patches are "mutually incompatible by design" because they translate the same keys — [search summary of Moodle Descriptions Expanded patch](https://steamcommunity.com/sharedfiles/filedetails/?id=3684807879).
- `incompatible=` is used by body texture packs, e.g. `incompatible=\TombBodyTexDOLL,\TombBodyTex` — [Local: workshop](file:///Users/user/Library/Application%20Support/Steam/steamapps/workshop/content/108600).

**Versioning across patches**
- Pre-Release builds are kept "for at least one week" before Stable — [42.22 Pre-Release post](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1847286114049399).
- After updates TIS recommends a new save with no mods — [42.15.0 notes](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1826362059930323).
- TIS only investigates bugs reproduced without mods — [A Note on Java Mods](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1847286114028340).
- "B42", "B42.13" and "B42.20" are not interchangeable compatibility labels — [search summary, hosting guides](https://connecthosting.net/blog/project-zomboid-b42-mod-load-order).

**Performance** — all from [PZModdingGuides Optimisation.md](https://github.com/demiurgeQuantified/PZModdingGuides/blob/main/guides/Optimisation.md):
- Cache getter results and globals in locals ("Globals are really slow to access").
- Function call overhead is heavy in Kahlua. Calls from Lua into Java are expensive, so cut their number.
- `pairs` is slow and `ipairs` "really sucks": use `for i = 1, #t`.
- Kahlua's `table.newarray()` is about twice as fast for array tables.
- Avoid per-tick work such as `getCell():getZombieList()` in `OnTick`; cache it on `OnPostMapLoad`.

**Licensing and policy**
- TIS modding policy (projectzomboid.com/blog/modding-policy, last updated 04/10/2022 per the snippet) — [Modding policy (search snippets)](https://projectzomboid.com/blog/modding-policy/):
  - modders own their mods, but TIS needs a license to distribute them and let others play them;
  - mods cannot be sold without TIS approval;
  - donations are allowed, but donor-only mods or donor-only content are not;
  - servers may charge for access if their mods follow the policy.
- The 2026-10-21 post links the same policy — [A Note on Java Mods](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1847286114028340).
- Java mods "require a different level of trust". TIS "strongly recommend[s] Java modders themselves to provide mods that are open source, or allow for their builds to be reproduced" — [A Note on Java Mods](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1847286114028340).
- Re-uploading someone's mod draws complaints on Workshop discussions, but the policy excerpts found do not address re-uploads — [search summary](https://steamcommunity.com/workshop/filedetails/discussion/2913633066/5617721963196466610).

### Inferences
- **Naming for a new mod:** choose one short unique token, e.g. `RetroRayGun`, and use it consistently:
  - mod `id`;
  - script `module RetroRayGun`;
  - registry namespace `retroraygun:`;
  - Lua folder `media/lua/{client,shared,server}/RetroRayGun/`;
  - translation key prefixes;
  - texture names such as `Item_RetroRayGun_*`.
  This avoids both file overrides and ID collisions.
- **Extending vanilla:** add new files rather than copying vanilla files. Patch vanilla Lua by wrapping functions (`local orig = X.fn; X.fn = function(...) ... return orig(...) end`) and patch scripts via your own module.
- **Trademarks:** keep real-world trademarked product or brand names out of titles, items and previews unless licensed, for Steam and TIS policy safety. Parody names follow vanilla's own practice, e.g. "Spiffo's". No explicit TIS rule on trademarks was found, so treat this as general caution.

### Gaps
- The full modding policy text (re-uploads, forks, asset reuse, crediting) could not be fetched because of Cloudflare.
- No TIS or Steam statement specific to trademark use in mods was found.
- No authoritative performance numbers specific to B42 were found. The optimisation guide is from 2025 and not version-pinned.

## 8. Main community resources

### Takeaway
- **Reading:** PZwiki (modding, Build 42 changelog, Registries and Mod structure pages, most current but bot-protected), TIS forums (PZ Modding and Tutorials & Resources, official migration guides 42.13 and 42.15) and the Steam patch notes.
- **Asking:** the official PZ Discord (#mod_portal) and the PZ Modding Community Discord.
- **Tooling:** PZ-Umbrella, ZomboidDecompiler, PZEventStubs, PZModdingGuides and the Lua Events docs.
- **Community guides:** gotmayonase/pz-modding-guide (B42.15+, useful but with errors).

### Cited Findings
**Official sources**
- TIS forums: PZ Modding forum (`/forum/71-pz-modding/`) and Tutorials & Resources (`/forum/72-tutorials-resources/`) — [JBD-Mods awesome list](https://github.com/JBD-Mods/awesome-project-zomboid-build42-resources).
- Official migration guides: "Modding Migration Guide (42.13)", topic 88499 — [42.13.0 notes](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1818752592122972). The 42.15 guide is topic 92433 — [42.15.0 notes](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1826362059930323).
- Official Discord: `discord.gg/theindiestone`. TIS asks mod authors to report compatibility issues "in the mod_portal channel on our Discord" — [42.20.0 notes](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1839676055882259); [JBD-Mods awesome list](https://github.com/JBD-Mods/awesome-project-zomboid-build42-resources).
- Official patch notes are available in full through the Steam News API (`api.steampowered.com/ISteamNews/GetNewsForApp/v2/?appid=108600`). The feed covers every 42.x release from 42.0 (2024-12-17) to 42.22.2 (2026-11-09) and is fetchable without Cloudflare — [Steam announcements](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1848664643355564).
- Official modding tools (TileZed, WorldEd) are free on Steam for game owners — [JBD-Mods awesome list](https://github.com/JBD-Mods/awesome-project-zomboid-build42-resources).

**PZwiki and community Discord**
- PZwiki pages referenced across sources: Modding, Build 42, Lua (API), Category:Modding, Mod structure, Mod.info, Registries, Creating a trait mod, ItemTag, Item (scripts), CraftRecipe (scripts), Inputs, Lua Events, Getting started with modding, TIS Modding Guides (last updated for 42.17.0 per snippet), per-build changelogs (Build_42.13.0, Build_42.15.0 ...) and Unofficial JavaDocs (Build 42) — [gotmayonase resources.md](https://github.com/gotmayonase/pz-modding-guide); [search snippets](https://pzwiki.net/wiki/TIS_Modding_Guides).
- PZ Modding Community Discord: `discord.gg/756PPhcB3u`, the link in the Umbrella README — [Umbrella README](https://github.com/PZ-Umbrella/Umbrella). The awesome list gives `discord.com/invite/8Nq444K` for a "PZ Modding Community" server — [JBD-Mods awesome list](https://github.com/JBD-Mods/awesome-project-zomboid-build42-resources). Which link is current is unverified.

**GitHub repositories** (activity dates from the GitHub API on 2026-11-25)
- PZ-Umbrella/Umbrella: last push 2026-11-09, releases per game version — [GitHub](https://github.com/PZ-Umbrella/Umbrella).
- demiurgeQuantified/ZomboidDecompiler: 2026-09-29 — [GitHub](https://github.com/demiurgeQuantified/ZomboidDecompiler).
- demiurgeQuantified/PZEventStubs: 2025-10-22 — [GitHub](https://github.com/demiurgeQuantified/PZEventStubs).
- demiurgeQuantified/PZModdingGuides (GameTime, LoadOrder, Modules, Optimisation, RemoteDebugging, SandboxOptions, ScriptFunctions): 2025-08-22 — [GitHub](https://github.com/demiurgeQuantified/PZModdingGuides).
- gotmayonase/pz-modding-guide: "A practical, ground-up guide to modding Project Zomboid (Build 42)", 2026-04-05, covering B42 changes, item, recipe and Lua scripting, multiplayer, gotchas and per-version changelog up to 42.16 — [GitHub](https://github.com/gotmayonase/pz-modding-guide).
- JBD-Mods/awesome-project-zomboid-build42-resources: 2025-08-19 — [GitHub](https://github.com/JBD-Mods/awesome-project-zomboid-build42-resources).
- FWolfe/Zomboid-Modding-Guide: community WIP tracking API changes — [GitHub](https://github.com/FWolfe/Zomboid-Modding-Guide).
- The "B42 Mod Template" repository `LabX1/ProjectZomboid-Build42-ModTemplate` is listed by gotmayonase but returned **404 Not Found** from the GitHub API on 2026-11-25 — [gotmayonase resources.md](https://github.com/gotmayonase/pz-modding-guide).
- Konijima/PZ-Libraries is an older IntelliJ and decompile tutorial (Capsid) whose file names may not match current builds — [search summary](https://github.com/Konijima/PZ-Libraries).

**Other guides and example mods**
- Steam guide "How to Update Your Mod for Build 42" — [Steam guide 3391657438](https://steamcommunity.com/sharedfiles/filedetails/?id=3391657438). It returned 429 to my fetch and was not read.
- Example B42 mods recommended for study: Hydrocraft Wheelbarrow (2926995676) and SaucedCarts (3651954650) — [gotmayonase resources.md](https://github.com/gotmayonase/pz-modding-guide).
- Locally available complete B42 reference: Fletcher (3813857786, `versionMin=42.20`, uses registries, JSON translations, craftRecipe, traits, sandbox options, tiles, animations) — [Local: workshop 3813857786](file:///Users/user/Library/Application%20Support/Steam/steamapps/workshop/content/108600/3813857786/mods/Fletcher/42).

### Inferences
- Current Stable is 42.22.2, and TIS itself says more API docs are "planned". The most reliable references for a 42.21/42.22 mod are therefore, in order:
  1. the game's own `media/` (Lua, scripts, Translate JSON, WorkshopTags) and a fresh ZomboidDecompiler output;
  2. official patch notes (Steam API);
  3. Umbrella stubs matching the game version;
  4. well-maintained recent mods such as Fletcher.

  PZwiki and community guides are good but lag or contain errors: the `workshopid=` key, "common loaded by B41", the dead template link.

### Gaps
- PZwiki itself (the most comprehensive community documentation) could not be read directly. Its current statements on mod structure, mod.info, registries, Workshop and debug mode are known only from search snippets.
- I could not determine which Discord invite is the canonical "PZ Modding Community" link, or whether the TIS forum migration guides were updated after 42.15. No 42.20, 42.21 or 42.22 migration guide was found in the patch notes.
