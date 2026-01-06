# Trait Evolution Visual Guide

This document provides a visual, quick-reference guide to trait evolutions in Duskbourne Divine.

📖 **For authoritative trait definitions, evolution mechanics, and implementation details, see: [personality.md](./personality.md)**

---

## Purpose

This guide uses emoji indicators and condensed formatting for quick lookup during development and testing. It complements the detailed trait system documentation in personality.md.

**Use this document for:**

- Quick visual reference of trait evolution paths
- Development and debugging
- Testing trait progression systems
- Understanding trait polarity at a glance

**For complete information, see personality.md:**

- Trait strength values and ranges
- Evolution probability formulas
- Trait conflict resolution rules
- Life stage integration details
- Implementation specifications

---

## Visual Legend

- 🔥 = Negative trait outcome
- ⚪ = Neutral trait outcome  
- 🌟 = Positive trait outcome

---

## Quick Reference: Life Stage Progression

- **Baby**: Temperament Domain
- **Toddler**: Interaction Domain
- **Child**: Emotion Domain
- **Tween**: Cognition Domain
- **Teen**: Socialization Domain
- **Young Adult**: Identity Domain
- **Adult**: Purpose Domain
- **Middle Age**: Morals Domain
- **Elder**: Perspective Domain
- **Old Age**: Legacy Domain

**Evolution Effects per Stage:**

- **Baby**: Traits influence basic needs decay (e.g., Calm reduces stress buildup by 10%). No skill growth.
- **Toddler**: Traits affect social behaviors (e.g., Social increases cooperation utility by 15%). Basic skill learning starts.
- **Child**: Emotional traits modify morale/focus (e.g., Empathetic boosts social need satisfaction by 20%). Skill growth +10% for creative traits.
- **Tween**: Cognitive traits enhance problem-solving (e.g., Analytical reduces action failure chance by 5%). Skill decay halved for focused traits.
- **Teen**: Social traits influence relationships (e.g., Loyal increases trust in alliances by 25%). Skill growth +15% for social skills.
- **Young Adult**: Identity traits shape ambitions (e.g., Confident boosts motivation by 30%). All skills grow +20% for matching traits.
- **Adult**: Purpose traits define goals (e.g., Ambitious increases productivity by 25%). Skill mastery unlocked for driven traits.
- **Middle Age**: Moral traits guide decisions (e.g., Ethical reduces corruption risk by 50%). Skill decay reduced for principled traits.
- **Elder**: Perspective traits provide wisdom (e.g., Wise grants +10% to teaching effectiveness). Skills stabilize for insightful traits.
- **Old Age**: Legacy traits focus on impact (e.g., Generous increases mentorship rewards by 20%). No new skill growth, but decay minimized.

**Note:** Each domain contains 18 traits (6 negative, 6 neutral, 6 positive). Evolution paths follow the mappings below, with trait polarity influencing outcome quality.

---

## Trait Evolution Charts

### Domain Trait Groups

#### Socialization

🔥 Isolative, Rebellious, Clingy, Insecure, Dependent, Awkward

⚪ Compliant, Cooperative, Docile, Flexible, Moderate, Discerning

🌟 Warm, Encouraging, Nurturing, Friendly, Trusting, Affirming

#### Cognition

🔥 Rigid, Confused, Forgetful, Distractible, Indecisive, Dogmatic

⚪ Analytical, Methodical, Reflective, Practical, Strategic, Detail‑oriented

🌟 Insightful, Innovative, Creative, Visionary, Resourceful, Astute

#### Interaction

🔥 Aggressive, Passive, Manipulative, Distant, Avoidant, Intrusive

⚪ Diplomatic, Tactful, Courteous, Composed, Patient, Discreet

🌟 Compassionate, Collaborative, Persuasive, Engaging, Uplifting, Charismatic

#### Identity

🔥 Uncertain, Insecure, Conformist, Superficial, Defensive, Hesitant

⚪ Self‑aware, Grounded, Authentic, Consistent, Self‑reliant, Evolving

🌟 Confident, Empowered, Self‑assured, Bold, Self‑actualized, Unique

#### Ambition

🔥 Apathetic, Aimless, Envious, Greedy, Overambitious, Risk‑averse

⚪ Goal‑driven, Cautious, Persistent, Pragmatic, Competitive, Balanced

🌟 Driven, Optimistic, Focused, Inspiring, Proactive, Trailblazing

#### Perspective

🔥 Narrow‑minded, Pessimistic, Cynical, Biased, Shortsighted, Inflexible

⚪ Open‑minded, Realistic, Objective, Temperate, Evaluative, Measured

🌟 Holistic, Inclusive, Enlightened, Hopeful, Generous, Expansive

#### Morals

🔥 Unethical, Dishonest, Selfish, Apathetic, Hypocritical, Indifferent

⚪ Principled, Fair‑minded, Tolerant, Conscientious, Judicious, Considerate

🌟 Altruistic, Honest, Just, Ethical, Integrity‑driven, Benevolent

#### Legacy

🔥 Forgettable, Self‑centered, Inconsequential, Resentful, Neglectful, Irrelevant

⚪ Dependable, Stable, Respectable, Sustainable, Thoughtful, Steadfast

🌟 Inspirational, Enduring, Impactful, Philanthropic, Mentor‑like, Celebrated

### Evolutions

#### Socialization → Interaction

🔥

Isolative → Aggressive ⚪ Docile 🌟 Compassionate

Rebellious → Manipulative ⚪ Diplomatic 🌟 Collaborative

