# 3D models, textures and animations for Project Zomboid Build 42 mods (focus: a custom retro ray gun pistol)

> Scope and method. **Most of these notes come from the installed game on this Mac**, which is **build 42.21.0** (`version=42.21.0 4a0e9546ec` in `~/Zomboid/console.txt`). The game was inspected read-only: the vanilla scripts, models, Lua and AnimSets, plus string constants in `projectzomboid.jar`. I also read three B42 workshop mods with custom models: Fletcher (3813857786), Legendary Tactical Weapons (3689524052) and US Military Grenades (3745718141). Web sources were thin. pzwiki.net, the Indie Stone forums, the official blog and extensions.blender.org returned HTTP 403 to automated fetches, so some web facts below come only from search-result snippets and are labelled that way.
>
> The user's mod right now: `mod/Contents/mods/RetroRayGun/42/media/scripts/RayGun_Items.txt`, `module RayGun`. It uses `WeaponSprite = Base.Handgun03`, `MuzzleFlashModelKey = muzzle_flash_handgun`, `AttachmentType = Holster`, `SwingAnim = Handgun` and `Icon = RayGun` — [RayGun_Items.txt (local)](file:///Users/user/Documents/Dev/Repo/Projet/RetroRayGun/mod/Contents/mods/RetroRayGun/42/media/scripts/RayGun_Items.txt)

Local links below are file:// URLs, with spaces encoded. Shorthand used in the prose:
- `PZ` = `file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java`
- `WS` = `file:///Users/user/Library/Application%20Support/Steam/steamapps/workshop/content/108600`

---

## 1. Tools: Blender versions, PZ-specific add-ons and reference rigs, scale/units, axes, polygon and texture budget

### Takeaway
No official PZ Blender add-on or template exists. Any recent Blender works, because the game loads models through Assimp, and B42 mods ship files exported from Blender 3.0 up to 5.1. Scale and axes are the hard part. Vanilla pistols are about 0.15 units long, so 1 unit is roughly 1 m, with the barrel along +Y of the mesh file and the origin at the grip. The safest workflow is to import the vanilla `M9_Pistol.x` into Blender as a reference and build the ray gun on top of it. A vanilla pistol has about 400–1000 vertices and a 256×256 texture.

### Cited Findings
- **The engine loads models through Assimp.** The game ships `libjassimp.dylib`, and the jar has `jassimp/*` plus `zombie/core/skinnedmodel/model/jassimp/JAssImpImporter`, `ImportedStaticMesh` and `ImportedSkinnedMesh`. — [projectzomboid.jar + libjassimp.dylib (local, 42.21)](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/projectzomboid.jar)
- **Exporters behind the vanilla 42.21 files.** I read each FBX header:
  - Some vanilla FBX were written by `Blender (stable FBX IO) - 3.0.1`: `weapons/1handed/EntrenchingTool.fbx`, `PenSpiffo.fbx`, `Cigarette_Lit.fbx`.
  - Others came from a non-Blender DCC through `FBX SDK/FBX Plugins version 2020.3.x`, with UnitScaleFactor 30.48 or 100 and OriginalUnitScaleFactor 2.54. Examples are `BookHand.fbx`, `Flint_Stone.fbx` and `Broom_Crafted.fbx`.
  - The vanilla `.glb` door models were written by `Khronos glTF Blender I/O v3.6.28`.
  - Source: [vanilla models_X (local)](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/media/models_X)
