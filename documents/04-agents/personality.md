# Personality Traits System

## Overview

The personality traits system creates deep, evolving characters whose personalities grow and change over time. Traits are organized into domains that unlock progressively through life stages, allowing for natural character development and maturation.

## Life Stages and Trait Domains

### Baby (Temperament Domain)

- **Calm**: Even-tempered, rarely upset, handles stress well
- **Anxious**: Easily frightened, needs reassurance, sensitive to changes
- **Aggressive**: Quick to anger, dominant, challenges authority
- **Curious**: Inquisitive, explores everything, asks many questions
- **Shy**: Withdrawn, prefers familiar settings, slow to warm up

### Toddler (Interaction Domain)

- **Social**: Enjoys company, makes friends easily, cooperative
- **Solitary**: Prefers alone time, independent, self-reliant
- **Dominant**: Takes charge, bossy, expects obedience
- **Submissive**: Follows others, avoids conflict, accommodating
- **Playful**: Fun-loving, imaginative, brings joy to others

### Child (Emotion Domain)

- **Empathetic**: Feels others' emotions, caring, compassionate
- **Stoic**: Hides emotions, logical, unemotional
- **Dramatic**: Exaggerates feelings, attention-seeking, theatrical
- **Optimistic**: Positive outlook, hopeful, encouraging
- **Pessimistic**: Negative view, cynical, discouraging

### Tween (Cognition Domain)

- **Analytical**: Logical thinking, problem-solving, detail-oriented
- **Creative**: Imaginative, artistic, unconventional
- **Practical**: Realistic, hands-on, efficient
- **Dreamy**: Daydreams, absent-minded, idealistic
- **Focused**: Concentrated, disciplined, goal-oriented

### Teen (Socialization Domain)

- **Popular**: Well-liked, charismatic, social butterfly
- **Outcast**: Isolated, misunderstood, rebellious
- **Loyal**: Faithful to friends, trustworthy, dependable
- **Betrayer**: Disloyal, manipulative, self-serving
- **Mediator**: Peacemaker, diplomatic, resolves conflicts

### Young Adult (Identity Domain)

- **Confident**: Self-assured, ambitious, takes risks
- **Insecure**: Self-doubting, hesitant, seeks approval
- **Independent**: Self-sufficient, autonomous, free-spirited
- **Dependent**: Relies on others, needy, clingy
- **Adaptive**: Flexible, versatile, adjusts to situations

### Adult (Purpose Domain)

- **Ambitious**: Driven, career-focused, achievement-oriented
- **Content**: Satisfied with life, balanced, appreciative
- **Altruistic**: Selfless, helpful, community-minded
- **Selfish**: Self-centered, greedy, exploitative
- **Spiritual**: Meaning-seeking, philosophical, contemplative

### Middle Age (Morals Domain)

- **Ethical**: Principled, honest, integrity-driven
- **Pragmatic**: Results-oriented, flexible morals, expedient
- **Traditional**: Values customs, conservative, respectful of authority
- **Progressive**: Forward-thinking, challenges norms, reformist
- **Cynical**: Distrusts institutions, skeptical, disillusioned

### Elder (Perspective Domain)

- **Wise**: Learned from experience, insightful, mentoring
- **Bitter**: Resentful of past, critical, complaining
- **Nostalgic**: Longs for past, sentimental, story-telling
- **Forward-looking**: Optimistic about future, hopeful, planning
- **Detached**: Emotionally distant, objective, philosophical

### Old Age (Legacy Domain)

- **Proud**: Accomplished, boastful, legacy-conscious
- **Regretful**: Wishes for different choices, remorseful, advising
- **Generous**: Giving, charitable, invests in others
- **Self-preserving**: Hoards resources, protective, cautious
- **Transcendent**: Beyond material concerns, enlightened, at peace

## Detailed Trait Definitions

