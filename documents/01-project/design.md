# DUSKBOURNE DIVINE — GAME DESIGN DOCUMENT (GDD)

A 2D Top-Down Life Survival Simulation RPG

1. Introduction

Duskbourne Divine is a 2D top-down life survival simulation RPG that blends procedural world generation, agent-based AI, emergent storytelling, and deep crafting systems. Players inhabit a dynamically evolving ecosystem shaped by geological forces, climate patterns, and living agents whose genetics, needs, emotions, and relationships drive unique narratives. The game balances scientific simulation with mystical undertones, creating a world that is as harsh as it is wondrous.

This document outlines all major foundational systems: world generation, biomes, agents, genetics, crafting, needs, weather, AI logic, and the player-facing visual/UI framework.

## World Generation

2.1 Geological Simulation

World creation begins at the planet’s bones:

Fully simulated tectonic plates.

Collisions, subduction, rifting, and spreading zones.

Resulting elevation maps form mountains, basins, ridges, and continental shelves.

Sea-level calibration ensures ~29% land / 71% ocean.

Procedural continent generation guarantees at least two major landmasses.

### Climate & Environmental Modeling

Environmental behavior is defined by:

Latitude-based solar insolation.

Elevation lapse rates and slope/aspect microclimates.

Wind currents, precipitation systems, moisture transport.

Polar ice caps, global temperature gradients.

Procedural rivers, deltas, lakes, aquifers, watersheds.

2.3 Biome Placement

Biomes emerge from combinations of temperature, moisture, latitude, and elevation. The system includes 14 distinct biomes organized into 6 major groups: Forests, Grasslands, Deserts, Wetlands, Highlands, Rocklands, and Coastal regions.

📖 **For complete biome specifications, see: [03-world/biomes.md](../03-world/biomes.md)**

📖 **For technical implementation details, see: [02-technical/architecture.md](../02-technical/architecture.md)**

Examples include:

- **Boreal Forest**: Cold climate forests with moderate moisture
- **Rainforest**: Hot, humid tropical forests
- **Tundra**: Arctic/alpine environments with minimal vegetation
- **Desert**: Arid regions ranging from polar to hot sand deserts

### Biome Groups

- **Forests**: Boreal, Deciduous, Rainforest
- **Grasslands**: Steppe, Savanna
- **Deserts**: Polar, Semi-Arid, Sand
- **Wetlands**: Swamp
- **Highlands**: Tundra, Heath
- **Rocklands**: Chaparral
- **Coastal**: Ocean, Coastal (beaches, cliffs, estuaries)

Each biome contains unique flora, fauna, minerals, and resources appropriate to its environmental conditions.

## Agents

### Agent Design

Agents are human–animal hybrids with:

Modular sprites (body type, facial structure, ears/tails, hairstyles, clothing).

Unique DNA defining appearance and base stats.

a custom created engine skeletal animations for natural movement.

### Perception

Realistic line-of-sight influenced by lighting, weather, obstacles.

Dynamic hearing based on movement, terrain, and agent stats.

### Physical Needs

Each need has urgency curves, decay rates, thresholds, and consequences:

Hunger

Thirst

Fatigue

Hygiene

Bladder

Pain

Health

Mana

Temperature regulation

### Emotional & Cognitive Needs

Morale

Motivation

Stress

Sanity

Enjoyment

Focus

Social Fulfillment

These shape mood states such as calm, inspired, anxious, or agitated.

### Relationships & Social Life

Agents can form:

Friendships

Rivalries

Mentorships

Romance

Familial bonds

Children inherit DNA and learn skills by teaching and observation.

### Life Stages (10 Stages)

Each life stage influences personality development:

Temperament → Interaction → Emotion → Cognition → Socialization → Identity → Purpose → Morals → Perspective → Legacy

### Stats & Skills

Core Stats:
Stamina, Strength, Dexterity, Perception, Willpower, Charisma, Resilience, Vitality.

Derived Stats:
Health, Mana, Carry Capacity, Move Speed, Crafting Speed.

Skills:
Farming, Foraging, Hunting, Combat, Crafting, Alchemy, Healing, Negotiation, Engineering.

Skills level through practice, instruction, and failures.

## Resources & Crafting

### Resource Categories

26 categories, including:

Edible, Drinkable, Medicinal

Textile, Fuel, Mechanical, Alchemical

Tool Materials, Weapon Components, Armor Materials

Ritual, Enchanted, Decorative

Writing, Construction, Magical Essences

Each resource defines:

Biome availability

Seasonal availability

Extraction method

Spoilage/decay

Crafting uses

Trade value

### Crafting System

Recipes identified by ID or tags.

Substitution logic encourages experimentation.

Supports primitive → refined → advanced → magical crafting tiers.

Examples:

Stick + Resin → Crude Torch

Clay + Charcoal → Alchemical Vessel

