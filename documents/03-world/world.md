# World Info

**🌿 Resources**

|-------|-------------------|---------------------------------------------------------------|

| **#** | **Category**      | **Use Case / Notes**                                          |
|-------|-------------------|---------------------------------------------------------------|
| 01    | Tree              | Wood, fuel, tools, structures, sap                            |
| 02    | Bush              | Berries, small game shelter, thorns, herbal use               |
| 03    | Flower            | Aesthetics, alchemy, decoration, rituals                      |
| 04    | Stone             | Building, tools, weapon heads, terrain shaping                |
| 05    | Gemstone          | Rare crafting, enchantments, jewelry, magic channels          |
| 06    | Metal             | Armor, weapons, tools, currency                               |
| 07    | Mineral Deposit   | Salt, sulfur, chalk, crystals, non-metal industrial uses      |
| 08    | Fruit             | Food, seeds, trade, brewing                                   |
| 09    | Vegetable         | Sustenance, farming, medicine                                 |
| 10    | Fungus            | Poison, food, glow, unique spore mechanics                    |
| 11    | Herb              | Potions, medicine, magic, seasoning                           |
| 12    | Resin/Sap         | Glue, firestarter, incense, medicine                          |
| 13    | Insect/Creature   | Protein, exotic uses, bait, reagents                          |
| 14    | Water Source      | Drinking, irrigation, purification, ecosystem core            |
| 15    | Clay/Soil Type    | Pottery, building, pigments, agriculture                      |
| 16    | Fiber Source      | Cloth, rope, nets, weaving, string instruments                |
| 17    | Fuel Source       | Heat, blacksmithing, cooking, signaling                       |
| 18    | Wax               | Candles, sealants, waterproofing, magical inscribing          |
| 19    | Shell             | Jewelry, tools, charms, lime for soil and mortar              |
| 20    | Coral             | Magical reagent, decoration, lime source, marine health       |
| 21    | Bone              | Tools, weapons, rituals, fertilizer, carving                  |
| 22    | Feather           | Arrows, fletching, pillows, ceremonial wear, quills           |
| 23    | Hide/Leather      | Clothing, armor, tents, bags, containers                      |
| 24    | Scale/Carapace    | Armor, tools, rare materials, trophies                        |
| 25    | Mud/Peat          | Insulation, low-tech bricks, fertilizer, fuel                 |
| 26    | Ice/Permafrost    | Cooling, preservation, rare flora/fungi, barriers             |
|-------|-------------------|---------------------------------------------------------------|

**Biomes**

For complete biome definitions including temperature ranges, latitude, moisture, elevation, and group classifications, see the authoritative reference:

📖 **[Biome Definitions](./biomes.md)**

The biome system includes 14 distinct biomes organized into 6 groups:

- **Forests**: Boreal Forest, Deciduous Forest, Rainforest
- **Grasslands**: Steppe, Savanna
- **Deserts**: Polar Desert, Semi-Arid Desert, Sand Desert
- **Wetlands**: Swamp
- **Highlands**: Tundra, Heath
- **Rocklands**: Chaparral
- **Coastal**: Ocean, Coastal

Each biome is defined by precise environmental parameters and contains unique flora, fauna, and resources appropriate to its conditions.

**Properties**

