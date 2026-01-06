# Needs System

Needs drive agent motivation and behavior, with each having urgency curves and consequences. Arbitration follows a non-democratic hierarchy to resolve competing needs without compromise logic.

## Physical Needs

- **Hunger** (Priority: 1, Decay: 0.05)
  - Urgency: Increases steadily, critical at 80%
  - Consequences: Reduced energy, health damage, weakened combat
  - Satisfaction: Eating food

- **Thirst** (Priority: 2, Decay: 0.08)
  - Urgency: Fast decay, very critical
  - Consequences: Health damage, reduced movement, eventual death
  - Satisfaction: Drinking water

- **Energy** (Priority: 2, Decay: 0.04)
  - Urgency: Moderate decay, affects all activities
  - Consequences: Reduced speed, impaired skills, forced rest
  - Satisfaction: Resting, sleeping

- **Hygiene** (Priority: 3, Decay: 0.03)
  - Urgency: Slow decay, social consequences
  - Consequences: Reduced charisma, social penalties, disease risk
  - Satisfaction: Bathing, cleaning

- **Bladder** (Priority: 2, Decay: 0.06)
  - Urgency: Builds gradually, becomes urgent
  - Consequences: Discomfort, reduced focus, health damage if ignored
  - Satisfaction: Relieving self appropriately

- **Health** (Priority: 1, Decay: N/A)
  - Urgency: No decay, always critical when damaged
  - Consequences: Reduced effectiveness, death at 0
  - Satisfaction: Healing, rest, medicine

- **Temperature** (Priority: 2, Decay: 0.03)
  - Urgency: Environmental dependent
  - Consequences: Hypothermia/heatstroke, reduced stats
  - Satisfaction: Appropriate clothing/shelter

- **Pain** (Priority: 1, Decay: 0.02)
  - Urgency: Increases with injury severity
  - Consequences: Reduced movement, impaired skills
  - Satisfaction: Healing, painkillers

## Emotional/Social Needs

- **Morale** (Priority: 3, Decay: 0.01)
  - Urgency: Very slow decay, long-term effects
  - Consequences: Reduced motivation, depression
  - Satisfaction: Social interaction, achievements, positive events

- **Motivation** (Priority: 2, Decay: 0.02)
  - Urgency: Moderate decay, affects productivity
  - Consequences: Reduced skill growth, procrastination
  - Satisfaction: Goal achievement, meaningful work

- **Stress** (Priority: 2, Decay: 0.02)
  - Urgency: Accumulates under pressure
  - Consequences: Reduced focus, health damage, poor decisions
  - Satisfaction: Relaxation, social support, meditation

- **Sanity** (Priority: 1, Decay: 0.02)
  - Urgency: Slow decay, catastrophic when low
  - Consequences: Hallucinations, irrational behavior, permanent damage
  - Satisfaction: Social bonds, meaningful activities, mental health care

- **Focus** (Priority: 2, Decay: 0.03)
  - Urgency: Moderate decay, affects mental tasks
  - Consequences: Reduced skill effectiveness, errors
  - Satisfaction: Quiet environment, stimulants, practice

- **Social** (Priority: 3, Decay: 0.02)
  - Urgency: Slow decay, social species dependent
  - Consequences: Loneliness, reduced morale, depression
  - Satisfaction: Conversation, group activities, relationships

- **Enjoyment** (Priority: 4, Decay: 0.02)
  - Urgency: Low priority, quality of life
  - Consequences: Reduced morale over time
  - Satisfaction: Hobbies, entertainment, positive experiences

## Mystical Needs

- **mana** (Priority: 2, Decay: N/A)
  - Urgency: Consumed by spells, regenerates with rest
  - Consequences: Inability to cast magic, magical backlash
  - Satisfaction: Meditation, mana potions, rest

## Needs Quick Reference

| Need        | Min  | Max | Decay | Priority | Tags            | Notes                                         |
| ----------- | ---- | --- | ----- | -------- | --------------- | --------------------------------------------- |
| Health      | 0    | 100 | 0.00  | 3        | Physical        | Injuries, illness, starvation                 |
| Thirst      | 0    | 100 | 0.08  | 2        | Physical        | Fast decay; critical for survival             |
| Hunger      | 0    | 100 | 0.05  | 1        | Physical        | Steady decay; affects energy and health       |
| Temperature | -100 | 100 | 0.03  | 2        | Physical/Enviro | Clothing & environment affect health & energy |
| Pain        | 0    | 100 | 0.02  | 1        | Physical        | Increases with injury; limits effectiveness   |
| Energy      | 0    | 100 | 0.04  | 2        | Physical        | Rest and sleep recover energy                 |
| Sanity      | -100 | 100 | 0.02  | 1        | Mental          | Affected by trauma, solitude, magical flux    |
| Stress      | -100 | 100 | 0.02  | 2        | Mental          | Accumulates under pressure; reduces focus     |
| Bladder     | 0    | 100 | 0.06  | 2        | Physical        | Needs relief; builds gradually                |
| Morale      | -100 | 100 | 0.01  | 3        | Mental          | Driven by success/failure & environment       |
| Motivation  | -100 | 100 | 0.02  | 2        | Mental          | Impacts skill growth, energy use              |
| Focus       | 0    | 100 | 0.03  | 2        | Mental          | Reduced by stress, increased by calm          |
| mana        | 0    | 100 | 0.00  | 2        | Magical         | Consumed by spells; regenerates with rest     |
| Hygiene     | -100 | 100 | 0.03  | 3        | Physical/Social | Affects social interaction and morale         |
| Social      | -100 | 100 | 0.02  | 3        | Mental/Social   | Influences morale, stress                     |
| Enjoyment   | -100 | 100 | 0.02  | 4        | Mental/Social   | Low enjoyment affects morale over time        |
