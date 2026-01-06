# Duskbourne Divine — Technical Design Document

## Architecture Overview

A complete, richly detailed 2D top-down life survival simulation RPG with pixel-art visuals, built on a Rust core engine with Python scripting and TypeScript UI. The simulation is modular, component-based, YAML-driven, and capable of supporting deep agent-based AI systems, emergent behavior, and a living, evolving world.

This world must be **procedurally generated from the ground up**, beginning with **tectonic plate formation** and resolving the geological interactions between them, including:

- continental collisions
- spreading zones
- subduction
- rifting
- orogenic uplift
- basin formation
- oceanic trench formation

These interactions define the **elevation map**, producing natural mountain ranges, valleys, highlands, coastal shelves, islands, basins, and plateaus. Sea level must adjust dynamically to maintain a realistic **29% land and 71% ocean** distribution.

### **Environmental Simulation & Climate Systems**

After tectonics, simulate:

- **polar ice cap distribution and melting behavior**
- **wind currents** influenced by global circulation cells and terrain
- **temperature gradients** determined by latitude, elevation, slope, aspect, and season
- **river generation** driven by mountain runoff
- **lake formation** in basins
- **watersheds**, **erosion**, and **sediment transport**
- **dynamic waterflow** across all elevations

These define the world’s environmental baseline, upon which **biomes** are placed using multi-variable evaluation of:

- temperature
- latitude
- moisture
- elevation
- slope
- aspect
- wind shadow
- proximity to bodies of water

### **Biome Definitions**

The world generation system uses 14 distinct biomes with precise environmental parameters. Each biome is defined by temperature range, latitude, moisture level, elevation, and group classification.

📖 **For authoritative biome definitions and parameters, see: [03-world/biomes.md](../03-world/biomes.md)**

Biomes are placed using multi-variable evaluation of:

- temperature
- latitude
- moisture
- elevation
- slope
- aspect
- wind shadow
- proximity to bodies of water

Biome groups include: **Forests, Grasslands, Deserts, Wetlands, Highlands, Rocklands, Coastal**.

Each biome contains unique flora, fauna, seasonal cycles, and resource distributions including:
wood, stone, metal ores, gems, herbs, fungi, hides, fuel, ice, clay, fibers, bone, wax, shells, coral, and more.

### **Resource and Crafting Systems**

Items fall into **26 categories**, including:

- edible
- drinkable
- medicinal
- textile
- fuel
- tool
- weapon
- armor
- ritual
- enchanted
- mechanical
- alchemical
- decorative
- writing
- storage
- building material
- and more

Resources have:

- rarity
- biome presence
- harvest method
- seasonal availability
- decay rates
- spoilage effects
- crafting uses
- trade value

Containers include bark baskets, clay pots, resin flasks, woven fiber bags, stone chests, root bundles, shell containers, fungal vats, hide sacks, metal boxes, crystal caskets, and ice boxes—each with unique durability, fragility, and capacity.

Crafting supports:

- recipes by ID
- recipes by tag
- flexible substitutions
- experimentation
- failures providing skill XP

Items have: durability, material, quality, spoilage, stack size, buffs, debuffs, and enchantments.

### **Agents (40 Total, 4 Groups of 10)**

Agents are human-animal hybrid beings with **DNA strands** determining:

- body type
- facial structure
- tail and ear types
- skin tone
- hairstyle and color
- clothing layers
- initial stats

DNA affects **appearance only**, not personality.

Agents are animated using **Rust-based skeletal animation system**, supporting modular sprite components, layered visuals, injuries, equipment, aging, and emotional expression.

Agents possess:

- dynamic line of sight
- hearing radius
- sensory modifiers based on lighting, weather, obstacles, and status

### **Needs, Emotions, Social Dynamics**

Agents have **Physical Needs**:

- hunger
- thirst
- energy
- hygiene
- bladder
- health
- pain
- temperature
- mana

And **Emotional Needs**:

- morale
- motivation
- stress
- sanity
- enjoyment
- focus
- social fulfillment

Each need has:

- urgency decay curve
- priority weighting
- consequences for neglect

Agents have **mood states** influenced by memories, environment, relationships, and recent events.

Social relationships include:

- parent
- child
- friend
- rival
- ally
- mentor
- lover
- betrayer
- clanmate

Reputation is shaped by memory, gossip, witnessed acts, and social circles.

### **Reproduction & Life Stages**

Romance emerges from compatibility and shared experience.

Opposite-sex pairs with strong bonds may reproduce.

Offspring inherit DNA, stats, traits, and predispositions.

Children learn through:

- observation
- instruction
- social modeling

Life stages (10 total):

1. Temperament (baby)
2. Interaction (toddler)
3. Emotion (child)
4. Cognition (tween)
5. Socialization (teen)
6. Identity (young adult)
7. Purpose (adult)
8. Morals (middle age)
9. Perspective (elder)
10. Legacy (old age)

### **Skills & Stats**

Core Stats:

- stamina
- strength
- dexterity
- perception
- willpower
- charisma
- resilience
- vitality

Derived Stats:

