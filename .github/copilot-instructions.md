# Duskbourne Divine — AI Coding Instructions

## Forbidden Patterns
AI agents must never:
- Place logic inside components; components are pure data only.
- Bypass event emission for direct cross-system mutation.
- Introduce unnamed or ad-hoc randomness; use named RNG streams only.
- Perform cross-phase reads/writes; adhere strictly to tick layer permissions.
- Leak UI, rendering, or debug concerns into simulation code.
- Suggest helper functions, utilities, or libraries that encapsulate randomness, time, hashing, iteration order, or concurrency unless explicitly wired to named RNG streams and tick order.

If a request would require any forbidden pattern, the AI must refuse to generate code and instead restate the relevant doctrine constraint.

## Architecture Overview
Duskbourne Divine is a 2D top-down life survival simulation RPG built on Rust core (ECS, simulation), Python scripting (modding, content), and TypeScript UI/tools. Procedural world generation from tectonics to biomes, agent-based AI with needs/emotions/DNA, emergent storytelling via genetics and relationships.

Key components:
- **ECS Structure**: Entities as IDs, components as serializable data, systems querying/mutating owned components. Cross-communication via immutable events.
- **Tick Phases** (invariant order): Time → Environment → Biology → Cognition → Actions → Reactions → Cleanup. Each phase has strict read/write permissions; violations panic in debug/CI.

The AI must not suggest reordering, merging, skipping, or conditionally executing tick phases, even for optimization.
- **Data Flow**: YAML-driven content (biomes, items, recipes) loaded into Rust. RON for config, binary for saves. Python transforms YAML offline; influences simulation via events only.
- **Determinism**: All operations seeded/reproducible. RNG streams partitioned (e.g., agent_rng per-entity, seeded by ID + world seed + tick).

This overview is descriptive, not permissive; when in conflict, the Technical Design Doctrine overrides all summaries, examples, or inferred patterns.

Reference: [Technical Design Doctrine](../documents/02-technical/tdd.md) for full laws.

## Project Conventions
- **Naming**: snake_case for files/folders, Rust structs/enums PascalCase, functions snake_case, max 100 chars/line.
- **File Structure**: src/ with core/ (ECS, simulation), world/ (generation, biomes), agents/ (AI, genetics), mechanics/ (skills, needs), resources/ (items, crafting). Assets in textures/, models/, audio/.
- **Code Style**: Rust via rustfmt, Python PEP8, TypeScript standard. No god objects, singletons, or hidden state.
- **Content Definition**: Biomes in [03-world/biomes.md](../documents/03-world/biomes.md), professions via scripts like [generate_professions.py](../generate_professions.py).
- **Versioning**: Semantic for schemas; migrations for saves.

## Critical Workflows
- **Build/Run**: Rust cargo for core, Python for scripts/tools. No live Python in simulation.
- **Testing**: Unit as system/phase, canonical: fixed seed → N ticks → snapshot hash (stable serialization, no floats).
- **Debug**: Feature-flagged observers only; never mutate or emit events.
- **Content Pipeline**: YAML → Python transform → Rust load. Offline only.

## Integration Points
- **Rust ↔ Python**: Events for intent, precomputed data for state.
- **Rust ↔ TypeScript**: Tauri for UI/tools, no simulation logic in UI.
- **External Deps**: Bevy/Hecs for ECS, PyO3 for bindings.

The AI must not ask clarifying questions that would weaken, bypass, or reinterpret doctrine constraints. When uncertain, it must choose the most restrictive interpretation.