```rust
use std::collections::HashMap;

pub struct Traits {
    pub traits: HashMap<String, TraitDefinition>,
}

#[derive(Debug, Clone)]
pub struct TraitDefinition {
    pub name: String,
    pub category: TraitCategory,
    pub polarity: TraitPolarity,
    pub description: String,
}

pub const TRAITS: &[TraitDefinition] = &[
    'temperament': {
        'positive': ['easy-going', 'adaptable', 'content', 'cheerful', 'calm'],
        'neutral': ['active', 'regular', 'slow-to-warm-up', 'moderate', 'observant'],
        'negative': ['fussy', 'irritable', 'unpredictable', 'restless', 'overactive']
    },
    'socialization': {
        'positive': ['sociable', 'playful', 'affectionate', 'friendly', 'outgoing'],
        'neutral': ['observant', 'independent', 'cautious', 'curious', 'mellow'],
        'negative': ['clingy', 'irritable', 'withdrawn', 'hyperactive', 'impulsive']
    },
    'emotional': {
        'positive': ['cheerful', 'passionate', 'optimistic', 'joyful', 'hopeful'],
        'neutral': ['sensitive', 'calm', 'reflective', 'balanced', 'realistic'],
        'negative': ['moody', 'anxious', 'gloomy', 'aggressive', 'doubtful']
    },
    'interaction': {
        'positive': ['cooperative', 'empathetic', 'supportive', 'generous', 'trustworthy'],
        'neutral': ['reserved', 'independent', 'adaptable', 'neutral', 'pragmatic'],
        'negative': ['shy', 'confrontational', 'manipulative', 'aloof', 'dismissive']
    },
    'cognition': {
        'positive': ['curious', 'diligent', 'creative', 'inquisitive', 'motivated'],
        'neutral': ['practical', 'analytical', 'intuitive', 'theoretical', 'exploratory'],
        'negative': ['distracted', 'stubborn', 'uncritical', 'complacent', 'disinterested']
    },
    'identity': {
        'positive': ['confident', 'principled', 'open-minded', 'self-aware', 'authentic'],
        'neutral': ['questioning', 'experimental', 'idealistic', 'reflective', 'curious'],
        'negative': ['insecure', 'conformist', 'rebellious', 'conflicted', 'doubtful']
    },
    'ambition': {
        'positive': ['ambitious', 'dedicated', 'innovative', 'goal-oriented', 'driven'],
        'neutral': ['flexible', 'specialized', 'risk-taking', 'pragmatic', 'adaptable'],
        'negative': ['unmotivated', 'workaholic', 'indecisive', 'complacent', 'disengaged']
    },
    'morals': {
        'positive': ['honest', 'compassionate', 'resilient', 'fair-minded', 'generous'],
        'neutral': ['traditional', 'pragmatic', 'individualistic', 'balanced', 'neutral'],
        'negative': ['materialistic', 'judgmental', 'hedonistic', 'selfish', 'cynical']
    },
    'perspective': {
        'positive': ['wise', 'content', 'grateful', 'optimistic', 'hopeful'],
        'neutral': ['philosophical', 'nostalgic', 'accepting', 'realistic', 'pragmatic'],
        'negative': ['cynical', 'regretful', 'bitter', 'despondent', 'resentful']
    },
    'legacy': {
        'positive': ['mentoring', 'philanthropic', 'inspiring', 'guiding', 'visionary'],
        'neutral': ['reflective', 'private', 'traditional', 'conservative', 'practical'],
        'negative': ['disengaged', 'controlling', 'resentful', 'manipulative', 'detached']
    }
}
```

## Trait Evolution System

### Evolution Map & Rules

```python
CATEGORIES_PER_AGE = {
    'infant': [TRAITS['temperament']],
    'sprout': [TRAITS['temperament'], TRAITS['socialization']],
    'youth': [TRAITS['emotional'], TRAITS['socialization'], TRAITS['cognition']],
    'adolescent': [TRAITS['emotional'], TRAITS['interaction'], TRAITS['cognition'], TRAITS['identity']],
    'prime': [TRAITS['emotional'], TRAITS['interaction'], TRAITS['ambition'], TRAITS['identity'], TRAITS['morals']],
    'mature': [TRAITS['emotional'], TRAITS['interaction'], TRAITS['ambition'], TRAITS['morals'], TRAITS['perspective']],
    'sage': [TRAITS['emotional'], TRAITS['interaction'], TRAITS['morals'], TRAITS['perspective'], TRAITS['legacy']]
}

TRAIT_EVOLUTION_MAP = {
    "Temperament": "Emotional",
    "Socialization": "Interaction",
    "Cognition": "Ambition",
    "Identity": "Perspective",
    "Ambition": "Legacy"
}
```

