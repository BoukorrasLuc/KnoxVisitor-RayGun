# Content scripting for Project Zomboid Build 42 mods (items, firearms, ammo, recipes, translations, loot, sounds, icons)

Context: the local install is **42.21.0** (revision 4a0e9546ec), per ~/Zomboid/version.txt (`~/Zomboid/version.txt`). The online community docs (PZ-API-Docs) are labelled "42.22.2", so a newer build may exist; nothing below was checked against it. Most findings come from the vanilla files and the jar (UTF-8 constant-pool strings pulled out with a Python script, since no Java runtime is installed). They also draw on subscribed B42 mods, Fletcher above all (versionMin=42.20). Link shorthands used below:
- V = `~/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/media`
- W = `~/Library/Application%20Support/Steam/steamapps/workshop/content/108600`
- JAR = `~/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/projectzomboid.jar`

Links are written out in full.

## Q1. Item scripts in B42: module/imports, ItemType, DisplayCategory, namespaced Tags, per-type properties, models and icons

### Takeaway
Since **42.13**, a B42 item is `item Id { ItemType = base:<type>, DisplayCategory = X, Icon = Y, Tags = ns:tag;ns:tag, StaticModel/WorldStaticModel = model }` inside `module M { imports { Base } ... }`. `Type = Normal` became `ItemType = base:normal`, tags became namespaced registry ids (`base:hasmetal`), `TeachedRecipes` became `LearnedRecipes`, and `DisplayName` is deprecated in favour of `ItemName.json`. Icons are `media/textures/Item_<Icon>.png` (32×32 in the reference mod). Models are `model` script blocks that point to meshes under `media/models_X` and textures under `media/textures`.

### Cited Findings
**File/module skeleton**
- Vanilla item files all start with `module Base {` and define blocks as `    item SpadeHead { DisplayCategory = JunkWeapon, ... }` with comma-terminated `Key = Value,` lines. Vanilla splits items by type into `scripts/generated/items/{normal,weapon,food,drainable,clothing,container,literature,weaponpart,radio,moveable,map,key,alarmclock,alarmclockclothing,animal}.txt`. — V/scripts/generated/items/weapon.txt (`dossier du jeu : Project Zomboid.app/Contents/Java/media/scripts/generated/items/weapon.txt`)
- Mod example: `module Fletcher { imports { Base } item SimpleBow { ... } }`. Items are then referenced as `Fletcher.SimpleBow`. Models in the same module are referenced module-qualified, e.g. `WorldStaticModel = Fletcher.FletcherBow_Ground`. — W/3813857786/.../scripts/Fletcher/Fletcher_Items.txt (`Workshop : 108600/3813857786/mods/Fletcher/42/media/scripts/Fletcher/Fletcher_Items.txt`)
- The script parser recognises these block types: `item, recipe, uniquerecipe, evolvedrecipe, fixing, model, spriteModel, sound, soundTimeline, vehicle, entity, entityComponent, itemConfig, itemFilter, craftRecipe, fluidFilter, stringList, energy, fluid, physicsShape, timedAction, ragdoll, clock, character_trait_definition, character_profession_definition, xui*`. — JAR: zombie/scripting/ScriptType.class (`dossier du jeu : Project Zomboid.app/Contents/Java/projectzomboid.jar`)

