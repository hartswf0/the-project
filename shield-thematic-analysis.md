# Shield HTML Thematic Analysis
## Iterative Feature Diff Across 19 Files

---

## Overview: File Families

| Family | Files | Core Technology |
|--------|-------|-----------------|
| **a-** | 03, 04, 05, 06, 07, 08, 09, 11 | Shader-based terrain |
| **achilles-** | lynch | Lynch element toggles |
| **shield-** | 10 files | Multi-modal interfaces |

---

## SHADER FILES (a-*.html) — Evolution

### Feature Progression

```diff
a-03.html (FBM Terrain)
+ Ocean/Earth/Cosmos zones
+ Biome coloring (water→sand→grass→forest→rock→snow)
+ City clusters as dots
- No ring structure
- No narrative layers

a-06.html (Ring Structure)
+ 5 concentric rings with thematic zones
+ vCity variable (Peace/War differentiation)
+ Crop rows in agricultural zone
+ City blocks via grid patterns
- Static ring boundaries
- Limited narrative encoding

a-08.html (Enhanced Materials)
+ vDetailMask for micro-features
+ Improved metallic properties
+ Better ring-to-ring transitions
- Still lacks narrative markers

a-11.html (NARRATIVE LAYERS) ★ LATEST
+ vNarrativeLayer varying (1-5 encoding)
  1 = Agora (Elders on stones)
  2 = Ares & Athena (MEIZONES)
  3.1 = Plowing, 3.2 = Reaping
  4 = Vineyard
  5 = Dance (Knossos)
+ Explicit landmark logic:
  - Agora circle at (dist-0.34, angle-1.5)
  - Divine figures at (dist-0.32, angle+1.5)
+ kyanos material color: vec3(0.01, 0.05, 0.25)
+ Black Earth miracle: mix(cBlackEarth, cGold, 0.12)
+ Labyrinth pattern for Dance floor
+ Greek UI + Greek quote
+ Sun/Moon orbital animation
```

### Key Innovation in a-11.html

```glsl
// RING 1: TWO CITIES
if (angle > 0.0) { // PEACE CITY
    // Agora Circle Landmark (Elders on polished stones)
    if (length(vec2(dist-0.34, angle-1.5)) < 0.05) {
        elevation += 0.08;
        vNarrativeLayer = 1.0;  // ← EXPLICIT ENCODING
    }
} else { // WAR CITY
    // Divine Landmarks: Ares & Athena (Line 516)
    if (length(vec2(dist-0.32, angle+1.5)) < 0.04) {
        elevation += 0.3; // Looming gods (MEIZONES)
        vNarrativeLayer = 2.0;
    }
}
```

---

## UI FILES (shield-*.html) — Evolution

### Feature Matrix

| File | Poem | Lynch | Materials | Mapping | Annotations | Resize |
|------|:----:|:-----:|:---------:|:-------:|:-----------:|:------:|
| shield-comprehensive | ❌ | ✅ | ❌ | ❌ | ❌ | ❌ |
| shield-drydock | ✅ | ❌ | ❌ | ❌ | ✅ | ✅ |
| shield-hyperclay | ✅ | ❌ | ❌ | ❌ | ❌ | ❌ |
| shield-territories | ❌ | ✅ | ✅ | ❌ | ❌ | ✅ |
| shield-mapper | ✅ | ❌ | ❌ | ✅ | ✅ | ✅ |
| **shield-forge** | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |

### Key Innovation per File

```diff
shield-hyperclay.html
+ Full 54-line poem transclusion
+ Greek text + translation
- No spatial mapping

shield-territories.html  
+ 8 explorable territories
+ Material palette (9 materials)
+ 5-fold laminate diagram
+ Lynch elements per zone
- No poem integration

shield-mapper.html
+ Click-to-place spatial markers
+ Coordinate system (x, y, ring)
+ localStorage persistence
+ Per-line annotations
- No territory/material data

shield-forge.html (UNIFIED)
+ 5 modes: Poem/Territory/Lynch/Blueprint/Mapper
+ All features combined
+ Mode-specific panel content
+ Unified ring navigation
```

---

## THEMATIC LAYERS: Cross-File Comparison

### 1. COSMOS (Ring 0)

| Element | a-11 Shader | shield-forge Data |
|---------|-------------|-------------------|
| Sun | `sunMat` with fresnel | LANDMARK: Electrum |
| Moon | Canvas texture | LANDMARK: Silver |
| Bear | Star hash pattern | NORTH LOCK (never bathes) |
| Sky | `cKyanos` blue | DISTRICT: kyanos frit |

### 2. TWO CITIES (Ring 1)

| Element | a-11 Shader | shield-forge Data |
|---------|-------------|-------------------|
| Peace City | `angle > 0.0`, grid pattern | EUNOMIA logic |
| War City | `angle < 0.0`, massive walls | STASIS logic |
| Agora | vNarrativeLayer=1.0 | NODE: Sacred circle |
| Ares/Athena | vNarrativeLayer=2.0, +0.3 elevation | LANDMARK: MEIZONES |
| Doom (Ker) | cBlood color | EDGE: Blood patina |

