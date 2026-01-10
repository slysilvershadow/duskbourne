# 🗺️ Duskbourne Divine — The Archive Map

Welcome, Traveler.

You stand at the entrance to the **Duskbourne Divine** documentation. This archive has been meticulously reorganized to guide you from the high-level vision to the deepest bedrock of the simulation code.

![Duskbourne Divine](duskbourne_divine.png)

## 📚 Learning Path (Recommended Reading)

If you are new here, follow this path to understand Duskbourne Divine in the order it was meant to be understood—foundation before law, world before life, life before code.

1. **Orientation** — Learn the Language
Begin with [Intro](01-project/intro.md) and [About](01-project/about.md) to understand the project’s scope, philosophy, and intent. Read the [Glossary](./glossary.md) and [Documentation Style Guide](./documentation-style-guide.md) early to avoid semantic drift.

2. **The Vision** — Understand the Promise
Read the [GDD](01-project/gdd.md) (executive summary), then [Design](01-project/design.md) for deeper design pillars and experiential goals. [Marketing](01-project/marketing.md) is optional here and serves as emotional framing rather than instruction.

3. **The World** — A Planet Before People
Start with [World](03-world/world.md) and [Cycles](03-world/cycles.md) to understand planetary logic and time systems. Continue with [Geology](03-world/geology.md), [Biomes](03-world/biomes.md), and [Biome Transitions](03-world/biome-transitions.md). Read [World Simulation Specs](03-world/world-sim-specs.md) only after these foundations are clear.

4. **The Life** — Agents Emerge
Read [Agent System Overview](04-agents/agent-system-overview.md), then [Genetics](04-agents/genetics.md) and [Genetic Traits](04-agents/genetic-traits.md). Follow with [Personality](04-agents/personality.md), [Trait Evolutions](04-agents/trait-evolutions.md), and [Behavior](04-agents/behavior.md). Social systems ([Clans](04-agents/clans.md)) and anomalies ([Magic Addiction](04-agents/magic-addiction.md)) come last.

5. **The Rules** — Pressure and Choice
Study [Actions](05-mechanics/actions.md), [Needs](05-mechanics/needs.md), [Stats](05-mechanics/stats.md), and [Skills](05-mechanics/skills.md).

6. **The Matter** — Resources and Transformation
Read [Attributes](06-resources/attributes.md), [Flora](06-resources/flora.md), [Minerals](06-resources/minerals.md), [Items](06-resources/items.md),then [Crafting](06-resources/crafting.md) and [Chains](06-resources/chains.md).

7. **The Machine** — For Builders
Only after understanding the systems above, read [Architecture](02-technical/architecture.md), [Specifications](02-technical/specifications.md), [Project Structure](02-technical/project-structure.md),and finally the [TDD](02-technical/tdd.md).

---

## 📂 File Hierarchy & Navigation