**ItemType values (registry `item_type`)**
- The `ItemType` registry constants are `ALARM_CLOCK, ALARM_CLOCK_CLOTHING, ANIMAL, CLOTHING, CONTAINER, DRAINABLE, FOOD, KEY, KEY_RING, LITERATURE, MAP, MOVEABLE, NORMAL, RADIO, WEAPON, WEAPON_PART`. — JAR: zombie/scripting/objects/ItemType.class (`dossier du jeu : Project Zomboid.app/Contents/Java/projectzomboid.jar`)
- Vanilla 42.21 uses these values (with counts): `base:clothing` 1395, `base:normal` 1099, `base:food` 722, `base:literature` 561, `base:weapon` 409, `base:moveable` 393, `base:container` 308, `base:drainable` 150, `base:radio` 17, `base:alarmclockclothing` 16, `base:map` 15, `base:weaponpart` 11, `base:key` 6, `base:alarmclock` 2, `base:animal` 1. — V/scripts/generated/items/*.txt (`dossier du jeu : Project Zomboid.app/Contents/Java/media/scripts/generated/items/`)
- PZ-API-Docs: ItemType is required. It "defines the class of the item which will impact which parameters the item can take", and **custom classes are not allowed**. — [PZ-API-Docs item](https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html)

**B41/42.0 → 42.13 syntax migration, shown on one mod item in three version folders**
- 42.0 folder: `Type = Literature, ... TeachedRecipes = 91range.MakeHood;..., Tags = Magazine,`. 42.13/42.20 folders: `ItemType = base:literature, ... LearnedRecipes = 91rangeMakeHood;..., Tags = base:magazine,`. Recipe ids lose the module prefix. — W/2409333430/mods/91range/{42.0,42.13,42.20}/media/scripts/vehicles/91range_vehiclesitems.txt (`Workshop : 108600/2409333430/mods/91range/`)
- `DisplayName` is "Deprecated in 42.13.0"; naming should use a translation entry. — [PZ-API-Docs item](https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html). Vanilla generated item scripts contain 0 `DisplayName` lines. Some mods still ship it in their 42.20 folders (91range). — V/scripts/generated/items (`dossier du jeu : Project Zomboid.app/Contents/Java/media/scripts/generated/items/`)
- The Item parser has the warning string `adding unknown item param "" = "", script: , path:`, so a typo'd or obsolete key is logged, not silently accepted. — JAR: zombie/scripting/objects/Item.class (`dossier du jeu : Project Zomboid.app/Contents/Java/projectzomboid.jar`)

**DisplayCategory**
- Vanilla values (with counts) include Food 707, Clothing 481, Material 383, Accessory 355, Furniture 339, ProtectiveGear 290, Memento 218, Literature 198, Container 162, RecipeResource 150, SkillBook 144, Gardening 137, WeaponCrafted 115, Junk 109, Bag 107, VehicleMaintenance 105, Tool 72, ToolWeapon 53, FirstAid 53, Camping 45, **Weapon 44**, Electronics 43, Explosives 33, **Ammo 33**, WaterContainer 31, LightSource 22, JunkWeapon 18, **WeaponPart 11**, and others. — V/scripts/generated/items (`dossier du jeu : Project Zomboid.app/Contents/Java/media/scripts/generated/items/`)
- DisplayCategory is a translation key: `IGUI_ItemCat_{value}` in IG_UI.json. — [PZ-API-Docs item](https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html). Vanilla EN IG_UI.json contains `"IGUI_ItemCat_Ammo": "Ammo"` and `"IGUI_ItemCat_Weapon": "Weapon"`. — V/lua/shared/Translate/EN/IG_UI.json (`dossier du jeu : Project Zomboid.app/Contents/Java/media/lua/shared/Translate/EN/IG_UI.json`)

**Tags (registry `item_tag`)**
- Syntax: `Tags = base:hasmetal;base:firearm,`. These are `;`-separated `namespace:id` values. — V/.../items/weapon.txt (Pistol) (`dossier du jeu : Project Zomboid.app/Contents/Java/media/scripts/generated/items/weapon.txt`)
- The ItemTag class holds about 466 constants. Constant names map to ids by lowercasing and removing underscores: `AMMO_CASE`→`base:ammocase`, `HAS_METAL`→`base:hasmetal`, `FIREARM_LOOT`→`base:firearmloot`, `PISTOL_MAGAZINE`→`base:pistolmagazine`. Vanilla items use `base:ammo` (9), `base:ammocase` (20), `base:firearm` (21), `base:firearmloot` (46), `base:pistolmagazine` (3), `base:riflemagazine` (3), `base:shotgunshell` (1), `base:reloadfastmagazines` (6). — JAR: ItemTag.class (`dossier du jeu : Project Zomboid.app/Contents/Java/projectzomboid.jar`) + V/.../items (`dossier du jeu : Project Zomboid.app/Contents/Java/media/scripts/generated/items/`)
- Mods register their own tags in `media/registries.lua`: `ItemTag.register("vgc:console")` (W/2831786301 Video Game Consoles registries.lua (`Workshop : 108600/2831786301/mods/Video Game Consoles/42/media/registries.lua`)), `ItemTag.register("fletcher:launcher")` (Fletcher registries.lua (`Workshop : 108600/3813857786/mods/Fletcher/42/media/registries.lua`)). They then use them as `Tags = fletcher:launcher,`. — Fletcher_Items.txt (`Workshop : 108600/3813857786/mods/Fletcher/42/media/scripts/Fletcher/Fletcher_Items.txt`)

**Per-type property examples (exact vanilla)**
- Normal/ammo: `item Bullets9mm { DisplayCategory = Ammo, ItemType = base:normal, Weight = 0.02, Icon = PistolAmmo, count = 5, MetalValue = 1.0, WorldStaticModel = 9mmRounds, Tags = base:ammo, }`. — V/.../items/normal.txt (`dossier du jeu : Project Zomboid.app/Contents/Java/media/scripts/generated/items/normal.txt`)
- Drainable: `item Battery { DisplayCategory = Electronics, ItemType = base:drainable, Weight = 0.1, Icon = Battery, MetalValue = 1.0, UseDelta = 0.007, UseWhileEquipped = false, cantBeConsolided = true, WorldStaticModel = Battery, Researchablerecipes = MakeImprovisedLighter, Tags = base:hasmetal, }`. — V/.../items/drainable.txt (`dossier du jeu : Project Zomboid.app/Contents/Java/media/scripts/generated/items/drainable.txt`)
- Food: `item Apple { DisplayCategory = Food, ItemType = base:food, Weight = 0.2, Icon = Apple, EvolvedRecipe = Cake:16;FruitSalad:8;..., FoodType = Fruits, HungerChange = -16.0, ThirstChange = -7.0, Calories = 95.0, Carbohydrates = 25.13, Lipids = 0.31, Proteins = 0.47, CustomEatSound = EatingFruit, StaticModel = Apple_Ground, WorldStaticModel = Apple_Ground, DaysFresh = 5, DaysTotallyRotten = 8, }`. — V/.../items/food.txt (`dossier du jeu : Project Zomboid.app/Contents/Java/media/scripts/generated/items/food.txt`)
- Skill book (literature): `item BookCarpentry1 { DisplayCategory = SkillBook, ItemType = base:literature, Weight = 1.0, Icon = Book8, LvlSkillTrained = 1, NumLevelsTrained = 2, NumberOfPages = 220, SkillTrained = Carpentry, StaticModel = BookBrown, WorldStaticModel = BookBrown_Ground, }`. — V/.../items/literature.txt (`dossier du jeu : Project Zomboid.app/Contents/Java/media/scripts/generated/items/literature.txt`)
- Weapon part: `item x2Scope { DisplayCategory = WeaponPart, ItemType = base:weaponpart, Icon = Scope4x, Weight = 0.3, WeightModifier = 0.3, AimingTimeModifier = 5, MaxSightRange = 12.0, MinSightRange = 4, Tags = base:optics, MountOn = Base.HuntingRifle;Base.VarmintRifle;Base.AssaultRifle;..., PartType = Scope, Tooltip = Tooltip_Scope, WorldStaticModel = Rifle_2XScope_Ground, CanAttach = ItemCodeOnTest.hasScrewdriver, CanDetach = ItemCodeOnTest.hasScrewdriver, }`. — V/.../items/weaponpart.txt (`dossier du jeu : Project Zomboid.app/Contents/Java/media/scripts/generated/items/weaponpart.txt`)
- Item-level recipe hooks that exist in vanilla items: `DoubleClickRecipe =` (179), `EvolvedRecipe =` (374), `LearnedRecipes =` (199, literature only), `OpeningRecipe =` (22), and `Researchablerecipes =` (about 955, mostly weapons and clothing). — V/.../items (`dossier du jeu : Project Zomboid.app/Contents/Java/media/scripts/generated/items/`)

**Models**
- A static model block looks like `model 9mmRounds { mesh = WorldItems/9mmRounds, texture = WorldItems/BulletRound, scale = 0.8, }`. Vanilla meshes live under `media/models_X/WorldItems/*.fbx` and textures under `media/textures/WorldItems/*.png`. — V/scripts/generated/models_items.txt (`dossier du jeu : Project Zomboid.app/Contents/Java/media/scripts/generated/models_items.txt`)
- `StaticModel` (held / in-hand) and `WorldStaticModel` (on the ground) both name `model` blocks. Example: `Bullets9mmBox` has `StaticModel = HandGunAmmoBox, WorldStaticModel = HandGunAmmoBox`. — V/.../items/normal.txt (`dossier du jeu : Project Zomboid.app/Contents/Java/media/scripts/generated/items/normal.txt`)
- Weapons use `WeaponSprite = <model>` for the in-hand mesh. The vanilla Pistol has `WeaponSprite = Handgun03`, defined as `model Handgun03 { mesh = weapons/firearm/M9_Pistol, attachment muzzle {offset/rotate}, attachment reddot, attachment gunlight, attachment scope, attachment laser, attachment world, attachment Bip01_Prop2 }`. — V/scripts/generated/models_weapons.txt (`dossier du jeu : Project Zomboid.app/Contents/Java/media/scripts/generated/models_weapons.txt`)
- Mod model example (Fletcher): `model FL_AluminumBoltBox_Ground { mesh = WorldItems/FL_AluminumBoltBox, texture = WorldItems/FL_AluminumBoltBox, scale = 12.0, }`, with meshes shipped as `.fbx` in `media/models_X/WorldItems/` and weapon meshes as `.x` in `media/models_X/Weapons/`. — Fletcher_ModelsItems.txt (`Workshop : 108600/3813857786/mods/Fletcher/42/media/scripts/Fletcher/Fletcher_ModelsItems.txt`)

**Icons**
- `Icon = X` loads `media/textures/Item_X.png`. In the script you omit the prefix and extension. Subfolders work by putting the `Item_` prefix on the folder. Food variants use suffixes `Rotten`/`Spoiled`, `Cooked`, `Overdone`/`Burnt`. — [PZ-API-Docs item](https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html)
- Fletcher ships `media/textures/Item_FletcherBow.png` and `Item_FletcherArrow.png` at **32×32 px**. Its scripts use `Icon = FletcherBow`. — W/3813857786/.../media/textures (`Workshop : 108600/3813857786/mods/Fletcher/42/media/textures/`)
- Vanilla `media/textures` holds **no** loose `Item_*.png`. Vanilla icons are packed in `media/texturepacks/*.pack`. — V/textures, V/texturepacks (`dossier du jeu : Project Zomboid.app/Contents/Java/media/texturepacks/`)
- Other icon keys in vanilla: `IconColorMask`, `IconFluidMask` (WaterBottle: `IconColorMask = WaterBottle_Mask2, IconFluidMask = WaterBottle_Mask`), `IconsForTexture` (8), `WorldStaticModelsByIndex` (9), `StaticModelsByIndex` (5). — V/.../items (`dossier du jeu : Project Zomboid.app/Contents/Java/media/scripts/generated/items/`)

### Inferences
- A minimal working B42 item for a mod is: `module MyMod { imports { Base } item RayGunCell { DisplayCategory = Ammo, ItemType = base:normal, Weight = 0.05, Icon = RayGunCell, WorldStaticModel = MyMod.RayGunCell_Ground, Tags = base:ammo, } }`, plus `media/textures/Item_RayGunCell.png` (32×32) and an `ItemName.json` entry `"MyMod.RayGunCell": "..."`.
- Don't use `DisplayName`. Use only lowercase `namespace:id` tags and registry ids. ResourceLocation lowercases ids (see Q7), so mixed case in tags such as `SPF:Spiffomon` probably resolves to `spf:spiffomon`.
- Older tutorials that use `Type = Weapon`, bare `Tags = Magazine`, `TeachedRecipes`, or `AmmoType = Base.Bullets9mm` are pre-42.13 syntax. The last one is a B41-era form recalled from memory, not checked in local files.

### Gaps
- Official icon size rules for B42 are not documented. Vanilla icons are packed, so their size wasn't measured; 32×32 comes from one mod only.
- The full list of valid properties per ItemType wasn't extracted. The PZ-API-Docs item page is over 120k characters and was read only up to `ReplaceOnUse`.
- The id string for `KEY_RING` (probably `base:keyring`) wasn't confirmed, since no vanilla item uses it.

## Q2. Firearms in B42: key properties, custom ammo type, ammo boxes, magazines, B42 ballistics

### Takeaway
A B42 gun is an `ItemType = base:weapon` item with `IsAimedFirearm = true` and `Ranged = true`. Its `AmmoType` must be a **registry id** (`base:bullets_9mm`), not an item name. A custom ammo needs three things: an ammo item, a line in `media/registries.lua` (`AmmoType.register("mymod:id", "MyMod.RoundItem")`), and `AmmoType = mymod:id` on the gun and its magazine. Reload behaviour comes from `WeaponReloadType` plus `MagazineType`/`HaveChamber`/`RackAfterShoot`/`ManuallyRemoveSpentRounds`/`InsertAllBulletsReload`. B42 adds sandbox-level ballistics options (Chance-To-Damage, weather, moodles, jam), and those apply to modded guns too.

### Cited Findings
**Reference gun (vanilla Pistol, full key set)**
```
item Pistol {
  DisplayCategory = Weapon, ItemType = base:weapon, Weight = 1.5, Icon = HandGun3,
  AimingPerkCritModifier = 6, AimingPerkHitChanceModifier = 4, AimingPerkMinAngleModifier = 0.05, AimingPerkRangeModifier = 0,
  AimReleaseSound = M9AimRelease, Aimingtime = 25, AmmoBox = Base.Bullets9mmBox, AmmoType = base:bullets_9mm,
  AttachmentType = Holster, BreakSound = M9Break, BringToBearSound = M9BringToBear, ClickSound = M9Jam, ClipSize = 15,
  ConditionLowerChanceOneIn = 200, ConditionMax = 10, CritDmgMultiplier = 4.0, CriticalChance = 20.0, DoorDamage = 5,
  DropSound = M9Drop, EjectAmmoSound = M9EjectAmmo, EjectAmmoStartSound = M9EjectAmmoStart, EjectAmmoStopSound = M9EjectAmmoStop,
  EquipSound = M9Equip, HitChance = 50, HitSound = BulletImpact, ImpactSound = null, InsertAmmoSound = M9InsertAmmo,
  InsertAmmoStartSound = M9InsertAmmoStart, InsertAmmoStopSound = M9InsertAmmoStop, IsAimedFirearm = true, JamGunChance = 1,
  KnockBackOnNoDeath = true, KnockdownMod = 2.0, MagazineType = Base.9mmClip, MaxAmmo = 15, MaxDamage = 1.0, MaxHitcount = 1,
  MaxRange = 15.0, MinSightRange = 2, MaxSightRange = 6.0, MetalValue = 30.0, MinAngle = 0.95, MinDamage = 0.6, MinRange = 0.61,
  MinimumSwingtime = 0.5, ModelWeaponPart = GunLight GunLight gunlight gunlight, ModelWeaponPart = Laser Laser laser laser,
  MultipleHitConditionAffected = false, MuzzleFlashModelKey = muzzle_flash_handgun, NPCSoundBoost = 1.5, Projectilecount = 1,
  PushBackMod = 0.3, RackSound = M9Rack, Ranged = true, RecoilDelay = 12, Reloadtime = 30, RunAnim = Run_Weapon2,
  ShellFallSound = M9CartridgeFall, SoundGain = 1.5, SoundRadius = 100, SoundVolume = 30, SplatBloodOnNoDeath = true,
  SplatNumber = 3, SplatSize = 3, StopPower = 5.0, SubCategory = Firearm, SwingAmountBeforeImpact = 0.0, SwingAnim = Handgun,
  SwingSound = M9Shoot, Swingtime = 0.5, ToHitModifier = 1.5, UnequipSound = M9UnEquip, UseEndurance = false,
  WeaponReloadType = handgun, WeaponSprite = Handgun03, Tags = base:hasmetal;base:firearm, }
```
— V/.../items/weapon.txt (`dossier du jeu : Project Zomboid.app/Contents/Java/media/scripts/generated/items/weapon.txt`)
- Vanilla 42.21 has 22 firearms (`IsAimedFirearm = true`): AssaultRifle, AssaultRifle2, DoubleBarrelShotgun(+Sawnoff), HuntingRifle, Pistol, Pistol2, Pistol3, Revolver(+_Long, _Short), Shotgun(+Sawnoff), VarmintRifle, Revolver_CapGun, Rifle_CapGun, JS14_Rifle, JS3T_Shotgun, L92_Carbine, L94_Rifle, MSR7T_Rifle, TrapperCarbine. Keys used by only some guns: MagazineType (7), HaveChamber (7), RackAfterShoot (11), PiercingBullets (13), FireMode (14), RangeFalloff/ProjectileSpread/ProjectileWeightCenter/AngleFalloff (5, shotguns), ManuallyRemoveSpentRounds (4), InsertAllBulletsReload (2), FireModePossibilities (2), CyclicRateMultiplier (2), `needtobeclosedoncereload` (2). — V/.../items/weapon.txt (`dossier du jeu : Project Zomboid.app/Contents/Java/media/scripts/generated/items/weapon.txt`)
- `WeaponReloadType` values in vanilla: `handgun` (3), `revolver` (4), `shotgun` (3), `boltaction` (4), `boltactionnomag` (4), `leveraction` (2), `doublebarrelshotgun` (1), `doublebarrelshotgunsawn` (1). The magazine-fed M16 (`AssaultRifle`) uses `boltaction`. The internal-magazine HuntingRifle uses `boltactionnomag` with `MaxAmmo = 4, RackAfterShoot = true`. — V/.../items/weapon.txt (`dossier du jeu : Project Zomboid.app/Contents/Java/media/scripts/generated/items/weapon.txt`)
- Revolver pattern: `HaveChamber = false, ManuallyRemoveSpentRounds = true, MaxAmmo = 6, WeaponReloadType = revolver`, no MagazineType. Pump shotgun pattern: `MaxAmmo = 5, Projectilecount = 9, ProjectileSpread = 1.0, ProjectileWeightCenter = 1.0, RackAfterShoot = true, WeaponReloadType = shotgun`. Auto rifle pattern: `FireMode = Auto, FireModePossibilities = Auto/Single, CyclicRateMultiplier = 1.0, PiercingBullets = true, MaxHitcount = 2, MagazineType = Base.556Clip, MaxAmmo = 30, TwoHandWeapon = true, RequiresEquippedBothHands = true`. — V/.../items/weapon.txt (`dossier du jeu : Project Zomboid.app/Contents/Java/media/scripts/generated/items/weapon.txt`)
- Docs on key semantics:
  - **AmmoType** "indicates what ammo is consumed when shooting" and must reference a registry entry, e.g. `base:bullets_9mm`.
  - Without **MagazineType** the gun loads rounds individually.
  - **MaxAmmo** is the capacity of the magazine or the gun.
  - **HaveChamber** (default True) is one extra round beyond the magazine.
  - **FireMode** accepts `Single`/`Auto`; other values are treated as Single.
  - **FireModePossibilities** is `/`-separated.
  - **Projectilecount** is only used with `RangeFalloff`.
  - Keep **MaxHitcount** 1 for a normal rifle, 2 with PiercingBullets.
  - **AimingTime** formula: `aimingDelay = AimingTime × (Dextrous ? 0.8 : AllThumbs ? 1.2 : 1.0) × (in vehicle ? 1.5 : 1.0)`.
  - **IsAimedFirearm** "enables the full firearm subsystem" and is separate from `Ranged`, which only drives animation conditions.
  - Listed as "useless": `ClipSize`, `AimingMod`, `IdleAnim`, `ImpactSound`, `AlwaysWelcomeGift`. `KnockdownMod` and `MultipleHitConditionAffected` are deprecated.

  — [PZ-API-Docs item](https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html)
- `MuzzleFlashModelKey` values in vanilla: `muzzle_flash_handgun`, `_handgun02`, `_handgun03`, `_assault_rifle`, `_assault_rifle02`, `_hunting_rifle`, `_varmint_rifle`, `_revolver`, `_revolver_long`, `_revolver_short`, `_shotgun`, `_shotgun_sawed_off`, `_shotgun_double_barrel`, `_shotgun_double_barrel_sawed_off`, `_revolver_cap_gun`, `_rifle_cap_gun`. — V/.../items/weapon.txt (`dossier du jeu : Project Zomboid.app/Contents/Java/media/scripts/generated/items/weapon.txt`)
- `ModelWeaponPart` lines are four space-separated tokens, e.g. `ModelWeaponPart = x4Scope x4Scope scope scope` and `ModelWeaponPart = TritiumSights IronSight scope2 scope2`. The gun model (`model Handgun03`) defines matching `attachment scope / laser / gunlight / reddot / muzzle` nodes. Weapon parts declare which guns accept them via `MountOn = Base.HuntingRifle;...` and `PartType = Scope`. — V/.../weapon.txt (`dossier du jeu : Project Zomboid.app/Contents/Java/media/scripts/generated/items/weapon.txt`), V/.../models_weapons.txt (`dossier du jeu : Project Zomboid.app/Contents/Java/media/scripts/generated/models_weapons.txt`), V/.../weaponpart.txt (`dossier du jeu : Project Zomboid.app/Contents/Java/media/scripts/generated/items/weaponpart.txt`)

**Ammo registry and custom ammo**
- Vanilla AmmoType ids: `base:bullets_3030, bullets_308, bullets_357, bullets_38, bullets_44, bullets_45, bullets_556, bullets_9mm, cap_gun_cap, shotgun_shells`. The class has `register(String, String)` and `register(String, ItemKey)`, plus `itemKey` and `translationName` fields and `getByItemKey`. — JAR: zombie/scripting/objects/AmmoType.class (`dossier du jeu : Project Zomboid.app/Contents/Java/projectzomboid.jar`)
- Custom ammo, as in a live mod. In `media/registries.lua`: `AmmoType.register("fletcher:arrow_wood", "Fletcher.WoodenArrow")`. The file's own header says "identifiers registered before scripts load (Build 42.13+). Must live at media/registries.lua with exactly this name." — Fletcher registries.lua (`Workshop : 108600/3813857786/mods/Fletcher/42/media/registries.lua`)
- Gun side: `item SimpleBow { ItemType = base:weapon, AmmoType = fletcher:arrow_wood, MaxAmmo = 1, FireMode = Single, WeaponReloadType = boltactionnomag, RackAfterShoot = false, Ranged = true, IsAimedFirearm = true, SubCategory = Firearm, ... }`. Round side: `item WoodenArrow { DisplayCategory = Ammo, ItemType = base:normal, Weight = 0.04, Icon = FletcherArrow, ... }`. — Fletcher_Items.txt (`Workshop : 108600/3813857786/mods/Fletcher/42/media/scripts/Fletcher/Fletcher_Items.txt`)
- ModRegistries runs `<mod version dir>/media/registries.lua` and also the mod's common dir, using `LuaManager.RunLua`. — JAR: zombie/scripting/objects/ModRegistries.class (`dossier du jeu : Project Zomboid.app/Contents/Java/projectzomboid.jar`)

**Magazines, boxes, cartons**
- Magazine: `item 9mmClip { DisplayCategory = Ammo, ItemType = base:normal, Weight = 0.2, Icon = BerettaClip, AmmoType = base:bullets_9mm, CanStack = false, GunType = Base.Pistol, MaxAmmo = 15, StaticModel = GunMagazine, WorldStaticModel = Gun_Pistol_Magazine, Tags = base:hasmetal;base:pistolmagazine, }`. — V/.../items/normal.txt (`dossier du jeu : Project Zomboid.app/Contents/Java/media/scripts/generated/items/normal.txt`)
- Box: `item Bullets9mmBox { DisplayCategory = Ammo, ItemType = base:normal, Weight = 0.8, Icon = HandgunAmmoBox, MetalValue = 30.0, PlaceMultipleSound = BoxOfRoundsPlaceAll, PlaceOneSound = BoxOfRoundsPlaceOne, StaticModel = HandGunAmmoBox, WorldStaticModel = HandGunAmmoBox, DoubleClickRecipe = OpenBoxOfBullets50, }`. Carton: `Bullets9mmCarton { Weight = 8.0, Icon = Parcel_Medium_Ammo, Tags = base:hasmetal;base:ignorezombiedensity, DoubleClickRecipe = OpenCarton12, ... }`. — V/.../items/normal.txt (`dossier du jeu : Project Zomboid.app/Contents/Java/media/scripts/generated/items/normal.txt`)
- Opening and packing boxes is ordinary craftRecipes with itemMappers in `recipes_ammunition.txt`. For example, `OpenBoxOfBullets50` takes `item 1 [Base.Bullets9mmBox;...] mappers[ammoTypes] flags[Prop2;AllowFavorite;InheritFavorite]` and outputs `item 50 mapper:ammoTypes`. `place_ammo_in_box` uses per-item count overrides inside the list: `item 20 [Base.Bullets44;...;25:Base.ShotgunShells;...;50:Base.Bullets9mm;...] mappers[ammoType] flags[AllowFavorite;InheritFavorite;IsExclusive]`. — V/scripts/generated/recipes/recipes_ammunition.txt (`dossier du jeu : Project Zomboid.app/Contents/Java/media/scripts/generated/recipes/recipes_ammunition.txt`)
- Loot code for guns reads `getMagazineType`, `getAmmoBox`, `getMaxAmmo`, `setCurrentAmmoCount`, `randomizeFirearmAsLoot`, `AMMO_MIN/AMMO_MAX`, `clipCount`, `boxCount`, and `FIREARM_LOOT`. — JAR: zombie/inventory/ItemPickerJava.class (`dossier du jeu : Project Zomboid.app/Contents/Java/projectzomboid.jar`)

**B42 ballistics and firearm system changes**
- New sandbox options:
  - `FirearmUseDamageChance`: "Replaces Chance-To-Hit mechanics with Chance-To-Damage calculations. This mode prioritizes player aiming". Options are Disabled / Zombies only / All types of target.
  - `FirearmNoiseMultiplier`
  - `FirearmMoodleMultiplier`
  - `FirearmJamMultiplier` (0 disables jamming)
  - `FirearmWeatherMultiplier` (wind, rain, fog)
  - `FirearmHeadGearEffect` (welding masks affect hit chance)

  — V/lua/shared/Translate/EN/Sandbox.json (`dossier du jeu : Project Zomboid.app/Contents/Java/media/lua/shared/Translate/EN/Sandbox.json`)
- 42.13 changelog, as quoted in a search-result excerpt: "targeting with firearms will now prioritize the head first, followed by the spine, pelvis, and then other limbs". — [projectzomboid.com 42.13 post](https://projectzomboid.com/blog/news/2025/12/unstable-42-mp-released/). The page returns 403 to automated fetch, so this is unverified beyond the snippet.
- Community write-ups say B42 moved from "chance to hit" to "chance to damage", where missed shots can still stagger, and that setting the sandbox option to Disabled restores the older behaviour. — [BisectHosting help article](https://help.bisecthosting.com/hc/de/articles/49740402363035-How-to-Restore-Build-41-Firearm-Damage-Mechanics-in-Build-42-on-a-Project-Zomboid-Server). Shotgun pellet damage was described as an "all-or-nothing" known issue. — [pzfans.com](https://pzfans.com/shotguns_feel_nerfed_in_b42_here_s_why_your_aim_isn_t_the_problem/)
- 42.15 added new vanilla firearms "balanced to fit in with the existing set of guns (and their refreshed visuals)". — [projectzomboid.com 42.15 post](https://projectzomboid.com/blog/news/2026/03/some-new-things/) (search snippet only).

### Inferences
- Recipe for a custom gun with custom ammo (for example a "RetroRayGun"):
  1. `media/registries.lua`: `AmmoType.register("retroraygun:energy_cell", "RetroRayGun.EnergyCell")`.
  2. An ammo item with `ItemType = base:normal, DisplayCategory = Ammo, Tags = base:ammo`.
  3. Optionally a magazine item with `AmmoType = retroraygun:energy_cell, MaxAmmo = N, GunType = RetroRayGun.RayPistol, CanStack = false`.
  4. The gun with `AmmoType = retroraygun:energy_cell, MagazineType = RetroRayGun.CellPack, AmmoBox = RetroRayGun.EnergyCellBox, IsAimedFirearm = true, Ranged = true, SubCategory = Firearm, WeaponReloadType = handgun, WeaponSprite = RetroRayGun.RayPistolModel, MuzzleFlashModelKey = muzzle_flash_handgun`.
  5. Its own open/pack recipes. Vanilla's `itemMapper` blocks are closed lists inside Base recipes.
- `AmmoBox` matters for loot (`randomizeFirearmAsLoot` reads it), not just as documentation. Set it, or guns may spawn without matching boxes. This is inferred from the jar strings.
- Vanilla scopes and lights won't fit a modded gun unless their `MountOn` includes it. You'd have to define your own parts or patch MountOn at runtime (untested).
- Animation is chosen by `WeaponReloadType` + `SwingAnim` (Handgun/Rifle). A modded gun reuses the vanilla animations by picking these values; custom animations need AnimSets, as Fletcher ships.

### Gaps
- No official 42.13/42.15 modder changelog could be fetched (projectzomboid.com returns 403). Exact version boundaries for `AmmoType` becoming a registry id are inferred from the Fletcher header ("Build 42.13+") and mod folder diffs.
- Semantics of `ManuallyRemoveSpentRounds`, `RackAfterShoot`, `InsertAllBulletsReload`, `needtobeclosedoncereload`, `CyclicRateMultiplier`, `RangeFalloff`/`AngleFalloff` are not documented ("No description provided"). Meanings are inferred from vanilla usage only.
- How `AmmoType.translationName` is set or translated for a modded ammo type wasn't found. No vanilla translation key contains `bullets_9mm`.
- I don't know if `MuzzleFlashModelKey` can take a custom mod-defined flash model.

## Q3. craftRecipe syntax in B42 (timedAction, time, Tags, category, skills, learning, inputs/outputs, flags, callbacks, benches) and B41 `recipe` status

### Takeaway
All 965 vanilla recipe blocks in 42.21 are `craftRecipe`; there are zero B41-style `recipe` blocks. A recipe is `craftRecipe Id { timedAction = X, time = N, Tags = InHandCraft|AnySurfaceCraft|<BenchTag>, category = C, SkillRequired/xpAward/NeedToBeLearn/AutoLearnAll/AutoLearnAny, inputs { item N [A;B] | tags[ns:tag] mode:keep|destroy flags[...] | -fluid V [Fluid] }, outputs { item N Module.Item | mapper:x } }`. Recipes are learned through `LearnedRecipes` on literature, auto-learn thresholds, MetaRecipe, or research. Benches are `entity` blocks whose `component CraftBench { Recipes = TagName }` matches a recipe's `Tags`.

### Cited Findings
**Canonical vanilla examples**
```
craftRecipe MakeBoneClub {
    time = 200, Tags = AnySurfaceCraft, category = Weaponry,
    xpAward = Maintenance:10, SkillRequired = Maintenance:1, NeedToBeLearn = true,
    timedAction = CraftWeapon1H, AutoLearnAll = Maintenance:3;SmallBlunt:1,
    inputs {
        item 1 [Base.AnimalBone;Base.LargeAnimalBone] mappers[ClubMapper] flags[Prop2;InheritCondition],
        item 2 [Base.LeatherStrips],
    }
    outputs { item 1 mapper:ClubMapper, }
    itemMapper ClubMapper { Base.BoneClub = Base.AnimalBone, Base.LargeBoneClub = Base.LargeAnimalBone, default = Base.LargeBoneClub, }
}
craftRecipe MakeBoneHatchet { ... inputs {
    item 1 tags[base:sharpknife;base:meatcleaver] mode:keep flags[IsNotDull;MayDegradeLight],
    item 1 [Base.HatchetHead_Bone] flags[Prop1;IsHeadPart],
    item 1 [Base.TreeBranch2] flags[Prop2;InheritCondition], item 2 [Base.LeatherStrips], }
  outputs { item 1 Base.Hatchet_Bone, } }
```
— V/scripts/generated/recipes/recipes_bone.txt (`dossier du jeu : Project Zomboid.app/Contents/Java/media/scripts/generated/recipes/recipes_bone.txt`)
- Fluid input and wildcard: `RefillLighterWithGasoline { timedAction = Making, time = 30, OnCreate = RecipeCodeOnCreate.refillLighterGasoline, Tags = AnySurfaceCraft, inputs { item 1 tags[base:refillablelighter] mode:keep flags[NotFull;ItemCount], item 1 tags[base:funnel] mode:keep, item 1 [*], -fluid 0.01 [Petrol], } outputs { } }`. Other fluid forms: `-fluid 0.3 categories[Water] mode:mixture,` and `-fluid 1.0 [CowMilk],`. — V/.../recipes/recipes.txt (`dossier du jeu : Project Zomboid.app/Contents/Java/media/scripts/generated/recipes/recipes.txt`), recipes_baking.txt (`dossier du jeu : Project Zomboid.app/Contents/Java/media/scripts/generated/recipes/recipes_baking.txt`)
- OnTest example: `craftRecipe BreakGlass { timedAction = SmashBottle, time = 15, OnTest = RecipeCodeOnTest.breakGlass, Tags = InHandCraft;CanBeDoneInDark, inputs { item 1 tags[base:glass] flags[ItemCount], } outputs { item 1 Base.BrokenGlass, } }`. — V/.../recipes/recipes.txt (`dossier du jeu : Project Zomboid.app/Contents/Java/media/scripts/generated/recipes/recipes.txt`)
- Output flag example: `outputs { item 1 Base.GunPowder flags[HasOneUse], }` in `GatherGunpowder` (`category = Packing`, input `item 1 tags[base:ammo] mode:destroy`). — recipes_ammunition.txt (`dossier du jeu : Project Zomboid.app/Contents/Java/media/scripts/generated/recipes/recipes_ammunition.txt`)

**Key frequency in vanilla `scripts/generated/recipes`** (623 recipes)
- Keys: time 623, Tags 623, timedAction 620, category 599, xpAward 395, SkillRequired 297, NeedToBeLearn 260, OnCreate 127, AutoLearnAny 126, AllowBatchCraft 112, MetaRecipe 57, AutoLearnAll 53, Tooltip 38, OnTest 20, recipeGroup 9, Icon 4, ResearchSkillLevel 2, ResearchAny 1.
- Modes: `mode:keep` 820, `mode:destroy` 144, `mode:mixture` 16 (fluids).
- Categories: Tailoring 183, Cooking 86, Miscellaneous 50, Carving 47, Weaponry 42, Packing 32, Electrical 29, Carpentry 28, Metalworking 18, Assembly 16, Repair 14, Farming 13, Knapping 11, Medical 8, Glassmaking 8, Fishing 6, Pottery 5, Masonry 3.
- Most common timedActions: Making 128, SewingCloth 123, SharpenStakeWood 39, MixingBowl 36, CraftWeapon2H 24, CraftWeapon1H 24, MakingElectrical 19, CraftArmourPiece 19.

— V/scripts/generated/recipes (`dossier du jeu : Project Zomboid.app/Contents/Java/media/scripts/generated/recipes/`)
- `timedAction` names `timedAction` blocks defined in `timedactions.txt` (119 of them), e.g. `timedAction Making { metabolics = SedentaryActivity, actionAnim = Making, prop2 = Base.CraftingMetalPart, }`. — V/scripts/generated/timedactions.txt (`dossier du jeu : Project Zomboid.app/Contents/Java/media/scripts/generated/timedactions.txt`)

**Complete enums (from the jar)**
- **InputFlag**: HandcraftOnly, AutomationOnly, IsFull, NotFull, ItemIsUses, ItemIsFluid, ItemIsEnergy, IsEmpty, NotEmpty, Prop1, Prop2, ToolLeft, ToolRight, IsDamaged, IsUndamaged, IsWholeFoodItem, IsEmptyContainer, IsUncookedFoodItem, IsCookedFoodItem, IsNotDull, IsHeadPart, IsSharpenable, DontPutBack, InheritColor, InheritCondition, InheritEquipped, InheritSharpness, InheritHeadCondition, MayDegrade, MayDegradeLight, MayDegradeVeryLight, MayDegradeHeavy, SharpnessCheck, InheritUses, InheritUsesAndEmpty, InheritFood, InheritFoodAge, InheritCooked, InheritModelVariation, InheritWeight, InheritName, InheritFreezingTime, DontInheritCondition, AllowFrozenItem, AllowRottenItem, NoBrokenItems, AllowDestroyedItem, IsWorn, IsNotWorn, InheritAmmunition, CopyClothing, AllowFavorite, InheritFavorite, FakeOutput, DontReplace, CanBeDoneFromFloor, ItemCount, IsExclusive, RecordInput, DontRecordInput, ResearchInput, IsBlunt, HasOneUse, HasNoUses, IsSealed, IsNotSealed, Unseal, EquipSecondary, SetActivated.
- **OutputFlag**: HandcraftOnly, AutomationOnly, IsEmpty, ForceEmpty, AlwaysFill, RespectCapacity, IsBlunt, HasOneUse, HasNoUses, DontInheritCondition, EquipSecondary, SetActivated.
- **CraftMode**: Handcraft, Automation.

— JAR: zombie/entity/components/crafting/InputFlag.class, OutputFlag.class, CraftMode.class (`dossier du jeu : Project Zomboid.app/Contents/Java/projectzomboid.jar`)
- Flag usage counts in vanilla: MayDegradeLight 514, Prop2 244, IsNotDull 210, Prop1 177, ItemCount 122, InheritCondition 77, SharpnessCheck 67, MayDegradeVeryLight 62, AllowFavorite 61, InheritFavorite 54, InheritFoodAge 46, MayDegrade 32, IsEmpty 32, AllowDestroyedItem 31, NoBrokenItems 29, InheritColor 29, IsHeadPart 26, DontReplace 25, IsExclusive 19. — V/scripts/generated/recipes (`dossier du jeu : Project Zomboid.app/Contents/Java/media/scripts/generated/recipes/`)
- **CraftRecipeTag** (valid `Tags` values, bench tags included): AnySurfaceCraft, InHandCraft, CanBeDoneInDark, CanBeDoneWhileWalking, CanBeDoneFromFloor, RightClickOnly, CannotBeResearched, CanAlwaysBeResearched, RemoveResultItems, EntityRecipe, AutoRotate. Station tags: PotteryBench, PotteryWheel, ChoppingBlock, ChurnBucket, CoffeeMachine, DomeKiln, KilnLarge, KilnSmall, PrimitiveForge, Forge, AdvancedForge, PrimitiveFurnace, Furnace, AdvancedFurnace, Grindstone, HandPress, Heckling, KeyDuplicator, MetalBandsaw, StandingDrillPress, SpinningWheel, Toaster, TanLeather, DryLeatherSmall/Medium/Large, DryingRackGrain, DryingRackHerb, RemoveFlesh, RemoveFur, Rippling, Scutching, Weaving, WoodCharcoal, BurnWood, FuelCharcoal. Category-style tags: Carpentry, Cooking, Electrical, Engineer, Farming, Fishing, Furniture, Glassmaking, Health, Masonry, Outdoors, Packing, Pottery, Survival, Survivalist, Trapper, Welding. — JAR: zombie/scripting/objects/CraftRecipeTag.class (`dossier du jeu : Project Zomboid.app/Contents/Java/projectzomboid.jar`)

**Parameter semantics (docs)**
- `Tags` is required, and "at least one crafting bench tag, such as AnySurfaceCraft, is necessary".
- `time` defaults to 50, unit unspecified.
- `AllowBatchCraft` defaults to true.
- `category` is a translation key: `IGUI_CraftingCategories_<category>` in IG_UI.json.
- `Tooltip` is a key in Tooltip.json.
- `AutoLearnAll` means the recipe is learned when all listed `skill:level` pairs are reached; `AutoLearnAny` when any one is.
- `MetaRecipe`: "If the meta recipe is known, this recipe becomes known" (not the reverse).
- `ResearchSkillLevel` defaults to -1; the Inventive trait lowers it by 2.
- Callbacks: `OnCreate(craftRecipeData, character)`, `OnTest(item, character) → boolean`, `OnFailed`, `OnUpdate` (every tick), `OnAddToMenu` (return true or false). They must be global Lua functions or members of a global table.
- `CanWalk` defaults to false.

— [PZ-API-Docs craftRecipe](https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/craftrecipe.html)
- Mod OnCreate in practice: `OnCreate = Fletcher.OnCreate.markWood,` in the script, and in Lua `function F.OnCreate.markWood(data, character) ... data:getAllConsumedItems() ... data:getAllCreatedItems() ... it:getModData() ... if isServer() and syncItemModData then pcall(syncItemModData, character, it) end end` (placed in `media/lua/shared`). — Fletcher Seasoning.lua (`Workshop : 108600/3813857786/mods/Fletcher/42/media/lua/shared/Fletcher/Seasoning.lua`), Fletcher_Recipes.txt (`Workshop : 108600/3813857786/mods/Fletcher/42/media/scripts/Fletcher/Fletcher_Recipes.txt`)
- Vanilla `RecipeCodeOnCreate`, `RecipeCodeOnTest`, `ItemCodeOnCreate` and `ItemCodeOnTest` are now **Java classes** (`zombie/scripting/logic/*.class`). The only Lua in `lua/server/CraftRecipeCode/` is `CraftRecipe_BuildMenu.lua`. — JAR listing (`dossier du jeu : Project Zomboid.app/Contents/Java/projectzomboid.jar`), V/lua/server/CraftRecipeCode (`dossier du jeu : Project Zomboid.app/Contents/Java/media/lua/server/CraftRecipeCode/`)

**Learning recipes**
- Magazines: `item SmithingMag1 { DisplayCategory = RecipeResource, ItemType = base:literature, ..., LearnedRecipes = Forge_Tongs;Forge_Heading_Tool;...;Forge_Wrench, StaticModel = Magazine, WorldStaticModel = MagazineGround, Tags = base:magazine, OnCreate = ItemCodeOnCreate.onCreateRecipeMagazine, }`. `LearnedRecipes` can also name a MetaRecipe id: `LearnedRecipes = base:kitchentools;Forge_Cooking_Pot;...` (SmithingMag2). — V/.../items/literature.txt (`dossier du jeu : Project Zomboid.app/Contents/Java/media/scripts/generated/items/literature.txt`)
- `MetaRecipe = base:assembleadvancedframepack` is used with `NeedToBeLearn = true, AutoLearnAll = Tailoring:1;Woodwork:7` (MakeAdvancedFramepackFrame). — recipes_carpentry.txt (`dossier du jeu : Project Zomboid.app/Contents/Java/media/scripts/generated/recipes/recipes_carpentry.txt`). `meta_recipe` is a registry. — JAR: Registries.class (`dossier du jeu : Project Zomboid.app/Contents/Java/projectzomboid.jar`)
- Research: items carry `Researchablerecipes = CraftMakeshiftRadio;CraftMakeshiftWalkieTalkie`, and the recipe Tags `CannotBeResearched` / `CanAlwaysBeResearched` control it. — V/.../items (`dossier du jeu : Project Zomboid.app/Contents/Java/media/scripts/generated/items/`)
- `TeachedRecipes` (B41/42.0) became `LearnedRecipes` (42.13+), and recipe ids are referenced unqualified (`91rangeMakeHood`, not `91range.MakeHood`). — 91range 42.0 vs 42.13 folders (`Workshop : 108600/2409333430/mods/91range/`)

**Workbenches (entities)**
- Vanilla bench recipes sit next to their entities, e.g. `entities/pottery/cratRecipes/craftrecipe_potterywheel.txt`: `craftRecipe MakeCeramicCrucible { timedAction = Craft_PotteryWheel, time = 120, Tags = PotteryWheel, SkillRequired = Pottery:1, xpAward = Pottery:25, category = Pottery, inputs { item 2 [Base.Clay], item 1 [Base.Sandbag], } outputs { item 1 Base.CeramicCrucibleUnfired, } }`. Vanilla bench entities declare `component CraftBench { Recipes = PotteryWheel, }`; others use `Recipes = AnySurfaceCraft;ChoppingBlock` or `PrimitiveForge;Forge;AdvancedForge`. — V/scripts/generated/entities (`dossier du jeu : Project Zomboid.app/Contents/Java/media/scripts/generated/entities/`)
- Mod bench: `entity Fletching_Bench { component UiConfig { xuiSkin = default, entityStyle = ES_Fletching_Bench, uiEnabled = true, } component CraftBench { Recipes = FletchingBench, } component SpriteConfig { face S { layer { row = fletcher_01_0 fletcher_01_1, } } face E {...} } component CraftRecipe { timedAction = BuildLowHammer, time = 400, SkillRequired = Woodwork:4;Archery:6, xpAward = ..., category = Archery, Tooltip = Tooltip_Fletcher_BenchDesc, inputs { item 1 tags[base:hammer] mode:keep flags[Prop1;MayDegradeVeryLight], item 6 [Base.Plank], ... } } }`. That needs a custom tile sheet plus an xui entity style (`scripts/xui/x_entity_fletching_bench.txt`). The mod's notes say: "A sprite can belong to ONE entity only: a duplicate stops the world loading." — Fletcher_Bench.txt (`Workshop : 108600/3813857786/mods/Fletcher/42/media/scripts/Fletcher/Fletcher_Bench.txt`)

**B41 `recipe` blocks**
- The 42.21 parser still lists `recipe` and `uniquerecipe` script types. — JAR: ScriptType.class (`dossier du jeu : Project Zomboid.app/Contents/Java/projectzomboid.jar`). But vanilla scripts hold 0 `recipe` blocks against 965 `craftRecipe` blocks. — V/scripts (`dossier du jeu : Project Zomboid.app/Contents/Java/media/scripts/`)
- Mod authors report that "B42 requires the new version and isn't backwards compatible", with load errors from the craft recipe loader and strict input-flag validation (e.g. "Duplicate Prop2 in recipe CrushStone"). — [Steam Workshop discussions (search summary)](https://steamcommunity.com/workshop/filedetails/discussion/3391325510/592888305856614524)

### Inferences
- An input with no `mode:` is consumed. Many vanilla consumables, e.g. `item 2 [Base.LeatherStrips],`, have no mode, and `mode:destroy` appears only 144 times against 820 `mode:keep`.
- Meanings of common flags, inferred from names and vanilla usage, not from docs:
  - `Prop1`/`Prop2`: which item shows in the left or right hand during the animation.
  - `MayDegrade*`: a kept tool loses condition (Heavy > normal > Light > VeryLight).
  - `IsNotDull`: a bladed tool must not be dull (B42 sharpness).
  - `ItemCount`: count items, not uses or fluid amount.
  - `InheritCondition`/`InheritColor`/`InheritFavorite`: copy that attribute from input to output.
  - `IsExclusive`: all N units must be the same item from the list.
  - `AllowFavorite`: lets favourited items be used.
  - `NoBrokenItems` / `AllowDestroyedItem`: broken-item filters.
  - `HasOneUse` (output): the drainable is created with one use.
- To check that a mod recipe shows up: open the B42 crafting window (handcraft), filter by your `category`, and check `console.txt` for craft-recipe load errors and "unknown item param" warnings. With `NeedToBeLearn = true`, the recipe is hidden or locked until learned.
- For a firearm-themed mod, a sensible split is: hand recipes (`Tags = InHandCraft`) for opening and packing ammo boxes, `AnySurfaceCraft` for assembling parts, and an optional custom bench only if there's a tile sprite to go with it.

### Gaps
- No authoritative description of each InputFlag/OutputFlag was found. The enum names come from the jar; meanings are inferred.
- No official doc of the in-game recipe-verification workflow (debug tools for "learn all recipes") was found.
- Whether old `recipe` blocks still load at all in 42.21 (the parser type exists) or are ignored by the UI couldn't be tested without running the game.

## Q4. Translations in B42 (JSON under media/lua/shared/Translate/<LANG>/)

### Takeaway
From **42.15**, translations are **UTF-8 JSON** files: `media/lua/shared/Translate/<LANG>/<File>.json`, each a flat `{ "key": "text" }` object, with one folder per language code and a `language.json` per language. Item names use the full type (`"MyMod.Item": "Name"`). Recipe names use the bare craftRecipe id. Other files use prefixed keys (`Tooltip_`, `IGUI_`, `Sandbox_`, `ContextMenu_`...). The B41/42.13 `ItemName_EN.txt` Lua-table format is legacy.

### Cited Findings
- 42.21 vanilla EN/FR folders hold: Attributes, BodyParts, Challenge, ContextMenu, Credits, Credits_Translator, DynamicRadio, Entity, EvolvedRecipeName, Farming, Fluids, GameSound, IG_UI, ItemName, MakeUp, MapLabel, Moodles, Moveables, MultiStageBuild, Print_Media, Print_Text, RadioData, RecipeGroups, Recipes, Recorded_Media, Sandbox, Stash, SurvivalGuide, SurvivorNames, Tooltip, UI, one file per town (e.g. `Muldraugh, KY.json`), `glossary.tbx`, and `language.json`. — V/lua/shared/Translate/EN (`dossier du jeu : Project Zomboid.app/Contents/Java/media/lua/shared/Translate/EN/`)
- Exact vanilla key formats:
  - ItemName: `"Base.3030Box": "Box of .30-30 Rounds"`
  - Recipes: `"AddACigarette": "Add Cigarette to Pack"`
  - Tooltip: `"Tooltip_food_Bowl": "Bowl of %1"`
  - IG_UI: `"IGUI_invpanel_Type": "Item"`
  - Sandbox: `"Sandbox_SavedPresets": "Saved Presets:"`
  - ContextMenu: `"ContextMenu_Destroy": "Destroy"`
  - EvolvedRecipeName: `"Base.CannedBologneseOpen": "Bolognese"`
  - RecipeGroups: `"RecipeGroup_OpenBox": "Open Box"`
  - Fluids: `"Fluid_Transfer_Fluids": "Transfer Liquid"`
  - Entity: `"EC_Entity_DisplayName_Default": ...`
  - Moveables: `"50s_Barstool": "Old Red Metal Stool"`

  — V/lua/shared/Translate/EN/*.json (`dossier du jeu : Project Zomboid.app/Contents/Java/media/lua/shared/Translate/EN/`)
- Key patterns and lookup functions: ItemName `^[A-Za-z0-9_]+\.[A-Za-z0-9_]+$` ("the key needs to be the full type of the item"); Recipes "the key needs to be the ID of the craftRecipe block"; Sandbox `^Sandbox_...(_option[0-9]+|_tooltip)?$`; Tooltip `^Tooltip_...`; IG_UI `^IGUI_...`; ContextMenu `^ContextMenu_...`; RecipeGroups `^RecipeGroup_...`; Fluids `^Fluid_...`; Entity `^EC_...`. A `Mod` file can translate `mod.info` keys "name" and "description". `language.json` defines a new language. — [PZ-API-Docs translation files](https://pz-wiki-modding.github.io/PZ-API-Docs/translations/translation_files.html)
- The Translator loads `%s/media/lua/shared/Translate/%s/%s.json`. It iterates mods (`getModIDs`, `getVersionDir`, `getCommonDir`, `readModTranslation`) and has `defaultLanguage`/`getTextMediaEN`. It enforces `fullType must contain "." i.e. module.type`, reads `language.json` values `version`, `language_name`, `azerty` and `base`, and logs `JSON Error in: %s`. — JAR: zombie/core/Translator.class (`dossier du jeu : Project Zomboid.app/Contents/Java/projectzomboid.jar`)
- `language.json` examples: EN `{"version": "1", "language_name": "English"}`, FR `{"version": "1", "language_name": "Français", "azerty": "true"}`. — V/.../Translate/FR/language.json (`dossier du jeu : Project Zomboid.app/Contents/Java/media/lua/shared/Translate/FR/language.json`)
- Encoding: the vanilla FR ItemName.json is UTF-8 (`Boîte` encoded as `c3 ae`). For comparison, an old-format mod `Sandbox_FR.txt` is ISO-8859 with CRLF. — V/.../Translate/FR/ItemName.json (`dossier du jeu : Project Zomboid.app/Contents/Java/media/lua/shared/Translate/FR/ItemName.json`), W/3253385114 DeLorean Sandbox_FR.txt (`Workshop : 108600/3253385114/mods/81deloreanDMC12/media/lua/shared/Translate/FR/Sandbox_FR.txt`)
- Language folder codes in 42.21: AR, CA, CH, CN, CS, DA, DE, EN, ES, ES_CL, ES_MX, FI, FR, HU, ID, IT, JP, KO, NL, NO, PL, PT, PTBR, RO, RU, STREW, TH, TR, UA. — V/lua/shared/Translate (`dossier du jeu : Project Zomboid.app/Contents/Java/media/lua/shared/Translate/`)
- Old format (42.13-era mod folder): `ItemName_EN.txt` containing `ItemName_EN = { ItemName_ProjectArcade.ArcadePacMan = "Pac-Man Arcade", ... }`. — W/3645980077/.../42.13/.../ItemName_EN.txt (`Workshop : 108600/3645980077/mods/ProjectArcade/42.13/media/lua/shared/Translate/EN/ItemName_EN.txt`). The same kind of mod's 42.15+ folders use JSON (LegendaryTacticalWeapons 42.15: `ContextMenu.json, IG_UI.json, ItemName.json, Recipes.json, Sandbox.json, UI.json`). — W/3689524052/.../42.15/.../Translate/EN (`Workshop : 108600/3689524052/mods/LegendaryTacticalWeapons/42.15/media/lua/shared/Translate/EN/`)
- "After the build 42.15 update, Project Zomboid changed the translation file format", and some translated mods then fell back to English or broke. — [Moodle Descriptions Expanded – Patch B42.15+ (smods catalogue)](https://catalogue.smods.ru/archives/440641)
- Mod examples: Fletcher EN `ItemName.json` has `"Fletcher.SimpleBow": "Simple Bow"`, `Recipes.json` has `"FL_CarveBowStave": "Carve Bow Stave"`, `Tooltip.json` has `"Tooltip_Fletcher_HipQuiver": "..."`, `IG_UI.json` has `"IGUI_CraftingCategories_Archery": "Archery"`, `Sandbox.json` has `"Sandbox_Fletcher": "Fletcher"`, `"Sandbox_Fletcher_TrueProjectiles": "Arrows Fly"`, `"..._tooltip"`. It ships CN, EN, ES, ES_CL, ES_MX, PTBR and RU folders. — Fletcher Translate/EN (`Workshop : 108600/3813857786/mods/Fletcher/42/media/lua/shared/Translate/EN/`)
- Recipe display names: one mirror notes the craftRecipe block "doesn't support translations (confirmed last 42.15)" inside the block itself. Names come from Recipes.json. — [sirdoggyjvla pz-scripts-data (search snippet)](https://sirdoggyjvla.github.io/pz-scripts-data/blocks/craftrecipe.html)

### Inferences
- Minimal translation set for an item/gun/recipe mod: `Translate/EN/ItemName.json` (`"MyMod.RayPistol": "Ray Pistol"`), `Recipes.json` (`"MyMod_OpenCellBox": "Open Box of Energy Cells"`), `Tooltip.json` (any `Tooltip = Tooltip_MyMod_X` used in scripts), `IG_UI.json` (`IGUI_ItemCat_<NewDisplayCategory>` and `IGUI_CraftingCategories_<NewCategory>` if you invent them), `Sandbox.json` (`Sandbox_<page>`, `Sandbox_<translation>`, `_tooltip`). Then copy the folder to `FR/` and other languages.
- Missing keys in a non-EN language likely fall back to EN (the Translator has `defaultLanguage`/`getTextMediaEN`). Keys missing in EN too show the raw key, inferred from observed B41 behaviour.
- The VFS log line `mod "ZombieBuddy" overrides media/lua/shared/translate/en/ui.json` shows that same-named files get flagged as overrides (~/Zomboid/console.txt (`~/Zomboid/console.txt`)). The Translator also reads each mod's own translate dir separately, so keys are most likely merged, not replaced. To be safe, use unique, mod-prefixed keys.
- Mods that still ship only `*_EN.txt` in their 42.20 folders, such as KI5campers (W/3670064951/.../42.20/.../Translate/EN (`Workshop : 108600/3670064951/mods/KI5campers/42.20/media/lua/shared/Translate/EN/`)), probably show untranslated keys in 42.21. The 42.21 Translator only references the `.json` path pattern.

### Gaps
- No official TIS changelog line for the JSON switch was found. "42.15" rests on a third-party mod page plus mod folder evidence.
- What the `base` key in language.json does (probably inheriting from another language) wasn't confirmed. Vanilla ES_MX, ES_CL and PTBR don't use it.
- Whether 42.21 still reads legacy `.txt` translations at all is unverified at runtime.

## Q5. Loot: ProceduralDistributions, insertion timing, list names, zombie loot, vehicle loot, weights, count, sandbox multipliers

### Takeaway
Loot is plain Lua tables. `ProceduralDistributions.list.<ListName> = { rolls = N, items = { "Item", weight, ... }, junk = { rolls = 1, items = {...} } }`. Room/container tables in `Distributions` point to lists through `procList`. Zombie inventories are `SuburbsDistributions.all.inventorymale/inventoryfemale/Outfit_<Name>`, and vehicles are `VehicleDistributions.<Name>`. Mods append `"Module.Item", weight` pairs, best inside `Events.OnPreDistributionMerge` and after checking that the list exists. Global sandbox loot multipliers are applied per loot category, and the category is derived from the item's type, tags and DisplayCategory.

### Cited Findings
- Structure (vanilla): `ProceduralDistributions.list = { AmbulanceDriverOutfit = { rolls = 3, items = { "Jacket_NavyBlue", 10, "Shirt_FormalWhite", 6, ... "BookFirstAid5", 0.5, ... }, junk = { rolls = 1, items = { "HandTorch", 4, ... } } }, ... }`, with 1352 lists. Vanilla uses bare names (implicitly Base). Mods use `Module.Item`. — V/lua/server/Items/ProceduralDistributions.lua (`dossier du jeu : Project Zomboid.app/Contents/Java/media/lua/server/Items/ProceduralDistributions.lua`)
- Room → container → list: `Distributions = Distributions or {}; local distributionTable = { aesthetic = { counter = { procedural = true, procList = { {name="StoreCounterCleaning", min=0, max=99, forceForTiles="location_shop_accessories_01_0;..."}, {name="SalonShelfHaircare", min=0, max=99, weightChance=100}, } } }, all = { barbecue = { procedural = true, procList = { {name="BBQCharcoalRich", min=0, max=99, forceForZones="Rich"}, ... } } } }`. The file ends with `table.insert(Distributions, 1, distributionTable); SuburbsDistributions = distributionTable;`. — V/lua/server/Items/Distributions.lua (`dossier du jeu : Project Zomboid.app/Contents/Java/media/lua/server/Items/Distributions.lua`)
- Parse keys understood by the Java loot picker: `rolls, fillRand, isShop, procedural, maxMap, stashChance, dontSpawnAmmo, ignoreZombieDensity, cookFood, canBurn, isTrash, isWorn, onlyOne, junk, bags, weightChance`. — JAR: zombie/inventory/ItemPickerJava.class (`dossier du jeu : Project Zomboid.app/Contents/Java/projectzomboid.jar`). The docs list per-list properties `rolls`, `ignoreZombieDensity`, `isShop`, `isWorn`, `dontSpawnAmmo`, `gunStorage`. — [PZ-API-Docs procedural distributions](https://pz-wiki-modding.github.io/PZ-API-Docs/mapping/procedural_distributions.html)
- Merge pipeline (vanilla SuburbsDistributions.lua): `Events.OnPreDistributionMerge.Add(preDistributionMerge)` (empty in vanilla), then `Events.OnDistributionMerge.Add(mergeDistributions)`. That step sets `SuburbsDistributions = Distributions[1]`, runs `MergeDistributionRecursive` for every extra table modders pushed into `Distributions` (appending `items` arrays, adding missing keys), and defines aliases such as `SuburbsDistributions.garage = SuburbsDistributions.mechanic`. Last comes `Events.OnPostDistributionMerge.Add(postDistributionMerge)`. — V/lua/server/Items/SuburbsDistributions.lua (`dossier du jeu : Project Zomboid.app/Contents/Java/media/lua/server/Items/SuburbsDistributions.lua`)
- Safe-insert pattern (Fletcher, 42.20+): `require "Items/ProceduralDistributions"; require "Items/Distributions"`, a table `F.LOOT = { ["Fletcher.CompoundBow"] = { { 2, "GunStoreRifles" }, { 1, "GunStoreGuns" }, { 1, "HuntingLockers" }, ... } }`, and then:
  ```
  function F.insertLoot()
    local pd = ProceduralDistributions and ProceduralDistributions.list
    ... local list = pd[e[2]]; local w = e[1] * mul
    if w <= 0 then ... elseif list and list.items then
        table.insert(list.items, fullType); table.insert(list.items, w)
    else F.log("no loot list '"..e[2].."' ... skipped") end
  end
  Events.OnPreDistributionMerge.Add(F.insertLoot)
  ```
  The header notes "an insert into a missing list vanishes silently". — Fletcher lua/server/Fletcher/Distributions.lua (`Workshop : 108600/3813857786/mods/Fletcher/42/media/lua/server/Fletcher/Distributions.lua`)
- Simpler direct insert at file load (91range 42.20): `require "Items/ProceduralDistributions"; table.insert(ProceduralDistributions.list["BookstoreMisc"].items, "Base.91rangeMagazine"); table.insert(ProceduralDistributions.list["BookstoreMisc"].items, 0.3);`. — W/2409333430/.../42.20/.../91range_itemDistro.lua (`Workshop : 108600/2409333430/mods/91range/42.20/media/lua/server/Items/91range_itemDistro.lua`). Other mods hook `Events.OnPreDistributionMerge` (Functional Appliances 2, Spiffomon42, Video Game Consoles). — W/3042138819 FANewProceduralDistributions.lua (`Workshop : 108600/3042138819/mods/FunctionalAppliances2/42.20/media/lua/server/Items/FANewProceduralDistributions.lua`)
- Zombie loot: `all = { inventoryfemale = {...}, inventorymale = { rolls = 1, items = { "Base.LouisvilleMap1", 0.01, ..., "IDcard_Male", 20, ... } }, ... }`. The comment reads "Outfits found here will spawn these items instead of the ones in 'inventorymale' and 'inventoryfemale'": `Outfit_Police = { rolls = 1, items = { "Badge", 50, "9mmClip", 8, "Bullets9mm", 10, "Bullets9mmBox", 1, ... }, junk = {...} }`. Fletcher appends to `SuburbsDistributions.all.Outfit_Hunter`, `Outfit_Ranger`, and `Outfit_Survivalist..05`. — V/.../Distributions.lua (`dossier du jeu : Project Zomboid.app/Contents/Java/media/lua/server/Items/Distributions.lua`), Fletcher Distributions.lua (`Workshop : 108600/3813857786/mods/Fletcher/42/media/lua/server/Fletcher/Distributions.lua`)
- Vehicle loot: `media/lua/server/Vehicles/VehicleDistributions.lua` defines `VehicleDistributions.GloveBox = { rolls = 1, items = {}, junk = ClutterTables.GloveBoxJunk }`, plus `TrunkStandard`, `TrunkHeavy`, `TrunkSports` and others, then `table.insert(VehicleDistributions, 1, distributionTable)`. — V/lua/server/Vehicles/VehicleDistributions.lua (`dossier du jeu : Project Zomboid.app/Contents/Java/media/lua/server/Vehicles/VehicleDistributions.lua`). Mod pattern: `local distribution = VehicleDistributions[name]; if distribution then table.insert(distribution.items, "damnCraft.TireRepairKit"); table.insert(distribution.items, 10) end`, registered with `Events.OnPostDistributionMerge.Add(...)`. — W/3171167894 damnlib DAMN_gloveboxDistro.lua (`Workshop : 108600/3171167894/mods/damnlib/42.20/media/lua/server/Vehicles/DAMN_gloveboxDistro.lua`)
- Vanilla weight calibration for guns and ammo, as `list (rolls): weight`:
  - Pistol: GunStorePistols (4): 8; GunStoreGuns (4): 4; PawnShopGuns (4): 4; GarageFirearms (4): 4; PoliceStorageGuns (4): 10 and 20; SWATStorageGuns (4): 20; PoliceDesk (2): 1; BedroomSidetable (4): 0.1; BedroomDresser (4): 0.01.
  - AssaultRifle: SWATStorageGuns (4): 8; ArmyStorageElectronics (4): 10/20; FirearmWeapons (2): 1.
  - Bullets9mmBox: GunStoreAmmunition (4): 10/20; PoliceStorageAmmunition (4): 20/50; ArmyStorageAmmunition (4): 10/20.
  - 9mmClip: GunStoreMagsAmmo (4): 20/50.

  — V/.../ProceduralDistributions.lua (`dossier du jeu : Project Zomboid.app/Contents/Java/media/lua/server/Items/ProceduralDistributions.lua`). The vanilla list names a gun mod would target include GunStoreGuns, GunStorePistols, GunStoreRifles, GunStoreAmmunition, GunStoreMagsAmmo, PawnShopGuns, PawnShopGunsSpecial, PoliceStorageGuns, PoliceStorageAmmunition, SWATStorageGuns, ArmyStorageAmmunition, HuntingLockers, Hunter, GarageFirearms, FirearmWeapons(_Mid/_Late). Fletcher uses several of these. — Fletcher Distributions.lua (`Workshop : 108600/3813857786/mods/Fletcher/42/media/lua/server/Fletcher/Distributions.lua`)
- Docs estimate chance as "sums up the weights of the item, divide it by the total weight of the procedural distribution", "not fully accurate", with the rolls multiplier applied after. — [PZ-API-Docs procedural distributions](https://pz-wiki-modding.github.io/PZ-API-Docs/mapping/procedural_distributions.html)
- `count`: ammo items carry `count = 5` (Bullets9mm), and ItemPickerJava references `getCount`. — V/.../normal.txt (`dossier du jeu : Project Zomboid.app/Contents/Java/media/scripts/generated/items/normal.txt`), JAR: ItemPickerJava.class (`dossier du jeu : Project Zomboid.app/Contents/Java/projectzomboid.jar`)
- Sandbox loot categories (B42 "...LootNew"):
  - SurvivalGears, Medical, Food, CannedFood, Weapon (melee), RangedWeapon ("also includes weapon attachments"), Ammo ("loose ammo, boxes and magazines"), Mechanics, Clothing, Container (bags), Key, Media, Memento, Cookware, Material, Farming, Tool, Other, SkillBook, RecipeResource.
  - Also `RollsMultiplier` ("recommended that you DO NOT change this") and `LootItemRemovalList` ("comma-separated list of item types that won't spawn").

  — V/.../Translate/EN/Sandbox.json (`dossier du jeu : Project Zomboid.app/Contents/Java/media/lua/shared/Translate/EN/Sandbox.json`). The Java side has `getLootType`, `getLootModifierFromType`, `getDisplayCategory`, `AMMO_CASE`, `getAmmoType`, `WEAPON`, `isRanged`, `WEAPON_PART`, `FIREARM_LOOT`, `AmmoLootType`, `RangedWeaponLootType`, ..., plus rarity factors (`insaneLootFactor ... abundantLootFactor`) and `getZombieDensityFactor`. — JAR: ItemPickerJava.class (`dossier du jeu : Project Zomboid.app/Contents/Java/projectzomboid.jar`)
- Mod-level sandbox multiplier pattern: `media/sandbox-options.txt` with `VERSION = 1, option Fletcher.TrueProjectiles { page = Fletcher, translation = Fletcher_TrueProjectiles, type = boolean, default = true, }` (or `type = double, min = 0.25, max = 3.0, default = 1.0`), read in Lua as `SandboxVars.Fletcher.BowLoot` and multiplied into weights before insertion. — Fletcher sandbox-options.txt (`Workshop : 108600/3813857786/mods/Fletcher/42/media/sandbox-options.txt`), Fletcher Distributions.lua (`Workshop : 108600/3813857786/mods/Fletcher/42/media/lua/server/Fletcher/Distributions.lua`)

### Inferences
- Recommended pattern: a file in `media/lua/server/Items/` that `require`s the vanilla files, defines `{weight, listName}` pairs, inserts with `table.insert(list.items, "MyMod.Item"); table.insert(list.items, w)` inside `Events.OnPreDistributionMerge.Add(fn)`, and skips (and logs) missing lists. Lists are renamed across 42.x builds, and a missing list errors or does nothing.
- So the global "Ammo" and "Ranged Weapons" sliders apply, give ammo `DisplayCategory = Ammo` and `Tags = base:ammo`, boxes `base:ammocase`, guns `Tags = base:firearm` and `SubCategory = Firearm`, and consider `base:firearmloot`. This mapping is inferred from tag and jar names. It is not documented.
- Weights roughly comparable to vanilla: rare gun 1–4 in gun stores and 8 in a specialty list, boxes 10–20 in ammo lists. Domestic lists should use 0.01–0.1.

### Gaps
- The exact roll formula in 42.21 (whether a weight is a percent chance per roll, as in B41, or normalised as the docs suggest) couldn't be verified without decompiling. The sources disagree.
- The exact semantics of `count` (spawn N per pick) and of `weightChance`/`forceForTiles` were not documented in sources fetched.
- Whether OnPreDistributionMerge or direct load-time insert is officially preferred has no TIS statement. Both appear in working 42.20 mods.

## Q6. Sounds: script blocks, formats, file placement, item references, FMOD banks

### Takeaway
Sounds are `sound Name { category = X, ... clip { file = media/sound/foo.ogg | event = FMOD/Path, distanceMin, distanceMax, volume, ... } }` script blocks. Items reference the sound **name** (`SwingSound = MyGunShoot`). Vanilla uses FMOD events from its own banks almost everywhere. Mods ship loose `.ogg`/`.wav` files under `media/sound/` and point to them with `file =`. No mechanism was found for a mod to add its own FMOD bank. The only bank mods seen replace `ZomboidSound.bank` with a manual install.

### Cited Findings
- Vanilla firearm sound: `module Base { sound M9Shoot { category = Item, maxInstancesPerEmitter = 2, clip { event = Weapon/Firearm/M9/Shoot, distanceMax = 1000, } } }` in `scripts/generated/sounds/weapons/sounds_firearm_m9.txt`. — V/scripts/generated/sounds/weapons (`dossier du jeu : Project Zomboid.app/Contents/Java/media/scripts/generated/sounds/weapons/`)
- Vanilla totals across all sound scripts: `event=` 3595, `file=` 1. The one file clip is `sound TutorialZombie { category = Zombie, clip { file = media/sound/fzombierand5.wav, distanceMax = 100, } }`. Categories: Item 2075, Player 696, Object 351, Animals 184, Vehicle 168, Zombie 55, World 35, UI 19, Meta 12, Music 1. — V/scripts/generated/sounds (`dossier du jeu : Project Zomboid.app/Contents/Java/media/scripts/generated/sounds/`)
- Every keyword the parser accepts: sound level `category`, `is3D`, `loop`, `master`, `maxInstancesPerEmitter`, `clip`. Clip level `event`, `file`, `distanceMin`, `distanceMax`, `volume`, `pitch`, `reverbFactor`, `reverbMaxRange`, `stopImmediate`. — JAR: zombie/scripting/objects/GameSoundScript.class (`dossier du jeu : Project Zomboid.app/Contents/Java/projectzomboid.jar`)
- Docs: `is3D = false` means "the distance to the sound will not impact its volume". `loop` plays until stopped by Lua or until the emitter is destroyed. `master` defaults to `Primary`; allowed values are `Ambient`, `Music`, `Primary`, `VehicleEngine`, and the page says it "doesn't seem to work properly". `maxInstancesPerEmitter` caps simultaneous copies. Example: `clip { file = media/sound/RideOfTheValkyries.ogg, ...`. — [PZ-API-Docs sound](https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/sound.html)
- Mod example (B42 folder): `sound ECTO1Alarm { category = Vehicle, loop = true, clip { file = media/sound/ecto1.wav, distanceMin = 50, distanceMax = 300, reverbMaxRange = 10, reverbFactor = 0, } }`. Mods commonly use `volume = 0.4…2`. — W/2772575623/.../ECTO1_sounds.txt (`Workshop : 108600/2772575623/mods/59 Cadillac Miller-Meteor/42.13/media/scripts/vehicles/ECTO1_sounds.txt`)
- Formats: vanilla `media/sound` holds 221 `.ogg`, 455 `.wav`, 3 `.sfk`, and 5 `.bank` files (ZomboidSound.bank, ZomboidSound.strings.bank, ZomboidSoundMP.bank, ZomboidMusic.bank, radio.bank in `media/sound/banks/`). — V/sound (`dossier du jeu : Project Zomboid.app/Contents/Java/media/sound/`)
- FMODManager loads banks by path pattern `./media/sound/banks/<name>.bank` (`FMOD_Studio_System_LoadBankFile`, `loadBank`, `ZomboidSound.strings`). — JAR: fmod/fmod/FMODManager.class (`dossier du jeu : Project Zomboid.app/Contents/Java/projectzomboid.jar`)
- Community bank mods are full replacements: a "complete 'ZomboidSound.bank' replacement mod", about 600 MB, needing manual install from the workshop folder. Repacking some banks was reported "currently impossible". — [Old School Resident Evil Zombie Sounds (B42), smods catalogue](https://catalogue.smods.ru/?p=397118), [[42] Silent Hill Dynamic Music Replacement](https://catalogue.smods.ru/archives/381981)
- Item sound fields on vanilla guns: SwingSound (shot), EquipSound, UnequipSound, InsertAmmoSound/StartSound/StopSound, EjectAmmoSound/StartSound/StopSound, RackSound, ClickSound (jam/dry fire), ShellFallSound, AimReleaseSound, BringToBearSound, BreakSound, DropSound, HitSound (BulletImpact), ImpactSound = null. Ammo boxes have PlaceOneSound and PlaceMultipleSound. Gun noise for zombie attraction is separate: `SoundRadius`, `SoundVolume`, `SoundGain`, `NPCSoundBoost`. — V/.../weapon.txt (`dossier du jeu : Project Zomboid.app/Contents/Java/media/scripts/generated/items/weapon.txt`). Docs: `HitSound` can be `null` for silence. — [PZ-API-Docs item](https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html)

### Inferences
- Custom gun sound recipe: put `media/sound/RayGun_Shoot.ogg` in the mod, then define `module RetroRayGun { sound RayGunShoot { category = Item, maxInstancesPerEmitter = 2, clip { file = media/sound/RayGun_Shoot.ogg, distanceMax = 100, volume = 1.0, } } }` in `media/scripts/`. Reference it as `SwingSound = RayGunShoot` on the item, and do the same for the reload, rack and equip sounds. Mod sound blocks are often put in `module Base` (ECTO1). Either works as long as the name is unique, which is inferred.
- Can mods ship banks? In practice no, not additively. Banks load from a fixed set of names under the game's `media/sound/banks/`, and the only bank mods seen are manual whole-bank replacements. Use `file =` clips.

### Gaps
- Defaults for `volume`, `distanceMin`, `pitch`, `reverbFactor` and `stopImmediate` aren't documented in fetched sources.
- Whether `file =` paths resolve inside the mod folder through the VFS (they appear to, since ECTO1 ships `media/sound/ecto1.wav`) and whether `.mp3`/`.flac` work were not verified.
- No TIS statement on modded FMOD banks was found.

## Q7. B42-specific systems a modder should know: registries.lua, ResourceLocation ids, fluids, entities, research

### Takeaway
42.13+ adds a **registry layer**. Many former strings are now `namespace:id` registry entries. Mods add their own in `media/registries.lua`, which runs before scripts load: `ItemTag.register`, `AmmoType.register`, `ItemBodyLocation.register`, `CharacterTrait.register`, and so on. ItemType is closed. Other B42 systems that touch content are fluid containers (`component FluidContainer`, `-fluid` recipe inputs), crafting entities (`entity` + components), recipe research, and per-category loot sandbox options.

### Cited Findings
- Registries in 42.21: `ammo_type, book, book_subject, brochure, business, catalogue, character_profession, character_trait, comic_book, container_type, doodle, doodle_kids, flier, game_mode, item_body_location, item_tag, item_type, job, keybind_id, locket, magazine, magazine_subject, meta_recipe, moodle_type, newspaper, old_newspaper, pet_name, photo, postcard, rpg_magazine, season_recipe, sound_key, survival_guide_entry, tile_property_key, weapon_category`. — JAR: zombie/scripting/objects/Registries.class (`dossier du jeu : Project Zomboid.app/Contents/Java/projectzomboid.jar`)
- ResourceLocation behaviour: errors "Namespace cannot be null or empty" and "Path cannot be null or empty"; splits on `:`; default namespace `base`; lowercases ids with `Locale.ENGLISH`. Registry duplicates throw `Tried to register duplicate object: %s in: %s`. — JAR: ResourceLocation.class, Registry.class (`dossier du jeu : Project Zomboid.app/Contents/Java/projectzomboid.jar`)
- registries.lua examples:
  - Fletcher: `ItemBodyLocation.register("fletcher:quiver")`, `CharacterTrait.register("fletcher:archer")`, `ItemTag.register("fletcher:fletching")`, `AmmoType.register("fletcher:bolt_iron", "Fletcher.IronBolt")`.
  - Legendary Tactical Weapons stores the return value: `LTWBodyLocation.ItemBodyLocation.LTWSheathBack = ItemBodyLocation.register("ltwbodylocation:LTWSheathBack")`.
  - The file also appears in `common/media/registries.lua` in several clothing mods.

  — Fletcher registries.lua (`Workshop : 108600/3813857786/mods/Fletcher/42/media/registries.lua`), LTW registries.lua (`Workshop : 108600/3689524052/mods/LegendaryTacticalWeapons/42.15/media/registries.lua`)
- Fluid container item: `item WaterBottle { DisplayCategory = Water, ItemType = base:normal, ..., IconColorMask = WaterBottle_Mask2, IconFluidMask = WaterBottle_Mask, FillFromTapSound = ..., component FluidContainer { ContainerName = BottlePlastic, Capacity = 1.0, PickRandomFluid = true, Fluids { fluid = Water:1.0, fluid = CarbonatedWater:1.0, } } }`. Fluids are defined in `scripts/generated/fluids*.txt` and named in `Translate/<LANG>/Fluids.json` (`Fluid_` keys). — V/.../items (`dossier du jeu : Project Zomboid.app/Contents/Java/media/scripts/generated/items/`), V/scripts/generated/fluids.txt (`dossier du jeu : Project Zomboid.app/Contents/Java/media/scripts/generated/fluids.txt`)
- Docs index pages exist for `fluid`, `Fluids`, `component FluidContainer`, `entity`, `component CraftBench`, `component CraftBenchSounds`, `component CraftRecipe`, `itemMapper`, `Item Tags`, `ItemBodyLocation`, `timedAction`, `soundTimeline`. There are no dedicated pages for registries, ItemType, or firearms/ammo. — [PZ-API-Docs index](https://pz-wiki-modding.github.io/PZ-API-Docs/)
- Mod layout seen in 42.x mods: `mods/<Name>/{42 | 42.13 | 42.15 | 42.20 | common}/media/...`, with `mod.info` carrying `versionMin=42.20` (Fletcher) or `versionMin=42.13.0` (91range 42.13). ModRegistries reads both the version dir and the common dir. — Fletcher mod.info (`Workshop : 108600/3813857786/mods/Fletcher/42/mod.info`), JAR: ModRegistries.class (`dossier du jeu : Project Zomboid.app/Contents/Java/projectzomboid.jar`)
- A non-registry state change that mods must handle: Fletcher syncs item modData after crafting in MP (`if isServer() and syncItemModData then pcall(syncItemModData, character, it) end`). — Fletcher Seasoning.lua (`Workshop : 108600/3813857786/mods/Fletcher/42/media/lua/shared/Fletcher/Seasoning.lua`)

### Inferences
- Checklist for a firearm content mod on 42.21:
  1. `media/registries.lua`: ammo types and any custom tags.
  2. `media/scripts/*.txt`: items (gun, ammo, box, magazine), models, sounds, craftRecipes.
  3. `media/textures/Item_*.png`: icons. Model textures go in `media/textures/...` and meshes in `media/models_X/...`.
  4. `media/sound/*.ogg`.
  5. `media/lua/shared/Translate/EN/{ItemName,Recipes,Tooltip,IG_UI,Sandbox}.json`, plus FR.
  6. `media/lua/server/Items/<mod>_Distributions.lua`.
  7. Optionally `media/sandbox-options.txt`.
- Ids used in registries should be lowercase `modid:snake_case`, to avoid depending on the lowercasing in ResourceLocation. Registering the same id twice, for example by shipping registries.lua in both `42/` and `common/`, likely throws the duplicate-object error.
- A custom MetaRecipe id (`MetaRecipe = mymod:xxx`) probably needs `MetaRecipe.register("mymod:xxx")` in registries.lua, by analogy with the `meta_recipe` registry. No mod example of this was found.

### Gaps
- The Lua-side global names for every registry (e.g. `MetaRecipe.register`, `WeaponCategory.register`) weren't confirmed. Only ItemTag, AmmoType, ItemBodyLocation and CharacterTrait are seen in mods.
- The fluid script syntax (`fluid` block fields) and how a mod defines a new fluid were not studied in detail.
- No official TIS modding guide for 42.13+ could be fetched. projectzomboid.com returns 403 to automated requests, so the official changelogs are known only through search-result snippets.
