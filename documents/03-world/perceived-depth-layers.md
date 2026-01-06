# Perceived Depth: Stacked 2D Layers & Descent Mechanics

## Purpose & Narrative Role

Adds logical strata without 3D heresy. Depths birth forbidden lore, Scars pierce layers (Cognitive Pressure *1.5), clans mine Abyssal Crystals.

## Core Concept

World = vec![Layer; 8] (0 surface, -1 to -7 depths). Connectors (ramps/caves) allow descent. Biome-aware connector placement (volcanic → Lava Tubes, fungal → Root Webs).

## Quantified Properties

Layer Count: 8

Light Decay: 1.0 → 0.1 at -7

Temp/Moist Modifiers: Temp -2–5°C per layer; moist +0.1–0.3

Connector Density: 1–5% tiles/layer; biome-biased placement

## Environmental Effects

Underground Biomes: Fungal Depths, Lava Tubes

Hazards: Oxygen decay, deeper layers

Magic Flux: +0.2–0.5 per layer; Scars +1.0

Ecosystem: Endemic horrors, rare ores

## Implementation in Generation Pipeline

Extrude layers from surface; apply depth offsets + noise.

Assign biomes, biome-aware connector walks.

Apply tints; dynamic lighting for hazards (oscillating RGB).

Batch tile renders with shaders; parallel updates via Rust (wgpu + Rayon).

## Examples

Surface forest → -1 cave → dim rocky tiles, light 0.7, +0.2 magic.

Deep Scar -5 → glitches, random teleports 5%/tick.

## Player Experience Goals

Limited sight breeds paranoia; loot rewards, agents return scarred.
