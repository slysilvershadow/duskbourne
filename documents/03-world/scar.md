# World Scar System Design

## Purpose

This document defines **World Scars** as a core worldbuilding and simulation concept. World Scars are persistent, large-scale wounds left on the world by catastrophic events. They exist to ensure that history, conflict, and consequence are permanently reflected in terrain, systems, and player experience.

World Scars are not locations created for spectacle. They are **states of damage** that alter how the world behaves.

This document is intentionally system-facing and non-code. It describes *what must be true* for all World Scars, regardless of implementation.

---

## Core Concept

A **World Scar** is a permanent condition applied to a region that modifies environmental behavior, systemic rules, and narrative interpretation.

A city, forest, or landmass may be destroyed—but the Scar remains.

World Scars represent:

- Consequence without reset
- Memory embedded in terrain
- Failure that reshaped the world

They are meant to be felt before they are understood.

---

## Narrative Role

World Scars exist to:

- Ground historical conflicts in tangible aftermath
- Demonstrate that no ideology or faction is without fault
- Provide locations defined by absence, distortion, or refusal
- Encourage discovery through exploration rather than exposition

They should never exist only in lore text.

---

## Timeline Placement

- Each World Scar originates from a specific historical event.
- The event is known, misremembered, or denied depending on faction.
- Details are fragmented and revealed indirectly over time.
- The Scar persists into the present day, unchanged.

---

## Regional Identity

A World Scar:

- Occupies a defined region
- Overrides the region’s original purpose or identity
- Cannot be fully restored or undone
- Is not meant to be settled or normalized

Any resemblance to a former city or biome should feel like a ghost.

---

## Scar Definition (Design-Level)

Every World Scar must define the following quantified properties. These values are intentionally abstract and system-agnostic, meant to be consumed by multiple systems.

Each value is rated on a **0–100 scale**, where 0 is unaffected and 100 is absolute.

- **Environmental Stability (0–100):** How intact physical reality is.

  - 0–20: Stable, normal world behavior
  - 21–60: Noticeable anomalies
  - 61–100: Reality-altering conditions

- **Biological Viability (0–100):** How capable the region is of supporting normal life.

  - 0–30: Thriving ecosystem
  - 31–70: Sparse or altered life
  - 71–100: Near-total absence of life

- **Structural Integrity (0–100):** How usable existing or new structures are.

  - 0–30: Normal construction
  - 31–70: Reinforcement required
  - 71–100: Construction functionally impossible

- **Cognitive Pressure (0–100):** Psychological or spiritual strain on characters.

  - 0–30: No effect
  - 31–60: Discomfort or unease
  - 61–100: Dread, obsession, or madness

- **Cultural Taboo (0–100):** How strongly societies discourage interaction.

  - 0–30: Known but tolerated
  - 31–70: Avoided, stigmatized
  - 71–100: Forbidden or erased

These values define how every system interprets the region.

---

## Environmental Effects

Environmental behavior is driven by Environmental Stability.

- Stability 0–30: Normal biome rules apply
- Stability 31–60: Visual distortion, unreliable weather (precipitation variance +20%)
- Stability 61–100: Persistent anomalies, suppressed systems (temperature fluctuation ±5°C)

Environmental presentation must scale with severity.

**Agent Effects Formulas:**

- Health decay rate += (100 - Biological_Viability) * 0.001 per tick
- Stress decay rate += Cognitive_Pressure * 0.01 per tick
- Skill success chance *= (1 - (Structural_Integrity / 100) * 0.5)
- Action energy cost += Environmental_Stability * 0.01
- Movement speed *= (1 - (Environmental_Stability / 100) * 0.2)

**AI Behavior Thresholds:**

- If Cognitive_Pressure > 60, avoid Scar (utility -0.5)
- If Biological_Viability < 30, flee Scar (utility -1.0)
- If Structural_Integrity < 50, reduce exploration (utility -0.3)

**Player Interaction Thresholds:**

