# Blender motion and model inspection

Only the basic calls (background run, `frame_set`, pose head, evaluated mesh) ran, on Blender 4.3.2. API names change across releases (actions, render engine identifiers): check the installed version's docs.

## Contents
- Method
- Reading state correctly
- Diagnostics and starting thresholds
- Report

## Method
1. Inventory meshes, armatures, empties, cameras, modifiers, parents, hidden objects; separate the character from proxy and helper geometry.
2. Record the clean baseline (rest pose, bounds, materials) before applying motion.
3. Map semantic bones (hips, spine, head, shoulders, elbows, hands, knees, ankles, feet); flag missing left/right pairs and odd naming, rest axes, roll and constraints.
4. Determine forward, up and side from head, chest, pelvis, feet and root motion together, never from one mesh normal. glTF is Y-up and Blender Z-up; importers convert, sometimes on top of an earlier conversion.
5. Sample first, middle, contact, airborne and extreme frames; denser around landings, flips and turns.
6. Check model integrity before blaming retargeting: an unexplained blob or crushed body is often an import or selection error.

## Reading state correctly
- Run with `blender --background scene.blend --python inspect.py`; write JSON and keep the file unsaved. For a file
  from a stranger put `--disable-autoexec` before the file name (check current docs).
- Move time with `scene.frame_set(f)`, so constraints and drivers update.
- Bone positions in world space: `armature.matrix_world @ pose_bone.head`.
- Deformed vertices come from the evaluated object (`obj.evaluated_get(bpy.context.evaluated_depsgraph_get())`, then `to_mesh()`); `obj.data` is the undeformed mesh.
- Apply `matrix_world` before comparing bounding boxes; unapplied or non-uniform scale distorts measurements and constraints.

## Diagnostics and starting thresholds
Assume metres unless the scene's unit scale says otherwise. The thresholds are starting points to adjust per shot.

| Symptom | Measure | Suspect when |
|---|---|---|
| Floating or penetrating | lowest foot or shoe vertex against floor height, per frame | more than 1 to 2 cm |
| Foot sliding | world position of a planted foot across its contact frames | it travels while planted |
| Leg crossover | left/right order of thigh, knee, ankle in the character's side axis | order flips |
| Twist damage | roll around the limb axis apart from swing | candy-wrapper pinching, sudden roll |
| Scale drift | animated bounds against baseline | more than about 5% |
| Heading pop | root heading change per frame | more than about 30 degrees without a snap turn |
| Backwards import | face and toe direction against root travel | opposite |

## Report
Scene inventory; orientation (up, forward, root heading, mirror risk); baseline integrity; a table of frame, finding, evidence (object, bone, coordinates, threshold); verdict and required fix. Attach renders after the facts, from the angles that show them. Do not change body proportions to force a pose to match, and do not delete helpers before recording why they are not part of the character.
