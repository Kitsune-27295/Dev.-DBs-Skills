# FreeCAD scripting

The snippets and the sketch, FeaturePython and STEP calls ran headless on FreeCAD 1.0.0. Check the installed version
and current docs.

## Contents
- Headless discipline
- Solids and booleans
- Sketcher
- FeaturePython
- Export and verification

## Headless discipline
- Run with `freecadcmd script.py`. Guard every `FreeCADGui`, PySide or ViewProvider use with `if FreeCAD.GuiUp:`.
- `doc = FreeCAD.ActiveDocument or FreeCAD.newDocument("Model")`. Headless there is usually no active document.
- Lengths are millimetres; `FreeCAD.Rotation(axis, angle)` takes degrees. A `Placement` rotates, then translates.

## Solids and booleans
- `Part.makeBox`, `Part.makeCylinder(radius, height, base_point)`, then `cut`, `fuse`, `common`.
- Coplanar faces make booleans brittle: let a cutting tool pass through by a small margin. `removeSplitter()` merges leftover seams.
- Apply fillets and chamfers after the booleans, with a radius smaller than the adjacent edges and wall thickness. Edge indices can change after a model edit, so select edges by geometry, not by number.

```python
base = Part.makeBox(40, 20, 10)
hole = Part.makeCylinder(4, 12, FreeCAD.Vector(20, 10, -1))   # overshoots both faces
solid = base.cut(hole).removeSplitter()
feat = doc.addObject("Part::Feature", "Bracket")
feat.Shape = solid
doc.recompute()
assert feat.Shape.isValid() and feat.Shape.Volume > 0
```

## Sketcher
- `addGeometry` returns a zero-based index used by constraints.
- Point positions in constraints: 1 start, 2 end, 3 centre.
- Example: `Sketcher.Constraint("DistanceX", i, 1, i, 2, 20.0)`.
- Recompute, then check the sketch is not over-constrained before building on it.

## FeaturePython
- In `__init__`: `obj.Proxy = self`, then `obj.addProperty("App::PropertyLength", "Width", "Dimensions", "tooltip").Width = 50`.
- `execute(self, obj)` computes and assigns `obj.Shape`; no document edits or GUI calls inside it.
- The proxy is serialized into the file: keep no widgets or handles on it. Implement `dumps`/`loads` (newer releases) or `__getstate__`/`__setstate__` (older), returning simple data or `None`.
- Attach the ViewProvider only when `GuiUp`.
- A saved document needs the class importable at the same module path to reload: put it in a module, not in a pasted macro.

## Export and verification
- Exact interchange: `Part.export([obj], "out.step")`.
- Printing: tessellate explicitly instead of default mesh export:

```python
import MeshPart
mesh = MeshPart.meshFromShape(Shape=feat.Shape, LinearDeflection=0.05, AngularDeflection=0.3)
mesh.write("out.stl")
```

- STL has no unit field: state millimetres to whoever consumes it.
- Before delivering: `Shape.isValid()`, expected `BoundBox` and `Volume`, solid count, and reopen the exported file.
