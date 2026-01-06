# Animal System

## Overview

The animal system is designed to create a diverse and dynamic ecosystem where creatures interact with the environment, each other, and the player. Animals are categorized into three main types: Mammals, Reptiles, and Insects. Each creature has DNA that determines its sprite makeup, initial attributes, and behaviors. DNA affects appearance only, not personality.

## Creature Types

### Mammals

- **Examples**: Wolves, deer, bears, rabbits, foxes, lions, elephants, monkeys
- **Characteristics**: Warm-blooded, fur-covered, live birth, nurse young with milk
- **Behaviors**: Social packs, territorial marking, migration patterns, parental care

### Reptiles  

- **Examples**: Snakes, lizards, turtles, crocodiles, dinosaurs
- **Characteristics**: Cold-blooded, scaly skin, egg-laying, basking for heat
- **Behaviors**: Ambush hunting, territorial displays, seasonal hibernation, basking

### Insects

- **Examples**: Bees, ants, beetles, butterflies, spiders, wasps
- **Characteristics**: Exoskeleton, metamorphosis, social colonies, pheromone communication
- **Behaviors**: Swarm intelligence, caste systems, pheromone trails, seasonal emergence

## Genetics

> **Note**: Full details on genetic structure, alleles, and inheritance are located in [genetics.md](genetics.md).

Each creature's DNA strand determines:

- **Body Type**: Size, shape, limb configuration
- **Facial Structure**: Eyes, ears, nose, mouth features
- **Tail and Ear Types**: Length, shape, mobility
- **Skin Tone**: Base coloration and patterns
- **Hairstyle and Color**: Fur patterns, mane styles, feather arrangements
- **Initial Stats**: Strength, speed, intelligence, health
- **Behavioral Tendencies**: Aggression, curiosity, sociality

## Attributes and Stats

### Core Stats

- **Strength**: Physical power, combat effectiveness, carrying capacity
- **Dexterity**: Agility, precision, evasion
- **Constitution**: Health, endurance, disease resistance
- **Intelligence**: Problem-solving, learning capacity, tool use
- **Perception**: Awareness, sensory acuity, tracking ability
- **Charisma**: Social influence, mating success, leadership

### Derived Stats

- **Health**: Overall vitality and damage resistance
- **Speed**: Movement rate and reaction time
- **Attack Power**: Combat effectiveness
- **Defense**: Damage mitigation
- **Social Standing**: Influence within species groups

## Behaviors and AI

### Basic Behaviors

- **Foraging**: Searching for food sources
- **Hunting**: Pursuing prey or defending territory
- **Resting**: Sleeping, conserving energy
- **Socializing**: Interacting with pack/group members
- **Migration**: Seasonal movement patterns
- **Mating**: Reproduction and courtship rituals

### Advanced Behaviors

- **Territorial Defense**: Protecting home ranges
- **Pack Hunting**: Coordinated group predation
- **Parental Care**: Raising and teaching offspring
- **Tool Use**: Using environment for advantage
- **Learning**: Adapting behaviors based on experience

## Life Cycle

### Stages

1. **Infancy**: High vulnerability, rapid growth, parental dependence
2. **Juvenile**: Learning behaviors, developing skills, exploring
3. **Adult**: Peak physical condition, reproduction, territory establishment
4. **Elder**: Wisdom accumulation, reduced physical ability, mentoring

### Reproduction

- **Mating Rituals**: Courtship displays, territory displays
- **Gestation**: Development period varies by species
- **Offspring**: Inherit DNA combinations from parents
- **Rearing**: Parental investment in teaching and protection

## Environmental Interactions

### Habitat Preferences

- **Climate Adaptation**: Temperature, humidity, seasonal changes
- **Terrain Navigation**: Movement through different landscapes
- **Resource Utilization**: Food sources, water, shelter

### Ecosystem Role

- **Predator/Prey Dynamics**: Food chain interactions
- **Competition**: Resource competition with other species
- **Symbiosis**: Mutualistic relationships with other creatures
- **Population Control**: Natural balance through predation and starvation

## Player Interactions

### Taming and Domestication

- **Trust Building**: Consistent positive interactions
- **Training**: Teaching commands and behaviors
- **Breeding**: Selective reproduction for desired traits
- **Bonding**: Emotional attachment and loyalty

### Combat and Defense

- **Aggression Triggers**: Threat perception and response
- **Pack Tactics**: Group coordination against threats
- **Escape Behaviors**: Flight responses and hiding
- **Defensive Strategies**: Warning displays, camouflage

## Implementation Notes

### Sprite System

- Modular components for different body parts
- DNA-driven sprite assembly
- Animation states for different behaviors
- Seasonal appearance changes

### AI Architecture

- Behavior trees for decision making
- State machines for activity cycles
- Learning systems for adaptation
- Social network modeling

### Performance Considerations

- LOD (Level of Detail) for distant creatures
- Instancing for identical species
- Procedural generation of individual variations
- Efficient pathfinding and collision detection
