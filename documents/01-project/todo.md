# Duskbourne Divine – Solo Developer Weekly TODO List

---

## **Phase 1: Foundation & Core Infrastructure (Months 1–3)**

* [ ] **Week 1–2:**

  * [ ] Create Rust project base and folder structure
  * [ ] Set up version control and project config

* [ ] **Week 3:**

  * [ ] Integrate ECS (Bevy/Hecs)
  * [ ] Define core components (Transform, Sprite, Physics)

* [ ] **Week 4:**

  * [ ] Implement entity management and queries
  * [ ] Build a small test scene with placeholder entities

* [ ] **Week 5:**

  * [ ] Build core simulation loop with deterministic tick progression
  * [ ] Implement basic movement system

* [ ] **Week 6:**

  * [ ] Implement simple 2D renderer with sprite batching and layering
  * [ ] Test rendering of 50–100 entities

* [ ] **Week 7:**

  * [ ] Implement camera with pan and zoom controls
  * [ ] Verify smooth rendering and ECS updates

* [ ] **Week 8:**

  * [ ] Goal: Render 100–200 entities, all ECS components functioning

---

## **Phase 2: World Generation Engine (Months 4–6)**

* [ ] **Week 9:**

  * [ ] Generate base terrain using elevation and moisture maps

* [ ] **Week 10:**

  * [ ] Implement biome placement rules and transition zones

* [ ] **Week 11:**

  * [ ] Place static resources (water, food sources)

* [ ] **Week 12:**

  * [ ] Implement temperature and precipitation gradients

* [ ] **Week 13:**

  * [ ] Generate rivers and watershed paths

* [ ] **Week 14–15:**

  * [ ] Test scrollable world, debug resource placement and terrain generation

* [ ] **Week 16:**

  * [ ] Goal: Fully explorable world with terrain, biomes, rivers, and resources

---

## **Phase 3: Agents & Basic AI (Months 7–9)**

* [ ] **Week 17:**

  * [ ] Create base agent archetypes
  * [ ] Place agents in world for testing

* [ ] **Week 18:**

  * [ ] Implement needs system: hunger, thirst, fatigue

* [ ] **Week 19:**

  * [ ] Implement basic agent movement and pathfinding

* [ ] **Week 20:**

  * [ ] Add basic AI behaviors: wander, seek food, seek water, rest

* [ ] **Week 21:**

  * [ ] Implement visual variation and simple DNA system

* [ ] **Week 22–24:**

  * [ ] Test agents’ autonomous survival
  * [ ] Debug AI and needs system
  * [ ] Goal: Agents survive, move, and display simple behaviors

---

## **Phase 4: Crafting & Emergent Mechanics (Months 10–12)**

* [ ] **Week 25:**

  * [ ] Implement inventory system (stacking, carry limits)

* [ ] **Week 26:**

  * [ ] Define items and crafting recipes

* [ ] **Week 27:**

  * [ ] Implement simple structures (shelters, storage)

* [ ] **Week 28:**

  * [ ] Implement world and agent state saving/loading

* [ ] **Week 29:**

  * [ ] Add skill progression through repeated actions

* [ ] **Week 30:**

  * [ ] Implement reproduction and life cycles

* [ ] **Week 31–32:**

  * [ ] Add simplified weather and disaster events
  * [ ] Goal: Agents can craft, build, survive, reproduce, and interact with environment

---

## **Phase 5: UI & Tools (Months 13–15)**

* [ ] **Week 33:**

  * [ ] Implement minimal in-game UI (needs and agent inspection)

* [ ] **Week 34:**

  * [ ] Add debug and visualization tools (state overlays, world map)

* [ ] **Week 35:**

  * [ ] Move static content to external data files (biomes, items, agents)

* [ ] **Week 36:**

  * [ ] Implement scripting hooks for mods/external behaviors

* [ ] **Week 37–38:**

  * [ ] Profile performance and optimize bottlenecks

* [ ] **Week 39–40:**

  * [ ] Goal: Playable alpha build with functional UI, tools, and stable performance

---

## **Phase 6: Testing & Launch Preparation (Months 16–18)**

* [ ] **Week 41–42:**

  * [ ] Conduct alpha testing and balance adjustments

* [ ] **Week 43–44:**

  * [ ] Fix bugs and stabilize build

* [ ] **Week 45:**

  * [ ] Prepare modding API documentation and sample mods

* [ ] **Week 46:**

  * [ ] Conduct final QA and cross-platform testing

* [ ] **Week 47–48:**

  * [ ] Launch marketing and community outreach
  * [ ] Goal: Public release with stable gameplay, mod support, and initial community engagement

---

### **Notes**

* Tasks are sequential, checkable individually.
* Each phase should produce a runnable/testable version before moving forward.
* Incremental progress is key: commit builds and backup often.
* Allow buffer weeks for unexpected debugging or feature adjustments.
