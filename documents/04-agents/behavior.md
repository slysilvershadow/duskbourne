# Behavior System

## Overview

The behavior system governs how agents act in the world, making decisions based on needs, emotions, personality traits, and environmental stimuli. Behaviors are organized hierarchically from basic survival instincts to complex social interactions. Conflict emerges from mutual exclusion without defaulting to violence.

## Core Behavior Categories

### Survival Behaviors

- **Foraging**: Searching for food and resources
- **Sheltering**: Finding or building protection from elements
- **Resting**: Sleeping and recovering energy
- **Drinking**: Seeking water sources
- **Healing**: Treating injuries and illnesses

### Social Behaviors

- **Greeting**: Initial social interactions
- **Conversation**: Exchanging information and building relationships
- **Cooperation**: Working together on tasks
- **Competition**: Rivalrous interactions
- **Courtship**: Romantic and mating behaviors
- **Parenting**: Caring for offspring

### Exploration Behaviors

- **Scouting**: Investigating unknown areas
- **Mapping**: Recording geographical knowledge
- **Resource Discovery**: Finding new materials and locations
- **Migration**: Seasonal movement patterns

### Combat Behaviors

- **Defensive**: Protecting self and territory
- **Aggressive**: Attacking threats
- **Strategic**: Tactical combat decisions
- **Retreat**: Fleeing dangerous situations

## Behavior Architecture

### Behavior Trees

Hierarchical decision structures:

```
Root
├── Survival Priority
│   ├── Health Critical?
│   │   ├── Seek Healing
│   │   └── Continue
│   └── Hunger Check
│       ├── Forage
│       └── Continue
├── Social Priority
│   ├── Relationship Opportunities
│   │   ├── Initiate Conversation
│   │   └── Continue
│   └── Group Needs
│       ├── Assist Allies
│       └── Continue
└── Exploration Priority
    ├── Unknown Areas
    │   ├── Investigate
    │   └── Continue
    └── Resource Opportunities
        ├── Gather
        └── Continue
```

### Utility AI System

Behavior selection based on utility scores:

- **Need Satisfaction**: How well behavior meets current needs
- **Risk Assessment**: Danger level of the behavior
- **Trait Influence**: Personality modifiers
- **Environmental Factors**: Weather, time, location
- **Social Context**: Relationships and group dynamics

### State Machines

Finite state machines for complex behaviors:

- **Idle**: Default resting state
- **Alert**: Increased awareness
- **Active**: Engaged in task
- **Social**: Interacting with others
- **Combat**: Fighting or fleeing
- **Recovery**: Healing or resting

## Decision Making Process

### 1. Need Assessment

Evaluate current need levels:

- Health, hunger, thirst, energy
- Social fulfillment, safety, curiosity
- Long-term goals and motivations

### 2. Option Generation

Brainstorm possible actions:

- Immediate survival needs
- Social opportunities
- Exploration possibilities
- Skill development activities

### 3. Utility Calculation

Score each option:

```
Utility = (Need_Satisfaction × Weight) + (Trait_Bonus) - (Risk_Penalty) + (Social_Benefit)
```

### 4. Behavior Selection

Choose highest utility action, considering:

- Personality trait influences (see Trait Modifiers below)
- Past experience and learning
- Current emotional state
- Environmental constraints

#### Trait Modifiers to Utility Scores

Traits modify behavior utility based on strength (1-10 scale). Modifiers are additive to base utility.

- **Temperament Domain**:
  - Calm: +0.1 to Resting, -0.05 to Combat
  - Anxious: -0.1 to Exploration, +0.05 to Sheltering
  - Aggressive: +0.2 to Combat, -0.1 to Social

- **Interaction Domain**:
  - Social: +0.15 to Cooperation, +0.1 to Conversation
  - Solitary: -0.1 to Group activities, +0.1 to Exploration
  - Dominant: +0.1 to Leadership, -0.05 to Following

- **Emotion Domain**:
  - Empathetic: +0.2 to Social, +0.1 to Healing
  - Stoic: -0.05 to Emotional responses, +0.1 to Combat
  - Dramatic: +0.1 to Performance, -0.05 to Subtle actions

- **Cognition Domain**:
  - Analytical: +0.1 to Planning, +0.05 to Crafting
  - Creative: +0.15 to Innovation, -0.05 to Routine
  - Practical: +0.1 to Survival, +0.05 to Building

