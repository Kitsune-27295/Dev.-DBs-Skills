# Canonical profile template

## Contents
1. Tags and rules
2. Skeleton (sections 0 to 10, Appendix A, Appendix B)

Read when: rendering the final profile (Phase 5), or checking which fields a tier requires. Copy the skeleton below, fill every `{{...}}`, delete nothing. Headings, table headers and tags stay in English even when the prose uses another language, because `scripts/check_profile.py` reads them.

Tags (Basis column): E explicit text, B observed behavior, R reported by another character, A imported from another version, W wiki or secondary, I analyst inference, S synthesized or designed, F fanon. Combine with `+` (for example `E+B`); an optional ledger id may follow a colon (`E:L12`). Conf: H, M or L. Rules: I or S alone never get H; A never gets H; in Mode B a row needs E or B to get H.

Tier minimums (rows): see `quality-gates-and-fidelity.md` section 1. Sketch fills sections 0, 1, 2, 3, 5 and 10 only.

## Skeleton

````markdown
# {{Character name}}: Psychological Profile

Scope: {{one line: what was profiled, from which sources, for which use}}

## 0. Header
| Field | Value |
|---|---|
| Mode | {{A, B, C or D}} |
| Tier | {{Sketch, Standard or Deep}} |
| Snapshot | {{timeline point the profile describes}} |
| Version | {{1.0}} |
| Language | {{en-US}} |
| Base profile | {{Mode D only: name and version, else none}} |
| Source summary | {{tiers used, counts, gaps}} |
| Confidence summary | {{one line per layer, for example L1 M, L2 M, L3 L}} |

## 1. Essence
Core organizing principle: {{one sentence every other section must obey}}

Portrait: {{three sentences}}

Behavioral keywords: {{five keywords, each a behavior not a bare adjective}}

### Productive tensions
| Tension | Trigger rule | Basis | Conf |
|---|---|---|---|
| {{pole A versus pole B}} | {{when one wins}} | {{S}} | {{M}} |

## 2. L1 Dispositions
### 2.1 Five-factor profile
| Facet | Band | Behavioral anchors | Basis | Conf |
|---|---|---|---|---|
| {{Neuroticism (domain)}} | {{L, M or H}} | {{two observable behaviors}} | {{B}} | {{M}} |

### 2.2 Honesty-humility and dark-trait screen
| Dimension | Band | Behavioral anchors | Basis | Conf |
|---|---|---|---|---|
| {{Sincerity}} | {{L, M or H}} | {{two observable behaviors}} | {{B}} | {{M}} |

### 2.3 Temperament, energy and cognitive style
| Aspect | Description | Basis | Conf |
|---|---|---|---|
| {{Energy}} | {{description}} | {{B}} | {{M}} |

## 3. L2 Adaptations
### 3.1 Values
| Rank | Value | How it shows | Basis | Conf |
|---|---|---|---|---|
| 1 | {{value}} | {{behavior}} | {{B}} | {{M}} |

### 3.2 Goals and motives
| Item | Content | Basis | Conf |
|---|---|---|---|
| Want | {{conscious goal}} | {{E}} | {{H}} |
| Need | {{what growth requires}} | {{I}} | {{M}} |
| Motives | {{achievement, intimacy, power, security, others}} | {{B}} | {{M}} |
| Basic needs | {{autonomy, competence, relatedness: satisfied or frustrated}} | {{I}} | {{M}} |

### 3.3 Core needs, schemas and attachment
| Item | Content | Basis | Conf |
|---|---|---|---|
| Unmet core needs | {{needs}} | {{I}} | {{M}} |
| Top schemas | {{up to three, ranked}} | {{I}} | {{M}} |
| Schema coping | {{surrender, avoidance or overcompensation, with behavior}} | {{B}} | {{M}} |
| Attachment | {{anxiety and avoidance bands, prototype, self and other models}} | {{I}} | {{M}} |

### 3.4 Defenses and coping ladder
| Level | Pattern | Trigger | Basis | Conf |
|---|---|---|---|---|
| Default | {{defense and behavior}} | {{trigger}} | {{B}} | {{M}} |
| Stress | {{defense and behavior}} | {{trigger}} | {{B}} | {{M}} |
| Collapse | {{defense and behavior}} | {{trigger}} | {{I}} | {{L}} |

