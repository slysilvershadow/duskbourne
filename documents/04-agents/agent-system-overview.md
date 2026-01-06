# 🧬 Agents: Biology, Psychology & AI Interconnections

This document is a conceptual overview of how Genetics, Personality, and Behavior are intended to interconnect within the Duskbourne Divine simulation. It explains design intent and planned causal relationships to aid developer understanding. This document is non-authoritative: some referenced systems or sections may be incomplete, missing, or subject to change, and links should not be treated as specifications. Use this as a guide for understanding, not a rulebook for implementation.

---

## 1. Genetics → Personality

**Concept:** Genetics provides the biological foundation for psychological traits.

- **Example:**

  * A dopamine-related allele may increase risk-taking tendencies.
  * A stress-resilience gene may reduce panic reactions in dangerous situations.

**Cross-links:**

- See [Personality Traits](../04-agents/personality.md#trait-inheritance) for detailed mapping of alleles to personality traits.
- Related: [Genetics](../04-agents/genetics.md#physical-attributes) for physical traits that may influence behavior.

---

## 2. Personality → Behavior

**Concept:** Personality defines the probabilities and tendencies for AI decision-making.

- **Example:**

  * An agent with **high curiosity** is more likely to explore new environments.
  * An agent with **low patience** may abandon tasks early.

**Cross-links:**

- See [Behavior Trees & Utility AI](../04-agents/behavior.md#decision-logic) for implementation details.
- Personality trait weights can be referenced in the behavior decision logic ([Personality](../04-agents/personality.md#trait-weighting)).

---

## 3. Genetics → Behavior (Direct Influence)

**Concept:** Physical traits encoded in Genetics can also directly modify Behavior.

- **Example:**

  * Strong leg muscles from Genetics → higher movement speed → faster exploration in Behavior.
  * Height or reach traits → access to specific tasks or items.

**Cross-links:**

- See [Behavior Action Modifiers](../04-agents/behavior.md#physical-modifiers) for integrating physical traits into AI behavior.
- See [Genetics Physical Attributes](../04-agents/genetics.md#physical-attributes) for trait definitions.

---

## 4. Visual Overview

```
Genetics ──> Personality ──> Behavior
    │                        ▲
    └──────── Direct Influence ┘
```

- **Genetics → Personality:** Determines psychological traits.
- **Personality → Behavior:** Modulates AI choices.
- **Genetics → Behavior:** Modifies actions via physical capability.

---

## 5. Best Practices for Developers

1. **Document upstream/downstream dependencies:** Each module should note which other modules influence it.
2. **Use trait tables:** Define alleles, personality traits, and behavior modifiers in a structured table for clarity.
3. **Test emergent behaviors:** Verify that changes in genetics or personality propagate correctly to behavior.
4. **Maintain cross-links in docs:** Inline Markdown links help developers navigate the causal chain.

---

# 🧬 Agent Traits Reference Table: Genetics, Personality & Behavior

This table explicitly maps **genetic alleles**, **personality traits**, and **behavioral modifiers**, providing a practical guide for developers implementing AI agents.

---

## 1. Genetic Traits → Personality → Behavior

| Genetic Trait        | Personality Effect  | Example Behavioral Outcome                            | Notes / Links                                                             |
| -------------------- | ------------------- | ----------------------------------------------------- | ------------------------------------------------------------------------- |
| Dopamine Sensitivity | Increased Curiosity | Explores new biomes, more likely to try risky actions | See [Personality Traits](../04-agents/personality.md#curiosity)           |
| Stress-Resilience    | Lower Anxiety       | Maintains focus during crises, slower panic response  | See [Behavior Panic Logic](../04-agents/behavior.md#panic-handling)       |
| Aggression Allele    | Higher Aggression   | More likely to attack or defend aggressively          | [Behavior Combat Trees](../04-agents/behavior.md#combat)                  |
| Endurance Gene       | High Stamina        | Longer continuous activity, less fatigue              | [Behavior Movement](../04-agents/behavior.md#movement)                    |
| Sociability Gene     | Higher Social Drive | Seeks interaction, forms groups                       | [Behavior Social Interactions](../04-agents/behavior.md#social-behaviors) |
| Risk-Taking Allele   | Lower Caution       | Engages in hazardous tasks                            | [Behavior Risk Assessment](../04-agents/behavior.md#risk-evaluation)      |
| Visual Acuity Gene   | Sharp Vision        | Better spotting resources or threats                  | Direct effect on exploration & hunting behaviors                          |
| Strength Gene        | High Physical Power | Can carry heavier loads, fight more effectively       | Direct effect on combat and labor actions                                 |

---

## 2. Personality Traits → Behavior Modifiers

| Personality Trait | Behavior Influence                | Example Actions                                 | Notes / Links                                                              |
| ----------------- | --------------------------------- | ----------------------------------------------- | -------------------------------------------------------------------------- |
| Curiosity         | Increases exploration probability | Moves to unexplored areas, investigates objects | [Behavior Decision Logic](../04-agents/behavior.md#decision-probabilities) |
| Patience          | Task persistence                  | Completes long crafting or building tasks       | [Behavior Task Handling](../04-agents/behavior.md#task-completion)         |
| Aggression        | Combat engagement                 | Attacks hostile agents, defends territory       | [Behavior Combat Trees](../04-agents/behavior.md#combat)                   |
| Anxiety           | Risk-avoidance                    | Avoids danger, flees from threats               | [Behavior Panic Handling](../04-agents/behavior.md#panic)                  |
| Social Drive      | Interaction likelihood            | Seeks alliances, trades, forms groups           | [Behavior Social Interactions](../04-agents/behavior.md#social-behaviors)  |
| Caution           | Safety preference                 | Avoids hazardous zones, careful exploration     | Ties back to Risk-Taking allele                                            |

---

## 3. Direct Genetic Influence on Behavior

| Genetic Trait  | Direct Behavior Modifier | Example                            | Notes / Links                          |
| -------------- | ------------------------ | ---------------------------------- | -------------------------------------- |
| Endurance Gene | Max Action Points        | Can move longer distances per tick | Overrides personality-based limits     |
| Strength Gene  | Carrying Capacity        | Can carry heavier items            | Modifies inventory & crafting behavior |
| Visual Acuity  | Detection Range          | Spots distant threats or resources | Modifies AI perception systems         |
| Speed Gene     | Movement Rate            | Faster exploration                 | Adjusts navigation & pathfinding       |

---

## 4. Implementation Notes

- **Causal Flow:** Genetics → Personality → Behavior, with some traits directly modifying behavior.
- **Decision Trees / Utility AI:** Each behavior node should query both **personality weights** and **physical capabilities**.
- **Testing:** Use the table to design test agents with varied trait combinations and observe emergent behaviors.
- **Documentation:** Maintain cross-links to original trait definitions and behavior logic for clarity.