duskbourne/
    └── documents/
        ├── 01-project/
        │   ├── [about.md](01-project/about.md): The philosophical core: "Living Planet" and agent-based design.
        │   ├── [contributing.md](01-project/contributing.md): How to help build this world (Tech stack & guidelines).
        │   ├── [data-loading-architecture.md](01-project/data-loading-architecture.md): Data loading and architecture specifications.
        │   ├── [design.md](01-project/design.md): Core design pillars: Emergence, Simulation, and Storytelling.
        │   ├── [gdd.md](01-project/gdd.md): **Game Design Document - Executive Summary**. Quick overview with links to detailed systems.
        │   ├── [implementation_roadmap.md](01-project/implementation-roadmap.md): Step-by-step implementation plan.
        │   ├── [intro.md](01-project/intro.md): Introduction to the project.
        │   ├── [mapping.md](01-project/mapping.md): The archive index and reorganization history.
        │   ├── [marketing.md](01-project/marketing.md): The "Elevator Pitch" and emotional hook.
        │   ├── [planning.md](01-project/planning.md): Roadmap, todo lists, and development phases.
        │   └── [todo.md](01-project/todo.md): Additional todo items.
        ├── 02-technical/
        │   ├── [architecture.md](02-technical/architecture.md): The Codebase Map. ECS organization, data flow, and modules.
        │   ├── [specifications.md](02-technical/specifications.md): Technical constraints, performance targets (FPS), and data structures.
        │   ├── [tdd.md](02-technical/tdd.md): **CRITICAL**. The Technical Design Doctrine. Non-negotiable laws of the code.
        │   ├── [style-guide.md](02-technical/style-guide.md): The style guide for this project.
        │   └── [project-structure.md](02-technical/project-structure.md): Complete file structure plan for the project.
        ├── 03-world/
        │   ├── [biomes.md](03-world/biomes.md): Environmental classifications (Temp/Moisture maps).
        │   ├── [cycles.md](03-world/cycles.md): Time, moons, seasons, and celestial events.
        │   ├── [geology.md](03-world/geology.md): Deep dive into rock types, strata, and geological realism.
        │   ├── [scar.md](03-world/scar.md): Scar-related world features and lore.
        │   ├── [world.md](03-world/world.md): The procedural generation pipeline (Tectonics -> Climate -> Erosion).
        │   ├── [world-sim-specs.md](03-world/world-sim-specs.md): Authoritative rules for tectonics, hydrology, and climate physics.
        │   ├── [biome-transitions.md](03-world/biome-transitions.md): Biome Transitions: Fractional Affinities & Gradient Blending.
        │   ├── [perceived-depth-layers.md](03-world/perceived-depth-layers.md): Perceived Depth: Stacked 2D Layers & Descent Mechanics.
        │   └── [sea-level-adjustment.md](03-world/sea-level-adjustment.md): Sea Level Adjustment: Emergent Flooding & Ratio Clamping.
        ├── 04-agents/
        │   ├── [agent_system_overview.md](04-agents/agent-system-overview.md): Overview of the agent system architecture.
        │   ├── [animals.md](04-agents/animals.md): Fauna definitions: Mammals, Reptiles, Insects.
        │   ├── [behavior.md](04-agents/behavior.md): The AI Brain. Behavior trees, utility AI, and decision logic.
        │   ├── [clans.md](04-agents/clans.md): Clan systems and social structures.
        │   ├── [genetics.md](04-agents/genetics.md): DNA, alleles, inheritance, and physical appearance.
        ├── [genetic-traits.md](04-agents/genetic-traits.md): An agent's starting point.
        │   ├── [personality.md](04-agents/personality.md): The psychological layer. Traits, evolution, and soul formation.
        │   ├── [trait_evolutions.md](04-agents/trait-evolutions.md): Evolution of agent traits over time.
        │   ├── [magic-addiction.md](04-agents/magic-addiction.md): Magic Addiction: Arcane Taint & Withdrawal Mechanics.
        │   └── professions/
        │       ├── [emergent-professions.md](04-agents/professions/emergent-professions.md): Emergent professions and their mechanics.
        │       └── mermaid/
        │           ├── [index.md](04-agents/professions/mermaid/index.md): Index of all professions.
        │           ├── [agriculture.mmd](04-agents/professions/mermaid/agriculture.mmd): Agriculture profession details.
        │           ├── [all.mmd](04-agents/professions/mermaid/all.mmd): Overview of all professions.
        │           ├── [artisan.mmd](04-agents/professions/mermaid/artisan.mmd): Artisan profession details.
        │           ├── [combat.mmd](04-agents/professions/mermaid/combat.mmd): Combat profession details.
        │           ├── [craftsman.mmd](04-agents/professions/mermaid/craftsman.mmd): Craftsman profession details.
        │           ├── [criminal.mmd](04-agents/professions/mermaid/criminal.mmd): Criminal profession details.
        │           ├── [enforcer.mmd](04-agents/professions/mermaid/enforcer.mmd): Enforcer profession details.
        │           ├── [entertainer.mmd](04-agents/professions/mermaid/entertainer.mmd): Entertainer profession details.
        │           ├── [explorer.mmd](04-agents/professions/mermaid/explorer.mmd): Explorer profession details.
        │           ├── [healer.mmd](04-agents/professions/mermaid/healer.mmd): Healer profession details.
        │           ├── [hospitality.mmd](04-agents/professions/mermaid/hospitality.mmd): Hospitality profession details.
        │           ├── [mage.mmd](04-agents/professions/mermaid/mage.mmd): Mage profession details.
        │           ├── [merchant.mmd](04-agents/professions/mermaid/merchant.mmd): Merchant profession details.
        │           ├── [scholar.mmd](04-agents/professions/mermaid/scholar.mmd): Scholar profession details.
        │           ├── [spiritual.mmd](04-agents/professions/mermaid/spiritual.mmd): Spiritual profession details.
        │           ├── [statesman.mmd](04-agents/professions/mermaid/statesman.mmd): Statesman profession details.
        │           ├── [survivalist.mmd](04-agents/professions/mermaid/survivalist.mmd): Survivalist profession details.
        │           ├── [town-services.mmd](04-agents/professions/mermaid/town-services.mmd): Town services profession details.
        │           └── [weaver.mmd](04-agents/professions/mermaid/weaver.mmd): Weaver profession details.
        ├── 05-mechanics/
        │   ├── [actions.md](05-mechanics/actions.md): The verbs agents can perform and their costs.
        │   ├── [needs.md](05-mechanics/needs.md): Agent needs system.
        │   ├── [skills.md](05-mechanics/skills.md): Learned abilities (Smithing, Diplomacy) and leveling logic.
        │   └── [stats.md](05-mechanics/stats.md): Core attributes (Strength, Will) and Needs (Hunger, Sanity).
        ├── 06-resources/
        │   ├── [attributes.md](06-resources/attributes.md): Item scales: Rarity, Quality, Durability tiers.
        │   ├── [chains.md](06-resources/chains.md): Production pipelines (e.g., Ore -> Ingot -> Sword).
        │   ├── [crafting.md](06-resources/crafting.md): Rules of creation: Recipes, Stations, Quality.
        │   ├── [flora.md](06-resources/flora.md): Plant species and harvestable resources.
        │   ├── [items.md](06-resources/items.md): The comprehensive item catalog and container definitions.
        │   └── [minerals.md](06-resources/minerals.md): Ores, gems, and geological resources.
        ├── [documentation-style-guide.md](documentation-style-guide.md): Documentation Style Guide.
        ├── [duskbourne_divine.png](duskbourne_divine.png): Project logo image.
        ├── [file-list.md](file-list.md): Comprehensive list of all documentation files.
        ├── [glossary.md](glossary.md): Technical Glossary.
        └── [README.md](README.md): This file - main documentation index.

---

## 🛠️ Maintenance & Contribution

### Adding New Documents

1. **Categorize**: Place the file in the most relevant numbered directory.
2. **Naming**: Use `lowercase-with-dashes.md`.
3. **Link**: Update this README to include the new file in the inventory.
4. **Verify**: Ensure all internal links use relative paths (e.g., `../03-world/world.md`).

### Versioning

- Documentation uses Semantic Versioning (Major.Minor).
- Major updates (folder structure changes) require a reorganization plan.
- Minor updates (content edits) should be committed with clear messages.

## System Reconciliation Notes

The documentation has been reconciled to ensure consistency across needs → actions → skills → traits → behavior mappings, resolved biome overlaps, quantified world scar effects, normalized stats/traits, and provided cross-system references. See [design.md](01-project/design.md#master-cross-system-reference) for the master table and individual files for reconciled details.

    *Documentation Last Updated: 2026-01-03*