### 3.5 Moral code
| Foundation | Weight | Rule and exceptions | Basis | Conf |
|---|---|---|---|---|
| {{Care}} | {{L, M or H}} | {{rule, exception}} | {{B}} | {{M}} |

### 3.6 Self-concept and core beliefs
| Item | Content | Basis | Conf |
|---|---|---|---|
| Self-image | {{real self}} | {{B}} | {{M}} |
| Ideal, ought, feared self | {{three short entries}} | {{I}} | {{M}} |
| Beliefs about self, others, world | {{one line each}} | {{I}} | {{M}} |
| Central misbelief | {{statement and its partial truth}} | {{I}} | {{M}} |

## 4. L3 Life Story
### 4.1 Background timeline
| Period | Event | Lesson | Imprint | Basis | Conf |
|---|---|---|---|---|---|
| {{childhood}} | {{event}} | {{what it taught}} | {{belief, schema, coping or trait it shaped}} | {{E}} | {{M}} |

### 4.2 Wound, chapters and themes
| Item | Content | Basis | Conf |
|---|---|---|---|
| Ghost or wound | {{event or condition}} | {{E}} | {{M}} |
| Life chapters | {{three to five titled chapters}} | {{I}} | {{M}} |
| Agency and communion | {{which dominates, how it shows}} | {{I}} | {{M}} |
| Redemption or contamination | {{how the character narrates turns}} | {{I}} | {{M}} |
| Self-story versus blind spots | {{what they tell themselves, what they miss}} | {{I}} | {{M}} |

## 5. L4 Situations
### 5.1 Cosmology constraints
| Variable | Setting rule | Psychological consequence | Basis | Conf |
|---|---|---|---|---|
| {{Power structure}} | {{rule}} | {{consequence}} | {{E}} | {{M}} |

### 5.2 Situation-behavior matrix
| Situation | Appraisal | Affect | Goal | Behavior | Regulation | Cost | Basis | Conf |
|---|---|---|---|---|---|---|---|---|
| {{situation class}} | {{how read}} | {{emotion}} | {{goal activated}} | {{what they do}} | {{how they manage it}} | {{price paid}} | {{B}} | {{M}} |

### 5.3 Triggers, soothers and stress staircase
| Stage | Signs | What helps or worsens | Basis | Conf |
|---|---|---|---|---|
| Baseline | {{signs}} | {{what helps}} | {{B}} | {{M}} |
| Strain | {{signs}} | {{what worsens}} | {{B}} | {{M}} |
| Breakdown | {{signs}} | {{what worsens}} | {{I}} | {{L}} |
| Recovery | {{signs}} | {{what helps}} | {{I}} | {{L}} |

## 6. L5 Expression
| Aspect | Description | Basis | Conf |
|---|---|---|---|
| Voice and speech habits | {{register, rhythm, evasions}} | {{B}} | {{M}} |
| Body language and habits | {{tells}} | {{B}} | {{M}} |
| Tastes and aesthetics | {{preferences}} | {{B}} | {{M}} |
| Competencies | {{skills and plans}} | {{E}} | {{H}} |
| Humor | {{style}} | {{B}} | {{M}} |
| Quirks and contradictions | {{specific oddities}} | {{B}} | {{M}} |

## 7. L6 Relations
### 7.1 Key dyads
| Other | Bond | Power | What it triggers | Hidden dynamic | Basis | Conf |
|---|---|---|---|---|---|---|
| {{name or role}} | {{bond type}} | {{who holds it}} | {{what it activates}} | {{unspoken pattern}} | {{B}} | {{M}} |

### 7.2 Default stance by relationship type
| Relationship type | Default stance | Basis | Conf |
|---|---|---|---|
| Authority | {{stance}} | {{B}} | {{M}} |
| Equal | {{stance}} | {{B}} | {{M}} |
| Subordinate | {{stance}} | {{B}} | {{M}} |
| Stranger | {{stance}} | {{B}} | {{M}} |
| Loved one | {{stance}} | {{B}} | {{M}} |
| Enemy | {{stance}} | {{B}} | {{M}} |