### 3. AGRICULTURAL BELT (Ring 2)

| Element | a-11 Shader | shield-forge Data |
|---------|-------------|-------------------|
| Plowing | `sin(dist*350)*0.02` furrows | PATH: 12 furrows |
| THAUMA | `mix(cBlackEarth, cGold, 0.12)` | NOTE: Gold→Black |
| Vineyard | vNarrativeLayer=4.0 | EDGE: Kyanos ditch |
| Single Path | — (missing) | PATH: ONE entry |
| Boy/Lyre | — (missing) | NODE: Linos-song |
| Lions | — (missing) | NODE: Violence |
| Dogs | — (missing) | NODE: FAILURE |

### 4. DANCE (Ring 3)

| Element | a-11 Shader | shield-forge Data |
|---------|-------------|-------------------|
| Floor | `step(0.88, fract(...))` labyrinth | PATH: Wheel motion |
| Tumblers | — (missing) | NODE: Center vortex |
| Dancers | Oil shimmer effect | DISTRICT: Fine linen |
| Daedalus | vNarrativeLayer=5.0 | NOTE: Knossos parallel |

### 5. OCEANUS (Ring 4)

| Element | a-11 Shader | shield-forge Data |
|---------|-------------|-------------------|
| River | `sin(uTime*2+vDist*30)` waves | EDGE: World limit |
| Rim | dist > 0.88 | EDGE: Triple rim |

---

## GAPS IDENTIFIED

### a-11.html Missing (vs. shield-forge):
1. ❌ Boy with lyre in vineyard center
2. ❌ Lion attack node (2 lions on bull)
3. ❌ Dogs frozen (won't bite)
4. ❌ King standing silent (σιωπῇ)
5. ❌ Two tumblers at dance center
6. ❌ Single path access control
7. ❌ Triple rim differentiation

### shield-forge Missing (vs. a-11.html):
1. ❌ Shader-based terrain generation
2. ❌ Orbital sun/moon animation
3. ❌ Video capture/recording
4. ❌ Greek language UI option
5. ❌ Fly-through camera animation

---

## RECOMMENDED SYNTHESIS

### Next Version: `shield-ultimate.html`

Combine:
- **a-11.html shader logic** (terrain, materials, narrative layers)
- **shield-forge UI structure** (5 modes, panels, annotations)
- **shield-mapper spatial logic** (click-to-place, localStorage)

Add missing elements:
1. Explicit shader encoding for ALL Lynch elements
2. Acoustic layer visualization (where sound is encoded)
3. Failure zone highlighting (dogs, acoustic trap)
4. Interactive narrative layer toggle (show/hide by vNarrativeLayer)

---

## MATERIAL CONSISTENCY CHECK

| Material | a-11 Hex | shield-forge Hex | Match? |
|----------|----------|------------------|:------:|
| Gold | `vec3(1.2, 1.0, 0.4)` | `#d4af37` | ~✅ |
| Silver | `vec3(0.9, 0.95, 1.1)` | `#a8b0b8` | ✅ |
| Kyanos | `vec3(0.01, 0.05, 0.25)` | `#1a5080` | ⚠️ |
| Niello | `vec3(0.06, 0.05, 0.04)` | `#181818` | ⚠️ |
| Bronze | `vec3(0.4, 0.25, 0.15)` | `#8b6914` | ⚠️ |
| Blood | `vec3(0.6, 0.05, 0.02)` | — | ❌ |

> Recommendation: Standardize hex values across all files.

---

## LINE-BY-LINE MAPPING STATUS

| Iliad Line | a-11 Shader | shield-forge | Mapped? |
|------------|:-----------:|:------------:|:-------:|
| 483 (Earth/Sky/Sea) | ✅ Cosmos center | ✅ Ring 0 | ✅ |
| 487 (Bear/Wain) | ✅ Star hash | ✅ NORTH LOCK | ✅ |
| 504 (Elders on stones) | ✅ vNarrativeLayer=1 | ✅ Peace NODE | ✅ |
| 516 (Ares/Athena) | ✅ vNarrativeLayer=2 | ✅ War LANDMARK | ✅ |
| 548 (Black earth) | ✅ Black Gold mix | ✅ THAUMA | ✅ |
| 566 (Single path) | ❌ | ✅ Access control | ⚠️ |
| 570 (Linos-song) | ❌ | ✅ Lament note | ⚠️ |
| 579 (Lions) | ❌ | ✅ Violence NODE | ⚠️ |
| 585 (Dogs) | ❌ | ✅ FAILURE | ⚠️ |
| 604 (Tumblers) | ❌ | ✅ Center vortex | ⚠️ |

---

**Conclusion:** a-11.html has the best shader-based visualization, shield-forge has the best data structure. Merge required.
