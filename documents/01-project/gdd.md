# Game Design Document - Executive Summary

**Duskbourne Divine** is a 2D top-down life survival simulation RPG focused on emergent gameplay through agent-based AI, procedural world generation, and deep systemic interactions.

📖 **For the complete Game Design Document, see: [design.md](./design.md)**

---

## Quick Overview

### High Concept

A living world simulation where autonomous agents with needs, emotions, and memories create emergent narratives through their interactions with a scientifically-grounded procedural environment.

### Core Gameplay Loop

1. Observe agents, environment, and needs
2. Allocate labor, resources, and priorities
3. Craft tools, shelter, and infrastructure
4. Adapt to environmental and social change
5. Survive, reproduce, and pass knowledge forward
6. Watch new generations reshape the world

---

## Key Systems (Summary)

### World Generation

- **Tectonic simulation** → Climate modeling → Biome placement
- 14 distinct biomes across 6 groups
- Vertical world layers (surface to mantle)
- 29% land / 71% ocean distribution

📖 **Details:** [design.md](./design.md#world-generation), [03-world/](../03-world/)

### Agents & Life

- **DNA-driven appearance** (not personality)
- **10 life stages** with evolving personality domains
- Physical & emotional needs drive behavior
- Social relationships and reputation systems

📖 **Details:** [design.md](./design.md#agents), [04-agents/](../04-agents/)

### Skills & Stats

- **8 core stats**: Stamina, Strength, Dexterity, Perception, Willpower, Charisma, Resilience, Vitality
- **20+ skills** that improve through practice, teaching, and observation
- Skill-based crafting quality

📖 **Details:** [05-mechanics/](../05-mechanics/)

### Crafting & Resources

- **Data-driven recipes** with substitutions and experimentation
- 26 resource categories
- Quality factors and discovery mechanics
- Crafting ranges from primitive survival to advanced metallurgy and magic

📖 **Details:** [06-resources/](../06-resources/)

### Time & Environment

- **300-day year** with dual moons and 8 seasons
- Dynamic weather systems
- Natural disasters and ecological shifts
- Day/night cycle with celestial events

📖 **Details:** [03-world/cycles.md](../03-world/cycles.md)

---

## Design Philosophy

> **"Stories are not written. They emerge."**

Duskbourne Divine prioritizes:

- ✨ **Emergent gameplay** over scripted events
- 🧬 **Simulation depth** over immediate spectacle
- ⏳ **Long-term consequences** over short-term rewards
- 🔗 **Systemic interactions** over isolated mechanics

**The player is a catalyst, not an author.**

Narratives arise from:

- Environmental pressure
- Social dynamics
- Resource scarcity
- Generational memory

---

## Technical Overview

- **Architecture**: ECS-inspired, component-based
- **Languages**: Rust (core) + Python (scripting) + TypeScript (tools/UI)
- **Rendering**: Rust-based with pixel-art sprites
- **Data**: YAML-driven content definitions
- **Performance**: Chunk-based loading, async AI processing

📖 **Details:** [02-technical/](../02-technical/)

---

## Full Documentation

For detailed specifications of all systems, see:

| Document                                                            | Description                                      |
|---------------------------------------------------------------------|--------------------------------------------------|
| **[design.md](./design.md)**                                        | Complete Game Design Document                    |
| **[02-technical/architecture.md](../02-technical/architecture.md)** | Technical implementation details                 |
| **[02-technical/tdd.md](../02-technical/tdd.md)**                   | Technical Design Doctrine (non-negotiable rules) |
| **[03-world/](../03-world/)**                                       | World generation and simulation systems          |
| **[04-agents/](../04-agents/)**                                     | AI, genetics, personality, and behavior          |
| **[05-mechanics/](../05-mechanics/)**                               | Actions, needs, skills, and stats                |
| **[06-resources/](../06-resources/)**                               | Items, crafting, and resource systems            |

---

**This is an executive summary.** For implementation details, system specifications, and complete game mechanics, refer to the full documentation linked above.