- Scar entry warning at Environmental_Stability > 50
- Action failure popup at Structural_Integrity < 70
- Sanity damage at Cognitive_Pressure > 40 (sanity -= pressure * 0.05 per hour)

---

## Biological Effects

Biological Viability determines living presence.

- Viability 0–30: Normal fauna and flora
- Viability 31–60: Rare, altered, or symbolic life
- Viability 61–100: Life absent except for anomalies

Absence is a deliberate signal, not empty space.

---

## NPC and Cultural Behavior

- Most NPCs avoid World Scars unless motivated by belief, desperation, or duty
- Dialogue references are indirect or euphemistic
- Different factions interpret the same Scar differently
- Responsibility is disputed, denied, or reframed

No single truth should be universally accepted.

---

## Player Experience Goals

- Entry should feel wrong, quiet, or heavy
- Systems should subtly fail or behave differently
- The player should understand danger before being told
- Full understanding should require time and synthesis

World Scars reward attention, not haste.

---

## Gameplay Restrictions

Restrictions scale primarily with Structural Integrity and Environmental Stability.

Suggested thresholds:

- Integrity 0–30: Normal gameplay
- Integrity 31–60: Increased costs, failure chance
- Integrity 61–100: Systems disabled entirely

Players should learn these limits through friction, not UI warnings.

---

## Rewards and Incentives

World Scars may contain:

- Unique materials or artifacts
- Knowledge unavailable elsewhere
- High-risk, high-impact discoveries

Rewards should feel earned and morally complex.

---

## Progression and Gating

World Scars are gated by aggregate severity.

Aggregate severity is calculated as the average of all Scar values. However, individual systems may additionally gate behavior based on **peak severity** (any single value exceeding a threshold).

Suggested aggregate severity bands:

- 0–30: Accessible early
- 31–60: Mid-game challenge
- 61–100: Late-game or endgame

Preparation may reduce penalties but never removes them entirely.

---

## Scar Influence Gradient

World Scars exert diminishing influence beyond their defined region.

- Effects weaken with distance but never fully disappear
- Peripheral zones may exhibit ecological thinning, social avoidance, or altered weather
- Players should feel a Scar before they see it

This gradient allows foreshadowing without explicit boundaries.

---

## Reusability

World Scars are a reusable design pattern, not one-off locations.

Examples include:

- Vitrified cities
- Flooded land
- Volcanic eruption sites
- Collapsed mountain realms
- Godfall (meteorite) impact sites

Each instance follows the same rules, with different expressions.

---

## The First World Scar: The Vitrified City

The **Vitrified City** is the first and mandatory World Scar.

### Baseline Severity (Cannot Be Reduced)

- Environmental Stability: 85
- Biological Viability: 90
- Structural Integrity: 95
- Cognitive Pressure: 65
- Cultural Taboo: 80

Existing structures are fused, hollow, or load-bearing in ways that defy reinforcement. New construction is functionally impossible beyond temporary or sacrificial structures.

### Interpretive Primacy

The Vitrified City defines the world’s understanding of catastrophe.

All subsequent World Scars are interpreted, compared, and culturally framed in relation to it. No Scar may exceed its baseline severity without redefining the world’s history, cosmology, or fundamental assumptions.

This Scar establishes the upper bounds of early-world catastrophe.

---

## Design Rule

If a system interacts with terrain, time, life, memory, or behavior, it must respond to the presence of a World Scar.

Systems may reduce penalties through preparation, belief, or technology, but may never nullify a Scar’s effects entirely.

If a World Scar becomes safe, convenient, or routine, it has failed and must be re-evaluated.

---

## Success Criteria

This system is successful if:

- Players sense past catastrophe without being told
- The world behaves as though it remembers
- Entering a World Scar feels like a decision
- The world never forgets what it survived

## Persistence and Propagation

World Scars increase cognitive pressure (stress decay +20%), biological viability (health penalties), and structural integrity (action failures). Agents avoid or adapt psychologically. Scars propagate influence across space, weakening with distance but never disappearing.
