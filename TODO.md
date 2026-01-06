# Duskbourne Divine System Reconciliation TODO

## Phase 1: Life Stages Alignment

- [x] Harmonize naming between personality.md and trait_evolutions.md (use personality.md's 10 stages as authoritative)
- [x] Update trait_evolutions.md to match 10 stages and integrate evolution effects
- [x] Add sections defining active needs, skills, traits per stage with evolution impacts on decay rates, skill growth, and behavior tendencies

## Phase 2: Needs → Actions → Skills → Traits → Behavior Mapping

- [x] Add missing actions: "Relieve Bladder" (Utility category, Dexterity 0.5, no skill), "Meditate" (Utility category, Willpower 0.7, Spiritual Healing skill)
- [x] Ensure all needs have at least one action (e.g., Enjoyment → Hobby action)
- [x] Quantify trait influences in behavior.md: Add trait strength multipliers to utility scores (e.g., Aggressive trait +0.2 to Combat utility)
- [x] Link actions to skills where missing (e.g., add skills to basic actions like Walking)
- [x] Formalize implied behaviors (e.g., explicit trait-driven behavior tendencies)

## Phase 3: Biome & World Generation Resolution

- [x] Resolve overlapping ranges in biomes.md with priority rules (e.g., elevation > temperature > moisture)
- [x] Add transition thresholds and edge case handling (e.g., coastal at elevation 0-10m, ocean below -200m)
- [x] Define hybrid biome logic for overlaps

## Phase 4: World Scars Quantification

- [x] Add numerical formulas in scar.md for agent effects (e.g., stress_decay += scar_cognitive_pressure * 0.01)
- [x] Define thresholds for AI/player interactions (e.g., action failure chance = scar_structural_integrity / 100)
- [x] Quantify skill success penalties and stat modifiers

## Phase 5: Stats & Traits Normalization

- [x] Normalize action stat weights in actions.md (scale to 0-1, add missing weights)
- [x] Resolve conflicting trait influences (e.g., Ambitious + Altruistic = reduced ambition utility)
- [x] Add caps for extreme values (e.g., max Strength = 20, damage multiplier cap)

## Phase 6: Cross-System Reference

- [x] Create master table in new section of design.md linking needs → actions → skills → traits → behaviors → life stages → biomes → resources → scars
- [x] Add cross-links and references throughout files

## Phase 7: Formatting & Typos Fixes

- [x] Standardize naming: Rockland → Rocklands in biomes.md
- [x] Fix capitalization inconsistencies (e.g., Mana → mana)
- [x] Verify and fix broken relative links
- [x] Ensure consistent hyphenation and formatting

## Phase 8: Verification

- [x] Test all internal links
- [x] Validate master table for completeness
- [x] Ensure no information loss from reconciliation

## Documentation Improvements TODO

## Phase 1: Recreate Root README

- [x] Recreate corrupted root README.md with project overview

## Phase 2: Fix Broken Links

- [x] Fix incorrect links in documents/README.md (style_guide.md, project_structure.md paths)
- [x] Fix spacing issues in links (world-sim-specs.md, genetic-traits.md)

## Phase 3: Add Cross-References

- [x] Add "See Also" sections to key documentation files where missing
- [x] Ensure consistent cross-linking between related documents

## Phase 4: Project Organization

- [x] Archive completed progress files to archive/ subdirectory
- [x] Review file lengths and split overly long documents if needed
- [x] Update CONTRIBUTING.md if necessary

## Phase 5: Formatting Consistency

- [x] Apply consistent formatting across all .md files
- [x] Ensure all code blocks have language specifiers
- [x] Standardize heading hierarchies

## Phase 6: Automation Setup

- [x] Suggest CI configuration for markdown linting and link checking
- [x] Document formatting standards in style guide if needed
