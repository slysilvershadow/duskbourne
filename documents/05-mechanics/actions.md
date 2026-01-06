# Actions System

Actions are specific activities agents can perform, requiring stat checks and skill applications.

## Movement Actions

### Walking (Stamina: 0.3, Dexterity: 0.2)

- **Description**: Normal ground movement
- **Requirements**: Clear terrain, adequate energy
- **Effects**: Moderate speed, low energy cost

### Running (Stamina: 0.6, Dexterity: 0.4)

- **Description**: Fast movement with energy cost
- **Requirements**: Good fitness, open terrain
- **Effects**: High speed, significant energy drain

### Jumping (Strength: 0.4, Dexterity: 0.6)

- **Description**: Vertical or horizontal leaps
- **Requirements**: Adequate strength, coordination
- **Effects**: Cross obstacles, reach high places

### Climbing (Strength: 0.5, Dexterity: 0.5)

- **Description**: Vertical surface ascension
- **Requirements**: Hand/foot holds, upper body strength
- **Effects**: Access elevated areas, slow movement

### Crouching (Dexterity: 0.6, Stealth: 0.4)

- **Description**: Low-profile movement
- **Requirements**: Stealth skill, appropriate terrain
- **Effects**: Reduced visibility, slower movement

## Interaction Actions

### Inspecting (Perception: 0.7, Intelligence: 0.3)

- **Description**: Examining objects or areas closely
- **Requirements**: Adequate light, time available
- **Effects**: Discover details, hidden items, clues

### Picking Up (Dexterity: 0.6, Strength: 0.4)

- **Description**: Collecting items from ground or surfaces
- **Requirements**: Item accessibility, carrying capacity
- **Effects**: Add to inventory, item acquisition

### Using (Dexterity: 0.5, Intelligence: 0.5)

- **Description**: Operating tools or objects
- **Requirements**: Understanding of function, appropriate tool
- **Effects**: Tool effects, item activation

### Speaking (Charisma: 0.7, Intelligence: 0.3)

- **Description**: Verbal communication
- **Requirements**: Language compatibility, social context
- **Effects**: Information exchange, relationship changes

### Trading (Charisma: 0.6, Perception: 0.4)

- **Description**: Bartering goods or services
- **Requirements**: Items to trade, willing participants
- **Effects**: Item exchange, relationship modification

## Combat Actions

### Attacking (Strength: 0.5, Dexterity: 0.5)

- **Description**: Offensive strikes with weapons
- **Requirements**: Weapon equipped, target in range
- **Effects**: Damage dealt, combat engagement

### Defending (Strength: 0.5, Willpower: 0.5)

- **Description**: Protective stances and blocks
- **Requirements**: Appropriate weapon/shield, combat awareness
- **Effects**: Damage reduction, counter opportunities

### Dodging (Dexterity: 0.6, Perception: 0.4)

- **Description**: Evasive movement to avoid attacks
- **Requirements**: Space to maneuver, quick reflexes
- **Effects**: Attack avoidance, positioning changes

### Special Ability (Varies by skill)

- **Description**: Unique combat techniques
- **Requirements**: Skill proficiency, appropriate situation
- **Effects**: Enhanced combat effects, tactical advantages

## Crafting Actions

### Gathering (Stamina: 0.4, Perception: 0.3)

- **Description**: Collecting raw materials
- **Requirements**: Resource availability, appropriate tools
- **Effects**: Material acquisition, resource depletion

### Processing (Dexterity: 0.5, Intelligence: 0.3)

- **Description**: Converting raw materials
- **Requirements**: Crafting station, recipe knowledge
- **Effects**: Material transformation, item creation

### Building (Strength: 0.4, Dexterity: 0.4)

- **Description**: Constructing structures or items
- **Requirements**: Materials

## Actions Quick Reference