- **Exporters behind B42 workshop mods that work.**
  - Legendary Tactical Weapons FBX: `Blender (stable FBX IO) - 4.5.0`. — [LTW models_X (local)](file:///Users/user/Library/Application%20Support/Steam/steamapps/workshop/content/108600/3689524052/mods/LegendaryTacticalWeapons/42.20/media/models_X)
  - Fletcher FBX: `Blender (stable FBX IO) - 4.3.2`. — [Fletcher models_X (local)](file:///Users/user/Library/Application%20Support/Steam/steamapps/workshop/content/108600/3813857786/mods/Fletcher/42/media/models_X)
  - US Military Grenades `.glb`: `Khronos glTF Blender I/O v5.1.18`, i.e. Blender 5.1. — [Explosives models_X (local)](file:///Users/user/Library/Application%20Support/Steam/steamapps/workshop/content/108600/3745718141/mods/Explosives/42/media/models_X)
- **io_directx_x add-on for DirectX `.x`.** It is a Blender extension by SaintBaron, v1.4.0, and requires Blender 4.2+.
  - It imports and exports text, binary and compressed `.x`.
  - It builds an armature from the `.x` Frame hierarchy and exports SkinWeights as vertex groups.
  - It imports and exports AnimationSet/AnimationKey (quaternion or matrix keys).
  - It lists Project Zomboid as supported for import/export of character and animation `.x`, "verified loading in-game".
  - Install: Edit → Preferences → Get Extensions → Install from Disk. It then appears under File → Import/Export → "DirectX X (.x)".
  - Source: [SaintBaron/io_directx_x (GitHub)](https://github.com/SaintBaron/io_directx_x). The search snippet of the Blender extensions listing says a reviewer called it helpful for the PZ community, and it gives inconsistent compatibility notes ("3.x through 5.x" vs "4.2 LTS and newer"). — [extensions.blender.org listing (snippet only, page 403)](https://extensions.blender.org/add-ons/io-directx-x/)
- **Older Blender lacks a DirectX importer.** A Steam thread from Oct 2024 says the DirectX import/export used in old 2.79-era tutorials is missing from current Blender. Its workaround is to convert `.x` to `.fbx` with online converters (3d-convert.com, Imagetostl). — [Steam workshop discussion, Oct 2024](https://steamcommunity.com/workshop/discussions/18446744073709551615/4699034922677165346/?appid=108600)
- **Scale claims from the same thread** (by a modder, "Rainmaker"):
  - "Zomboid uses their tool/weapon models at a 0.01 scale".
  - Converted files come out "upside down and literally 100 times too big".
  - Fix: flip 180° on Y and scale or export at 0.01.
  - Source: [Steam workshop discussion, Oct 2024](https://steamcommunity.com/workshop/discussions/18446744073709551615/4699034922677165346/?appid=108600)
- **Indie Stone forum tutorial "The One Stop Shop for 3D Modeling: From Blender to Zomboid!"** I saw it only as a search snippet; the page returned 403. Per the snippet it says:
  - The game accepts X and FBX.
  - Weapon models should have their rear end at the origin.
  - Apply transforms before export, and adjust scale in-game with a scale value.
  - Tested with Blender 3.2. It is pre-B42.
  - Source: [TIS forums topic 37647](https://theindiestone.com/forums/index.php?/topic/37647-the-one-stop-shop-for-3d-modeling-from-blender-to-zomboid/)
- **Old import-only scripts.** BlenderZomboidIO by JabJabJab (2015) imports the old `.txt` model format, so it is B41-era or older. — [TIS forums topic 12864](https://theindiestone.com/forums/index.php/topic/12864-blender-3d-model-import-export-scripts-wip)
- **Reference rigs on disk.** Vanilla skinned references are `models_X/Skinned/MaleBody.x`, `FemaleBody.x`, `Male_Skeleton.x` and `Female_Skeleton.x`.
  - In `MaleBody.x`, the frames `Bip01_Prop1` and `Bip01_Prop2` are children of `Bip01`, not of the hand bones. `Bip01_R_Hand` sits under `Bip01_R_Forearm` and the root chain is `Dummy01 → Bip01`. So the prop bones are animated on their own.
  - The vanilla install also ships `.blend` sources, but only for IsoObject doors/ramps and vehicles (`IsoObject/blender/*.blend`, `vehicles/ModernCarWithDoors.blend`). There are none for weapons.
  - Source: [MaleBody.x (local)](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/media/models_X/Skinned/MaleBody.x)
- **Size, axes and origin of the vanilla 9 mm pistol model** (`M9_Pistol.x`, the mesh behind `Base.Handgun03`). It is a text DirectX file (`xof 0303txt 0032`) with an identity FrameTransformMatrix.
  - 628 vertices and 432 faces.
  - Bounds: X −0.0100…0.0100 (width ≈ 2 cm), Y −0.0071…0.1442 (length ≈ 15 cm), Z −0.0391…0.0611.
  - The barrel runs along +Y and the origin is at the rear/grip. The `muzzle` attachment sits at `0.0 0.1443 -0.0279`, i.e. at the tip of +Y. The grip extends toward +Z and the slide top is toward −Z.
  - Source: [M9_Pistol.x (local)](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/media/models_X/weapons/firearm/M9_Pistol.x), [models_weapons.txt (local)](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/media/scripts/generated/models_weapons.txt)
- **Polygon and texture budget of other vanilla handguns:**

  | Model | Vertices | Faces |
  |---|---|---|
  | `D_E_Pistol.x` | 500 | 362 |
  | `1911_Pistol.x` | 740 | 559 |
  | `M36_Revolver.x` | 987 | 737 |
  | `M625_Revolver.x` | 869 | 721 |
  | `ToyGun_Hand.x` (toy pistol) | 415 | 322 |

  - Textures: `M9_Pistol.png`, `D_E_Pistol.png` and `1911_Pistol.png` are 256×256 RGBA, and `ToyGun.png` is 64 px wide. — [vanilla textures/weapons/firearm (local)](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/media/textures/weapons/firearm)
  - A B42 workshop melee mod (LTW) uses 1024×1024 weapon textures, so larger textures load fine. — [LTW textures (local)](file:///Users/user/Library/Application%20Support/Steam/steamapps/workshop/content/108600/3689524052/mods/LegendaryTacticalWeapons/42.20/media/textures/weapons)
- **A glTF file maps 1:1 in meters with no `scale`.** The US Military Grenades `.glb` meshes have identity node transforms, POSITION bounds of about −0.012…0.068 on glTF +Y (≈ 8 cm, close to a real grenade), and no `scale` line in the model script. — [M26Grenade.glb + ExplosivesModels.txt (local)](file:///Users/user/Library/Application%20Support/Steam/steamapps/workshop/content/108600/3745718141/mods/Explosives/42/media/scripts/generated/ExplosivesModels.txt)
- **FBX files keep object transforms.**
  - Vanilla Blender-made FBX store object-level transforms, for example PenSpiffo with `Lcl Rotation [-90,90,0]` and `Lcl Scaling 0.0254`.
  - The LTW knife FBX has the camera and empties at `Lcl Scaling 100` (the Blender "All Local" ×100 root scaling) but the mesh at 0.6016, with vertices up to 0.34.
  - Vanilla model-script `scale` values for FBX meshes vary widely: 0.4 (936 models), 0.1 (360), 0.125 (326), 0.15, 0.6, 0.01 (50) and so on. `.x` weapon meshes mostly have no `scale` (378 models).
  - Source: my parse of [vanilla models_X (local)](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/media/models_X) and [scripts/generated (local)](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/media/scripts/generated)
- **1 world unit ≈ 1 tile ≈ 1 m.**
  - Physics shapes for ramps step `translate = 0.0 0.0 0.5`, `1.5`, `2.5`… per tile segment. — [models_isoobject_physicsShape.txt (local)](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/media/scripts/generated/models_isoobject_physicsShape.txt)
  - A vehicle model log line in `console.txt` puts taxi headlights at x≈±0.6 and z≈±2.2, which is a car in meters. — local `~/Zomboid/console.txt`

### Inferences
- **Units.** Mesh units behave like meters: pistol ≈ 0.15, grenade ≈ 0.08, knife ≈ 0.2–0.34, 1 tile = 1 unit. So model the ray gun at about 0.15–0.20 m long in Blender's default metric units, roughly the size of the vanilla pistol (which is about 70% of a real M9).
- **Axes.** In the vanilla `.x`, the barrel points +Y, the grip hangs toward +Z, the slide top faces −Z, and the origin is at the grip/rear. Through Blender's glTF exporter (+Y Up), Blender Z becomes glTF Y. A pistol would then point its barrel **up (+Z) in Blender**, with the grip toward Blender −Y.
  - This is only inferred. I could not confirm whether Assimp flips DirectX handedness on import, so **verify by importing the vanilla M9_Pistol.x with io_directx_x and comparing in the Attachment Editor**.
- **Most predictable formats, in order:**
  1. `.glb`: meters, 1:1, apply all transforms first.
  2. `.x` written by io_directx_x, matching vanilla raw coordinates.
  3. FBX, which carries unit and transform scaling (Blender's ×100 "All Local" root scale, UnitScaleFactor). That is why tutorials report "×100 too big, use 0.01".
- **Budget.** For a pistol-class item, aim for about 500–1500 triangles and a 256×256 texture (512×512 at most). The camera is isometric and far away, and vanilla stays under 1000 vertices.

### Gaps
- I found no official or community "PZ Blender tools" add-on, template .blend or reference weapon rig for B42. Only the generic io_directx_x add-on and old B41-era scripts turned up.
- I could not verify whether the Assimp FBX path applies UnitScaleFactor and node transforms. The PenSpiffo and LTW data point in different directions, so FBX scale needs an in-game test.
- Exact Blender FBX export settings (Apply Scalings, Forward/Up) recommended for B42 are not documented anywhere I could reach. The forum tutorial page was 403.
- I did not check axis conversion from `.x` to Blender in practice, because Blender is not installed on this Mac.

---

## 2. Export formats in B42 (FBX vs .X vs glTF/glb), static vs skinned, where files go

### Takeaway
B42 loads `.fbx`, `.glb` (glTF binary), `.x` (DirectX) and the legacy `.txt`, all from `media/models_X/` without the extension. Textures are PNGs under `media/textures/`. A held weapon is a static (unskinned) mesh: no armature and no weights. The vanilla firearms themselves are still `.x`, but community docs recommend `.fbx` or `.glb` over `.x`.

### Cited Findings
- **Formats the loader accepts.** The 42.21 jar's `FileTask_AbstractLoadModel` has `loadX`, `loadFBX`, `loadGLTF` and `loadTxt`, with extensions `.fbx`, `.glb`, `.x` and `.txt`. `MeshAssetManager` checks `.fbx`, `.glb` and `.x`. The enum `ModelFileExtensionType` is {None, X, Fbx, glTF, Txt}. — [projectzomboid.jar (local)](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/projectzomboid.jar)
- **Paths the script validator looks for.** `ModelScript` holds the path templates `media/models_x/<mesh>.fbx`, `media/models_x/<mesh>.x` and `media/models/<mesh>.txt` with the message `no such mesh "…" for …`, and `media/textures/<tex>.png` with `no such texture "…" for …`. The loader also prints "Note: The 'x:' prefix is not required." — [projectzomboid.jar: ModelScript / FileTask_AbstractLoadModel (local)](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/projectzomboid.jar)
- **Community docs (PZ-API-Docs):**
  - `mesh` is a path relative to `media/models_X`, given without extension. It "accepts `.fbx` or `.glb`; `.x` is not recommended".
  - `texture` is relative to `media/textures` and must be `.png`.
  - Put files in a subfolder named after your mod to avoid name conflicts.
  - Source: [PZ-API-Docs model script](https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/model.html)
- **What vanilla 42.21 ships in models_X:** 2031 `.fbx`, 1781 `.x`, 59 `.glb` (IsoObject doors, `physics/ramp*.glb`) and 60 `.blend` sources.
  - All 83 files in `models_X/weapons/firearm/` are `.x`. The muzzle flashes in `weapons/firearm/fx/` are `.fbx`.
  - Weapons are grouped in `weapons/1handed`, `weapons/2handed`, `weapons/firearm`, `weapons/parts` and `weapons/Floor_FBX` (ground variants).
  - Source: [vanilla models_X (local)](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/media/models_X)
- **Static vs skinned in the model script.**
  - Character bodies use `static = false` plus `animationsMesh = Human`, e.g. `model MaleBody { mesh = Skinned/MaleBody, static = false, animationsMesh = Human }`.
  - Item and weapon models do not set `static`. The engine has a field `isStatic`.
  - Source: [models_characters.txt (local)](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/media/scripts/generated/models_characters.txt), [projectzomboid.jar (local)](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/projectzomboid.jar)
- **Animated glTF works.** Vanilla door `.glb` files, e.g. `IsoObject/door_n_sw.glb`, contain a `DoorBone`, a `Dummy01` root, a skin and animations. — [vanilla IsoObject .glb (local)](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/media/models_X/IsoObject)
- **B42 mod folder layout.** Version folders sit next to `common/`, each with its own `media/models_X`, `media/textures` and `media/scripts`:
  - LTW ships `42.15/` and `42.20/`. — [LTW mod (local)](file:///Users/user/Library/Application%20Support/Steam/steamapps/workshop/content/108600/3689524052/mods/LegendaryTacticalWeapons)
  - Fletcher ships `42/`. — [Fletcher (local)](file:///Users/user/Library/Application%20Support/Steam/steamapps/workshop/content/108600/3813857786/mods/Fletcher)
  - NWMFweaponry ships `42/` and `42.15/`. — [NWMF (local)](file:///Users/user/Library/Application%20Support/Steam/steamapps/workshop/content/108600/3651242585/mods/NWMFweaponry)
- **Real mod file placements:**
  - LTW: `42.20/media/models_X/weapons/1handed/LegendaryTacticalKnife.fbx` with `mesh = weapons/1handed/LegendaryTacticalKnife`. — [LTW_Models.txt (local)](file:///Users/user/Library/Application%20Support/Steam/steamapps/workshop/content/108600/3689524052/mods/LegendaryTacticalWeapons/42.20/media/scripts/generated/LTW_Models.txt)
  - Fletcher: `models_X/Weapons/FletcherHandCrossbow.x` with `mesh = Weapons/FletcherHandCrossbow, texture = FletcherHandCrossbow`, the texture at the root of `media/textures/`. — [Fletcher_ModelsCrossbow.txt (local)](file:///Users/user/Library/Application%20Support/Steam/steamapps/workshop/content/108600/3813857786/mods/Fletcher/42/media/scripts/Fletcher/Fletcher_ModelsCrossbow.txt)
  - Grenades: `models_X/M26Grenade.glb` with `mesh = M26Grenade`. — [ExplosivesModels.txt (local)](file:///Users/user/Library/Application%20Support/Steam/steamapps/workshop/content/108600/3745718141/mods/Explosives/42/media/scripts/generated/ExplosivesModels.txt)
- **Fletcher generates its `.x` models with its own Python scripts.** Its header says "GENERATED by animation/scripts/crossbows.py". — [Fletcher_ModelsCrossbow.txt (local)](file:///Users/user/Library/Application%20Support/Steam/steamapps/workshop/content/108600/3813857786/mods/Fletcher/42/media/scripts/Fletcher/Fletcher_ModelsCrossbow.txt)
- **A model with no texture is invisible.** — [Steam workshop discussion, Oct 2024](https://steamcommunity.com/workshop/discussions/18446744073709551615/4699034922677165346/?appid=108600)
- **Pre-B41 note:** "for build 40 and below… Models are in a custom .txt format". — [FWolfe Zomboid-Modding-Guide (snippet)](https://github.com/FWolfe/Zomboid-Modding-Guide)

### Inferences
- For the ray gun, export a **single static mesh**: no armature, transforms applied, one material, one UV map. Use `.glb` (Blender glTF, "+Y Up" on, Apply Modifiers) or `.fbx`. Place it at, for example, `42/media/models_X/RayGun/RayGun.glb` and the texture at `42/media/textures/RayGun/RayGun.png`, then reference it as `mesh = RayGun/RayGun, texture = RayGun/RayGun`.
- `.x` written by io_directx_x is the closest match to vanilla firearms, but the docs discourage it. Both glTF and `.x` round-trips need checking in game.
- `Handgun03` has no `texture =` line, and its texture exists at `textures/weapons/firearm/M9_Pistol.png`, the same relative path as the mesh. So **when `texture` is omitted, the engine probably uses the mesh path as the texture name**. To be safe, always give `texture` explicitly.
- A programmer could generate the mesh from Python, as Fletcher does. The user's `make_assets.py` already writes PNGs with no dependencies. Text `.x` is the simplest format to write by hand; `.glb` is a JSON header plus a binary buffer.
- Version folders (`42/`, or `42.20/` for engine-specific variants) and `common/` are the B42 layout. B41 used a flat `media/`.

### Gaps
- I found no official B42 statement on which format TIS recommends, or on whether `.x` is deprecated. The official B42 modding guide is "planned" but I couldn't read it; the blog was 403.
- The validator only lists `.fbx`, `.x` and `.txt` in its "no such mesh" templates, not `.glb`. A `.glb`-only mesh might trigger a spurious warning. I didn't check this.
- Whether a glTF embedded texture is used, or whether the PNG from `texture =` is always required: the grenade `.glb` files have no images and use a PNG via the script.

---

## 3. Model scripts and how items reference models (vanilla pistol definitions)

### Takeaway
A `model` block (`mesh`, `texture`, optional `scale`, `attachment` sub-blocks) defines a reusable model. Items refer to it, module-qualified, through `WeaponSprite` (held weapon; also used on the ground and in holsters when nothing else is set), `StaticModel` (held non-weapon), `WorldStaticModel` (ground), `ModelWeaponPart` (weapon parts) and `MuzzleFlashModelKey`. The vanilla 9 mm `Base.Handgun03` uses `muzzle`, `reddot`, `gunlight`, `scope`, `laser`, `world` and `Bip01_Prop2` attachments.

### Cited Findings
- **Vanilla 42.21 `Handgun03`, verbatim:**
  ```
  model Handgun03
  {
      mesh = weapons/firearm/M9_Pistol,
      attachment muzzle  { offset = 0.0 0.1443 -0.0279, rotate = -90.0 0.0 0.0, }
      attachment reddot  { offset = 0.0 0.044 -0.04, rotate = 1.0 1.0 1.0, scale = 0.85, }
      attachment gunlight{ offset = 0.0 0.0973 0.0048, rotate = 0.0 0.0 0.0, scale = 0.6699, }
      attachment scope   { offset = 0.0 0.0503 -0.0458, rotate = 180.0 0.0 -180.0, }
      attachment laser   { offset = 0.0 0.0915 -0.0053, rotate = 0.0 0.0 0.0, scale = 0.875, }
      attachment world   { offset = -0.009 0.062 0.0, rotate = 0.0 0.0 0.0, }
      attachment Bip01_Prop2 { offset = -0.0338 0.0424 0.0, rotate = 90.0008 1.1964 -90.0396, }
  }
  ```
  `Handgun` (D_E_Pistol) and `Handgun02` (1911) use the same `Bip01_Prop2` values. — [models_weapons.txt (local)](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/media/scripts/generated/models_weapons.txt)
- **Vanilla `Base.Pistol` item, model-related fields** (42.21):
  ```
  Icon = HandGun3, AttachmentType = Holster, WeaponSprite = Handgun03,
  SwingAnim = Handgun, RunAnim = Run_Weapon2, WeaponReloadType = handgun,
  MuzzleFlashModelKey = muzzle_flash_handgun,
  ModelWeaponPart = GunLight GunLight gunlight gunlight,
  ModelWeaponPart = Laser Laser laser laser
  ```
  There is no `WorldStaticModel`. — [items/weapon.txt (local)](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/media/scripts/generated/items/weapon.txt)
- **Muzzle flash models** are separate model scripts: `model muzzle_flash_handgun { mesh = weapons/firearm/fx/muzzle_flash_handgun, cullFace = None, }`. Some add `texture = weapons/firearm/fx/muzzle_flash_00`. The textures are `textures/weapons/firearm/fx/muzzle_flash_00…05.png`. — [muzzle_flash_models.txt (local)](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/media/scripts/generated/weapons/firearm/fx/muzzle_flash_models.txt)
- **Vanilla 42.21 has a test toy pistol, `Revolver_CapGun`.** It reuses the Handgun `Bip01_Prop2`/`world` style and adds holster scale overrides: `attachment holster_right { scale = 0.85, }`, `holster_left { scale = 0.85 }`, `ShoulderHolster { scale = 1.0 }`. — [TESTING_CapGuns.txt (local)](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/media/scripts/generated/TEMPORARY_TESTING_new_items/TESTING_CapGuns.txt)
- **Keys the 42.21 engine parses in a model block** (from the `ModelScript` constant pool): `mesh`, `texture`, `scale`, `static`, `shader` (default `basicEffect`), `invertX`, `cullFace` (BACK/FRONT/NONE), `postProcess`, `undoCoreScale`, `boneWeight`, `animationsMesh`, `attachment`.
  - Attachment sub-keys (from `ModelAttachment`): `offset`, `rotate`, `scale`, `bone`, `zoffset`, `canAttach`.
  - Source: [projectzomboid.jar (local)](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/projectzomboid.jar)
- **Docs meaning of those keys:**
  - `cullFace`: Back (default), Front, or None (render all polygons).
  - `invertX`: inverts X scale.
  - `static = true`: the model "does not deform with its parent bones".
  - `undoCoreScale`: multiplies scale by 0.6666667, mostly for tiles.
  - `shader` values seen in vanilla: animalEffect, door, vehicle, vehiclewheel, vehicle_multiuv, vehicle_norandom_multiuv.
  - Source: [PZ-API-Docs model](https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/model.html)
- **Attachment block per the docs:** `bone`, `offset` (x y z), `rotate` (x y z, degrees), `scale`. The docs recommend the attachment editor over hand edits. — [PZ-API-Docs attachment](https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/attachment.html)
- **Module-qualified references in B42 mods:**
  - LTW: `WeaponSprite = LTW.LegendaryTacticalSword`, `WorldStaticModel = LTW.LTWMag_Ground`. — [LTW_Items.txt (local)](file:///Users/user/Library/Application%20Support/Steam/steamapps/workshop/content/108600/3689524052/mods/LegendaryTacticalWeapons/42.20/media/scripts/generated/LTW_Items.txt)
  - Fletcher: `WeaponSprite = Fletcher.FletcherHandCrossbow`, `WorldStaticModel = Fletcher.FletcherHandCrossbow_Ground`, `ModelWeaponPart = Fletcher.StrappedFlashlight FL_StrappedFlashlightPart gunlight gunlight`. Its module declares `imports { Base }`. — [Fletcher_Items.txt (local)](file:///Users/user/Library/Application%20Support/Steam/steamapps/workshop/content/108600/3813857786/mods/Fletcher/42/media/scripts/Fletcher/Fletcher_Items.txt)
  - Grenades: `WeaponSprite = Explosives.M26Grenade`, `WorldStaticModel = Explosives.M26Grenade`, `PhysicsObject = Explosives.M26Grenade`. — [ExplosivesItems.txt (local)](file:///Users/user/Library/Application%20Support/Steam/steamapps/workshop/content/108600/3745718141/mods/Explosives/42/media/scripts/generated/ExplosivesItems.txt)
- **How often vanilla 42.21 uses each model-related item property:** `WorldStaticModel` 3844, `StaticModel` 1559, `WeaponSprite` 384, `AttachmentType` 353, `ModelWeaponPart` 50, `WorldStaticModelsByIndex` 34, `PhysicsObject` 33, `WeaponSpritesByIndex` 25, `MuzzleFlashModelKey` 22, `StaticModelsByIndex` 14. — [vanilla scripts (local)](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/media/scripts)
- **Mod model scripts can be minimal.** LTW's `model LegendaryTacticalKnife { mesh = weapons/1handed/LegendaryTacticalKnife, texture = weapons/1handed/LegendaryTacticalKnife, }` has no attachments and no scale. — [LTW_Models.txt (local)](file:///Users/user/Library/Application%20Support/Steam/steamapps/workshop/content/108600/3689524052/mods/LegendaryTacticalWeapons/42.20/media/scripts/generated/LTW_Models.txt)
- **Vanilla B42 scripts are generated from Java.** The 42.21 `AttachmentEditorState` contains `../src/generation/ModelScriptGenerator.java` and `.add(ModelBuilder.withId(ModelKey.` templates. That is why vanilla scripts live under `scripts/generated/`. — [projectzomboid.jar (local)](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/projectzomboid.jar)

### Inferences
- **`ModelWeaponPart` syntax** appears to be `<part item type> <part model> <attach point on weapon> <attach point on part>`. This comes from comparing the vanilla and Fletcher lines; it is not documented.
- **Keep the vanilla attachment names** (`muzzle`, `world`, `Bip01_Prop2`, `gunlight`, `laser`, `reddot`, `scope`) so vanilla systems find them. If the ray gun takes no parts, drop the `ModelWeaponPart` lines and their attachments.
- **Minimal ray-gun model script.** This is a starting point; tune the values in the Attachment Editor:
  ```
  module RayGun
  {
      imports { Base }
      model RayGun_Hand
      {
          mesh = RayGun/RayGun,          /* media/models_X/RayGun/RayGun.glb|.fbx|.x */
          texture = RayGun/RayGun,       /* media/textures/RayGun/RayGun.png */
          /* scale = 1.0,  only if the export is not 1:1 */
          attachment muzzle      { offset = 0.0 0.16 -0.028, rotate = -90.0 0.0 0.0, }   /* barrel tip */
          attachment world       { offset = -0.009 0.062 0.0, rotate = 0.0 0.0 0.0, }    /* from Handgun03 */
          attachment Bip01_Prop2 { offset = -0.0338 0.0424 0.0, rotate = 90.0008 1.1964 -90.0396, } /* left-hand case, from Handgun03 */
          attachment holster_right { scale = 1.0, }   /* optional, as on Revolver_CapGun */
      }
  }
  ```
  In the item, replace `WeaponSprite = Base.Handgun03` with `WeaponSprite = RayGun.RayGun_Hand`. Keep `SwingAnim = Handgun`, `AttachmentType = Holster` and `MuzzleFlashModelKey`.
- **Custom muzzle flash.** For a green "energy" flash, define a second model: a copy of `weapons/firearm/fx/muzzle_flash_handgun.fbx` with a green PNG, plus `cullFace = None`. The vanilla keys are bare names defined in module Base, so defining the flash model **in module Base** with a unique name (e.g. `RayGun_muzzle_flash`) is probably the safest bet.

### Gaps
- I found no documentation on whether `MuzzleFlashModelKey` accepts a module-qualified name.
- The exact semantics of `ModelWeaponPart` fields come from local examples only.
- `zoffset`, `canAttach` and `updateConstraint` on attachments are undocumented.

---

## 4. Lining the held weapon up with the hand; the Attachment Editor; holster/back attachment

### Takeaway
A weapon in the **primary (right) hand** is parented to the character's `Bip01_Prop1` bone. Its own model origin and axes decide the fit, so author the mesh with the grip at the origin and the barrel along vanilla's +Y. The weapon-side `Bip01_Prop2` attachment is the correction used when it sits in the secondary hand. Holsters use character attachment points (`holster_right` etc.) chosen by `AttachmentType`. The weapon-side attachment of the same name can tweak scale. The debug-mode **Attachment Editor** (Debug menu → DEV → "Attachment Editor") edits these offsets live and **Save** writes them back into the model's script file.

### Cited Findings
- **Which bone each hand uses.** The 42.21 `ModelManager` constant pool goes `getPrimaryHandMdl`, `Bip01_Prop1`, `getSecondaryHandMdl`, `Bip01_Prop2`. `AnimatedModel` has `primaryHandModelName`/`secondaryHandModelName` next to `Bip01_Prop1`/`Bip01_Prop2`. `AttachedModelName` stores `attachmentNameSelf` and `attachmentNameParent`. `ModelAttachmentId` hard-codes `world`, `Bip01_Prop1` and `Bip01_Prop2`. — [projectzomboid.jar (local)](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/projectzomboid.jar)
- **Character-side attachments** (MaleBody/FemaleBody in models_characters.txt):
  - `attachment Bip01_Prop1 { offset 0 0 0, rotate 0 0 0, bone = Bip01_Prop1 }` and the same for `Bip01_Prop2`.
  - `attachment holster_right { offset = 0.0975 -0.0929 -0.0299, rotate = -180.0 -2.0 86.0, bone = Bip01_Pelvis }` (female). The male version is `0.0975 -0.0935 -0.0065`, rotate `179 -2 86`.
  - `attachment ShoulderHolster { offset = 0.0247 0.068 0.0823, rotate = 7.411 -60.5349 88.0811, scale = 0.855, bone = Bip01_Spine1 }`.
  - Source: [models_characters.txt (local)](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/media/scripts/generated/models_characters.txt)
- **Attached-location names:** `"Holster Right"` → `holster_right`, `"Holster Left"` → `holster_left`, `"Holster Shoulder"` → `ShoulderHolster`, `"Holster Ankle"` → `AnkleHolster`. — [AttachedLocations.lua (local)](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/media/lua/shared/NPCs/AttachedLocations.lua)
- **Hotbar slots.**
  - HolsterRight `{ animset = "holster right", attachments = { Holster = "Holster Right", HolsterSmall = "Holster Right" } }`.
  - HolsterLeft and HolsterShoulder (animset "holster left") follow the same pattern.
  - HolsterAnkle accepts only `HolsterSmall`.
  - An item's `AttachmentType = Holster` therefore fits right/left/shoulder holsters, and `HolsterSmall` also fits the ankle.
  - Source: [ISHotbarAttachDefinition.lua (local)](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/media/lua/client/Hotbar/ISHotbarAttachDefinition.lua)
- **Zombie spawns.** Police zombies get random holstered handguns through `AttachedWeaponDefinitions.handgunHolster { weaponLocation = {"Holster Right"}, ensureItem = "Base.HolsterSimple" … }`. — [AttachedWeaponDefinitions.lua (local)](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/media/lua/shared/Definitions/AttachedWeaponDefinitions.lua)
- **Mods that fit the hand through the mesh itself.** LTW's B42 knife/axe/sword models have **no attachments at all**, and Fletcher's hand crossbow has only `muzzle` and `gunlight`. Their meshes are authored in the prop bone's space. — [LTW_Models.txt (local)](file:///Users/user/Library/Application%20Support/Steam/steamapps/workshop/content/108600/3689524052/mods/LegendaryTacticalWeapons/42.20/media/scripts/generated/LTW_Models.txt), [Fletcher_ModelsCrossbow.txt (local)](file:///Users/user/Library/Application%20Support/Steam/steamapps/workshop/content/108600/3813857786/mods/Fletcher/42/media/scripts/Fletcher/Fletcher_ModelsCrossbow.txt)
- **Opening the Attachment Editor.** Run the game in debug mode, then use the Debug menu's DEV section: `addButtonInfo(getText("IGUI_DebugMenu_Dev_Attachment"), showAttachmentEditor, "DEV")`. The EN label is "Attachment Editor", next to "Animation Viewer". — [ISDebugMenu.lua (local)](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/media/lua/client/DebugUIs/DebugMenu/ISDebugMenu.lua), [IG_UI.json (local)](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/media/lua/shared/Translate/EN/IG_UI.json)
- **What the editor UI offers** (42.21):
  - A combo to add any model script to the 3D scene.
  - A "Player model" combo (None/Female/Male) and a player-animation combo, plus animal and vehicle model combos.
  - A list of the model's attachments, with a name box and **New** and **Delete**.
  - Gizmo modes Translate/Rotate/Scale (keys **T/R/S**) and a Global/Local toggle.
  - **Z** resets the translation/rotation of the selected object or `world` attachment.
  - **Space** toggles character animation.
  - Grid multipliers ×10/×2/×1.
  - A "place attachment at origin" checkbox for the `world` attachment.
  - Live readouts of Offset/Rotate/Scale.
  - **Save** calls `getAttachmentEditorState():fromLua1("writeScript", <model full type>)`.
  - Source: [AttachmentEditorUI.lua (local)](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/media/lua/client/DebugUIs/AttachmentEditorUI.lua)
- **What `writeScript` does.** It resolves `ScriptManager.getModelScript(...)` → `getFileName()` → `ZomboidFileSystem.getString`. It then re-parses the file and rewrites the `attachment` blocks (`offset`/`rotate` formatted `%.4f %.4f %.4f`, plus `scale` and `bone`), logging "writing %s". — [projectzomboid.jar: AttachmentEditorState (local)](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/projectzomboid.jar)
- **A related debug tool**, `ISAttachedItemsUI` (Item / Location columns, Add/Remove, "ZombieAdd"), attaches items to the player or zombies at attached locations, which helps test holsters. — [ISAttachedItemsUI.lua (local)](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/media/lua/client/DebugUIs/ISAttachedItemsUI.lua)
- **Online Attachment Editor page.** The pzwiki page `Attachment_Editor` exists and the docs link to it, but it returned 403 to me. — [pzwiki Attachment Editor](https://pzwiki.net/wiki/Attachment_Editor)

### Inferences
- **Primary-hand fit is decided by the mesh.** The primary-hand weapon is drawn with its model origin on `Bip01_Prop1`. Vanilla pistols define no `Bip01_Prop1` attachment, and their mesh origin is at the grip with the barrel along +Y. So the fit comes from the mesh's origin and orientation. The weapon-side `Bip01_Prop2` block adjusts the left-hand case.
  - Simplest route: make the ray gun's origin and axes match M9_Pistol.x. The vanilla handgun animations then line up with no offsets.
  - If it is off, add or tune `attachment Bip01_Prop1 { … }` on the weapon model (self-attachment). This mirrors how `Bip01_Prop2` and `holster_right` self-attachments work, but **I did not confirm it in game**.
- **Practical Attachment Editor loop:**
  1. Start in debug mode and open the editor.
  2. Add `RayGun.RayGun_Hand` and `Base.Handgun03` to the scene.
  3. Pick Player = Male with an aim/idle handgun animation, and compare the two models.
  4. Select an attachment, press T/R/S and drag.
  5. Press Save.
  6. **Copy the edited file back into the source repo.** Save writes to whichever file the script was loaded from, which may be the Workshop or `~/Zomboid/mods` copy rather than this repo. This location is inferred from the jar strings.
- **Holster fit.** Character points give the holster pose. The weapon-side `holster_right`/`holster_left`/`ShoulderHolster` blocks can rescale or nudge the gun, as `Revolver_CapGun` does with `scale = 0.85`. For a back slot you would need `AttachmentType = Rifle`, i.e. "Big Weapon On Back", which fits a rifle-sized prop rather than a pistol.

#### Inferred end-to-end recipe for the ray gun (verify each step in game)
1. **Reference.** In Blender 4.2+ install io_directx_x and import `media/models_X/weapons/firearm/M9_Pistol.x` (copy it out first; do not modify the game files). Note where the grip, the barrel direction (+Y in file space) and the origin sit after import.
2. **Model.** Build the retro ray gun (bulbous emitter, fins, grip) at the same size, about 0.15–0.20 m. Put the grip where the M9's grip is, the origin at the same point and the barrel along the same axis. Keep it to about 500–1500 triangles, one material, one UV map. Apply all transforms (Ctrl+A → All Transforms) and recalculate normals outward.
3. **UV and texture.** Unwrap into one 256×256 or 512×512 PNG; RGBA is fine. Paint chrome, red and green to match the icon colours already in `make_assets.py`. Save it as `42/media/textures/RayGun/RayGun.png`.
4. **Export** to `42/media/models_X/RayGun/RayGun.glb` (glTF binary, +Y up, selected object only, no armature). As an alternative, re-export `.x` with io_directx_x in the same frame as the imported M9, which is the most vanilla-like route.
5. **Script.** Add the `model RayGun_Hand` block (section 3) in a new `42/media/scripts/RayGun_Models.txt` under `module RayGun`. Set `WeaponSprite = RayGun.RayGun_Hand` in the item.
6. **Calibrate.** In debug mode, open the Attachment Editor and compare with `Base.Handgun03`.
   - If it is 100× too big or small, add `scale = 0.01` or `100`, or fix the export.
   - If it is rotated, fix it in Blender or with `rotate` on a `Bip01_Prop1` self-attachment.
   - Place `muzzle` at the emitter tip (rotate `-90 0 0` as in vanilla) and `world` so the gun lies flat on the ground.
7. **Test** in hand (idle/aim/fire with `SwingAnim = Handgun`), on the ground (drop it, with 3D ground items on), and in a holster (equip a holster, attach it to the hotbar).

### Gaps
- I could not read the pzwiki Attachment Editor page (403) or any B42-specific video of it.
- Not confirmed in game: whether a weapon-side `Bip01_Prop1` attachment is honoured for the primary hand, and exactly which file Save writes for a mod loaded from the Workshop folder vs `~/Zomboid/mods`.
- There is no documented answer on how `world` offsets combine with the "place attachment at origin" checkbox.

---

## 5. Ground and world models: WorldStaticModel, physics shapes, how dropped items render

### Takeaway
Vanilla pistols have **no `WorldStaticModel`**. On the ground they reuse the `WeaponSprite` model, posed by its `world` attachment. A separate `WorldStaticModel` is optional, for when the ground pose or mesh should differ (folded knives, magazines, bows). `physicsShape` scripts are for IsoObject collision such as ramps, and the item property `PhysicsObject` is only for throwables. A dropped pistol needs neither.

### Cited Findings
- **Pistol ground rendering.** `Base.Pistol` defines `WeaponSprite = Handgun03` and no `WorldStaticModel`. `Handgun03` defines `attachment world { offset = -0.009 0.062 0.0, rotate = 0.0 0.0 0.0 }`. Only 46 entries in `items/weapon.txt` use `WorldStaticModel`, mostly traps and bombs. — [weapon.txt (local)](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/media/scripts/generated/items/weapon.txt), [models_weapons.txt (local)](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/media/scripts/generated/models_weapons.txt)
- **Vanilla ground variants with their own meshes.**
  - `weapons/Floor_FBX/ButterflyKnife_Closed` with `scale = 0.01`, and `…Closed2` with `scale = 0.1`.
  - These models also define holster/belt self-attachments such as `belt_left_upside { offset = -0.0075 0.04 0.0, rotate = 0.0 120.0 90.0 }`.
  - Source: [models_weapons.txt (local)](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/media/scripts/generated/models_weapons.txt)
- **Fletcher ground model.** `model FletcherHandCrossbow_Ground { mesh = WorldItems/FletcherHandCrossbow_Ground, texture = FletcherHandCrossbow, scale = 1.0 }`, used as `WorldStaticModel = Fletcher.FletcherHandCrossbow_Ground`. — [Fletcher_ModelsCrossbow.txt (local)](file:///Users/user/Library/Application%20Support/Steam/steamapps/workshop/content/108600/3813857786/mods/Fletcher/42/media/scripts/Fletcher/Fletcher_ModelsCrossbow.txt)
- **How the engine draws ground items.** `WorldItemModelDrawer` (42.21) refers to `isOption3DGroundItem`, `getOptionHighResPlacedItems`, `worldItemAtlas`, `itemsInChunkTexture`, `bRenderToChunkTexture` and `forcedRotation`. Ground items are drawn as 3D models when the 3D-ground-items option is on, and are batched into chunk textures and an atlas. — [projectzomboid.jar (local)](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/projectzomboid.jar)
- **physicsShape is for IsoObjects.** Example: `physicsShape ramp10segment1n { mesh = physics/ramp10|Segment1, translate = 0.0 0.0 0.5, rotate = 0.0 180.0 0.0 }`, where `file|node` selects a node inside `models_X/physics/ramp10.glb`. — [models_isoobject_physicsShape.txt (local)](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/media/scripts/generated/models_isoobject_physicsShape.txt)
- **PhysicsObject is for thrown items.** It appears only on throwables: `PhysicsObject = Base.Aerosolbomb`, `Base.Molotov`, `Base.PipeBomb`, `Base.SmokeBomb`, `Base.NoiseTrap`, `Base.FlameTrap`, `Base.Firecracker`. It pairs with `physicsHitReaction Aerosolbomb { impulse_pelvis = 200.0, … }`. A B42 mod uses `PhysicsObject = Explosives.M26Grenade` for its glb grenade. — [weapon.txt (local)](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/media/scripts/generated/items/weapon.txt), [physics_hit_reactions.txt (local)](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/media/scripts/generated/physics/physics_hit_reactions.txt), [ExplosivesItems.txt (local)](file:///Users/user/Library/Application%20Support/Steam/steamapps/workshop/content/108600/3745718141/mods/Explosives/42/media/scripts/generated/ExplosivesItems.txt)
- **Ragdoll scripts** live in `scripts/ragdolls/` (anchors, bodydynamics, constraints) and concern characters. — [scripts/ragdolls (local)](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/media/scripts/ragdolls)

### Inferences
- For the ray gun, start with **no WorldStaticModel**. Tune the `world` attachment in the Attachment Editor (there is a "place attachment at origin" option) so the gun lies flat on its side and does not sink into the floor.
- Add `WorldStaticModel = RayGun.RayGun_Ground` only if you want a different ground mesh or orientation.
- When the 3D ground items option is off, the ground item falls back to the 2D icon. Inferred from the option name; B41 had the same option.

### Gaps
- I found no documentation of the world-item physics introduced in B42, i.e. whether dropped items tumble. The engine strings cover only throwables and ragdolls.
- The exact visual rule for the `world` attachment (which side faces up) was not verified in game.

---

## 6. Inventory icons from 3D models; size and style

### Takeaway
Icons are separate 2D PNGs, not generated from the model. `Icon = X` resolves to `media/textures/Item_X.png`. In practice B42 mods use **32×32** PNGs. Vanilla icons are packed in `.pack` texture atlases. To make an icon from the 3D model, render it in Blender (orthographic camera, transparent background) and downscale to 32×32.

### Cited Findings
- **Vanilla icon storage.** `Base.Pistol` uses `Icon = HandGun3`. The 42.21 install has **no** loose `Item_*.png` in `media/textures`; vanilla icons sit in `media/texturepacks/*.pack` (UI.pack, UI2.pack, …). — [vanilla media/textures + texturepacks (local)](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/media/texturepacks)
- **Icon sizes in B42 mods.** I surveyed the `42*/media/textures/Item_*.png` files in workshop mods on this Mac: **395 of 401 are 32×32**. The outliers are one 64×64 and a few odd sizes. The LTW naming is `textures/item_LegendaryTacticalAxe.png` for `Icon = …LegendaryTacticalAxe`, 32×32. — [workshop mods (local)](file:///Users/user/Library/Application%20Support/Steam/steamapps/workshop/content/108600)
- **Icon variant mechanisms** in vanilla 42.21: `IconsForTexture` (222 uses, e.g. `Key1;Key2;…`), `IconColorMask` (86), `IconFluidMask` (73) and `WorldStaticModelsByIndex` (34). — [vanilla scripts (local)](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/media/scripts/generated/items)
- **Rendering help page.** A pzwiki help page "Help:Rendering item models" explains importing `.x` files with Blender's DirectX add-on to render item models. I saw it only as a search snippet; the page returned 403. — [pzwiki Help:Rendering item models](https://pzwiki.net/wiki/Help:Rendering_item_models)

### Inferences
- The user's `make_assets.py` already draws a 32×32 pixel-art `RayGun` icon. That is consistent with the B42 norm, so no change is needed when the 3D model arrives.
- For a matching look, optionally render the final model from a 3/4 angle and use it as a reference for the pixel-art icon.

### Gaps
- I found no in-engine tool that generates icons from models, and no official icon style guide (outline, angle, palette).
- Whether B42 renders 64×64 icons at higher UI scales was not verified.
- A search-engine summary said a B42 bug report showed bag icons as the default "?" missing texture after a bad icon reference. I could not tell which page it came from, so it is unattributed and unverified. It is plausible but unconfirmed that a wrong `Icon` name shows "?".

---

## 7. Animations: AnimSets XML, anims_X, custom weapon/action animations, B42 changes

### Takeaway
A pistol-style ray gun needs **no custom animation**. `SwingAnim = Handgun` makes the vanilla handgun AnimSet states (`IdleHandgun`, `aim_handgun`, …) apply through the `Weapon = handgun` condition, using vanilla `Bob_*Handgun*` clips. Custom animations, if ever needed, are `.x`/`.fbx`/`.glb` clips on the vanilla skeleton in `media/anims_X/Bob/`. They are wired through AnimSets XML in `media/AnimSets/player/<state>/` with conditions on variables you set from Lua.

### Cited Findings
- **Vanilla handgun idle state.** `AnimSets/player/idle/IdleHandgun.xml` is `<animNode x_extends="Idle.xml">` with `m_AnimName = Bob_IdleHandgun`, condition `Weapon` STRING `handgun`, and a transition to `aim_handgun` via `Bob_IdleToAim_Handgun`. Other states include `aim/aim_handgun.xml`, `sneakidleHandgun.xml` and more. — [IdleHandgun.xml (local)](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/media/AnimSets/player/idle/IdleHandgun.xml)
- **Vanilla clips.** There are 2232 `.x` clips under `anims_X/`, including `Bob/Bob_AttackHandgun_Down45.x`, `Bob_Run_Handgun.x`, `Bob_WalkBwdAimHandgun_Slow.x` and `Bob_VaultOver_End_Handgun.x`. — [anims_X/Bob (local)](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/media/anims_X/Bob)
- **The animation mesh / skeleton script (B42):** `animationsMesh Human { meshFile = Skinned/MaleBody, animationDirectory = Bob, animationDirectory = Kate, animationDirectory = Zombie }`. Animals use `animationPrefix`. — [animations_meshes.txt (local)](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/media/scripts/generated/animations_meshes.txt)
- **Animation hot reload.** The 42.21 `ModelManager$AnimDirReloader` watches `/anims/` and `/anims_X/` (including mod directories) for `.fbx`, `.x`, `.txt` and `.glb`, and logs "Reloading animation: %s". — [projectzomboid.jar (local)](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/projectzomboid.jar)
- **Fletcher's custom animations (B42):**
  - 96 clips in `42/media/anims_X/Bob/Fletcher_*.x`.
  - AnimSets in `42/media/AnimSets/player/{idle,movement,strafe,actions}/…xml`, e.g. `FletcherBow_NockSettle.xml`. It uses conditions `PerformingAction = Reload`, `WeaponReloadType = boltactionnomag`, `isRacking = true` and a custom `FletcherBow = true`, plus events `rackBullet` at `m_TimePc 0.30` and `rackingFinished` at End.
  - Its Lua sets those variables, e.g. `action.character:setVariable("FletcherEquip", "true")`.
  - Source: [FletcherBow_NockSettle.xml (local)](file:///Users/user/Library/Application%20Support/Steam/steamapps/workshop/content/108600/3813857786/mods/Fletcher/42/media/AnimSets/player/actions/FletcherBow_NockSettle.xml), [Bow.lua (local)](file:///Users/user/Library/Application%20Support/Steam/steamapps/workshop/content/108600/3813857786/mods/Fletcher/42/media/lua/client/Fletcher/Bow.lua)
- **A pitfall stated by a mod author.** Fletcher's AnimSets are "GENERATED by animation/scripts/flatten_animsets.py … (x_extends resolved: Linux servers can't resolve a mod's)". This is the author's claim and I did not verify it. — [IdleFletcherBow.xml (local)](file:///Users/user/Library/Application%20Support/Steam/steamapps/workshop/content/108600/3813857786/mods/Fletcher/42/media/AnimSets/player/idle/IdleFletcherBow.xml)
- **Timed action animations in B42.**
  - Scripts such as `timedAction ApplyAlcohol { actionAnim = ApplyAlcohol, prop1 = Base.WhiskeyBottle, prop2 = Base.DishCloth_Hand, … }` exist (119 entries).
  - Lua timed actions call `self:setActionAnim("Loot")` or `CharacterActionAnims.Pour`.
  - In 42.21 the timed actions live in `lua/shared/TimedActions/`. That B41 kept them in `lua/client` is from prior knowledge and was not re-verified.
  - Source: [timedactions.txt (local)](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/media/scripts/generated/timedactions.txt), [ISActivateGenerator.lua (local)](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/media/lua/shared/TimedActions/ISActivateGenerator.lua)
- **Vanilla firearms come in two families:** pistols use `SwingAnim = Handgun`, rifles `SwingAnim = Rifle` with `IdleAnim = Idle_Weapon2` and `RunAnim = Run_Weapon2`. `Base.Pistol` itself has `RunAnim = Run_Weapon2` and `WeaponReloadType = handgun`. — [weapon.txt (local)](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/media/scripts/generated/items/weapon.txt)
- **Debug viewers** (42.21): "Animation Viewer" (`AnimationViewerState`), `AnimationClipViewer.lua`, `ISDebugAnimationTextUI.lua` and `ISExtAnimListDebugUI.lua`. — [DebugUIs (local)](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/media/lua/client/DebugUIs)
- **Authoring clips.** io_directx_x imports and exports PZ animation `.x` (AnimationSet/AnimationKey, Bip01 rig, `AnimTicksPerSecond = 4800` option). — [io_directx_x](https://github.com/SaintBaron/io_directx_x)

### Inferences
- **No custom animation needed.** Keep `SwingAnim = Handgun` and `WeaponReloadType = handgun` (or whatever recharge logic the mod uses).
- **The gun model is not animated.** Held weapons are static meshes riding on `Bip01_Prop1`.
- **Animated parts.** Something like a spinning emitter ring would need either swapping models from Lua (Fletcher swaps the crossbow models between cocked and loaded) or a skinned or animated mesh. The latter is not explored here and is unverified for hand items.
- **Custom actions.** Recharging the energy cell would be a timed action with `setActionAnim(...)` using an existing vanilla action anim; that is far simpler than authoring a clip.

### Gaps
- I did not find which Java code maps `SwingAnim` to the `Weapon` AnimSet variable. That `Handgun` → `handgun` is inferred from vanilla data.
- I found no B42 tutorial for authoring new player clips in Blender: bone naming, root `Translation_Data` bone, frame rate.

---

## 8. Common pitfalls and debugging (invisible model, scale, normals, textures, case, fileGuidTable)

### Takeaway
Most failures come from five things:
- a missing or mis-named texture or mesh path (the console logs "no such mesh" / "no such texture");
- FBX unit scale, which can be 100× off;
- wrong axes or origin, so the gun points the wrong way in the hand;
- back-face culling hiding flipped normals;
- path case on case-sensitive systems.

`fileGuidTable.xml` matters only for clothing items, not for a weapon model.

### Cited Findings
- **Missing-file messages.** The engine's model-script check emits `no such mesh "<mesh>" for <item>` and `no such texture "<tex>" for <item>` after probing `media/models_x/…(.fbx|.x)`, `media/models/….txt` and `media/textures/….png`. Check `~/Zomboid/console.txt`. — [projectzomboid.jar: ModelScript (local)](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/projectzomboid.jar)
- **"A model alone is an invisible item."** It needs a texture. Converted models can be "upside down and literally 100 times too big", fixed with a 180° Y flip and 0.01 scale. — [Steam workshop discussion, Oct 2024](https://steamcommunity.com/workshop/discussions/18446744073709551615/4699034922677165346/?appid=108600)
- **Culling.** `cullFace` defaults to Back. `None` renders both sides, which vanilla uses for muzzle flashes. `invertX` mirrors X. — [PZ-API-Docs model](https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/model.html), [muzzle_flash_models.txt (local)](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/media/scripts/generated/weapons/firearm/fx/muzzle_flash_models.txt)
- **Name conflicts.** Put files in a mod-named subfolder to avoid conflicts. — [PZ-API-Docs model](https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/model.html)
- **fileGuidTable.xml** maps `media/clothing/clothingItems/*.xml` paths to GUIDs. Fletcher ships one for its worn bow and quiver clothing items; the vanilla table is `media/fileGuidTable.xml`. — [Fletcher fileGuidTable.xml (local)](file:///Users/user/Library/Application%20Support/Steam/steamapps/workshop/content/108600/3813857786/mods/Fletcher/42/media/fileGuidTable.xml), [vanilla fileGuidTable.xml (local)](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/media/fileGuidTable.xml)
- **Mesh hot reload.** `MeshAssetManager` keeps `watchedFiles`, and animations hot-reload in debug ("Reloading animation"). — [projectzomboid.jar (local)](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/projectzomboid.jar)
- **Case and paths.**
  - `ModelScript` lower-cases names (`toLowerCase` with `ENGLISH` locale) for its file map. Vanilla mixes case (`weapons/Floor_FBX`, `WorldItems`). — [projectzomboid.jar (local)](file:///Users/user/Library/Application%20Support/Steam/steamapps/common/ProjectZomboid/Project%20Zomboid.app/Contents/Java/projectzomboid.jar)
  - Fletcher warns that Linux servers fail on some mod-side XML resolution. — [IdleFletcherBow.xml (local)](file:///Users/user/Library/Application%20Support/Steam/steamapps/workshop/content/108600/3813857786/mods/Fletcher/42/media/AnimSets/player/idle/IdleFletcherBow.xml)

### Inferences
**Debug checklist for an invisible or mis-placed ray gun:**
1. Look in `console.txt` for "no such mesh" or "no such texture", and for any Assimp errors.
2. Confirm the paths relative to `42/media/models_X` and `42/media/textures` (no extension), and match case exactly. macOS is case-insensitive, but Linux dedicated servers and some players are not.
3. Open the Attachment Editor and add the model alone: if it is invisible there, it is a file or format problem; if it shows, it is an item-reference problem. Check that `WeaponSprite = RayGun.RayGun_Hand` is module-qualified.
4. If it is huge or tiny, apply scale in Blender, or set `scale = 0.01` / `100`.
5. If it looks inside-out, recalculate normals, avoid negative scale (or use `invertX`), or temporarily set `cullFace = None` to diagnose.
6. If it is mis-aligned in the hand, fix the origin and axes against the M9 reference (section 4).
7. If the old model persists, restart the game or reload the save. Script changes to items generally need a fresh spawn of the item in debug.

The user's mod needs no fileGuidTable for the weapon. It would only be needed if a custom holster is made as a clothing item with `clothingItems/*.xml`.

### Gaps
- I found no B42 source on whether item model changes hot-reload without restarting the game.
- I did not check an exhaustive list of Assimp import errors or how they appear in the B42 console.

---

## 9. Tutorials, videos and repos for PZ (B42) 3D modding

### Takeaway
Up-to-date B42 weapon-model tutorials are scarce. The most reliable "documentation" is the vanilla 42.21 files plus working B42 mods (Fletcher, Legendary Tactical Weapons, US Military Grenades) already on this Mac. Older tutorials (B41, Blender 2.79–3.2) still explain the concepts, but their DirectX-add-on steps are outdated.

### Cited Findings
- **PZ-API-Docs** (community): model and attachment block references with a B42-era note that `.fbx`/`.glb` are preferred. — [model](https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/model.html), [attachment](https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/attachment.html), [item](https://pz-wiki-modding.github.io/PZ-API-Docs/scripts/item.html)
- **TIS forum "The One Stop Shop for 3D Modeling: From Blender to Zomboid!"** (Blender 3.2; X and FBX; rear end of the weapon at the origin; apply transforms). I saw only a snippet. — [TIS forums 37647](https://theindiestone.com/forums/index.php?/topic/37647-the-one-stop-shop-for-3d-modeling-from-blender-to-zomboid/)
- **Steam guide "Como Moddear en Project Zomboid [ES]"**: a one-handed weapon model and texture, `.x`/`.fbx` conversion, folders `models_x` and `textures/weapons/1handed`, item and model script entries. Old build; snippet only, as the fetch was rate-limited. — [Steam guide 2179963765](https://steamcommunity.com/sharedfiles/filedetails/?id=2179963765)
- **Steam guide "Modding 101: Add Items"**: custom models as `.x` or `.fbx` in `models_X`. Snippet only. — [Steam guide 3006109377](https://steamcommunity.com/sharedfiles/filedetails/?id=3006109377)
- **French video "Tuto Project Zomboid : Créer ses objets/armes dans Blender et les exporter dans le jeu [FR]"**. I did not review it and do not know its build. — [YouTube nS4iJ9vnI5g](https://www.youtube.com/watch?v=nS4iJ9vnI5g)
- **pzwiki "Help:Rendering item models"**: Blender plus the DirectX add-on to render vanilla models. Snippet only. — [pzwiki](https://pzwiki.net/wiki/Help:Rendering_item_models)
- **io_directx_x** Blender extension (PZ `.x` meshes, rigs, animations). — [GitHub](https://github.com/SaintBaron/io_directx_x)
- **FWolfe Zomboid-Modding-Guide** (general; 3D section dates from B40). — [GitHub](https://github.com/FWolfe/Zomboid-Modding-Guide)
- **Version context.** Build 42 went stable as 42.20 on 29 July 2026. TIS said a "Build 42 Support Update" through the rest of 2026 would add modding support, and an "extensive modding guide" was announced (search snippets). 42.21 reached Stable on 28 Sep 2026; its modding change was re-enabling `loadstring`/`loadstream`, with nothing about models. — [42.21 stable blog post (snippet)](https://projectzomboid.com/blog/news/2026/09/42-21-stable-released/), [B42 stable plans (snippet)](https://projectzomboid.com/blog/news/2026/07/build-42-stable-plans/)
- **Local B42 reference mods:**
  - Fletcher 3813857786 (held `.x` models, AnimSets, anims_X, Lua model swaps).
  - LTW 3689524052 (Blender 4.5 FBX weapons with no attachments, `42.15`/`42.20` folders).
  - US Military Grenades 3745718141 (Blender 5.1 `.glb` held/thrown items).
  - Source: [workshop content (local)](file:///Users/user/Library/Application%20Support/Steam/steamapps/workshop/content/108600)

### Inferences
- For this project, the fastest learning path is:
  1. Read `Handgun03` and `Revolver_CapGun` in the vanilla scripts.
  2. Copy the LTW or Grenades file layout.
  3. Use the 42.21 Attachment Editor as the main tuning tool.
- Treat any tutorial that says "use `x:` prefix", "models in `.txt` format" or "Blender 2.79 DirectX exporter" as B41-or-older.

### Gaps
- I found no B42-specific weapon-model video or written guide that I could verify. Steam, the TIS forums and pzwiki blocked or rate-limited automated reading.
- I couldn't access the official B42 modding guide (announced in 2026) to cross-check these notes.
