# Duskbourne Divine — Coding Style Guide

This comprehensive style guide establishes coding conventions, file/folder naming systems, and development standards for the Duskbourne Divine project. It ensures consistency across the multi-language codebase (Rust, Python, TypeScript) and maintains code quality throughout the 12-18 month development timeline.

## Table of Contents

1. [File and Folder Naming Conventions](#file-and-folder-naming-conventions)
2. [Language-Specific Style Guides](#language-specific-style-guides)
3. [Documentation Standards](#documentation-standards)
4. [Project Structure Guidelines](#project-structure-guidelines)
5. [Version Control Practices](#version-control-practices)
6. [Code Quality Standards](#code-quality-standards)

---

## File and Folder Naming Conventions

### General Principles

- **Case**: Use `snake_case` for all file and folder names (lowercase with underscores)
- **Descriptive**: Names should clearly indicate purpose and content
- **Consistent Extensions**: Always use appropriate file extensions
- **No Spaces**: Never use spaces in file or folder names
- **Length**: Keep names concise but descriptive (max 40 characters preferred)

### File Naming Examples

```
# Correct
agent_system.rs
biome_definitions.yaml
simulation_loop.py
ui_components.tsx

# Incorrect
AgentSystem.rs
biome-definitions.yml
simulationLoop.py
UIComponents.TSX
```

### Folder Naming Examples

```
# Source code directories
src/
├── core/
│   ├── ecs/
│   ├── simulation/
│   └── rendering/
├── world/
│   ├── generation/
│   ├── biomes/
│   └── geology/

# Asset directories
assets/
├── textures/
├── models/
├── audio/
└── ui/

# Documentation
documents/
├── 01-project/
├── 02-technical/
├── 03-world/
```

### Special File Types

- **Configuration Files**: `config.ron`, `settings.yaml`
- **Build Scripts**: `build.py`, `deploy.sh`
- **Test Files**: `*_test.rs`, `test_*.py`
- **Documentation**: `README.md`, `CHANGELOG.md`

---

## Language-Specific Style Guides

### Rust (Core Engine)

**Code Style**:

- Follow the official [Rust Style Guide](https://doc.rust-lang.org/1.0.0/style/style/index.html)
- Use `rustfmt` for automatic formatting
- Maximum line length: 100 characters
- Use 4 spaces for indentation

**Naming Conventions**:

```rust
// Structs and Enums
struct BiomeDefinition { ... }
enum AgentState { ... }

// Functions and Methods
fn calculate_biome_temperature(...) -> f32 { ... }
fn spawn_agent(...) { ... }

// Variables
let agent_position = Vec2::new(0.0, 0.0);
let mut current_health = 100;

// Constants
const MAX_AGENTS: usize = 1000;
const GRAVITY_ACCELERATION: f32 = 9.81;
```

**Documentation**:

```rust
/// Calculates the temperature for a given biome based on latitude and elevation.
///
/// # Arguments
/// * `latitude` - Latitude in degrees (-90.0 to 90.0)
/// * `elevation` - Elevation in meters above sea level
///
/// # Returns
/// Temperature in Celsius
///
/// # Examples
/// ```
/// let temp = calculate_biome_temperature(45.0, 500.0);
/// assert!(temp > 0.0);
/// ```
fn calculate_biome_temperature(latitude: f32, elevation: f32) -> f32 { ... }
```

**Error Handling**:

- Use `Result<T, E>` for recoverable errors
- Use `panic!` only for programming errors
- Define custom error types for domain-specific errors

### Python (Scripting & AI)

**Code Style**:

- Follow [PEP 8](https://pep8.org/) standards
- Use `black` for automatic formatting
- Maximum line length: 88 characters (Black default)
- Use 4 spaces for indentation

**Naming Conventions**:

```python
# Classes
class AgentBehavior:
    pass

# Functions
def calculate_pathfinding_cost(current_node, target_node):
    pass

# Variables
agent_position = (0.0, 0.0)
current_health = 100

# Constants
MAX_AGENTS = 1000
GRAVITY_ACCELERATION = 9.81
```

**Documentation**:

```python
def calculate_pathfinding_cost(current_node: Node, target_node: Node) -> float:
    """Calculate the cost of moving from current to target node.

    Uses Manhattan distance for grid-based pathfinding with terrain
    modifiers applied.

    Args:
        current_node: Starting node position
        target_node: Target node position

    Returns:
        float: Movement cost including terrain penalties

    Raises:
        ValueError: If nodes are not on the same map layer
    """
    pass
```

**Type Hints**:

- Use type hints for all function parameters and return values
- Use `typing` module for complex types
- Enable strict mypy checking

### TypeScript (UI & Tools)

**Code Style**:

- Follow [TypeScript Style Guide](https://github.com/microsoft/TypeScript/wiki/Coding-guidelines)
- Use `prettier` for automatic formatting
- Maximum line length: 100 characters
- Use 2 spaces for indentation

**Naming Conventions**:

```typescript
// Interfaces and Types
interface BiomeDefinition {
  id: string;
  properties: BiomeProperties;
}

// Classes
class AgentSystem {
  constructor() { ... }
}

// Functions
function calculateBiomeTemperature(latitude: number, elevation: number): number {
  return 0;
}

// Variables
const agentPosition = { x: 0, y: 0 };
let currentHealth = 100;

// Constants
const MAX_AGENTS = 1000;
const GRAVITY_ACCELERATION = 9.81;
```

**Documentation**:

```typescript
/**
 * Calculates biome temperature based on latitude and elevation
 * @param latitude - Latitude in degrees (-90 to 90)
 * @param elevation - Elevation in meters above sea level
 * @returns Temperature in Celsius
 * @example
 * ```ts
 * const temp = calculateBiomeTemperature(45, 500);
 * console.log(temp); // > 0
 * ```
 */
function calculateBiomeTemperature(latitude: number, elevation: number): number {
  return (latitude * -0.5) + (elevation * -0.0065) + 15;
}
```

**React Components** (if used):

```typescript
interface Props {
  agent: Agent;
  onSelect: (agent: Agent) => void;
}

const AgentCard: React.FC<Props> = ({ agent, onSelect }) => {
  return (
    <div className="agent-card" onClick={() => onSelect(agent)}>
      <h3>{agent.name}</h3>
      <p>Health: {agent.health}</p>
    </div>
  );
};
```

### YAML (Configuration & Content)

**Structure**:

```yaml
# Biome definition
biome:
  id: boreal_forest
  version: 1
  metadata:
    author: "Design Team"
    created: "2025-01-15"
  properties:
    name: "Boreal Forest"
    climate:
      temperature:
        min: -10.0
        max: 15.0
```

**Guidelines**:

- Use consistent indentation (2 spaces)
- Add comments for complex structures
- Use snake_case for keys
- Include version numbers for data structures

### RON (Engine Configuration)

**Structure**:

```ron
SimulationConfig(
    version: 1,
    tick_rate: 20,
    max_agents: 1000,
    world_size: (1000, 1000),
    performance: PerformanceConfig(
        target_fps: 60,
        vsync: true,
    ),
)
```

**Guidelines**:

- Use PascalCase for struct names
- Use snake_case for field names
- Include version fields for compatibility checking

---

## Documentation Standards

### Code Comments

**Rust**:

```rust
// Single line comment

/* Multi-line
   comment for
   complex logic */

/**
 * Documentation comment
 * for public APIs
 */
```

**Python**:

```python
# Single line comment

"""
Multi-line docstring
for modules, classes, functions
"""

# TODO: Implement this feature
# FIXME: This needs fixing
# NOTE: Important implementation detail
```

**TypeScript**:

```typescript
// Single line comment

/*
 * Multi-line comment
 * for complex logic
 */

/**
 * JSDoc comment
 * for public APIs
 */
```

### README Files

Every directory with significant functionality must have a `README.md`:

```markdown
# Directory Name

Brief description of what this directory contains.

## Contents

- `file1.ext`: Description
- `file2.ext`: Description

## Usage

How to use the code in this directory.

## Dependencies

What this code depends on.
```

### Commit Messages

Follow conventional commit format:

```
type(scope): description

[optional body]

[optional footer]
```

Types:

- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation
- `style`: Code style changes
- `refactor`: Code refactoring
- `test`: Testing
- `chore`: Maintenance

Examples:

```
feat(world): add tectonic plate simulation
fix(ai): resolve pathfinding deadlock
docs(style-guide): add TypeScript conventions
```

---

## Project Structure Guidelines

### Directory Organization

Follow the structure outlined in `project-structure.md`:

```
duskbourne/
├── src/                    # Source code
│   ├── core/              # Core systems
│   ├── world/             # World generation
│   ├── agents/            # Agent systems
│   ├── mechanics/         # Game mechanics
│   └── utils/             # Utilities
├── assets/                # Game assets
├── tests/                 # Test suites
├── build/                 # Build tools
├── documents/             # Documentation
└── progress/              # Development tracking
```

### Module Organization

**Rust Modules**:

```rust
// lib.rs or main.rs
pub mod core {
    pub mod ecs;
    pub mod simulation;
}

pub mod world {
    pub mod generation;
    pub mod biomes;
}
```

**Python Modules**:

```
src/
├── __init__.py
├── core/
│   ├── __init__.py
│   ├── ecs.py
│   └── simulation.py
└── world/
    ├── __init__.py
    ├── generation.py
    └── biomes.py
```

### Import Organization

**Rust**:

```rust
// Standard library imports
use std::collections::HashMap;

// External crates
use serde::{Deserialize, Serialize};
use bevy::prelude::*;

// Local imports
use crate::core::ecs::Entity;
use crate::world::biomes::BiomeType;
```

**Python**:

```python
# Standard library
import os
import sys
from typing import Dict, List

# Third-party
import numpy as np
import pygame

# Local imports
from .core.ecs import Entity
from .world.biomes import BiomeType
```

**TypeScript**:

```typescript
// Standard library / runtime
import { readFileSync } from 'fs';

// Third-party
import React from 'react';
import { Button } from '@mui/material';

// Local imports
import { Entity } from './core/ecs';
import { BiomeType } from './world/biomes';
```

---

## Version Control Practices

### Branch Naming

```
feature/biome-generation
bugfix/pathfinding-crash
hotfix/critical-security-issue
release/v1.0.0
```

### Pull Request Guidelines

- Use descriptive titles
- Include issue references
- Add screenshots for UI changes
- Ensure CI passes
- Require code review from at least one team member

### Git Workflow

1. Create feature branch from `main`
2. Make commits with conventional format
3. Push branch and create PR
4. Code review and testing
5. Merge with squash or rebase

---

## Code Quality Standards

### Testing

**Rust**: Use built-in testing framework

```rust
#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn test_biome_temperature() {
        let temp = calculate_biome_temperature(45.0, 500.0);
        assert!(temp > 0.0 && temp < 30.0);
    }
}
```

**Python**: Use pytest

```python
import pytest
from src.world.biomes import calculate_biome_temperature

def test_biome_temperature():
    temp = calculate_biome_temperature(45.0, 500.0)
    assert 0.0 < temp < 30.0

def test_biome_temperature_edge_cases():
    # Test extreme latitudes
    assert calculate_biome_temperature(90.0, 0.0) < -10.0
    assert calculate_biome_temperature(-90.0, 0.0) < -10.0
```

**TypeScript**: Use Jest

```typescript
import { calculateBiomeTemperature } from './biomes';

describe('calculateBiomeTemperature', () => {
  it('should return reasonable temperatures', () => {
    const temp = calculateBiomeTemperature(45, 500);
    expect(temp).toBeGreaterThan(0);
    expect(temp).toBeLessThan(30);
  });

  it('should handle edge cases', () => {
    expect(calculateBiomeTemperature(90, 0)).toBeLessThan(-10);
    expect(calculateBiomeTemperature(-90, 0)).toBeLessThan(-10);
  });
});
```

### Performance Benchmarks

- Include performance tests for critical systems
- Set performance budgets (e.g., world generation < 30 seconds)
- Monitor frame rates and memory usage

### Linting and Formatting

**Tools**:

- Rust: `rustfmt` + `clippy`
- Python: `black` + `flake8` + `mypy`
- TypeScript: `prettier` + `eslint`

**CI Integration**:

- Run linters on every PR
- Fail builds on style violations
- Auto-fix formatting where possible

### Code Review Checklist

- [ ] Code follows style guide
- [ ] Functions have appropriate documentation
- [ ] Error handling is robust
- [ ] Tests are included and passing
- [ ] Performance impact assessed
- [ ] Security considerations addressed
- [ ] Dependencies are justified

---

## Enforcement

This style guide is enforced through:

1. **Automated Tools**: Linters, formatters, and CI checks
2. **Code Reviews**: PR reviews ensure compliance
3. **Documentation**: Regular updates to reflect project evolution
4. **Team Consensus**: Changes require team agreement

Violations should be addressed promptly to maintain code quality and consistency across the multi-language, multi-developer project.

---

## References

- [Rust Style Guide](https://doc.rust-lang.org/1.0.0/style/style/index.html)
- [PEP 8 - Python Style Guide](https://pep8.org/)
- [TypeScript Coding Guidelines](https://github.com/microsoft/TypeScript/wiki/Coding-guidelines)
- [Conventional Commits](https://conventionalcommits.org/)
- [Project Structure Document](./project-structure.md)