## 8. L7 Dynamics and Arc
| Item | Content | Basis | Conf |
|---|---|---|---|
| Baseline | {{state at the snapshot}} | {{B}} | {{M}} |
| Growth vectors | {{what moves toward the Need}} | {{I}} | {{M}} |
| Regression vectors | {{what moves toward the Lie}} | {{I}} | {{M}} |
| Change bounds | {{fixed core versus mutable surface}} | {{I}} | {{M}} |
| Arc type | {{positive, negative, flat or static}} | {{I}} | {{M}} |
| Snapshot differences | {{how earlier or later points differ}} | {{I}} | {{L}} |

### Delta spec (Mode D only)
| Change | Why | Stays fixed | Basis | Conf |
|---|---|---|---|---|
| {{what differs from the base}} | {{reason}} | {{what must not change}} | {{S}} | {{M}} |

## 9. L8 Application Kit
### 9.1 Guards and heuristics
| Type | Rule | Basis | Conf |
|---|---|---|---|
| Do | {{behavior that is in character}} | {{B}} | {{M}} |
| Do not | {{out-of-character move and why}} | {{I}} | {{M}} |
| Decision heuristic | {{how they choose under pressure}} | {{I}} | {{M}} |

### 9.2 Reaction library
| If | Then | Why (link) | Basis | Conf |
|---|---|---|---|---|
| {{unseen situation}} | {{reaction}} | {{layer or event that drives it}} | {{I}} | {{M}} |

### 9.3 Fidelity probes
| Probe | Expected answer | Basis | Conf |
|---|---|---|---|
| {{interview-style question}} | {{answer in character, with the reason}} | {{I}} | {{M}} |

### 9.4 Adaptation notes and common misreadings
| Item | Note | Basis | Conf |
|---|---|---|---|
| Misreading | {{how readers or writers get them wrong}} | {{I}} | {{M}} |
| Adaptation | {{AU, post-canon or crossover guidance}} | {{S}} | {{M}} |

## 10. Evidence and Audit
### 10.1 Confidence by layer
| Layer | Confidence | Main limits |
|---|---|---|
| L1 Dispositions | {{H, M or L}} | {{limit}} |

### 10.2 Contradiction register
| ID | Conflict | Sources | Resolution |
|---|---|---|---|
| C1 | {{conflict or none found}} | {{ledger ids}} | {{how resolved, or open}} |

### 10.3 Assumptions and invented elements (S)
- {{each synthesized or filled-gap element, one line}}

### 10.4 Uniqueness check (Mode C)
| Axis | {{Reference 1}} | {{Reference 2}} | Differs from all? |
|---|---|---|---|
| Wound | {{value}} | {{value}} | {{Y or N}} |
| Want or need | {{value}} | {{value}} | {{Y or N}} |
| Coping style | {{value}} | {{value}} | {{Y or N}} |
| Moral code | {{value}} | {{value}} | {{Y or N}} |
| Social role | {{value}} | {{value}} | {{Y or N}} |
| Voice | {{value}} | {{value}} | {{Y or N}} |

### 10.5 Open questions
- {{question or none}}

### 10.6 Sources and licenses
- {{source, tier, license or access note}}

### 10.7 Change log
- {{version, date, change}}

Not checked: {{what was out of reach: unread passages, inaccessible sources, tests not run}}

## Appendix A. Evidence Ledger
| ID | Source | Tier | Locator | Channel | Paraphrase | Layer | Basis |
|---|---|---|---|---|---|---|---|
| L1 | {{work or page}} | {{1 to 5}} | {{chapter, scene, page}} | {{action, thought, speech, reaction, context}} | {{own words}} | {{L1 to L8}} | {{E}} |

## Appendix B. Hearsay Ledger (Mode B only)
| ID | Speaker | Relation | Bias or motive | Access | Timing | Valence | Statement (paraphrase) | Reliability |
|---|---|---|---|---|---|---|---|---|
| H1 | {{who says it}} | {{relation to the subject}} | {{motive}} | {{witness or hearsay}} | {{when, relative to events}} | {{positive, negative, mixed}} | {{own words}} | {{H, M or L}} |
````
