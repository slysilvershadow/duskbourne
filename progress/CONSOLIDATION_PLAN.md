# Documentation Consolidation Plan
**Date:** 2025-01-XX
**Status:** In Progress

## Overview
This document tracks the consolidation of duplicated content across the Duskbourne Divine documentation to establish single authoritative sources.

---

## 1. BIOME DEFINITIONS

### Authoritative Source
**File:** `documents/03-world/biomes.md`
**Status:** ✅ Canonical (No changes needed)

### Files Requiring Deduplication

#### 1.1 documents/03-world/world.md
**Current State:** Contains full biome parameter table (12 biomes)
**Action:** Remove biome table, replace with reference
**Location:** Line ~40-52 (biome table section)
**Replacement Text:**
```
**Biomes**

For complete biome definitions including temperature ranges, latitude, moisture, elevation, and group classifications, see the authoritative reference:

📖 **[Biome Definitions](./biomes.md)**

The biome system includes 14 distinct biomes organized into 6 groups:
- Forests (Boreal, Deciduous, Rainforest)
- Grasslands (Steppe, Savanna)
- Deserts (Polar, Semi-Arid, Sand)
- Wetlands (Swamp)
- Highlands (Tundra, Heath)
- Rocklands (Chaparral)
- Coastal (Ocean, Coastal)
```

#### 1.2 documents/02-technical/architecture.md
**Current State:** Contains detailed biome definitions with full parameters
**Action:** Remove detailed definitions, replace with reference
**Location:** "Biome Definitions (All Values Must Be Preserved)" section
**Replacement Text:**
```
### Biome Definitions

The world generation system uses 14 distinct biomes with precise environmental parameters. Each biome is defined by temperature range, latitude, moisture level, elevation, and group classification.

📖 **For authoritative biome definitions and parameters, see: [03-world/biomes.md](../03-world/biomes.md)**

Biomes are placed using multi-variable evaluation of:
- temperature
- latitude
- moisture
- elevation
- slope
- aspect
- wind shadow
- proximity to bodies of water
```

#### 1.3 documents/01-project/design.md
**Current State:** Contains biome examples and list
**Action:** Remove detailed parameters, keep high-level overview with reference
**Location:** Section 2.3 "Biome Placement"
**Replacement Text:**
```
### 2.3 Biome Placement

Biomes emerge from combinations of temperature, moisture, latitude, and elevation. The system includes 14 distinct biomes organized into 6 major groups: Forests, Grasslands, Deserts, Wetlands, Highlands, Rocklands, and Coastal regions.

📖 **For complete biome specifications, see: [03-world/biomes.md](../03-world/biomes.md)**

Examples include:
- **Boreal Forest**: Cold climate forests with moderate moisture
- **Rainforest**: Hot, humid tropical forests
- **Tundra**: Arctic/alpine environments with minimal vegetation
- **Desert**: Arid regions ranging from polar to hot sand deserts

Each biome contains unique flora, fauna, minerals, and resources appropriate to its environmental conditions.
```

---

## 2. TRAIT EVOLUTION SYSTEMS

### Authoritative Source
**File:** `documents/04-agents/personality.md`
**Status:** ✅ Canonical (No changes needed)

### Files Requiring Deduplication

#### 2.1 documents/04-agents/trait_evolutions.md
**Current State:** Contains duplicate trait evolution mappings with emoji formatting
**Action:** Convert to visual companion document OR archive
**Recommendation:** Convert to visual/illustrative companion

**New Content Structure:**
```markdown
# Trait Evolution Visual Guide

This document provides a visual, quick-reference guide to trait evolutions in Duskbourne Divine. 

📖 **For authoritative trait definitions and evolution mechanics, see: [personality.md](./personality.md)**

## Purpose
This guide uses emoji indicators and condensed formatting for quick lookup during development and testing. It complements the detailed trait system documentation in personality.md.

## Visual Legend
- 🔥 = Negative trait outcome
- ⚪ = Neutral trait outcome  
- 🌟 = Positive trait outcome

## Quick Reference Charts

[Keep the emoji-formatted evolution charts as visual aids]

---

**Note:** This is a visual reference only. For:
- Trait strength values
- Evolution probabilities
- Trait conflict resolution
- Implementation details

See the authoritative documentation: [personality.md](./personality.md)
```

---

## 3. GAME DESIGN DOCUMENTS

### Authoritative Source
**File:** `documents/01-project/design.md`
**Status:** ✅ Canonical (Comprehensive GDD)

