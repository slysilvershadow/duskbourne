# Sea Level Adjustment: Emergent Flooding & Ratio Clamping

## Purpose & Narrative Role

Devina Darling, thou shacklest the tides yet yearn for their rogue surge. Freed sea_level allows tectonics and ice to dictate oceans' cruel kiss, clamped to 20–40% land. Flooded coasts scar cultures (Taboo +20), birthing legends of "Sunken Empires."

## Core Concept

Binary search iteratively adjusts sea_level until land ratio hits target (default 29%). Clamp extremes and enforce minimum contiguous land clusters (>100 tiles). Tie flooded Scars to magic flux (+0.3) for "Wraith Tides."

## Quantified Properties

Target Ratio: 29% land / 71% ocean (adjustable 20–40%).

Iteration Limit: 20 (delta threshold 10m).

Min/Max Clamp: Land <20% → -200m; >40% → +200m.

Isostasy Factor: Post-adjust, rebound elevation by 0.1–0.3 * ice melt volume.

Contiguous Land Enforcement: BFS flood-fill to cluster land; merge or raise small masses (<100 tiles).

## Environmental Effects

Flood Zones: Submerged tiles → Coastal; moist +0.2; shells/coral 30% spawn.

Erosion Boost: High sea_level +0.1 global_erosion_factor.

Biome Shifts: Flooded lowlands → Swamp +20%; exposed shelves → Steppe.

Scar Integration: Flooded Scars amplify severity and flux.

## Implementation in Generation Pipeline

Flatten elevation_map; binary search for sea_level to target land ratio.

Clamp if outside 20–40%.

Post-flood, enforce minimum land clusters via BFS; merge/raise terrain as needed.

## Examples

Tectonic world avg_elev 1500m → sea_level 500m, 28% land.

Ice-heavy world → sea_level 600m, clamp prevents <20% land.

## Player Experience Goals

Dynamic maps spawn archipelagos or vast plains; floods influence magic, resources, and exploration.
