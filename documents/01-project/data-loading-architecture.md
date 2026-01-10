# Data Loading Architecture Document

## Duskbourne Divine - Complete Data Flow Specification

**Version:** 1.0  
**Last Updated:** 2025-01-XX  
**Status:** Canonical Reference

---

## Table of Contents

1. [Overview](#overview)
2. [Data Flow Pipeline](#data-flow-pipeline)
3. [Format Specifications](#format-specifications)
4. [Mod System Architecture](#mod-system-architecture)
5. [Versioning & Migration](#versioning--migration)
6. [Performance Optimization](#performance-optimization)
7. [Implementation Details](#implementation-details)

---

## Overview

### Design Principles

1. **Human-First Content** - YAML for all game content (moddable, readable, version-controllable)
2. **Type-Safe Configuration** - RON for Rust-specific engine settings
3. **Performance-Critical Runtime** - Binary formats for saves and asset bundles
4. **Mod-Friendly Architecture** - Override system with clear precedence rules
5. **Zero-Copy Where Possible** - Minimize allocations in hot paths

### Data Lifecycle

```
┌─────────────────────────────────────────────────────────────┐
│                    DEVELOPMENT TIME                         │
├─────────────────────────────────────────────────────────────┤
│  Designer writes YAML → Git commit → CI validation          │
└─────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────┐
│                     BUILD TIME                              │
├─────────────────────────────────────────────────────────────┤
│  YAML → Validation → Schema check → Asset bundle compile    │
└─────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────┐
│                     LOAD TIME                               │
├─────────────────────────────────────────────────────────────┤
│  Base content → Mod discovery → Override resolution →       │
│  Rust struct deserialization → ECS component registration   │
└─────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────┐
│                     RUNTIME                                 │
├─────────────────────────────────────────────────────────────┤
│  ECS queries → Component access → Simulation tick →         │
│  State mutations → Event generation                         │
└─────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────┐
│                     SAVE TIME                               │
├─────────────────────────────────────────────────────────────┤
│  World state → Binary serialization → Compression →         │
│  Disk write → Checksum validation                           │
└─────────────────────────────────────────────────────────────┘
```

---

## Data Flow Pipeline

### Phase 1: Content Authoring (YAML)

**Location:** `content/` directory  
**Format:** YAML (.yaml)  
**Purpose:** Human-editable game content

```yaml
# content/biomes/boreal.yaml
biome:
  id: boreal_forest
  version: 1
  metadata:
    author: "Design Team"
    created: "2025-01-15"
    tags: [forest, cold, coniferous]
  
  properties:
    name: "Boreal Forest"
    group: forest
    
    climate:
      temperature:
        min: -10.0
        max: 15.0
      moisture:
        min: 0.40
        max: 0.60
      latitude:
        min: 50.0
        max: 70.0
      elevation:
        min: 200.0
        max: 1500.0
    
    ecology:
      flora:
        - id: pine_tree
          abundance: abundant
          seasonal: false
        - id: spruce_tree
          abundance: common
          seasonal: false
        - id: moss
          abundance: common
          seasonal: true
          seasons: [spring, summer, autumn]
      
      fauna:
        - id: deer
          population_density: 0.05
        - id: wolf
          population_density: 0.01
        - id: bear
          population_density: 0.005
      
      resources:
        wood:
          type: renewable
          abundance: abundant
          extraction_difficulty: easy
        berries:
          type: seasonal
          abundance: common
          seasons: [summer, autumn]
        mushrooms:
          type: seasonal
          abundance: rare
          seasons: [autumn]
```

**Validation Rules:**

- Schema validation at commit time (CI/CD)
- ID uniqueness checks
- Reference integrity (flora/fauna IDs must exist)
- Range validation (min < max)
- Enum validation (group must be valid BiomeGroup)

---

### Phase 2: Engine Configuration (RON)

**Location:** `config/` directory  
**Format:** RON (.ron)  
**Purpose:** Rust-specific engine settings

```ron
// config/simulation.ron
SimulationConfig(
    version: 1,
    
    tick_system: TickConfig(
        tick_rate: 20,
        max_tick_time_ms: 50,
        catch_up_threshold: 5,
    ),
    
    agent_system: AgentConfig(
        max_agents: 1000,
        spawn_rate: 10,
        despawn_distance: 100.0,
        ai_update_frequency: 5,
    ),
    
    world_system: WorldConfig(
        chunk_size: 32,
        render_distance: 8,
        simulation_distance: 12,
        unload_delay_seconds: 30,
    ),
    
    pathfinding: PathfindingConfig(
        algorithm: AStar,
        max_iterations: 1000,
        heuristic_weight: 1.2,
        diagonal_cost: 1.414,
        cache_size: 10000,
    ),
    
    performance: PerformanceConfig(
        target_fps: 60,
        vsync: true,
        multithreading: MultithreadConfig(
            enabled: true,
            thread_count: Auto,
            job_stealing: true,
        ),
        memory: MemoryConfig(
            entity_pool_size: 10000,
            component_pool_size: 50000,
            event_queue_size: 1000,
        ),
    ),
)
```

**Loading Priority:**

1. Default config (embedded in binary)
2. User config (`~/.config/duskbourne/config.ron`)
3. Command-line overrides

---

### Phase 3: Mod Discovery & Loading

**Location:** `mods/` directory  
**Format:** YAML + manifest  
**Purpose:** User-created content extensions

#### Mod Structure

```
mods/
├── volcanic_expansion/
│   ├── manifest.yaml          # Mod metadata
│   ├── content/
│   │   ├── biomes/
│   │   │   └── volcanic.yaml
│   │   ├── items/
│   │   │   └── obsidian_tools.yaml
│   │   └── recipes/
│   │       └── volcanic_crafting.yaml
│   └── assets/
│       └── textures/
│           └── volcanic_tiles.png
└── trait_overhaul/
    ├── manifest.yaml
    └── content/
        └── agents/
            └── traits.yaml
```

#### Mod Manifest

```yaml
# mods/volcanic_expansion/manifest.yaml
mod:
  id: volcanic_expansion
  name: "Volcanic Expansion"
  version: "1.2.0"
  author: "CommunityModder"
  description: "Adds volcanic biomes and obsidian crafting"
  
  compatibility:
    game_version: ">=0.5.0"
    conflicts: []
    dependencies:
      - id: core_geology
        version: ">=1.0.0"
  
  load_order: 100  # Higher = loads later (can override)
  
  content:
    biomes: ["content/biomes/volcanic.yaml"]
    items: ["content/items/obsidian_tools.yaml"]
    recipes: ["content/recipes/volcanic_crafting.yaml"]
  
  assets:
    textures: ["assets/textures/"]
```

#### Mod Loading Algorithm

```rust
pub struct ModLoader {
    base_content: ContentRegistry,
    mods: Vec<Mod>,
}

impl ModLoader {
    pub fn load_all() -> Result<ContentRegistry, LoadError> {
        // 1. Load base content
        let mut registry = Self::load_base_content()?;
        
        // 2. Discover mods
        let mod_manifests = Self::discover_mods("mods/")?;
        
        // 3. Resolve dependencies
        let load_order = Self::resolve_dependencies(&mod_manifests)?;
        
        // 4. Load mods in order
        for mod_id in load_order {
            let mod_content = Self::load_mod(&mod_id)?;
            registry.merge(mod_content, MergeStrategy::Override);
        }
        
        // 5. Validate final registry
        registry.validate()?;
        
        Ok(registry)
    }
    
    fn merge(&mut self, mod_content: ContentRegistry, strategy: MergeStrategy) {
        match strategy {
            MergeStrategy::Override => {
                // Mod content replaces base content
                for (id, item) in mod_content.items {
                    self.items.insert(id, item);
                }
            }
            MergeStrategy::Extend => {
                // Mod content adds to base content
                for (id, item) in mod_content.items {
                    if !self.items.contains_key(&id) {
                        self.items.insert(id, item);
                    }
                }
            }
            MergeStrategy::Patch => {
                // Mod content modifies base content
                for (id, patch) in mod_content.patches {
                    if let Some(base) = self.items.get_mut(&id) {
                        base.apply_patch(patch);
                    }
                }
            }
        }
    }
}
```

#### Override Precedence

```
Priority (Highest to Lowest):
1. Command-line overrides
2. User config
3. Mods (by load_order, higher = later = wins)
4. Base content
5. Default values
```

---

### Phase 4: Deserialization to Rust Structs

**Purpose:** Convert YAML/RON → strongly-typed Rust structs

```rust
use serde::{Deserialize, Serialize};

#[derive(Debug, Clone, Deserialize, Serialize)]
pub struct BiomeDefinition {
    pub id: String,
    pub version: u32,
    pub metadata: Metadata,
    pub properties: BiomeProperties,
}

#[derive(Debug, Clone, Deserialize, Serialize)]
pub struct BiomeProperties {
    pub name: String,
    pub group: BiomeGroup,
    pub climate: ClimateRange,
    pub ecology: Ecology,
}

#[derive(Debug, Clone, Deserialize, Serialize)]
pub struct ClimateRange {
    pub temperature: Range<f32>,
    pub moisture: Range<f32>,
    pub latitude: Range<f32>,
    pub elevation: Range<f32>,
}

#[derive(Debug, Clone, Deserialize, Serialize)]
pub struct Ecology {
    pub flora: Vec<FloraEntry>,
    pub fauna: Vec<FaunaEntry>,
    pub resources: HashMap<String, ResourceEntry>,
}

// Deserialization
pub fn load_biome(path: &Path) -> Result<BiomeDefinition, LoadError> {
    let content = std::fs::read_to_string(path)?;
    let biome: BiomeDefinition = serde_yaml::from_str(&content)
        .map_err(|e| LoadError::YamlParse {
            file: path.to_path_buf(),
            error: e.to_string(),
        })?;
    
    // Validate
    biome.validate()?;
    
    Ok(biome)
}
```

---

### Phase 5: ECS Component Registration

**Purpose:** Convert definitions → ECS components

```rust
use bevy::prelude::*;

// Definition (from YAML)
pub struct BiomeDefinition { /* ... */ }

// Runtime Component (in ECS)
#[derive(Component)]
pub struct Biome {
    pub id: BiomeId,
    pub name: String,
    pub group: BiomeGroup,
    pub climate: ClimateRange,
}

// Registration
pub fn register_biomes(
    definitions: Vec<BiomeDefinition>,
    world: &mut World,
) {
    for def in definitions {
        // Create entity with components
        world.spawn((
            Biome {
                id: BiomeId::from_str(&def.id),
                name: def.properties.name,
                group: def.properties.group,
                climate: def.properties.climate,
            },
            BiomeEcology {
                flora: def.properties.ecology.flora,
                fauna: def.properties.ecology.fauna,
            },
            BiomeResources {
                resources: def.properties.ecology.resources,
            },
        ));
    }
}
```

---

### Phase 6: Runtime Access

**Purpose:** Fast component queries during simulation

```rust
// Query biomes by climate
pub fn find_biomes_by_temperature(
    biomes: Query<(&Biome, &BiomeId)>,
    target_temp: f32,
) -> Vec<BiomeId> {
    biomes
        .iter()
        .filter(|(biome, _)| {
            biome.climate.temperature.contains(target_temp)
        })
        .map(|(_, id)| *id)
        .collect()
}

// System that uses biomes
pub fn spawn_flora_system(
    mut commands: Commands,
    biomes: Query<(&Biome, &BiomeEcology, &Transform)>,
    time: Res<Time>,
) {
    for (biome, ecology, transform) in biomes.iter() {
        for flora_entry in &ecology.flora {
            if should_spawn_flora(flora_entry, &time) {
                spawn_flora(&mut commands, flora_entry, transform.translation);
            }
        }
    }
}
```

---

### Phase 7: Save Serialization

**Purpose:** Persist world state to disk

```rust
use bincode;
use flate2::write::GzEncoder;

#[derive(Serialize, Deserialize)]
pub struct SaveData {
    pub version: u32,
    pub timestamp: u64,
    pub world_seed: u64,
    pub tick_count: u64,
    
    // Entity data
    pub agents: Vec<AgentSaveData>,
    pub world_tiles: Vec<TileSaveData>,
    pub items: Vec<ItemSaveData>,
    
    // Metadata
    pub mod_list: Vec<ModInfo>,
    pub checksum: u64,
}

pub fn save_world(world: &World, path: &Path) -> Result<(), SaveError> {
    // 1. Extract data from ECS
    let save_data = extract_save_data(world)?;
    
    // 2. Serialize to binary
    let bytes = bincode::serialize(&save_data)?;
    
    // 3. Compress
    let mut encoder = GzEncoder::new(Vec::new(), Compression::default());
    encoder.write_all(&bytes)?;
    let compressed = encoder.finish()?;
    
    // 4. Write to disk
    std::fs::write(path, compressed)?;
    
    Ok(())
}

pub fn load_world(path: &Path) -> Result<SaveData, SaveError> {
    // 1. Read from disk
    let compressed = std::fs::read(path)?;
    
    // 2. Decompress
    let mut decoder = GzDecoder::new(&compressed[..]);
    let mut bytes = Vec::new();
    decoder.read_to_end(&mut bytes)?;
    
    // 3. Deserialize
    let save_data: SaveData = bincode::deserialize(&bytes)?;
    
    // 4. Validate version
    if save_data.version != CURRENT_SAVE_VERSION {
        return Err(SaveError::VersionMismatch {
            expected: CURRENT_SAVE_VERSION,
            found: save_data.version,
        });
    }
    
    // 5. Validate checksum
    let computed_checksum = compute_checksum(&save_data);
    if computed_checksum != save_data.checksum {
        return Err(SaveError::CorruptedData);
    }
    
    Ok(save_data)
}
```

---

### Phase 8: Asset Bundle Compilation

**Purpose:** Pre-compile assets for fast loading

```rust
use rkyv::{Archive, Serialize, Deserialize};

#[derive(Archive, Serialize, Deserialize)]
pub struct AssetBundle {
    pub version: u32,
    pub assets: HashMap<AssetId, AssetData>,
}

pub fn compile_asset_bundle(
    content_dir: &Path,
    output: &Path,
) -> Result<(), BundleError> {
    let mut bundle = AssetBundle {
        version: ASSET_VERSION,
        assets: HashMap::new(),
    };
    
    // 1. Collect all assets
    for entry in WalkDir::new(content_dir) {
        let entry = entry?;
        if entry.file_type().is_file() {
            let asset_data = load_asset(entry.path())?;
            let asset_id = AssetId::from_path(entry.path());
            bundle.assets.insert(asset_id, asset_data);
        }
    }
    
    // 2. Serialize with rkyv (zero-copy)
    let bytes = rkyv::to_bytes::<_, 256>(&bundle)?;
    
    // 3. Write bundle
    std::fs::write(output, bytes)?;
    
    Ok(())
}

pub fn load_asset_bundle(path: &Path) -> Result<&ArchivedAssetBundle, BundleError> {
    // Memory-map the file
    let file = File::open(path)?;
    let mmap = unsafe { Mmap::map(&file)? };
    
    // Zero-copy access
    let archived = unsafe {
        rkyv::archived_root::<AssetBundle>(&mmap[..])
    };
    
    Ok(archived)
}
```

---

## Format Specifications

### YAML Content Schema

```yaml
# Schema version
$schema: "https://duskbourne.dev/schemas/content/v1"

# All content files must have:
required:
  - id          # Unique identifier (string)
  - version     # Schema version (integer)
  - metadata    # Author, date, tags
  - properties  # Type-specific data

# Example for biomes
biome:
  id: string (unique, snake_case)
  version: integer (>= 1)
  metadata:
    author: string
    created: date (YYYY-MM-DD)
    tags: array<string>
  properties:
    name: string
    group: enum(BiomeGroup)
    climate: ClimateRange
    ecology: Ecology
```

### RON Config Schema

```ron
// All config files must deserialize to a Rust struct
// Type safety enforced at compile time

SimulationConfig(
    version: u32,
    tick_system: TickConfig,
    agent_system: AgentConfig,
    world_system: WorldConfig,
    pathfinding: PathfindingConfig,
    performance: PerformanceConfig,
)
```

### Binary Save Format

```
┌─────────────────────────────────────┐
│ Header (64 bytes)                   │
├─────────────────────────────────────┤
│ - Magic number (4 bytes): "DUSK"   │
│ - Version (4 bytes): u32            │
│ - Timestamp (8 bytes): u64          │
│ - Checksum (8 bytes): u64           │
│ - Compressed size (8 bytes): u64    │
│ - Uncompressed size (8 bytes): u64  │
│ - Reserved (24 bytes)               │
├─────────────────────────────────────┤
│ Compressed Data (variable)          │
├─────────────────────────────────────┤
│ - World metadata                    │
│ - Entity data (agents, tiles)       │
│ - Item data                         │
│ - Mod list                          │
└─────────────────────────────────────┘
```

---

## Mod System Architecture

### Mod Discovery

```rust
pub fn discover_mods(mods_dir: &Path) -> Result<Vec<ModManifest>, ModError> {
    let mut manifests = Vec::new();
    
    for entry in std::fs::read_dir(mods_dir)? {
        let entry = entry?;
        if entry.file_type()?.is_dir() {
            let manifest_path = entry.path().join("manifest.yaml");
            if manifest_path.exists() {
                let manifest = load_manifest(&manifest_path)?;
                manifests.push(manifest);
            }
        }
    }
    
    Ok(manifests)
}
```

### Dependency Resolution

```rust
pub fn resolve_dependencies(
    manifests: &[ModManifest],
) -> Result<Vec<String>, ModError> {
    // Topological sort based on dependencies
    let mut graph = DependencyGraph::new();
    
    for manifest in manifests {
        graph.add_node(&manifest.id);
        for dep in &manifest.compatibility.dependencies {
            graph.add_edge(&manifest.id, &dep.id);
        }
    }
    
    // Check for cycles
    if graph.has_cycle() {
        return Err(ModError::CircularDependency);
    }
    
    // Sort by load_order, then dependencies
    let mut sorted = graph.topological_sort()?;
    sorted.sort_by_key(|id| {
        manifests
            .iter()
            .find(|m| m.id == *id)
            .map(|m| m.load_order)
            .unwrap_or(0)
    });
    
    Ok(sorted)
}
```

### Content Override System

```rust
pub enum OverrideStrategy {
    Replace,    // Completely replace base content
    Merge,      // Merge with base content
    Patch,      // Apply specific changes
}

pub struct ContentRegistry {
    biomes: HashMap<String, BiomeDefinition>,
    items: HashMap<String, ItemDefinition>,
    // ... other content types
}

impl ContentRegistry {
    pub fn apply_mod(&mut self, mod_content: ModContent) {
        for (id, biome) in mod_content.biomes {
            match biome.override_strategy {
                OverrideStrategy::Replace => {
                    self.biomes.insert(id, biome.definition);
                }
                OverrideStrategy::Merge => {
                    if let Some(base) = self.biomes.get_mut(&id) {
                        base.merge(biome.definition);
                    } else {
                        self.biomes.insert(id, biome.definition);
                    }
                }
                OverrideStrategy::Patch => {
                    if let Some(base) = self.biomes.get_mut(&id) {
                        base.apply_patch(biome.patch);
                    }
                }
            }
        }
    }
}
```

---

## Versioning & Migration

### Content Versioning

```yaml
# Version 1
biome:
  id: boreal_forest
  version: 1
  properties:
    temperature_range: [-10, 15]

# Version 2 (breaking change)
biome:
  id: boreal_forest
  version: 2
  properties:
    climate:
      temperature:
        min: -10
        max: 15
```

### Migration System

```rust
pub trait ContentMigration {
    fn from_version(&self) -> u32;
    fn to_version(&self) -> u32;
    fn migrate(&self, old_data: Value) -> Result<Value, MigrationError>;
}

pub struct BiomeMigration_1_to_2;

impl ContentMigration for BiomeMigration_1_to_2 {
    fn from_version(&self) -> u32 { 1 }
    fn to_version(&self) -> u32 { 2 }
    
    fn migrate(&self, mut old_data: Value) -> Result<Value, MigrationError> {
        // Extract old temperature_range
        let temp_range = old_data["properties"]["temperature_range"]
            .as_array()
            .ok_or(MigrationError::InvalidFormat)?;
        
        // Create new climate structure
        old_data["properties"]["climate"] = json!({
            "temperature": {
                "min": temp_range[0],
                "max": temp_range[1],
            }
        });
        
        // Remove old field
        old_data["properties"]
            .as_object_mut()
            .unwrap()
            .remove("temperature_range");
        
        old_data["version"] = json!(2);
        
        Ok(old_data)
    }
}

pub fn load_with_migration(path: &Path) -> Result<BiomeDefinition, LoadError> {
    let content = std::fs::read_to_string(path)?;
    let mut data: Value = serde_yaml::from_str(&content)?;
    
    let version = data["version"].as_u64().unwrap_or(1) as u32;
    
    // Apply migrations
    let migrations = get_migrations::<BiomeDefinition>();
    for migration in migrations {
        if migration.from_version() == version {
            data = migration.migrate(data)?;
        }
    }
    
    // Deserialize final version
    let biome: BiomeDefinition = serde_json::from_value(data)?;
    Ok(biome)
}
```

### Save File Versioning

```rust
pub const SAVE_VERSION: u32 = 1;

pub fn load_save_with_migration(path: &Path) -> Result<SaveData, SaveError> {
    let save_data = load_raw_save(path)?;
    
    match save_data.version {
        1 => Ok(save_data),
        0 => migrate_save_0_to_1(save_data),
        v => Err(SaveError::UnsupportedVersion(v)),
    }
}
```

---

## Performance Optimization

### Lazy Loading

```rust
pub struct LazyAsset<T> {
    path: PathBuf,
    data: Option<Arc<T>>,
}

impl<T: DeserializeOwned> LazyAsset<T> {
    pub fn get(&mut self) -> Result<Arc<T>, LoadError> {
        if self.data.is_none() {
            let content = std::fs::read_to_string(&self.path)?;
            let data: T = serde_yaml::from_str(&content)?;
            self.data = Some(Arc::new(data));
        }
        Ok(self.data.as_ref().unwrap().clone())
    }
}
```

### Caching Strategy

```rust
pub struct ContentCache {
    biomes: LruCache<String, Arc<BiomeDefinition>>,
    items: LruCache<String, Arc<ItemDefinition>>,
    max_size: usize,
}

impl ContentCache {
    pub fn get_biome(&mut self, id: &str) -> Option<Arc<BiomeDefinition>> {
        self.biomes.get(id).cloned()
    }
    
    pub fn insert_biome(&mut self, id: String, biome: Arc<BiomeDefinition>) {
        self.biomes.put(id, biome);
    }
}
```

### Parallel Loading

```rust
use rayon::prelude::*;

pub fn load_all_biomes_parallel(dir: &Path) -> Result<Vec<BiomeDefinition>, LoadError> {
    let paths: Vec<_> = std::fs::read_dir(dir)?
        .filter_map(|e| e.ok())
        .map(|e| e.path())
        .collect();
    
    let biomes: Result<Vec<_>, _> = paths
        .par_iter()
        .map(|path| load_biome(path))
        .collect();
    
    biomes
}
```

---

## Implementation Details

### Error Handling

```rust
#[derive(Debug, thiserror::Error)]
pub enum LoadError {
    #[error("IO error: {0}")]
    Io(#[from] std::io::Error),
    
    #[error("YAML parse error in {file}: {error}")]
    YamlParse {
        file: PathBuf,
        error: String,
    },
    
    #[error("Validation error: {0}")]
    Validation(String),
    
    #[error("Missing dependency: {0}")]
    MissingDependency(String),
    
    #[error("Circular dependency detected")]
    CircularDependency,
}
```

### Logging & Diagnostics

```rust
use tracing::{info, warn, error, debug};

pub fn load_content() -> Result<ContentRegistry, LoadError> {
    info!("Loading base content...");
    let base = load_base_content()?;
    info!("Loaded {} biomes, {} items", base.biomes.len(), base.items.len());
    
    info!("Discovering mods...");
    let mods = discover_mods("mods/")?;
    info!("Found {} mods", mods.len());
    
    for mod_manifest in &mods {
        debug!("Loading mod: {}", mod_manifest.name);
        // ...
    }
    
    Ok(base)
}
```

### Testing Strategy

```rust
#[cfg(test)]
mod tests {
    use super::*;
    
    #[test]
    fn test_biome_loading() {
        let biome = load_biome(Path::new("test_data/boreal.yaml")).unwrap();
        assert_eq!(biome.id, "boreal_forest");
        assert_eq!(biome.properties.group, BiomeGroup::Forest);
    }
    
    #[test]
    fn test_mod_override() {
        let mut registry = ContentRegistry::new();
        registry.load_base_content().unwrap();
        
        let mod_content = load_mod("test_mods/override_test").unwrap();
        registry.apply_mod(mod_content);
        
        let biome = registry.get_biome("boreal_forest").unwrap();
        assert_eq!(biome.properties.name, "Modified Boreal Forest");
    }
    
    #[test]
    fn test_save_load_roundtrip() {
        let original = create_test_world();
        save_world(&original, Path::new("test.save")).unwrap();
        let loaded = load_world(Path::new("test.save")).unwrap();
        assert_eq!(original, loaded);
    }
}
```

---

## Summary

### Data Flow at a Glance

```
YAML (human) → Rust structs (validated) → ECS components (runtime) → Binary (saves)
     ↑                                                                      ↓
   Mods (override)                                              Asset bundles (compiled)
```

### Key Takeaways

1. **YAML for content** - Human-readable, moddable, version-controlled
2. **RON for config** - Type-safe, Rust-native, developer-friendly
