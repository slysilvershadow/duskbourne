# Biome Definitions (All Values Must Be Preserved)

**Biome Placement Priority Rules:**

1. Elevation takes highest priority (highlands override others).
2. Latitude secondary (polar/arctic override temperate).
3. Moisture tertiary (wet overrides dry).
4. Temperature resolves ties.

**Overlap Resolutions:**

- Boreal Forest vs. Tundra: If latitude > 65°, Tundra; else Boreal.
- Deciduous Forest vs. Heath: If elevation > 800m, Heath; else Deciduous.
- Savanna vs. Sand Desert: If moisture > 0.45, Savanna; else Sand Desert.
- Coastal vs. Ocean: Coastal at elevation 0-10m near water; Ocean below -200m.
- Tundra vs. Steppe: Tundra at latitude > 60°; Steppe at lower latitudes with low moisture.

**Transition Zones:** Hybrid biomes form at boundaries (e.g., Boreal-Tundra mix at 50-65° latitude), with 50/50 resource distribution.

**Boreal Forest**

- **Group**: Forest
- Temp: -10 to 15°C
- Latitude: 50°–70°
- Moisture: 0.40–0.60
- Elevation: 200–1500m

**Deciduous Forest**

- **Group**: Forest
- Temp: 0 to 25°C
- Latitude: 30°–60°
- Moisture: 0.50–0.80
- Elevation: 0–1200m

**Rainforest**

- **Group**: Forest
- Temp: 24 to 30°C
- Latitude: 0°–15°
- Moisture: 0.80–1.00
- Elevation: 0–1000m

**Tundra**

- **Group**: Highland
- Temp: -30 to 5°C
- Latitude: 60°–80°
- Moisture: 0.20–0.50
- Elevation: 0–1000m

**Steppe**

- **Group**: Grassland
- Temp: -5 to 25°C
- Latitude: 40°–60°
- Moisture: 0.20–0.40
- Elevation: 200–1500m

**Savanna**

- **Group**: Grassland
- Temp: 20 to 30°C
- Latitude: 10°–20°
- Moisture: 0.30–0.60
- Elevation: 0–1200m

**Polar Desert**

- **Group**: Desert
- Temp: -50 to 0°C
- Latitude: 70°–90°
- Moisture: 0.00–0.20
- Elevation: 0–3000m

**Semi-Arid Desert**

- **Group**: Desert
- Temp: -5 to 20°C
- Latitude: 30°–50°
- Moisture: 0.10–0.30
- Elevation: 500–2000m

**Sand Desert**

- **Group**: Desert
- Temp: 20 to 45°C
- Latitude: 15°–30°
- Moisture: 0.00–0.15
- Elevation: 0–1000m

**Heath**

- **Group**: Highland
- Temp: 5 to 20°C
- Latitude: 45°–60°
- Moisture: 0.40–0.70
- Elevation: 100–1000m

**Chaparral**

- **Group**: Rocklands
- Temp: 10 to 30°C
- Latitude: 30°–40°
- Moisture: 0.30–0.50
- Elevation: 100–1200m

**Swamp**

- **Group**: Wetland
- Temp: 5 to 30°C
- Latitude: 0°–50°
- Moisture: 0.70–1.00
- Elevation: 0–200m

**Ocean**

- **Group**: Coastal
- Depth: 200–10,000m
- Temp: -2 to 30°C
- Moisture: 1.00
- Description: Covers areas from 200 to 10,000 meters deep. Ocean biomes affect surrounding climate and provide salt, minerals, and aquatic resources.

**Coastal**

- **Group**: Coastal
- Temp: 0 to 30°C
- Latitude: 0°–60°
- Moisture: 0.50–1.00
- Elevation: 0–200m
- Description: Contains dunes, cliffs, beaches, estuaries, and is influenced by tides and wind.