- **Socialization Domain**:
  - Popular: +0.2 to Social gatherings, +0.1 to Trade
  - Outcast: -0.15 to Social, +0.1 to Solitary exploration
  - Mediator: +0.15 to Conflict resolution, +0.1 to Diplomacy

- **Identity Domain**:
  - Confident: +0.2 to Risk-taking, +0.1 to Leadership
  - Insecure: -0.1 to Challenges, +0.05 to Safe behaviors
  - Independent: +0.15 to Solo activities, -0.05 to Group

- **Purpose Domain**:
  - Ambitious: +0.2 to Goal-driven tasks, +0.1 to Skill improvement
  - Content: +0.1 to Relaxation, -0.05 to High-risk
  - Altruistic: +0.15 to Helping others, +0.1 to Social

- **Morals Domain**:
  - Ethical: +0.1 to Honorable actions, -0.1 to Deceptive
  - Pragmatic: +0.1 to Efficient solutions, neutral to ethics
  - Cynical: -0.05 to Trust-based, +0.1 to Self-preserving

- **Perspective Domain**:
  - Wise: +0.15 to Teaching, +0.1 to Long-term planning
  - Bitter: -0.1 to Social, +0.05 to Defensive
  - Nostalgic: +0.1 to Tradition, -0.05 to Innovation

- **Legacy Domain**:
  - Proud: +0.2 to Achievements, +0.1 to Leadership
  - Regretful: -0.1 to New ventures, +0.05 to Reflection
  - Generous: +0.15 to Sharing, +0.1 to Mentorship

Modifiers scale with trait strength: full at 7-10, half at 4-6, quarter at 1-3.

### 5. Action Execution

Perform the chosen behavior with appropriate animations and effects.

## Learning and Adaptation

### Experience-Based Learning

- **Success Reinforcement**: Positive outcomes strengthen behavior patterns
- **Failure Adjustment**: Negative results modify future decisions
- **Observation Learning**: Watching others improves behavior repertoire

### Personality Influence

Traits modify behavior tendencies:

- **Bold** characters take more risks
- **Cautious** characters avoid danger
- **Social** characters prioritize interactions
- **Independent** characters prefer solitary activities

### Emotional State Effects

Current emotions influence choices:

- **Happy**: More likely to socialize and explore
- **Angry**: More aggressive and confrontational
- **Fearful**: More defensive and avoidant
- **Curious**: More exploratory and investigative

## Social Dynamics

### Relationship-Based Behaviors

- **Friends**: Cooperative, helpful, trusting
- **Rivals**: Competitive, challenging, suspicious
- **Mentors**: Teaching, guiding, patient
- **Allies**: Strategic cooperation, mutual defense

### Group Behaviors

- **Leadership**: Directing group activities
- **Following**: Supporting group decisions
- **Conflict Resolution**: Mediating disputes
- **Resource Sharing**: Distributing goods equitably

### Cultural Influences

- **Clan Traditions**: Behavior patterns specific to cultural groups
- **Taboos**: Forbidden actions and topics
- **Rituals**: Ceremonial behaviors and customs

## Environmental Interactions

### Weather Effects

- **Rain**: Seek shelter, reduced visibility
- **Heat**: Seek shade, increased thirst
- **Cold**: Seek warmth, reduced activity
- **Storm**: Hide, increased danger

### Time of Day

- **Dawn**: Increased activity, foraging
- **Day**: Full exploration and social interaction
- **Dusk**: Return to shelter, winding down
- **Night**: Resting, limited activity

### Seasonal Changes

- **Spring**: Mating, exploration, growth
- **Summer**: Abundant resources, social gatherings
- **Autumn**: Harvesting, preparation, migration
- **Winter**: Conservation, sheltering, minimal activity

## Implementation Considerations

### Performance Optimization

- **Behavior Caching**: Pre-calculate common decision trees
- **LOD System**: Simplified AI for distant agents
- **Parallel Processing**: Multi-threaded behavior evaluation

### Debugging Tools

- **Behavior Logs**: Record decision-making processes
- **Utility Visualization**: Display scoring for behavior options
- **State Inspection**: View current behavior states and transitions

### Balancing

- **Need Weights**: Adjust priority of different requirements
- **Risk Thresholds**: Tune acceptable danger levels
- **Trait Strengths**: Balance personality influence vs. situational factors
