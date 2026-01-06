# About This Project

Duskbourne Divine is a deeply systemic 2D top-down life simulation and survival RPG built around emergent behavior, agent psychology, and a scientifically grounded living world.

At its core, this project is an experiment in simulation-first design. Instead of scripted narratives or static NPCs, the game is driven by autonomous agents with needs, emotions, memories, skills, relationships, and life cycles. The world reacts to them—and they react to the world—in ways that are unscripted, persistent, and generational.

## A Living Planet

The game world is generated from the ground up using simulated tectonic plate dynamics. Continents form through collision, rifting, subduction, and uplift. Elevation, coastlines, mountain ranges, basins, and ocean trenches emerge from these processes rather than handcrafted maps.

From this foundation, climate and environmental systems take over:

Latitude, elevation, wind patterns, and seasonal cycles drive temperature and rainfall

Rivers, lakes, watersheds, erosion, and sediment transport emerge naturally

Biomes are placed through multi-variable evaluation rather than noise alone

The result is a believable planet with deserts, forests, tundra, wetlands, and highlands that make geographic sense.

Each map tile is vertically layered, extending underground through soil, stone, caverns, magma, and mantle. Digging, mining, and exploration interact with this depth system, making the underground as dangerous and meaningful as the surface.

Agent-Based Life Simulation

The world is inhabited by autonomous agents—human-animal hybrid beings—each generated with unique DNA that determines their physical appearance. Personality is not fixed at birth. It develops over time.

Agents experience:

Physical needs (hunger, thirst, energy, health, temperature, pain, mana)

Emotional and psychological needs (stress, morale, motivation, sanity, social fulfillment)

Memories that influence future decisions

Dynamic relationships including family, friendship, rivalry, mentorship, and romance

Agents age through ten life stages, from infancy to old age. Each stage unlocks new personality domains, allowing traits to grow, shift, and mature over time. Children learn by observing adults. Skills improve through practice, failure, teaching, and experience.

The simulation begins with a small population and evolves organically through cooperation, reproduction, cultural development, and environmental pressure.

## Crafting, Resources, and Knowledge

The crafting system is fully data-driven and supports experimentation rather than rigid recipes. Agents can discover new crafting paths, substitute materials, fail productively, and learn over time.

Resources are biome-dependent, seasonal, and geologically appropriate. Items have durability, quality, spoilage, enchantments, and material identity. Crafting spans primitive survival tools, advanced metallurgy, alchemy, magical artifacts, and construction.

Knowledge spreads socially—through teaching, observation, and shared experience—rather than being unlocked by menus alone.

Dynamic World Systems

Time advances through a tick-based simulation supporting:

Day/night cycles and seasons

Weather systems (rain, storms, snow, heatwaves, droughts)

Environmental hazards and natural disasters

Plant growth, decay, competition, and ecosystem shifts

These systems interact continuously, producing emergent challenges such as famine, migration, ecological collapse, or cultural flourishing.

## Technology & Architecture

The project is built with a modular, component-based, data-driven architecture using Rust, Python, and TypeScript. The architecture consists of:

Rust core engine for performance-critical simulation (world generation, agent AI, physics)

Python scripting layer for modding and high-level behavior definitions

TypeScript-driven UI and development tooling

ECS foundations, async AI logic, and chunk-based world loading

YAML-defined content for rapid iteration and modding support

Rendering uses a pixel-art 2D top-down presentation with dynamically assembled sprites that reflect aging, injuries, equipment, and emotional states.

Design Philosophy

Duskbourne Divine is not about winning.

It is about watching systems collide:

Biology meets culture

Climate meets survival

Memory meets decision-making

Time meets consequence

Stories are not written.
They emerge.
