# TDD_CORE.md

## Technical Design Doctrine – Core Laws

This document defines the non-negotiable technical laws of Duskbourne Divine.
All systems, content, and tools must obey these rules.
If a feature conflicts with this document, the feature is wrong.

---

## 1. Simulation Authority Model

### 1.1 Single Source of Truth

- The simulation layer is authoritative.
- Rendering, UI, and input are observers and requesters only.
- No gameplay logic is permitted in rendering code.

### 1.2 Determinism

- Given the same world seed, inputs, and tick order:
  - Simulation results must be reproducible.
- Non-deterministic operations (random, async, floating drift) must be:
  - Seeded
  - Ordered
  - Or explicitly marked as non-replayable (debug-only)

### 1.3 Simulation Ownership

- World systems own the environment.
- Agent systems own agent state.
- Physics systems own spatial resolution.
- No system may directly mutate another system’s internal state.

---

## 2. Time & Tick Model

### 2.1 Canonical Tick

- One simulation tick is the smallest unit of causality.
- All state changes occur on ticks.
- Rendering may interpolate between ticks but never advance logic.

### 2.2 Tick Layers

Simulation updates occur in ordered phases:

1. Time progression
2. Environmental systems
3. Agent needs & biology
4. Agent cognition & decisions
5. Actions & movement
6. World reactions & events
7. Cleanup & bookkeeping

This order is invariant.

### 2.2.1 Phase Read/Write Permissions

1. **Time progression**: Updates global time counters. No entity mutations.

2. **Environmental systems**: May read agent positions and states for environmental effects. May emit damage/status events to agents. May not directly mutate agent components.

3. **Agent needs & biology**: Updates agent needs, health, biology. May read environment state. May emit events for cognition.

4. **Agent cognition & decisions**: Processes perceptions, memories, goals. Perceptions are cached components updated in biology phase. No live world queries. May enqueue actions for next phase. May not mutate world directly.

5. **Actions & movement**: Executes queued actions, updates positions. May emit world reaction events.

6. **World reactions & events**: Processes action consequences, updates world state. May emit further events. May enqueue cognition for next tick via events, not direct mutation.

7. **Cleanup & bookkeeping**: Removes dead entities, archives events, resets phase-local state.

Violations of phase permissions must panic in debug builds and hard-fail CI. No warnings. No mercy.

### 2.3 Time Scaling

- Time acceleration multiplies tick frequency, not logic steps.
- Pausing halts simulation ticks entirely.
- Background systems must not advance while paused.

---

## 3. ECS-Inspired Architecture Rules

### 3.1 Entities

- Entities are IDs only.
- Entities contain no logic.

### 3.2 Components

- Components are pure data.
- No component may reference another component directly.
- Components must be serializable.

### 3.3 Systems

- Systems operate on component queries.
- Systems may only mutate components they own.
- Cross-system communication occurs via events.

### 3.4 Forbidden Patterns

- God objects
- Singleton mutable state
- Direct component mutation across system boundaries
- Hidden state in closures or lambdas

---

## 4. Event System

### 4.1 Event Properties

- Events are immutable once created.
- Events describe something that happened, not what should happen.

### 4.2 Event Lifetime

- Events exist for one tick unless persisted intentionally.
- Persistent events must be explicitly archived.

### 4.3 Event Ordering

- Events are processed in deterministic order.
- Systems declare phase-local priority integers (0-255), processed in ascending order.
- Ties resolve by deterministic registration order, frozen at build time.
- Event handlers must not assume execution order unless documented.

**Example:** An `AgentDeath` event triggers both inventory drop and relationship updates, but the order of these effects is not guaranteed.

---

## 5. Save / Load Doctrine

### 5.1 Save Authority

- Saves capture simulation state only.
- Rendering state is never saved.
- UI state is never saved.

### 5.2 Save Guarantees

- Loading a save and running N ticks must produce the same result
  as uninterrupted simulation for N ticks.

### 5.3 Backward Compatibility

- Save schema changes require migration rules.
- Breaking saves requires explicit version bump.

---

## 6. Randomness

### 6.1 RNG Sources

- All randomness flows from named RNG streams.
- Streams are global but partitioned.
- agent_rng is per-agent, seeded by entity ID + world seed + tick.
- Systems may create substreams via split().
- On agent rebirth, RNG reincarnates with same seed.
- Examples:
  - world_rng
  - agent_rng
  - weather_rng

### 6.2 RNG Rules

- No system may create its own RNG ad hoc.
- RNG calls must be deterministic per tick.

---

## 7. Async & Performance Rules

### 7.1 Async Boundaries

- Async is permitted only at system boundaries.
- Async systems must reconcile results on a tick boundary.

### 7.2 Performance Contracts

- No system may assume unlimited agents or tiles.
- Systems must degrade gracefully under load.
- Approximation is preferred over stalling.

---

## 8. Debug & Instrumentation

### 8.1 Debug Mode

- Debug tools may violate performance rules.
- Debug tools may not violate determinism rules unless marked.
- Debug systems compiled behind feature flags.
- Debug systems are observers only; subscribe to events but never emit.
- Debug systems may read all state but not mutate.

### 8.2 Observability

- All systems must expose metrics:
  - Tick cost
  - Entity count
  - Event volume

---

## 9. Design Philosophy Enforcement

- Emergence is a result, not a mechanic.
- Simulation clarity outweighs realism.
- Systems must fail visibly, not silently.
- No feature is exempt from these laws.

---

## 10. Python Scripting Boundaries

- Python scripts may emit intent events to influence simulation.
- Python may transform YAML into compiled data at load time.
- Python may run offline tooling (e.g., content generation).
- Python may not directly mutate Rust state or call simulation functions live.
- All influence through events or precomputed data.

---

## 11. YAML Schema Governance

- Schemas are versioned with semantic versioning.
- Breaking changes require migration functions.
- New required fields must have defaults.
- Saves include schema version; incompatible loads fail with migration prompt.

---

## 12. Testing Doctrine

- A "unit" is a system or phase.
- Canonical test pattern: fixed seed → N ticks → state snapshot hash comparison.
- Snapshots must be serialized with stable field ordering and normalized floats (floats banned where possible).
- Integration tests replay deterministic sequences.

---

End of Doctrine.
