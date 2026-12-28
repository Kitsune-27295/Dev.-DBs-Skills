---
topic: anatomy-and-proportion
scope: Static human body structure for drawing: proportion canon in head units, body masses, surface anatomy, head/face/hand/foot construction, joint ranges of motion, and common image-model anatomy errors.
read_when: Deciding body type, height in heads, limb and hand description, face layout, joint-safe poses, and anatomy-protective wording in the positive and negative prompt.
---
# Anatomy and Proportion

## Contents
1 Definitions; 2 Rules (A proportion, B masses, C surface anatomy, D head/face, E hands/feet/neck/shoulder, F joint ranges); 3 Failure modes; 4 Prompt translation; 5 Verification checklist; Sources

## 1. Definitions
- **Head unit (hu)**: height of one head, chin to crown. All "N heads" values are total standing height / head height.
- **Realistic canon**: about 7 to 7.5 hu, drawn from average adults. **Idealized/heroic**: 8 hu and above, an artistic choice, not a measurement.
- **Midpoint**: the vertical halfway point of standing height.
- **Acromion**: bony tip of the shoulder. **Epicondyles**: bony bumps at the lower humerus (elbow). **Greater trochanter**: outer bony hip landmark.
- **Mass tilt (contrapposto axis)**: shoulder line and hip line tilting opposite ways; the spine links them. Gesture and balance belong in pose-and-biomechanics.md.
- **ROM**: range of motion, in degrees, from neutral anatomical position, one joint, active, healthy adult.
- **Anime stylization [I]**: departures from the realistic canon (long legs, small mouth, large eyes). Always tagged [I].

## 2. Rules

### A. Proportion canon
1. [C] Realistic adult is about 7 to 7.5 hu; 8 hu is the common idealized figure. Sources differ: some art-education pages use 7.5 for the average figure, others 8 for convenience. State the number you choose in the prompt.
2. [C] Landmarks counted down from the chin (one art-education source, 8-hu figure): nipples at 1 hu, navel at 2 hu, crotch and gluteal fold at 3 hu. The figure midpoint falls near the pubic bone. Heuristic, not law.
3. [C] Knees sit at the middle of the leg segment (bottom of the kneecap when straight). Femur about 2 hu, lower leg plus foot about 2 hu, foot slightly longer than the head.
4. [C] Arm from armpit about 3 hu; the elbow lies about midway down the arm and lines up roughly with the waist/navel level with arms hanging. Wrist lines up roughly with the crotch/upper thigh level. Fingertips reach about mid-thigh. Common teaching rule; verify when the arm is foreshortened.
5. [C] Shoulder width including deltoids: about 2 hu male, about 1.67 hu female (one source). Female hip width (trochanter to trochanter) about 1.5 hu; male hips slightly narrower. Rule of thumb: male is wider at shoulders, female wider at hips relative to shoulders.
6. [F] Children have a larger head share of height. Head is about 50% of length before birth, about 25% at birth, about 20% around age 2 (growth-textbook source; the age-2 figure is a textbook-level value with a typo in the source, treat as approximate). Limbs and trunk grow faster than the head (cephalocaudal growth). The adult head is roughly 1/7 to 1/8 of height.
7. [C] Convenient age bands (art heuristics, interpolating rule 6; not measured values): toddler about 4 hu, small child about 5 hu, pre-teen about 6 hu, teen about 6.5 to 7 hu, adult 7 to 8 hu. Child traits: large cranium over a small face, face center lower, short limbs, soft round torso, small hands and feet.
8. [I] Anime figures commonly run 6.5 to 9 hu with legs lengthened and heads small for key-visual "idealized" adults, and 2 to 4 hu for chibi/super-deformed. Source type: industry model-sheet practice and tutorials (lower confidence).