- health
- mana
- carry capacity
- crit chance
- crafting aptitude

Skills include:

- farming
- hunting
- combat
- crafting
- smithing
- leadership
- healing
- spellcraft
- deception
- teaching
- foraging
- negotiation

Skills improve via:

- practice
- failure
- mentorship
- observation

### **Simulation Logic & World Evolution**

The game uses a **tick-based clock** driving:

- day/night cycle
- seasons
- celestial events:

  - solstices
  - eclipses
  - moon phases
  - meteor showers

Weather includes:

- fog
- storms
- drizzle
- heavy rain
- blizzards
- heatwaves
- droughts
- frost
- thunderstorms

Environmental systems affect:

- visibility
- temperature regulation
- hydration
- health
- movement
- crop growth
- resource availability

Plants grow, seed, spread, compete, decay, and form symbiosis.
Ecosystems shift over time.

Natural events include:

- floods
- wildfires
- plagues
- infestations
- invasive species
- drought → famine
- storms → erosion
- cold snaps → mass die-offs

### **UI & Visuals**

The UI must feature:

- layered agent sprites
- overlays for injuries, emotions, weather, and faction symbols
- radial menus
- need meters
- moodlets
- debug overlays
- world map showing:

  - biomes
  - elevation
  - weather patterns
  - migration routes
  - events

---

A full architecture specification, broken into modules, systems, and development phases.

1. OVERVIEW

Duskbourne Divine is a 2D top-down life survival simulation RPG built with a **Rust core engine** for performance-critical simulation, **Python scripting layer** for modding and high-level logic, and **TypeScript** for UI, editor tools, and development interfaces.

The simulation focuses on:

Procedural world generation rooted in geology

Dynamic climate modeling and biome placement

Agent-based AI with DNA, needs, emotions, relationships, skills, and lifecycle

Crafting, resource, and ecological systems

Dynamic weather, disasters, and ecosystem evolution

ECS-based architecture with YAML-driven content definitions

Fully emergent behavior

This document defines the architecture, systems, data flow, and development modules required to execute the vision.

## Core Technology Stack

Rust (Core Engine)

ECS implementation (Bevy or Hecs)

Game simulation and world generation

Physics & skeletal animation

Agent AI and pathfinding

Rendering (Bevy renderer or custom wgpu)

Performance-critical systems

Memory management

Python (Scripting Layer)

Modding API (via PyO3 bindings)

High-level behavior definitions

Content creation tools

Data processing and analysis

Prototyping and experimentation

TypeScript (UI & Tools)

World/map editor (Tauri-based)

Content editors (biomes, items, recipes)

Debug visualization dashboards

Mod management interface

Development tools

Data Formats

YAML: Game content definitions (human-editable, moddable)

RON: Engine configuration (Rust-native, type-safe)

Binary: Save files and asset bundles (performance-optimized)

### ARCHITECTURE

#### Entity–Component–System (ECS)

Entities

Agents

Plants

Objects

Items

Terrain tiles

Weather zones

Components

Transform (position, rotation)

Sprite/appearance

Physics body (Rust physics engine)

Needs

Emotions

Stats

Skills

Memory

Inventory

Equipment

AI goals

DNA

Sensors (sight, hearing)

Health and conditions

Environmental modifiers

Growth (plants)

Crafting capability

Relationship data

Temperature exposure

Weather exposure

Systems

Rendering

AI decision making

Needs decay

Emotion state machine

Social logic

Skill progression

Movement & pathfinding

Combat/interaction

Crafting

Sensory detection

Weather simulation

Plant growth

Ecosystem dynamics

Day/night cycle

Animation update

All components defined in YAML, loaded into Rust at runtime with Python bindings for modding.

## World Generation Pipeline

### Tectonic Simulation

Generate tectonic plates

Assign velocities & directions

Simulate:

collision

subduction

spreading

rifting

Compute resulting elevation

Produce:

mountain ranges

basins

continental shelves

trenches

plateaus

Sea-level balancing for 29% land / 71% ocean

Module B — Climate & Hydrology

Solar insolation by latitude

Temperature by:

latitude

elevation lapse rate

aspect

slope

Wind simulation

Moisture distribution

Ice cap formation + melt patterns

River pathing

Lake formation

Watersheds and erosion

Module C — Biome Placement

Every tile or cell is classified by:

Temperature

Moisture

Latitude

Elevation

Against defined biome criteria:

Boreal Forest

Deciduous

Rainforest

Tundra

Steppe

Savanna

Polar Desert

Semi-Arid Desert

Sand Desert

Heath

Chaparral

Swamp

Ocean

Coastal

Biomes grouped into:

Forests, Grasslands, Deserts, Wetlands, Highlands, Rocklands, Coastal

Module D — Resource Distribution

Resources determined by:

Biome

Geology (igneous, metamorphic, sedimentary zones)

Elevation

Water proximity

Climate

Resources include:

wood

stone

metals

gems

fungi

herbs

hides

fibers

clay

bone

fuel types

rare materials

magical substances

## Agents & AI Systems

### DNA System

DNA determines appearance only:

Body type

Face structure