```rust
use std::collections::HashMap;

pub struct ResourceProperties {
    pub properties: HashMap<String, ResourceProperty>,
}

#[derive(Debug, Clone)]
pub struct ResourceProperty {
    pub biome_affinity: f32,
    pub abundance: Abundance,
    pub extraction_difficulty: f32,
    pub seasonal_variation: bool,
}

pub const RESOURCE_PROPERTIES: &[(&str, ResourceProperty)] = &[
    "id": str,                                        # Unique identifier (e.g., "iron_ore", "bluecap_mushroom")
    "type": str,                                      # General category: (e.g., "Fungus", "Resin", "Fruit", etc.)
    "biomes": list[str],                              # Biomes where the resource naturally occurs
    "rarity": str,                                    # One of: "Abundant", "Common", "Uncommon", "Rare", "Mythic"
    "foraging_difficulty": int,                       # 1 (trivial) to 10 (extreme)
    "harvest_method": list[str],                      # "pick", "dig", "mine", "chop", "tap", "trap", "bleed", etc.
    "yield": str,                                     # "Sparse", "Moderate", "Lush", "Variable"
    "seasonality": list[str],                         # e.g., ["Spring", "Fall"] or ["Year-Round"]
    "regrowth_time_days": int | None,                 # Days to regrow (None if non-renewable)
    "toxicity_level": str,                            # "None", "Mild", "Toxic", "Deadly"
    "edibility": str,                                 # "Edible", "Inedible", "Medicinal", "Psychoactive", "Poisonous"
    "magic_affinity": list[str],                      # Affinities: "Fire", "Water", "Dream", "Decay", etc.
    "crafting_uses": list[str],                       # e.g., "Potion", "Elixir", "Tool", "Fuel", "Ink", "Talisman"
    "weight_kg": float,                               # Per unit
    "base_value": float,                              # Trade value (adjusted by scarcity)
    "temperature_range_C": tuple[float, float],       # Min/max viable temperature
    "moisture_range": tuple[float, float],            # Min/max moisture, scale 0.0–1.0
    "elevation_range_m": tuple[int, int],             # Viable elevation range
    "soil_preferences": list[str],                    # e.g., ["Loam", "Clay", "Peat"]
    "flammability": str,                               # "None", "Low", "Moderate", "High"
    "luminosity": float,                              # Light emission, if any (0.0 = none)
    "cultural_significance": list[str],               # "Sacred", "Forbidden", "Ceremonial", "Currency", "Heirloom"
    "resource_tags": list[str],                       # Keywords: "Metallic", "Fungal", "Medicinal", "Aromatic", "Fuel", etc.
    "symbiotic_relationships": list[str],             # Other resources or entities it coexists with
    "depletion_risk": str,                            # "None", "Recoverable", "Endangered", "Extinct if Overharvested"
}

tile_properties = {
    "x": int,
    "y": int,
    "elevation_m": float,                             # Elevation in meters
    "moisture": float,                                # 0.0 (arid) to 1.0 (saturated)
    "temperature_C": float,                           # Average temperature in Celsius
    "biome": str,                                     # Biome classification (e.g., "Taiga", "Swamp", "Savanna")
    "tile_type": str,                                 # e.g., "Plains", "Mountain", "Shore", "Valley"
    
    "continent_id": int,
    "region_id": int,

    "has_river": bool,
    "river_size": str | None,                         # "Trickle", "Stream", "River", "Delta", None if dry

    "plate_id": int,
    "plate_type": str,                                # "continental" or "oceanic"
    "collision_age_mya": float,                       # Million years since last tectonic event
    "uplift_rate": float,                             # Tectonic vertical movement per unit time
    "volcanic_activity": float,                       # 0.0 (dormant) to 1.0 (hyperactive)

    "soil_type": str,                                 # "Clay", "Sand", "Loam", "Peat", "Silt"
    "fertility_index": float,                         # 0.0 (infertile) to 1.0 (very fertile), based on many factors
    "flora_density": float,                           # 0.0 (barren) to 1.0 (lush)
    "fauna_density": float,                           # 0.0 (lifeless) to 1.0 (teeming)
    "biodiversity_score": float,                      # Composite ecological diversity

    "pollution_level": float,                         # 0.0 (clean) to 1.0 (polluted)
    "erosion_level": float,                           # 0.0 (stable) to 1.0 (highly eroded)
    "desertification_risk": float,                    # 0.0 to 1.0 likelihood if unchecked

    "magic_flux": float,                              # Ambient mana, 0.0 to 1.0
    "leyline_presence": bool,                         # True if a leyline intersects tile

    "cultural_tags": list[str],                       # e.g., ["Sacred", "Ancient Battlefield", "Burial Ground"]
    "land_use": str,                                  # "Unsettled", "Farming", "Urban", "Sacred", "Mining", etc.
    "historical_sites": list[str],                    # e.g., ["Ruins", "Monument", "Old Temple"]
    "claimed_by": str | None,                         # Faction name or None
}

biome_properties = {
    "name": str,                                      # e.g., "Boreal Forest"
    "temperature_range_celsius": tuple,               # (min_temp, max_temp)
    "precipitation_level": str,                       # "Arid", "Semi-Arid", "Moderate", "Wet", "Rainy"
    "elevation_range_meters": tuple,                  # (min_elev, max_elev)
    
    "dominant_soil_types": list[str],                 # e.g., ["Loam", "Clay", "Podzol"]
    "flora_density": float,                           # 0.0 (sparse) to 1.0 (lush)
    "fauna_density": float,                           # 0.0 (few animals) to 1.0 (teeming)
    
    "supports_rivers": bool,                          # True if rivers can flow here
    
    "seasonal_variations": list[str],                 # e.g., ["Spring Bloom", "Winter Freeze"]
    "weather_patterns": list[str],                    # e.g., ["Snow", "Fog", "Thunderstorms"]
    
    "magic_flux_range": tuple,                        # (min_flux, max_flux) ambient magic
    
    "color_palette": list[str],                       # Hex colors or names, for visual theme
    
    "common_terrain_features": list[str],             # e.g., ["Bog", "Cliffs", "Caves"]
    "available_resources": list[str],                 # Resource IDs found here
    
    "foraging_richness": str,                         # "Scarce", "Moderate", "Abundant"
    
    "visibility": str,                                # "Open", "Mixed", "Dense" (affects sight & navigation)
    "travel_difficulty": int,                         # 1 (easy) to 10 (arduous)
    
    "cultural_significance_tags": list[str],          # e.g., ["Haunted", "Sacred", "Frontier", "Ancestral"]
    "natural_hazards": list[str],                     # e.g., ["Quicksand", "Carnivorous Plants", "Flash Floods"]
    
    "inspiration_tags": list[str]                     # e.g., ["Taiga", "Mythic Forest", "Savage Garden"]
}

world_layer_properties = {
    "seed": int,                                      # World generation random seed
    "height": int,                                    # Map height in tiles
    "width": int,                                     # Map width in tiles
    
    "mantle_convection": float,                       # Intensity of mantle movement (0.0–1.0)
    "tectonic_plates_count": int,                     # Number of plates shaping the world
    
    "avg_elevation_m": float,                         # Mean elevation across all tiles (meters)
    "ice_coverage_ratio": float,                      # Fraction of world covered by ice (0.0–1.0)
    "sea_level": float,                               # Sea level elevation
    
    "global_wind_strength": float,                    # Average wind force (0.0–1.0)
    "global_moisture": float,                         # Average humidity/moisture (0.0–1.0)
    "river_coverage_ratio": float,                    # Fraction of land with rivers
    
    "global_erosion_factor": float,                   # Intensity of erosion shaping terrain
    "average_soil_fertility": float,                  # Soil richness across land
    
    "biome_count": int,                               # Number of unique biome types generated
    
    "resources": dict,                                # All resources distributed {resource_id: properties}
    "lifeforms": dict,                                # All life forms present {life_id: properties}
    
    "climate_modifier": float,                        # Global climate influence (e.g. warming/cooling)
    "weather_volatility": float,                      # Measure of weather unpredictability
    
    "tiles": list[list[dict]],                        # 2D grid of tile property dicts
    "biome_map": list[list[str]],                     # 2D biome name map, aligns with tiles
    
    "resource_map": list[list[list[str]]],            # 2D grid with lists of resource IDs per tile
    "magic_field_map": list[list[float]],             # 2D map of ambient magic intensity per tile
    
    "temperature_map": list[list[float]],             # 2D temperature grid (°C)
    "moisture_map": list[list[float]],                # 2D moisture grid (0.0–1.0)
    
    "plate_seeds": list[tuple[int, int]],             # Coordinates where plates originate
    "plate_count": int,                               # Useful duplicate for validation
    
    "plate_drift_vectors": list[tuple[float, float]], # Movement vectors per plate
    
    "adjacent_plate_pairs": list[tuple[int, int]],    # Neighboring plate ID pairs
    
    "plate_types": list[str],                         # "continental" or "oceanic" per plate
    
    "collision_zones": list[tuple[int, int, float]],  # (x, y, severity) zones of tectonic collision
    
    "volcano_locations": list[tuple[int, int]],       # Volcano-prone tile coordinates
    
    "fault_lines": list[list[tuple[int, int]]],       # Coordinates tracing fault lines
    
    "river_sources": list[tuple[int, int]]            # River origin points
}
```

