# Magic Addiction: Arcane Taint & Withdrawal Mechanics

## Purpose & Narrative Role

Addiction ties mana to consequence: overuse scars the soul. Cultural variations (Velunari resist via rituals, Draveth embrace).

## Core Concept

Arcane Taint 0–100; accrues per spell/potion, decays 0.5–2/day. Thresholds trigger debuffs; withdrawal if abstinent.

## Quantified Properties

Accrual Rate: Minor 1–3, Major 5–10, Potion 2–8

Decay Curve: Base 1/day; halved in low flux

Thresholds: 30+ Mild, 50+ Moderate, 80+ Severe

Withdrawal: Taint>50 & no magic 24h → pain +20, morale -30; lasts 3–7 days

AI Control: Satiation cooldown 4–12h to prevent Scar camping; cravings weighted by (1 - cooldown/max)

## Environmental Effects

Taint Amplifiers: Scars +0.5, Depths +0.2/layer

Mitigation: Rituals, herbs; cooldowns to prevent abuse

Overdose: Taint=100 → Arcane Rupture

## Implementation in Mechanics

actions.md: Post-cast → taint += power * (1+env_modifier)

Tick decay in simulation loop

AI behavior weights cravings with satiation cooldown

## Examples

Fireball +6 taint → at 55, dex debuff; skips day → withdrawal shakes

Potion addict 85 → cravings drive to Scar, illusions spawn

## Player Experience Goals

Power has price; addiction drives tragedy, betrayal, emergent narrative.
