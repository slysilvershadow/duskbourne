# README.md
# 🗺️ Duskbourne Divine — The Archive Map

Welcome, Traveler.

You stand at the entrance to the **Duskbourne Divine** documentation. This archive has been meticulously reorganized to guide you from the high-level vision to the deepest bedrock of the simulation code.

![](duskbourne_divine.png)

## 📚 Learning Path (Recommended Reading)

If you are new here, follow this path to understand the world:

1.  **The Soul**: Start with [Marketing](01-project/marketing.md) and [About](01-project/about.md) to feel the emotional hook.
2.  **The Blueprint**: Read the [Design](01-project/design.md) (complete GDD) or [GDD](01-project/gdd.md) (executive summary) to understand the game mechanics.
3.  **The Law**: Study the [TDD](02-technical/tdd.md) to learn the non-negotiable coding standards.
4.  **The World**: Dive into [World Specs](03-world/ world-sim-specs.md) and [Geology](03-world/geology.md).
5.  **The Life**: Explore [Genetics](04-agents/genetics.md) and [Personality](04-agents/personality.md).

---

## 📂 File Hierarchy & Navigation

duskbourne/
    └── documents/
        ├── 01-project/
        │   ├── [about.md](01-project/about.md): The philosophical core: "Living Planet" and agent-based design.
        │   ├── [contributing.md](01-project/contributing.md): How to help build this world (Tech stack & guidelines).
        │   ├── [data_loading_architechture.md](01-project/data_loading_architechture.md): Data loading and architecture specifications.
        │   ├── [design.md](01-project/design.md): Core design pillars: Emergence, Simulation, and Storytelling.
        │   ├── [gdd.md](01-project/gdd.md): **Game Design Document - Executive Summary**. Quick overview with links to detailed systems.
        │   ├── [implementation_roadmap.md](01-project/implementation_roadmap.md): Step-by-step implementation plan.
        │   ├── [intro.md](01-project/intro.md): Introduction to the project.
        │   ├── [mapping.md](01-project/mapping.md): The archive index and reorganization history.
        │   ├── [marketing.md](01-project/marketing.md): The "Elevator Pitch" and emotional hook.
        │   └── [planning.md](01-project/planning.md): Roadmap, todo lists, and development phases.
        ├── 02-technical/
        │   ├── [architecture.md](02-technical/architecture.md): The Codebase Map. ECS organization, data flow, and modules.
        │   ├── [specifications.md](02-technical/specifications.md): Technical constraints, performance targets (FPS), and data structures.
        │   ├── [tdd.md](02-technical/tdd.md): **CRITICAL**. The Technical Design Doctrine. Non-negotiable laws of the code.
        │   ├── [style_guide.md](01-project/style_guide.md): The style guide for this project.
        │   └── [project_structure.md](01-project/project_structure.md): Complete file structure plan for the project.
        ├── 03-world/
        │   ├── [biomes.md](03-world/biomes.md): Environmental classifications (Temp/Moisture maps).
        │   ├── [cycles.md](03-world/cycles.md): Time, moons, seasons, and celestial events.
        │   ├── [geology.md](03-world/geology.md): Deep dive into rock types, strata, and geological realism.
        │   ├── [scar.md](03-world/scar.md): Scar-related world features and lore.
        │   ├── [world.md](03-world/world.md): The procedural generation pipeline (Tectonics -> Climate -> Erosion).
        │   └── [world-sim-specs.md](../03-world/world-sim-specs.md): Authoritative rules for tectonics, hydrology, and climate physics.
        ├── 04-agents/
        │   ├── [agent_system_overview.md](04-agents/agent_system_overview.md): Overview of the agent system architecture.
        │   ├── [animals.md](04-agents/animals.md): Fauna definitions: Mammals, Reptiles, Insects.
        │   ├── [behavior.md](04-agents/behavior.md): The AI Brain. Behavior trees, utility AI, and decision logic.
        │   ├── [clans.md](04-agents/clans.md): Clan systems and social structures.
        │   ├── [genetics.md](04-agents/genetics.md): DNA, alleles, inheritance, and physical appearance.
    │   ├── [genetic-traits.md](04-agents/genetic-traits.md): An agents  starting point.
        │   ├── [personality.md](04-agents/personality.md): The psychological layer. Traits, evolution, and soul formation.
        │   ├── [trait_evolutions.md](04-agents/trait_evolutions.md): Evolution of agent traits over time.
        │   └── professions/
        │       ├── [index.md](04-agents/professions/index.md): Index of all professions.
        │       ├── [agriculture.mmd](04-agents/professions/agriculture.mmd): Agriculture profession details.
        │       ├── [all.mmd](04-agents/professions/all.mmd): Overview of all professions.
        │       ├── [artisan.mmd](04-agents/professions/artisan.mmd): Artisan profession details.
        │       ├── [combat.mmd](04-agents/professions/combat.mmd): Combat profession details.
        │       ├── [craftsman.mmd](04-agents/professions/craftsman.mmd): Craftsman profession details.
        │       ├── [criminal.mmd](04-agents/professions/criminal.mmd): Criminal profession details.
        │       ├── [enforcer.mmd](04-agents/professions/enforcer.mmd): Enforcer profession details.
        │       ├── [entertainer.mmd](04-agents/professions/entertainer.mmd): Entertainer profession details.
        │       ├── [explorer.mmd](04-agents/professions/explorer.mmd): Explorer profession details.
        │       ├── [healer.mmd](04-agents/professions/healer.mmd): Healer profession details.
        │       ├── [hospitality.mmd](04-agents/professions/hospitality.mmd): Hospitality profession details.
        │       ├── [mage.mmd](04-agents/professions/mage.mmd): Mage profession details.
        │       ├── [merchant.mmd](04-agents/professions/merchant.mmd): Merchant profession details.
        │       ├── [scholar.mmd](04-agents/professions/scholar.mmd): Scholar profession details.
        │       ├── [spiritual.mmd](04-agents/professions/spiritual.mmd): Spiritual profession details.
        │       ├── [statesman.mmd](04-agents/professions/statesman.mmd): Statesman profession details.
        │       ├── [survivalist.mmd](04-agents/professions/survivalist.mmd): Survivalist profession details.
        │       ├── [town_services.mmd](04-agents/professions/town_services.mmd): Town services profession details.
        │       └── [weaver.mmd](04-agents/professions/weaver.mmd): Weaver profession details.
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
        ├── [duskbourne_divine.png](duskbourne_divine.png): Project logo image.
        ├── [feedback.txt](feedback.txt): User feedback and notes.
        ├── [file_list.md](file_list.md): Comprehensive list of all documentation files.
        └── [README.md](README.md): This file - main documentation index.

---

## 🛠️ Maintenance & Contribution

### Adding New Documents
1.  **Categorize**: Place the file in the most relevant numbered directory.
2.  **Naming**: Use `lowercase-with-dashes.md`.
3.  **Link**: Update this README to include the new file in the inventory.
4.  **Verify**: Ensure all internal links use relative paths (e.g., `../03-world/world.md`).

### Versioning
-   Documentation uses Semantic Versioning (Major.Minor).
-   Major updates (folder structure changes) require a reorganization plan.
-   Minor updates (content edits) should be committed with clear messages.

*Documentation Last Updated: 2026-01-03*

## System Reconciliation Notes

The documentation has been reconciled to ensure consistency across needs → actions → skills → traits → behavior mappings, resolved biome overlaps, quantified world scar effects, normalized stats/traits, and provided cross-system references. See [design.md](../01-project/design.md#master-cross-system-reference) for the master table and individual files for reconciled details.
