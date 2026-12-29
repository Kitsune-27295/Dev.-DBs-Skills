---
name: 3d-and-games
description: "Use when the task scripts or debugs 3D, CAD or game animation: a FreeCAD macro or headless STEP or STL export, a parametric part, a Blender character or rig that looks twisted, mirrored, floating or foot-sliding, retargeted or imported motion that does not match, or Phaser sprite, atlas or Aseprite animations that restart, freeze or never fire their events, even when only the symptom is described. Covers FreeCAD Part, Sketcher and FeaturePython, mesh export, Blender scene and motion-state inspection, Phaser animation definitions, playback and events. Not for video rendering or editing (`video`), or 2D images and image-model prompts (`images-and-assets`)."
---

# 3D and games

One idea: read the structured state of the scene, model or animation and assert on it; a screenshot or a clean run proves little.

> **Kind:** procedure, model-invoked. **Role:** technical artist and tools programmer; the user owns the design intent and the asset.

## 1. Identify the tool and its version

| Task | Read |
|---|---|
| FreeCAD macro, parametric object, CAD export | [references/freecad.md](references/freecad.md): writing or debugging FreeCAD Python |
| Blender rig, pose, retargeting, contact, orientation | [references/blender-inspection.md](references/blender-inspection.md): judging an animated or imported model |
| Phaser frame animation | [references/phaser.md](references/phaser.md): building or debugging sprite animation |

Record the installed version; API names differ between major versions. Run scripts inside the tool's own interpreter (`freecadcmd`, `blender --background`): `bpy` and `FreeCAD` are normally not importable from system Python.

Done when: tool, version, units and axis convention are written down.

## 2. Protect the asset

Work on a copy or a new document. Do not overwrite `.blend`, `.FCStd` or source meshes, delete objects, or repair a mesh unless asked. Opening files from strangers can run embedded scripts: keep auto-execution off for untrusted files.

Done when: the original is untouched and the write path is new.

## 3. Capture the baseline state

Before changing anything, list what is there: objects, parents, transforms and scale, bounding boxes, bones, animation keys, or the loaded textures and frame names. Define the expected result as a measurable check (volume and validity, foot height per frame, facing direction, frame count, event fired).

Done when: the current facts and the expected values are both written.

## 4. Change in script, then assert

- Make the change in a re-runnable script; guard against duplicates on re-run.
- Recompute or advance to the frame before reading (`doc.recompute()`, `scene.frame_set`).
- Assert on the values from step 3 and exit non-zero on failure.

Done when: the script runs headless or in the game and the assertions pass.

## 5. Confirm visually and report

Render or play the frames the facts point at, from more than one angle. Report confirmed facts (object, bone, frame, value, threshold) separately from likely causes and proposed fixes.

Done when: the report names what was measured, what was only seen, and what was not checked.

## Gotchas

- FreeCAD works in millimetres and rotation in degrees; geometry read before `recompute()` is stale.
- In Blender the raw mesh data is the undeformed shape; evaluate through the dependency graph to measure an animated pose.
- One camera angle cannot prove a pose.
- Phaser animation definitions are global and outlive a scene restart; playback state is per sprite.
- Calling `play` every update restarts the animation unless told to ignore it.
- Exported meshes are only as fine as the tessellation settings; STEP keeps exact geometry, STL does not.

## Quick Decision Checklist

- [ ] Version, units and axes known
- [ ] Original asset untouched
- [ ] Expected values defined before the change
- [ ] Assertions run inside the tool
- [ ] Visual check from more than one view; limits stated

Sources: [references/sources.md](references/sources.md) (read when auditing where a rule came from).