**Generation Functions**

```
 seed()
  Seed all random number generators for reproducible results.
  Returns: The seed used to initialize the random number generators.
    arrays()
  Initialize base arrays for all simulation layers. 
  Creates empty or default-filled NumPy arrays representing terrain, elevation, temperature, moisture, and other environmental properties.
  
 ***Terrain Formation***
 
    mantle()
  Compute mantle convection patterns as a vector field. 
  Simulates heat-driven convection currents within the mantle layer, used to influence tectonic plate motion.
    plates()
  Generate tectonic plates using Voronoi seed points.
  Defines tectonic plate regions on the map using randomly seeded Voronoi diagrams and assigns initial plate identifiers.
    vectors()
  Assign drift vectors to tectonic plates based on mantle convection. 
  Calculates the average mantle vector at each plate's center to determine the direction and magnitude of plate motion.
    motion()
  Simulate tectonic plate movement over time.
  Updates plate positions and their effect on the surface based on drift vectors, inertia, and collisions.
    interact()
  Resolve interactions between tectonic plates.
  Identifies boundary types (convergent, divergent, transform) and determines their geophysical consequences, such as uplift or subduction.
    subduct()
  Simulate subduction zones by lowering elevation at convergent boundaries.
  Mimics one plate sliding beneath another, contributing to trench formation, volcanoes, and crust recycling.
    uplift()
  Simulate crustal uplift from tectonic collisions and compressions.
  Raises terrain elevation in areas of convergent boundaries or continental collisions.
    elevation()
  Finalize and normalize elevation values across the world.
  Applies smoothing, scaling, and adjustments to elevation data to prepare for hydrology and climate calculations.

 ***Climate & Water***
 
    ice()
  Apply polar ice caps and glaciation based on latitude and elevation.
  Adds ice layers in cold regions, which affect albedo, climate, and water sources.
    melt()
  Simulate ice melt due to climate and seasonal temperatures.
  Converts ice to water, routes runoff into rivers, and alters moisture levels.
    isostasy()
  Simulate isostatic rebound based on changes in surface weight.
  Adjusts elevation dynamically due to melting ice or sediment deposition.

    ***Environmental Systems***
 
 volcano()
  Add volcanic activity along subduction zones and hot spots.
  Forms volcanoes by raising elevation and modifying local terrain. May also deposit fertile soil and geothermal heat.
    seafloor()
  Simulate oceanic crust formation and mid-ocean ridges.
  Generates bathymetric features like oceanic trenches and spreading centers.
    wind()
  Generate global wind patterns based on latitude and pressure gradients.
  Simulates prevailing winds, trade winds, and jet streams for use in moisture transport.
    moisture()
  Distribute atmospheric moisture across the world.
  Uses wind, elevation, and water proximity to simulate rainfall and humidity.
    rivers()
  Generate river paths based on elevation and runoff flow.
  Traces water from sources to ocean, carving channels and forming watersheds.
    erosion()
  Simulate erosion from water, wind, and gravity.
  Modifies elevation by removing material from high areas and depositing it in low ones.
    soil()
  Simulate soil formation and distribution.
  Generates fertile land based on parent rock, erosion, moisture, and climate.
  
    ***Ecology & Resources***
 
 biome()
  Assign biomes based on elevation, moisture, and temperature.
  Categorizes each tile into ecosystem types such as forest, desert, tundra, etc.
    resources()
  Distribute natural resources according to geology and biome.
  Places ores, minerals, plants, and rare materials in ecologically and geologically appropriate locations.
    life()
  Seed the world with life forms based on biome and resources.
  Simulates plant and animal population distributions with diversity and niches.
    climate()
  Calculate global climate variables and seasonal effects.
  Determines temperature, precipitation cycles, and long-term environmental trends.
    weather()
  Generate local weather patterns and daily fluctuations.
  Simulates dynamic systems like storms, droughts, blizzards, and heatwaves.
  
    ***Final Assembly***
 
 features()
  Add major geographic features like mountains, rivers, lakes, and canyons.
  Identifies and names significant terrain elements for map generation.
    build()
  Compile and finalize the world generation process.
 generate()
  Runs all stages of simulation in sequence to produce a complete, playable world map.

## See Also

- [Biome Definitions](./biomes.md) - Detailed biome classifications and parameters
- [Geology](./geology.md) - Rock types, strata, and geological realism
- [World Simulation Specs](./world-sim-specs.md) - Authoritative rules for tectonics and climate
- [Cycles](./cycles.md) - Time, seasons, and celestial events
- [Scar](./scar.md) - World scars and their effects
```
