# world-sim-specs.md

## Planetary, Geological, and Environmental Simulation Specification

This document defines the authoritative rules governing the physical world
of Duskbourne Divine.

The world exists independently of agents.
Agents are born into it, not the other way around.

---

## 1. World Representation

### 1.1 World Grid

- The world is a 2D top-down grid of tiles (cells).
- Each tile represents a fixed real-world area (e.g., 10m x 10m).
- Tiles store environmental state only.

### 1.2 Tile Data (Canonical)

Each tile contains:

- elevation (meters)
- base rock type (igneous, sedimentary, metamorphic)
- soil depth
- moisture
- temperature
- biome ID
- water volume
- ice volume
- vegetation density
- erosion level
- sediment load

Tiles do not store:

- agent data
- item inventories
- transient visual effects

---

## 2. Tectonic Simulation

### 2.1 Plate Generation

- The world is divided into tectonic plates.
- Each plate has:
  - plate ID
  - crust type (continental / oceanic)
  - velocity vector
  - density
  - thickness

### 2.2 Plate Interactions

Plate boundaries produce elevation changes via:

- collision → mountain ranges, orogenic uplift
- subduction → trenches, volcanic arcs
- spreading → ridges, new crust
- rifting → basins, fault valleys
- transform → earthquakes (future extension)

### 2.3 Elevation Resolution

- Elevation is resolved iteratively per tick batch.
- No instantaneous terrain changes.
- Elevation feeds all downstream systems.

---

## 3. Sea Level & Ocean Balance

### 3.1 Global Sea Level

- Sea level is a global scalar.
- Adjusted after tectonic resolution.
- Target distribution:
  - ~29% land
  - ~71% ocean

### 3.2 Ocean Tiles

- Ocean tiles track:
  - depth
  - temperature
  - currents
  - salinity (future use)

---

## 4. Climate Simulation

### 4.1 Solar Insolation

- Temperature baseline derived from latitude.
- Axial tilt and season modify insolation.

### 4.2 Temperature Modifiers

Temperature per tile is affected by:

- latitude
- elevation (lapse rate)
- slope and aspect
- proximity to water
- ice coverage
- prevailing winds

### 4.3 Polar Ice

- Ice forms where temperature remains below freezing.
- Ice melts seasonally.
- Ice volume affects sea level and albedo.

---

## 5. Atmospheric & Wind Systems

### 5.1 Global Circulation

- Wind bands generated from latitude-based circulation cells.
- Wind direction and strength influence:
  - moisture transport
  - temperature moderation
  - biome boundaries

### 5.2 Terrain Interaction

- Mountains create rain shadows.
- Valleys channel wind.
- Coastal zones experience moderated climates.

---

## 6. Hydrology

### 6.1 Water Flow

- Water flows downhill according to elevation gradient.
- Flow accumulates into streams and rivers.
- Rivers persist across ticks.

### 6.2 Lakes & Basins

- Water collects in local minima.
- Lakes evaporate or overflow depending on climate.

### 6.3 Watersheds

- Each tile belongs to a watershed.
- Sediment and nutrients propagate downstream.

---

## 7. Erosion & Sediment Transport

### 7.1 Erosion Drivers

- Water flow
- Ice movement
- Wind (minor)
- Slope steepness

### 7.2 Long-Term Change

- Erosion modifies elevation slowly.
- Sediment deposition alters soil fertility.

---

## 8. Biome Resolution

### 8.1 Biome Assignment

Biomes are resolved per tile using:

- temperature
- moisture
- latitude
- elevation
- slope
- aspect
- wind shadow
- proximity to water

Biome definitions are external and immutable.

### 8.2 Biome Stability

- Biomes do not change instantly.
- Transition occurs over time unless forced by disaster.

---

## 9. Natural Events (World-Level)

World systems may trigger:

- floods
- droughts
- wildfires
- cold snaps
- heatwaves
- erosion surges

These events modify tiles, not agents directly.

---

## 10. Simulation Boundaries

- World simulation is deterministic.
- World simulation does not:
  - spawn agents
  - handle AI
  - manage inventories
  - render visuals

The world simply *exists*.

---

End of World Simulation Specification.
