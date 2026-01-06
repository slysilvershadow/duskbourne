# Emergent Professions: Needs-Based Assignment & Settlement Gaps

## Purpose & Narrative Role

Professions emerge dynamically from skills, resources, and gaps. No static trees; agents adapt.

## Core Concept

Settlement scans needs; agents auto-assign if aptitude >0.5. Hysteresis timer: agents locked 3–7 days (scaled by resilience). AI rescan only on settlement events (>10% pop/resource change).

## Quantified Properties

Aptitude Calc: Relevant stats+skills/max

Gap Threshold: <0.5 triggers recruitment drive

Cultural Bias: Clans skew probabilities

Max per Settlement: 1/10 agents per type; cap 5 for rare

## Environmental Effects

Resource Ties: Mining gaps → Miner aptitude +0.4

Evolution: Agent profession flips yield XP changes

Conflict Spawn: Unfilled gaps → emergent events; high taint + missing Scholar → Rogue Arcana Outbreak

## Implementation in Agents

Daily scan gaps; assign if aptitude >0.6

Apply hysteresis timers; batch processing for Rust ECS perf

## Examples

Clan 20, no Healer → high-will agent fills gap

Overpopulated Merchants → some switch to Criminal

## Player Experience Goals

Emergent specialization, trade wars, alliances, and dynamic society.