Skin tone

Tail/ear type

Hair type/color

Clothing layers

DNA inheritance for offspring.

Module F — Senses

Dynamic line of sight

Hearing radius

Weather affects visibility

Lighting affects detection

Obstacles block vision

Module G — Needs System

Physical needs:

Hunger

Thirst

Energy

Hygiene

Bladder

Health

Pain

Temperature

Mana

Emotional needs:

Morale

Stress

Motivation

Sanity

Focus

Enjoyment

Social fulfillment

Each with:

urgency curve

decay pattern

consequences for neglect

Module H — Emotion & Mood

Mood states:

calm, inspired, anxious, agitated, depressed, euphoric, frightened, enraged

Shaped by:

memories

environmental stimuli

social interactions

physical state

Module I — Relationships & Social AI

Types:

parent

friend

rival

mentor

lover

betrayer

ally

clanmate

Systems:

reputation

gossip

memory logs

compatibility evaluation

bonding events

betrayal triggers

Module J — Reproduction

Opposite-sex pairs with bonding → chance of offspring

DNA mixing

Trait inheritance

Pregnancy timer

Child entity creation

Module K — Life Stages

Temperament (baby)

Interaction (toddler)

Emotion (child)

Cognition (tween)

Socialization (teen)

Identity (young adult)

Purpose (adult)

Morals (middle age)

Perspective (elder)

Legacy (old age)

Each stage modifies:

needs

skills

personality

social tendencies

Module L — Skills and Stats

Core stats:
stamina, strength, dexterity, perception, willpower, charisma, resilience, vitality

Derived stats:
health, mana, carry capacity, crafting accuracy, crit chance

Skills improve through:
practice, teaching, observation, failure experience

Skills include:

crafting

farming

hunting

foraging

healing

smithing

leadership

deception

spellcraft

negotiation

### INVENTORY, ITEMS & CRAFTING

Module M — Resource Categories

26 categories total, including:

edible

drinkable

fuel

medicine

textile

alchemical

mechanical

enchanted

weapon

armor

building material

ritual components

writing materials

Module N — Items

Each item has:

type

material

rarity

durability

spoilage

effects

buffs/debuffs

enchantments

stack size

Module O — Crafting System

Crafting supports:

recipe ID

tag-based recipes

substitutions

experimental crafting

failures granting XP

Containers include:

bark baskets

clay pots

resin flasks

stone chests

root bundles

fibers bags

hide sacks

fungi vats

metal boxes

crystal caskets

ice boxes

### WEATHER, PLANTS, ECOSYSTEMS, AND DISASTERS

Module P — Weather Simulation

Weather types:

fog

drizzle

heavy rain

thunderstorms

blizzards

snow

frost

heatwaves

droughts

Weather affects:

visibility

temperature

hydration

movement

health risk

Module Q — Ecosystem & Plant Simulation

Plants:

grow

seed

spread

compete

wither

decay

Ecosystems shift over time via:

climate changes

resource depletion

invasive species

natural predators

Module R — Natural Disasters

Triggered by environmental conditions:

Floods

Wildfires

Drought → famine

Plagues

Storm surges

Invasions / infestations

Cold snaps

Impact:

biome transformation

resource redistribution

agent migration

mortality events

social upheaval

### UI & VISUAL SYSTEMS

Module S — Rendering

Pixel sprites

Layered characters

Weather overlays

Biome coloration

Animated water

Day/night lighting

Module T — UI Elements

Radial menus

Inventory grid

Moodlets

Need bars

Injury overlays

Map visualization

Debug overlays

Module U — World Map

Shows:

elevation

biomes

climates

weather

agent migration

disasters

resource hotspots

### SIMULATION CLOCK

Module V — Time & Celestial Events

Tick-based clock controlling:

day/night

seasons

moon phases

eclipses

solstices

meteor showers

Celestial events influence:

magic

moods

wildlife behavior

weather patterns

### DEVELOPMENT PHASES

Phase 1 — Foundations

ECS framework

YAML loader

Map grid + world data structure

Rendering pipeline

Basic UI

Phase 2 — Tectonics & World Generation

Plates

Elevation map

Hydrology

Biomes

Resource spawning

Phase 3 — Agents (Basic)

DNA generation

Appearance builder

Movement + pathfinding

Basic needs

Basic social AI

Phase 4 — Crafting & Inventory

Items

Recipes

Containers

Crafting logic

Phase 5 — Advanced AI

Emotions

Relationships

Skills

Life stages

Reproduction

Gossip & memory

Phase 6 — Ecosystem Systems

Growth cycles

Weather

Disasters

Food chains

Phase 7 — Polishing Tools

TypeScript editors

Debug UI

YAML validation tools

## See Also

- [Technical Design Doctrine](../02-technical/tdd.md) - Non-negotiable coding standards
- [Style Guide](../02-technical/style-guide.md) - Coding conventions and best practices
- [Project Structure](../02-technical/project-structure.md) - File organization and modules
- [Specifications](../02-technical/specifications.md) - Performance targets and constraints
- [Game Design Document](../01-project/design.md) - High-level system overview