### B. Body masses
9. [F] Three main masses: head (ovoid), ribcage (egg shape, narrow end up), pelvis (bowl/block). Ribcage height is roughly 1.5 to 2 hu; pelvis is smaller than the ribcage in depth and width for most males.
10. [F] The spine is S-shaped in side view: cervical curve forward, thoracic curve backward, lumbar curve forward. The lumbar curve is stronger in females in many drawing canons; in photos it varies widely. Straight "stick spine" looks stiff.
11. [C] Torso is flexible between ribcage and pelvis (lumbar-thoracic rotation about 30 deg, flexion 45 to 50 deg, see rule 25), so the two masses may differ in direction. The pelvis and legs are a stable base; the head sits on the ribcage mass over the neck.
12. [F] Limb segment lengths: upper arm is about equal to forearm plus a little; thigh is longer than shin; the sum of limb segments stays constant while foreshortened. When drawing foreshortened limbs, shrink length but keep widths.

### C. Surface anatomy (artist level)
13. [F] Major muscle groups to name in a prompt: trapezius (neck to shoulder slope), deltoid (shoulder cap), pectoralis (chest), latissimus (back wedge), biceps/triceps (upper arm), forearm flexors/extensors, rectus abdominis (six-pack), obliques, gluteals, quadriceps, hamstrings, gastrocnemius (calf).
14. [F] Bone landmarks that show through skin: clavicle, acromion, ribs (lean), iliac crests, kneecap, elbow tip, wrist knobs, ankle bones, vertebra at the base of the neck.
15. [F] Dimorphism: males show broader shoulders, thicker neck, squarer jaw, heavier brow, flatter chest contour. Females show narrower shoulders, wider hips, more fat over thighs, smaller hands and feet. Variation is large; use as default only.
16. [F] Age: children show soft rounded contours and little visible muscle; teens are leaner; older adults show loss of muscle mass, rounded shoulders, bent posture, thinner skin over the bones.

### D. Head and face
17. [C] Loomis-style head: a sphere with side planes cut off, then a face plane attached. Heuristic, widely taught; source not opened here, confidence medium. Head is about as deep (front to back) as it is tall in side view.
18. [C] Front view: eye line at about the vertical middle of the head (the crown-to-chin height); the face from hairline to chin splits into thirds (hairline-brow, brow-nose base, nose base-chin). Eye width about equals the gap between the eyes (five-eye rule). Ears run from brow line to nose base, placed back of the jaw hinge in profile. Confidence medium (taught widely; not primary-sourced here).
19. [C] Children: eye line stays near the head's vertical middle, but the cranium above it is larger relative to the face, so features look low and small. Teens drift toward adult proportions.
20. [I] Anime stylization departures: eyes enlarged and set lower on the face, small nose reduced to a line or a point, small mouth, narrow chin, large skull for cuteness; mature/heroic characters use smaller eyes, sharper jaw, longer nose bridge. Source type: industry style tutorials (low confidence).

### E. Hands, feet, neck, shoulders
21. [C] Hand length about equals face height (chin to hairline); the middle finger is about half the hand length (one source, a heuristic). Back-of-hand fingers appear longer than palm-side fingers.
22. [F] Fingers have 3 phalanges, the thumb has 2. The knuckle row forms an arch; knuckles are not on a straight line. The thumb is shorter and wider, starts low on the palm side, and opposes the fingers via the thenar mass.
23. [C] Foot length slightly longer than the head; the arch is raised, the heel is narrow, toes taper toward the little toe; the big toe is the largest.
24. [F] Neck is a cylinder tilted forward, entering the skull behind the jaw; the trapezius slopes from neck to shoulder. The shoulder girdle (clavicle plus scapula) lets the shoulder move up, down, forward, back, independent of the ribcage; raising the arm lifts the shoulder.

### F. Joint ranges (degrees, healthy adult, one orthopedic reference table; other tables differ by a few degrees)
25. [F] Shoulder: flexion 180, extension 50, abduction 180, adduction 50, rotation each way 90 (arm abducted). Elbow: flexion 140, no hyperextension (0). Forearm: pronation 80, supination 80. Wrist: flexion 60, extension 60, radial deviation 20, ulnar deviation 30. Hip: flexion 100, extension 30, abduction 40, adduction 20, internal rotation 40, external rotation 50. Knee: flexion 150, no hyperextension. Ankle: plantar flexion 20, dorsiflexion 30. Neck: flexion 60, extension 75, side bend 45, rotation 80. Lumbar-thoracic spine: flexion 45 to 50, extension 25, side bend 25, rotation 30.
26. [F] Implausible poses (derived from rule 25): elbows or knees bent backward; head turned more than about 80 deg relative to the chest; leg abducted more than about 40 deg sideways without training; waist twist beyond about 30 deg with pelvis fixed. Trained dancers exceed the means; note it as a character trait.
27. [F] Head turn plus torso twist add up (about 80 plus 30 deg relative to pelvis), but the pelvis stays with the legs.

