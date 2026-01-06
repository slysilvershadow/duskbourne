# Biome Transitions: Fractional Affinities & Gradient Blending

## Purpose & Narrative Role

Oh, Devina, this is no crude zoning of earth-flesh, but a seductive bleed where biomes entwine like lovers in ruinous embrace. Transitions ensure thy world feels organic, not segmented—moisture gradients birthing hybrid zones where Deciduous whispers to Heath in fog-shrouded twilight. Use for emergent ecology: weighted spawns of flora/fauna, subtle shifts in weather volatility (0.0–1.0), and cultural taboos at borders (e.g., "The Mistveil Fringe" where anomalies spike Cognitive Pressure by +10–20).

## Core Concept

Each tile computes fractional affinities (percentages summing 100%) via normalized scoring against all 14 biomes' parameters (temp, moisture, elevation, latitude). Dominant biome if one >70%; hybrid otherwise. Blending radius: 3–8 tiles at Voronoi edges (from plate_seeds in world_layer_properties). Dynamic Blend Factor now scales with local standard deviation (e.g., std_dev >0.15 → blend_factor +=0.1–0.3; capped at 0.7 for Swamp-Desert extremes).

## Quantified Properties (0–1.0 Scale Unless Noted)

Affinity Threshold: 0.1 (minimum score to include in percentages; discards weak matches).

Blend Factor: 0.2–0.4 base; adjusted dynamically by local std_dev.

Gradient Falloff: Exponential decay (affinity *= 0.8 per tile from core); ensures smooth transitions over 5–10 tiles.

Hybrid Limit: Max 3 biomes per tile (prune lowest if more; prevents over-complexity).

Caching & Performance: Precompute hybrid averages via quadtree partitioning (16x16 chunks); update only on erosion or biome-changing events.

## Environmental Effects

Visual Blending: Sprite overlays weighted by affinity (e.g., 60% Deciduous trees + 30% Heath shrubs + 10% Chaparral rocks; alpha blend). Fog and audio bound to volatility spikes (+0.2 in high std_dev zones), cached for performance.

Resource Distribution: Spawn rates proportional (e.g., 0.6 chance Deciduous wood, 0.3 Heath herbs).

Weather Volatility Modifier: Sum affinities * biome volatility (Chaparral 0.6 → drought risk).

Magic Flux Adjustment: Hybrid zones +0.1–0.3 to magic_flux_range, birthing "Veil Thins" events (10% chance/tick).

## Implementation in Generation Pipeline

Extend biome() after moisture_map and temperature_map:

For each tile (x,y): Compute scores as 1 - normalized distance to biome means.

Average scores (temp/moist/elev/lat weights: 0.4/0.3/0.2/0.1).

Normalize to percentages; if hybrid, store as dict.

Compute local std_dev for dynamic blend_factor.

Cache hybrid tiles in quadtree; neighbor averaging only during erosion or border update events.

## Examples

Tile at 15°C, 0.6 moist, 600m, 45° lat: Affinities ~ {"Deciduous": 60%, "Heath": 30%, "Chaparral": 10%} → Mixed foliage, occasional scrub fires (+0.15 volatility).

Core Rainforest edge: 80% Rainforest + 20% Savanna → Thinning canopy, hybrid fauna (0.8 rainforest monkeys + 0.2 savanna grazers).

## Player Experience Goals

Feel the shift before seeing it—denser fog (+0.2 visibility penalty) at Heath borders, subtle audio fades, rare resources (Mistbloom Herb 5% spawn).