Metal Frame + Oil → Lantern

#### Containers & Storage

Each storage type has durability, capacity, and environmental strengths/weaknesses:

Bark Baskets (light, water-sensitive)

Clay Pots (fragile, good preservation)

Resin Flasks (moderate durability)

Woven Satchels (portable)

Stone Chests (durable, heavy)

Crystal Caskets (magical, fragile)

Ice Boxes (region-dependent cooling)

### Environment, Weather & Disasters

#### Dynamic Weather

Weather updates in real time:

Fog, drizzle, rain, storms

Snow, blizzards

Heatwaves, droughts

Frost, cold snaps

Weather affects:

Visibility

Temperature

Hydration

Movement speed

Agent health risks (hypothermia, heatstroke)

#### Flora & Fauna Ecology

Plants undergo:

Germination

Growth

Maturation

Seed dispersal

Decay into compost

Animals follow ecological niches and react to climate, food chains, and territorial behavior.

#### Natural Disasters

Triggered by environmental conditions:

Floods

Wildfires

Plagues

Insect swarms

Invasive species

Famines

Disasters reshape landscapes and spark emergent narrative events.

### AI Systems & Simulation Logic

#### Decision Framework

GoalManager: Determines agent priorities based on needs, emotions, environment.

EmotionState: Modifies reactions and decision weights.

Behavior Tree + Utility AI: Hybrid evaluation model. Arbitration hierarchy: Immediate Survival Needs veto all; Existential Threats veto exploration/expression; Long-Term Stability vetoes expression; Opportunity Seeking suggests; Expression lowest.

### Time Simulation

A tick-based clock governs:

Day/night cycle

Seasons

Weather cycles

Celestial events (eclipses, solstices, moon phases)

#### Emergent Gameplay

Agents do not follow scripts—they adapt.
They teach, fail, learn, form relationships, explore, migrate, settle, argue, fall in love, make mistakes, and survive.

### Visuals, Art & User Interface

#### Agent Visuals

Layered sprites reflect:

Age

Injuries

Clothing/gear

Emotional states

#### World Map

The map displays:

Elevation

Biome coloration

Rivers and lakes

Weather overlays

Migration paths

Major events

#### UI Elements

Radial menus

Moodlets

Needs panel

Skill & stat displays

Debug overlays (for development)

### Conclusion

Duskbourne Divine is a rich, meticulously structured simulation world where geology, ecology, magic, and psychology intertwine. Every system feeds into every other system, forming a unified ecosystem capable of surprising the player through emergent behavior. It is a game of survival, creation, curiosity, and consequence—an intricate stage upon which countless stories can unfold.

## See Also

- [Technical Architecture](../02-technical/architecture.md) - Implementation details and system integration
- [World Generation](../03-world/world.md) - Detailed procedural world creation
- [Agent Systems](../04-agents/) - AI, genetics, and personality
- [Mechanics](../05-mechanics/) - Needs, actions, skills, and stats
- [Resources](../06-resources/) - Crafting, items, and resource management

## Master Cross-System Reference

This table links core systems for developer reference. See individual docs for details.

| Need   | Actions            | Skills           | Traits              | Behaviors             | Life Stages            | Biomes                   | Resources        | World Scars                 |
|--------|--------------------|------------------|---------------------|-----------------------|------------------------|--------------------------|------------------|-----------------------------|
| Hunger | Forage, Cook       | Farming, Cooking | Practical, Creative | Survival, Exploration | All (decay varies)     | Forests (abundant food)  | Edible plants    | Viability <50: reduced yield|
| Thirst | Drink, Forage      | Tracking         | Analytical          | Survival              | All                    | Wetlands (high moisture) | Water sources    | Stability <60: contaminated |
| Energy | Rest, Sleep        | —                | Calm, Content       | Resting               | All                    | Highlands (cold slows)   | —                | Pressure >40: fatigue +10%  |
| Health | Heal, Rest         | Healing          | Empathetic          | Survival              | Adult+ (immune boost)  | Forests (medicinal)      | Herbs            | Viability <70: disease risk |
| Morale | Socialize, Perform | Performance      | Social, Optimistic  | Social                | Teen+ (social focus)   | Settlements              | —                | Taboo >50: avoidance        |
| Mana   | Meditate           | Spellcraft       | Focused             | Resting               | Adult+ (mana regen)    | —                        | Magical essences | Stability <80: mana drain   |
| Social | Speak, Trade       | Negotiation      | Loyal, Mediator     | Social                | Toddler+ (interaction) | Coastal (trade)          | —                | Pressure >60: isolation     |

**Key Links:**

- Traits influence behavior utility (e.g., Aggressive +0.2 Combat).
- Life stages unlock trait domains and modify need decay.
- Biomes provide resources affecting needs.
- World Scars impose penalties on all systems.