### Files Requiring Deduplication

#### 3.1 documents/01-project/gdd.md
**Current State:** Contains condensed game design overview
**Action:** Convert to Executive Summary with clear reference to design.md

**New Content Structure:**
```markdown
# Game Design Document - Executive Summary

**Duskbourne Divine** is a 2D top-down life survival simulation RPG focused on emergent gameplay through agent-based AI, procedural world generation, and deep systemic interactions.

📖 **For the complete Game Design Document, see: [design.md](./design.md)**

## Quick Overview

### High Concept
A living world simulation where autonomous agents with needs, emotions, and memories create emergent narratives through their interactions with a scientifically-grounded procedural environment.

### Core Gameplay Loop
1. Observe agents, environment, and needs
2. Allocate labor, resources, and priorities
3. Craft tools, shelter, and infrastructure
4. Adapt to environmental and social change
5. Survive, reproduce, and pass knowledge forward
6. Watch new generations reshape the world

### Key Systems (Summary)
- **World Generation**: Tectonic simulation → Climate modeling → Biome placement
- **Agents**: DNA-driven appearance, personality evolution through 10 life stages
- **Needs**: Physical, emotional, and mystical needs drive behavior
- **Skills**: 20+ skills that improve through practice and teaching
- **Crafting**: Data-driven recipes with experimentation and discovery
- **Time**: 300-day year with dual moons and seasonal cycles

### Design Philosophy
> "Stories are not written. They emerge."

Duskbourne Divine prioritizes:
- Emergent gameplay over scripted events
- Simulation depth over immediate spectacle
- Long-term consequences over short-term rewards
- Systemic interactions over isolated mechanics

---

## Full Documentation

For detailed specifications of all systems, see:
- **[Complete GDD](./design.md)** - Full game design document
- **[Technical Architecture](../02-technical/architecture.md)** - Implementation details
- **[World Systems](../03-world/)** - World generation and simulation
- **[Agent Systems](../04-agents/)** - AI, genetics, and behavior
- **[Game Mechanics](../05-mechanics/)** - Actions, needs, skills, stats
- **[Resources](../06-resources/)** - Items, crafting, and materials
```

---

## 4. RESOURCE DEFINITIONS

### Authoritative Sources
**Categories & Definitions:** `documents/06-resources/items.md`
**World Integration:** `documents/03-world/world.md`

### Files Requiring Deduplication

#### 4.1 documents/03-world/world.md
**Current State:** Contains resource category table
**Action:** Keep table (it's contextual for world generation), add reference to items.md for details

**Add Reference:**
```markdown
**🌿 Resources**

The world generation system distributes 26 resource categories across biomes based on environmental conditions.

📖 **For complete resource definitions, recipes, and crafting uses, see: [06-resources/items.md](../06-resources/items.md)**

[Keep existing resource category table as it's specific to world generation context]
```

#### 4.2 documents/06-resources/items.md
**Current State:** Contains resource categories section
**Action:** Keep as authoritative, add note about world generation

**Add Note at Top:**
```markdown
# Items and Recipes

📖 **For resource distribution in world generation, see: [03-world/world.md](../03-world/world.md)**

## Resource Categories & Uses
[Keep existing content]
```

---

## Implementation Checklist

### Phase 1: Biomes (PRIORITY)
- [ ] Edit documents/03-world/world.md - Remove biome table
- [ ] Edit documents/02-technical/architecture.md - Remove biome definitions
- [ ] Edit documents/01-project/design.md - Simplify biome section
- [ ] Verify all references work

### Phase 2: Traits
- [ ] Edit documents/04-agents/trait_evolutions.md - Convert to visual guide
- [ ] Verify personality.md remains unchanged

### Phase 3: GDD
- [ ] Edit documents/01-project/gdd.md - Convert to executive summary
- [ ] Verify design.md remains unchanged

### Phase 4: Resources
- [ ] Edit documents/03-world/world.md - Add reference note
- [ ] Edit documents/06-resources/items.md - Add reference note

### Phase 5: Verification
- [ ] Test all internal links
- [ ] Update feedback.txt with consolidation notes
- [ ] Create CHANGELOG.md entry

---

## Success Criteria

✅ Each system has ONE authoritative source
✅ All duplicated content removed or converted to references
✅ All cross-references are functional
✅ Document intent and readability preserved
✅ No information loss during consolidation

---

**Status:** Ready for implementation
**Next Step:** Execute Phase 1 (Biomes)