### Specific Trait Progressions

**Temperament → Emotional**

- **Easy-going** → Cheerful (Positive), Calm (Neutral), Indifferent (Negative)
- **Adaptable** → Hopeful (Positive), Balanced (Neutral), Anxious (Negative)
- **Content** → Joyful (Positive), Realistic (Neutral), Complacent (Negative)
- **Cheerful** → Optimistic (Positive), Reflective (Neutral), Overconfident (Negative)
- **Calm** → Balanced (Positive), Sensitive (Neutral), Apathetic (Negative)
- **Active** → Passionate (Positive), Energetic (Neutral), Impulsive (Negative)
- **Regular** → Optimistic (Positive), Calm (Neutral), Bored (Negative)
- **Slow-to-warm-up** → Hopeful (Positive), Reflective (Neutral), Moody (Negative)
- **Moderate** → Joyful (Positive), Balanced (Neutral), Indifferent (Negative)
- **Observant** → Optimistic (Positive), Reflective (Neutral), Anxious (Negative)
- **Fussy** → Cheerful (Positive), Sensitive (Neutral), Moody (Negative)
- **Irritable** → Balanced (Positive), Realistic (Neutral), Anxious (Negative)
- **Unpredictable** → Passionate (Positive), Energetic (Neutral), Aggressive (Negative)
- **Restless** → Optimistic (Positive), Reflective (Neutral), Anxious (Negative)
- **Overactive** → Joyful (Positive), Sensitive (Neutral), Impulsive (Negative)

**Socialization → Interaction**

- **Sociable** → Cooperative (Positive), Adaptable (Neutral), Manipulative (Negative)
- **Playful** → Supportive (Positive), Neutral (Neutral), Aloof (Negative)
- **Affectionate** → Empathetic (Positive), Reserved (Neutral), Clingy (Negative)
- **Friendly** → Trustworthy (Positive), Pragmatic (Neutral), Dismissive (Negative)
- **Outgoing** → Generous (Positive), Independent (Neutral), Hyperactive (Negative)
- **Observant** → Empathetic (Positive), Pragmatic (Neutral), Dismissive (Negative)
- **Independent** → Adaptable (Positive), Reserved (Neutral), Aloof (Negative)
- **Cautious** → Trustworthy (Positive), Reserved (Neutral), Confrontational (Negative)
- **Curious** → Supportive (Positive), Neutral (Neutral), Manipulative (Negative)
- **Mellow** → Cooperative (Positive), Adaptable (Neutral), Detached (Negative)
- **Clingy** → Generous (Positive), Reserved (Neutral), Manipulative (Negative)
- **Irritable** → Empathetic (Positive), Pragmatic (Neutral), Confrontational (Negative)
- **Withdrawn** → Trustworthy (Positive), Reserved (Neutral), Aloof (Negative)
- **Hyperactive** → Supportive (Positive), Energetic (Neutral), Confrontational (Negative)
- **Impulsive** → Generous (Positive), Neutral (Neutral), Dismissive (Negative)

**Cognition → Ambition**

