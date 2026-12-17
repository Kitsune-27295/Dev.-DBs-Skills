---
name: freecad-python-scripting
description: "Write parametric FreeCAD Python scripts, macros, FeaturePython objects, and headless geometry pipelines cleanly: separate headless App (FreeCAD/Part/Sketcher/Mesh) from FreeCADGui via FreeCAD.GuiUp, use millimeters and degrees consistently, call doc.recompute() before inspecting Shape metrics or exporting, implement ViewProvider + __getstate__/__setstate__ (or dumps/loads) on FeaturePython classes, tessellate solids accurately with MeshPart.meshFromShape for STL, and export STEP/BREP reliably. Not for generic Python backend code (`backend-and-api-engineering`). Use when writing or debugging FreeCAD macros, Part/Sketcher scripts, parametric FeaturePython objects, or headless CAD exports."
---

# FreeCAD Python Scripting & Parametric CAD

One idea: **keep document recomputation explicit, separate headless `FreeCAD`/`Part` geometry from `FreeCADGui`, and build parametric `FeaturePython` objects that serialize and recompute cleanly.**

## 1. Environment & Headless-First Discipline

- **Modules & units:** FreeCAD's core coordinate unit is **millimeters (mm)** and angles for `FreeCAD.Rotation(axis, angle)` are **degrees**. Always assume scripts may run headless via `freecadcmd` (`console` mode): guard any `FreeCADGui` / PySide UI import or ViewProvider binding with `if FreeCAD.GuiUp:`.
- **Document lifecycle:** acquire or create a document explicitly (`doc = FreeCAD.ActiveDocument or FreeCAD.newDocument("Model")`), add objects (`Part::Feature`, `Sketcher::SketchObject`), and call **`doc.recompute()`** *before* reading `Shape.Volume`, `BoundBox`, or exporting STL/STEP.

## 2. Modeling & Parametric Safety Rules

Read [references/geometry-sketcher-and-featurepython.md](references/geometry-sketcher-and-featurepython.md) when constructing BRep solids, Sketcher constraints, `MeshPart` exports, or custom `FeaturePython` classes.

Key FreeCAD pitfalls:
- **Boolean coplanar faces:** coplanar faces on `fuse`/`cut`/`common` create brittle BRep kernels; slightly overlap cutting tools (`+0.01 mm`) and clean up redundant seams with `.removeSplitter()` when appropriate.
- **Fillet/Chamfer fragility:** apply fillets/chamfers *after* primary Booleans, and ensure the radius is strictly smaller than the shortest adjacent edge or face thickness.
- **`FeaturePython` persistence:** implement `execute(self, obj)` (sets `obj.Shape`), plus `dumps(self)` / `loads(self, state)` (newer FreeCAD >= 0.21) or `__getstate__`/`__setstate__` returning `None` (no unpickleable widgets on the proxy!) so `.FCStd` files reload cleanly. Bind `ViewProvider` only when `FreeCAD.GuiUp` is `True`.
- **High-quality STL export:** avoid raw `Mesh.export` on coarse defaults — use `MeshPart.meshFromShape(Shape=solid, LinearDeflection=0.05, AngularDeflection=0.3)` for smooth curved surfaces, or `Part.export([obj], "out.step")` for exact BRep STEP interchange.

## 3. Verify Headless Before UI Use

Test macros via `freecadcmd <script>.py` (or FreeCAD Python console), printing `obj.isValid()` (`obj.Shape.isValid()` / `check()`) and non-zero `Volume` / `BoundBox` assertions before saving artifacts.

## Quick Decision Checklist

- [ ] `FreeCADGui` calls guarded behind `FreeCAD.GuiUp` so script runs headlessly?
- [ ] `doc.recompute()` called before reading geometry metrics or exporting STEP/STL?
- [ ] Cutting tools overlap cleanly (no fragile zero-margin coplanar booleans) and `Shape.isValid()` passes?

## Deep references

- [references/geometry-sketcher-and-featurepython.md](references/geometry-sketcher-and-featurepython.md): Part primitives, Sketcher constraint indices, `MeshPart` deflection export, and `FeaturePython` boilerplate. Read when authoring BRep/Sketcher/`FeaturePython` scripts.
- [references/sources.md](references/sources.md): origin attribution (`freecad-scripts` concepts). Read when auditing provenance or reading limits.
- [references/trigger-evals.md](references/trigger-evals.md): should-trigger and near-miss eval queries. Read when tuning this skill's description.