Clingy → Intrusive ⚪ Courteous 🌟 Engaging

Insecure → Avoidant ⚪ Patient 🌟 Uplifting

Dependent → Passive ⚪ Tactful 🌟 Charismatic

Awkward → Distant ⚪ Composed 🌟 Persuasive

⚪

Compliant → Passive ⚪ Courteous 🌟 Compassionate

Cooperative → Manipulative ⚪ Diplomatic 🌟 Collaborative

Docile → Avoidant ⚪ Patient 🌟 Engaging

Flexible → Intrusive ⚪ Composed 🌟 Uplifting

Moderate → Distant ⚪ Discreet 🌟 Persuasive

Discerning → Aggressive ⚪ Tactful 🌟 Charismatic

🌟

Warm → Intrusive ⚪ Courteous 🌟 Compassionate

Encouraging → Manipulative ⚪ Diplomatic 🌟 Collaborative

Nurturing → Avoidant ⚪ Discreet 🌟 Uplifting

Friendly → Distant ⚪ Tactful 🌟 Engaging

Trusting → Passive ⚪ Patient 🌟 Persuasive

Affirming → Aggressive ⚪ Composed 🌟 Charismatic

#### Cognition → Ambition

🔥

Rigid → Overambitious ⚪ Pragmatic 🌟 Focused

Confused → Aimless ⚪ Balanced 🌟 Optimistic

Forgetful → Apathetic ⚪ Persistent 🌟 Driven

Distractible → Risk‑averse ⚪ Cautious 🌟 Proactive

Indecisive → Envious ⚪ Balanced 🌟 Trailblazing

Dogmatic → Overambitious ⚪ Competitive 🌟 Optimistic

⚪

Analytical → Risk‑averse ⚪ Cautious 🌟 Trailblazing

Methodical → Goal‑driven ⚪ Persistent 🌟 Driven

Reflective → Balanced ⚪ Pragmatic 🌟 Optimistic

Practical → Competitive ⚪ Pragmatic 🌟 Focused

Strategic → Goal‑driven ⚪ Balanced 🌟 Trailblazing

Detail‑oriented → Cautious ⚪ Persistent 🌟 Proactive

🌟

Insightful → Optimistic ⚪ Balanced 🌟 Inspiring

Innovative → Greedy ⚪ Goal‑driven 🌟 Trailblazing

Creative → Envious ⚪ Competitive 🌟 Proactive

Visionary → Greedy ⚪ Balanced 🌟 Driven

Resourceful → Goal‑driven ⚪ Persistent 🌟 Optimistic

Astute → Cautious ⚪ Pragmatic 🌟 Trailblazing

#### Identity → Perspective

🔥

Uncertain → Shortsighted ⚪ Realistic 🌟 Hopeful

Insecure → Biased ⚪ Open‑minded 🌟 Expansive

Conformist → Narrow‑minded ⚪ Objective 🌟 Inclusive

Superficial → Biased ⚪ Evaluative 🌟 Holistic

Defensive → Cynical ⚪ Measured 🌟 Enlightened

Hesitant → Pessimistic ⚪ Temperate 🌟 Generous

⚪

Self‑aware → Narrow‑minded ⚪ Open‑minded 🌟 Enlightened

Grounded → Realistic ⚪ Objective 🌟 Holistic

Authentic → Biased ⚪ Evaluative 🌟 Inclusive

Consistent → Inflexible ⚪ Measured 🌟 Hopeful

Self‑reliant → Cynical ⚪ Temperate 🌟 Expansive

Evolving → Shortsighted ⚪ Realistic 🌟 Generous

🌟

Confident → Inflexible ⚪ Measured 🌟 Enlightened

Empowered → Pessimistic ⚪ Measured 🌟 Expansive

Self‑assured → Biased ⚪ Evaluative 🌟 Holistic

Bold → Narrow‑minded ⚪ Open‑minded 🌟 Generous

Self‑actualized → Cynical ⚪ Realistic 🌟 Enlightened

Unique → Biased ⚪ Objective 🌟 Inclusive

#### Ambition → Legacy

🔥

Apathetic → Forgettable ⚪ Stable 🌟 Inspirational

Aimless → Inconsequential ⚪ Respectable 🌟 Enduring

Envious → Resentful ⚪ Dependable 🌟 Impactful

Greedy → Neglectful ⚪ Stable 🌟 Philanthropic

Overambitious → Self‑centered ⚪ Sustainable 🌟 Mentor‑like

Risk‑averse → Irrelevant ⚪ Steadfast 🌟 Celebrated

⚪

Goal‑driven → Self‑centered ⚪ Dependable 🌟 Inspirational

Cautious → Resentful ⚪ Thoughtful 🌟 Mentor‑like

Persistent → Neglectful ⚪ Stable 🌟 Impactful

Pragmatic → Irrelevant ⚪ Respectable 🌟 Enduring

Competitive → Inconsequential ⚪ Sustainable 🌟 Celebrated

Balanced → Forgettable ⚪ Steadfast 🌟 Philanthropic

🌟

Driven → Steadfast ⚪ Dependable 🌟 Inspirational

Optimistic → Thoughtful ⚪ Sustainable 🌟 Enduring

Focused → Respectable ⚪ Stable 🌟 Impactful

Inspiring → Mentor‑like ⚪ Sustainable 🌟 Philanthropic

Proactive → Stable ⚪ Thoughtful 🌟 Mentor‑like

Trailblazing → Sustainable ⚪ Steadfast 🌟 Celebrated
