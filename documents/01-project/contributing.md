# Contributor README

## Project Overview

Duskbourne Divine is a simulation-first 2D top-down life survival RPG focused on emergent gameplay. The game is driven by autonomous agents, deep environmental simulation, procedural world generation, and long-term generational systems rather than scripted content.

The goal of the project is to build a living world where biology, psychology, culture, climate, and time interact continuously to produce believable societies and emergent stories.

This project values systems clarity, modular design, and scientific grounding over quick spectacle.

Core Design Pillars

Emergent gameplay over scripted events

Agent-based AI driven by needs, emotions, and memory

Procedural world generation grounded in geology and climate

Data-driven content and experimentation-friendly systems

Long-term simulation with generational consequences

## Tech Stack

- Core Engine: Rust (performance-critical simulation, ECS, world generation, agent AI, physics)
- Scripting Layer: Python (modding API, high-level behavior definitions, content tools)
- Frontend / UI & Tooling: TypeScript / JavaScript (UI components, development tools, editors)
- Rendering: Rust-based (Bevy or custom wgpu renderer for 2D top-down pixel art)
- Physics & Animation: Rust physics engine (skeletal rigs, collisions, movement)
- Architecture: ECS-based (Bevy/Hecs), component-based, modular
- Data: YAML-driven definitions (agents, items, recipes, biomes), RON for engine config
- Integration: PyO3 for Rust-Python bindings, Tauri for TypeScript-Rust communication

What We’re Looking For

Contributors do not need to be experts, but they should enjoy complexity and systems thinking.

High-priority roles:

Simulation / AI programmers (Rust for core engine, Python for modding)

Systems designers (needs, skills, crafting, ecology)

Procedural generation engineers (Rust for terrain, climate, biomes)

UI / UX developers (TypeScript)

Pixel artists and technical artists

Tooling and data-pipeline developers (Python/TypeScript)

Rust systems programmers (ECS, performance optimization)

Documentation maintainers (Markdown, cross-references, style consistency)

## Contribution Guidelines

- Keep systems modular and loosely coupled
- Prefer data-driven design over hard-coded logic
- Document assumptions and edge cases
- Optimize for clarity first, performance second
- Avoid premature feature creep

Project Structure (High-Level)

Development Philosophy

This project is long-term and research-heavy. Expect iteration, refactoring, and experimentation. The goal is not to rush toward a finished game, but to build a strong simulation foundation that can support years of expansion.