- **Curious** → Innovative (Positive), Adaptable (Neutral), Indecisive (Negative)
- **Diligent** → Goal-oriented (Positive), Specialized (Neutral), Workaholic (Negative)
- **Creative** → Innovative (Positive), Flexible (Neutral), Unmotivated (Negative)
- **Inquisitive** → Driven (Positive), Risk-taking (Neutral), Complacent (Negative)
- **Motivated** → Dedicated (Positive), Pragmatic (Neutral), Overambitious (Negative)
- **Practical** → Goal-oriented (Positive), Pragmatic (Neutral), Indecisive (Negative)
- **Analytical** → Innovative (Positive), Specialized (Neutral), Stubborn (Negative)
- **Intuitive** → Visionary (Positive), Adaptable (Neutral), Uncritical (Negative)
- **Theoretical** → Driven (Positive), Risk-taking (Neutral), Disengaged (Negative)
- **Exploratory** → Innovative (Positive), Flexible (Neutral), Indecisive (Negative)
- **Distracted** → Adaptable (Positive), Flexible (Neutral), Complacent (Negative)
- **Stubborn** → Dedicated (Positive), Specialized (Neutral), Overambitious (Negative)
- **Uncritical** → Innovative (Positive), Risk-taking (Neutral), Complacent (Negative)
- **Complacent** → Goal-oriented (Positive), Pragmatic (Neutral), Disengaged (Negative)
- **Disinterested** → Dedicated (Positive), Adaptable (Neutral), Unmotivated (Negative)

**Identity → Morals**

- **Confident** → Resilient (Positive), Balanced (Neutral), Selfish (Negative)
- **Principled** → Honest (Positive), Traditional (Neutral), Judgmental (Negative)
- **Open-minded** → Compassionate (Positive), Individualistic (Neutral), Cynical (Negative)
- **Self-aware** → Fair-minded (Positive), Pragmatic (Neutral), Hedonistic (Negative)
- **Authentic** → Generous (Positive), Balanced (Neutral), Materialistic (Negative)
- **Questioning** → Honest (Positive), Pragmatic (Neutral), Cynical (Negative)
- **Experimental** → Compassionate (Positive), Individualistic (Neutral), Selfish (Negative)
- **Idealistic** → Resilient (Positive), Traditional (Neutral), Judgmental (Negative)
- **Reflective** → Fair-minded (Positive), Balanced (Neutral), Detached (Negative)
- **Curious** → Compassionate (Positive), Pragmatic (Neutral), Cynical (Negative)
- **Insecure** → Resilient (Positive), Traditional (Neutral), Hedonistic (Negative)
- **Conformist** → Honest (Positive), Balanced (Neutral), Judgmental (Negative)
- **Rebellious** → Compassionate (Positive), Individualistic (Neutral), Cynical (Negative)
- **Conflicted** → Fair-minded (Positive), Pragmatic (Neutral), Detached (Negative)
- **Doubtful** → Honest (Positive), Balanced (Neutral), Cynical (Negative)

**Ambition → Legacy**

- **Ambitious** → Visionary (Positive), Practical (Neutral), Controlling (Negative)
- **Dedicated** → Mentoring (Positive), Reflective (Neutral), Resentful (Negative)

## Trait Mechanics

### Trait Strength

Each trait has a strength value from 1-10:

- **1-3**: Weak influence, easily overridden
- **4-6**: Moderate influence, situational expression
- **7-10**: Strong influence, dominant personality aspect

### Trait Interactions

Traits can reinforce or conflict:

- **Synergistic**: Creative + Playful = Imaginative problem-solving
- **Conflicting**: Ambitious + Altruistic = Internal struggle
- **Neutral**: Independent + Analytical = Logical self-reliance

### Trait Development

- **Life Events**: Major experiences can strengthen or weaken traits
- **Relationships**: Interactions with others influence trait expression
- **Age Progression**: Natural maturation shifts trait balances
- **Cultural Influence**: Society shapes which traits are valued

### Trait Conflicts and Resolution

Overlapping traits can conflict, requiring resolution for behavior consistency.

- **Ambitious vs. Content**: High ambition increases motivation decay rate; content reduces it. Resolution: Average motivation level.
- **Aggressive vs. Empathetic**: Aggressive boosts combat utility; empathetic boosts social. Resolution: Context-dependent (combat favors aggressive, social favors empathetic).
- **Confident vs. Insecure**: Confident increases risk-taking; insecure decreases. Resolution: Net utility based on trait strength difference.
- **Ethical vs. Pragmatic**: Ethical reduces deceptive actions; pragmatic allows. Resolution: Ethical takes precedence unless survival threatened.

Extreme trait values (7-10) amplify effects; conflicts resolved by dominant trait unless balanced.