| Category         | Action          | Stat Weights                     | Skill Used                             |
| ---------------- | --------------- | -------------------------------- | -------------------------------------- |
| **Movement**     | Walk            | Stamina 0.2                      | —                                      |
|                  | Run             | Stamina 0.6, Dexterity 0.4       | —                                      |
|                  | Jump            | Strength 0.4, Dexterity 0.6      | —                                      |
|                  | Climb           | Strength 0.5, Dexterity 0.5      | —                                      |
|                  | Crouch          | Dexterity 0.6, Stealth 0.4       | Stealth                                |
| **Interaction**  | Inspect         | Perception 0.7, Intelligence 0.3 | Foraging, Observation                  |
|                  | Pick Up         | Dexterity 0.6, Strength 0.4      | —                                      |
|                  | Use             | Dexterity 0.5, Intelligence 0.5  | —                                      |
|                  | Speak           | Charisma 0.7, Intelligence 0.3   | Conversation, Charisma                 |
|                  | Trade           | Charisma 0.6, Perception 0.4     | Bartering, Negotiation                 |
| **Combat**       | Attack          | Strength 0.5, Dexterity 0.5      | Melee, Archery, Martial Arts           |
|                  | Defend          | Strength 0.5, Willpower 0.5      | Defense                                |
|                  | Dodge           | Dexterity 0.6, Perception 0.4    | Reflex, Martial Arts                   |
|                  | Special Ability | Willpower 0.6, Intelligence 0.4  | Spellcraft, Tactics                    |
|                  | Equip/Swap      | Dexterity 0.6, Intelligence 0.4  | —                                      |
| **Utility**      | Craft           | Dexterity 0.5, Intelligence 0.5  | Crafting, Smithing, Tailoring, Alchemy |
|                  | Heal            | Willpower 0.6, Intelligence 0.4  | First Aid, Spiritual Healing, Alchemy  |
|                  | Rest            | —                                | —                                      |
|                  | Relieve Bladder | Dexterity 0.5                    | —                                      |
|                  | Meditate        | Willpower 0.7                    | Spiritual Healing                      |
|                  | Engage in Hobby | Charisma 0.5                     | Performance                            |
|                  | Signal          | Perception 0.5, Charisma 0.5     | Tactics, Communication                 |
| **Social**       | Befriend        | Charisma 0.7, Empathy 0.3        | Diplomacy, Empathy                     |
|                  | Intimidate      | Charisma 0.6, Strength 0.4       | Leadership                             |
|                  | Persuade        | Charisma 0.7, Intelligence 0.3   | Negotiation, Bartering                 |
|                  | Lie             | Intelligence 0.6, Charisma 0.4   | Deception                              |
| **Tactical**     | Wait            | Willpower 1.0                    | —                                      |
|                  | Scout           | Perception 0.7, Dexterity 0.3    | Navigation                             |
|                  | Prepare         | Willpower 0.6, Intelligence 0.4  | Tactics                                |
|                  | Distract        | Charisma 0.5, Dexterity 0.5      | Stealth, Performance                   |
|                  | Camouflage      | Dexterity 0.6, Intelligence 0.4  | Stealth                                |
| **Construction** | Build           | Strength 0.5, Intelligence 0.5   | Masonry, Carpentry, Engineering        |
|                  | Repair          | Dexterity 0.5, Intelligence 0.5  | Engineering, Masonry                   |
|                  | Survey          | Intelligence 0.7, Perception 0.3 | Design, Architecture                   |
|                  | Excavate        | Strength 0.6, Willpower 0.4      | Earthwork                              |
| **Resource**     | Plant           | Intelligence 0.6, Dexterity 0.4  | Farming                                |
|                  | Harvest         | Dexterity 0.6, Perception 0.4    | Farming, Foraging                      |
|                  | Tame            | Dexterity 0.6, Willpower 0.4     | Taming                                 |
|                  | Hunt            | Perception 0.5, Strength 0.5     | Tracking, Archery, Combat              |
|                  | Fish            | Dexterity 0.6, Perception 0.4    | Fishing                                |
|                  | Mine            | Strength 0.6, Willpower 0.4      | Mining                                 |
|                  | Chop            | Strength 0.7, Dexterity 0.3      | Logging                                |