## 3. Failure modes
| Symptom | Cause | Fix |
|---|---|---|
| Extra, merged or missing fingers | Fingers are small, repetitive; models blur counts | Say "five fingers on each hand", hands visible, simple pose; hands holding a clear object |
| Long, noodle arms or legs | No proportion anchor | State head count and "wrists reach mid-thigh" |
| Two heads or extra limbs | Tall non-square canvas, duplicated subject | Use proper aspect ratio, one-subject wording, negatives: extra limbs |
| Face tiny and distorted in full body | Too few pixels per face | Ask for upper-body or three-quarter shot; or note a larger face area |
| Adult with child proportions (or reverse) | Anime keywords mix ages | State age band and head count explicitly |
| Rigid, flat torso | No mass tilt or spine curve | Describe twisted torso, tilted shoulders vs hips |
| Hips and shoulders equal width on all bodies | No dimorphism cue | State body type: broad-shouldered, narrow-waisted, wide-hipped |
| Elbows/knees bending wrong | Ignoring joint limits | Describe bend direction; avoid contradictory limb descriptions |
| Floating or joined hands in front of the body | Crossed or overlapped limbs | Keep one hand clear; use spaced limbs |

## 4. Prompt translation
| Intent | Concrete English phrasing |
|---|---|
| Realistic adult | "adult proportions, about seven and a half heads tall" |
| Heroic idealized | "tall heroic figure, eight heads tall, long legs, broad shoulders" |
| Child | "young child, five heads tall, large head, short limbs, small hands" |
| Chibi | "chibi, two heads tall, oversized head, tiny body" |
| Male build | "broad shoulders, narrow waist, thick neck, defined jaw" |
| Female build | "narrow shoulders, defined waist, wider hips, slender neck" |
| Lean athletic | "lean muscle, visible collarbones, defined forearms, no bulk" |
| Correct hands | "five fingers on each hand, natural knuckles, relaxed fingers" |
| Face layout | "eyes at the middle of the head, small nose, small mouth" |
| Torso twist | "ribcage turned slightly from hips, shoulders tilted opposite to hips" |
| Safe joints | "elbows bent naturally inward, knees bent forward" |
| Avoid errors (negative) | "extra fingers, fused fingers, extra limbs, bad anatomy, long neck" |

## 5. Verification checklist
1. Does the prompt state a head count or age band (not only "tall" or "cute")?
2. Is the body type given with at least one shoulder, waist or hip cue?
3. Are hands either visible with "five fingers" or deliberately hidden by pose or object?
4. Are all limb bends consistent with joint limits (no backward elbows or knees)?
5. Is the face detail level compatible with the shot (face large enough to render)?
6. Are stylization departures (large eyes, long legs) stated on purpose rather than left to chance?
7. Does the negative prompt include extra/fused fingers, extra limbs, bad anatomy?
8. Is the subject count fixed (one figure) and the aspect ratio compatible with the figure?

## Sources
- Human Proportions: Average Figure (notes) - https://www.proko.com/course-lesson/human-proportions-average-figure/notes - B
- Proportions of the Body (child growth and development text) - https://socialsci.libretexts.org/Courses/Long_Beach_City_College/Child_Growth_and_Development/04%3A_Physical_Development_in_Infancy_and_Toddlerhood/4.02%3A_Proportions_of_the_Body - A/B
- Range of motion by joint (cites Luttgens and Hamilton 1997) - https://wikem.org/wiki/Range_of_motion_by_joint - C
- Hand anatomy for artists - https://anatomy4sculptors.com/blog/hand-anatomy-for-artists/ - B
- Common problems in AI images and how to fix them - https://stable-diffusion-art.com/common-problems-in-ai-images-and-how-to-fix-them/ - C
