# FreeCAD Geometry, Sketcher, and FeaturePython Patterns

## Contents
- Document, Placement, and Part Booleans
- Constrained Sketcher geometry
- Parametric FeaturePython template

## Document, Placement, and Part Booleans

```python
import FreeCAD
import Part

doc = FreeCAD.ActiveDocument or FreeCAD.newDocument("PartModel")
base = Part.makeBox(40.0, 20.0, 10.0)
hole = Part.makeCylinder(4.0, 12.0, FreeCAD.Vector(20.0, 10.0, -1.0))
solid = base.cut(hole).removeSplitter()

feat = doc.addObject("Part::Feature", "BracketBase")
feat.Shape = solid
doc.recompute()
assert feat.Shape.isValid()
```

Placements apply rotation first, then translation: `FreeCAD.Placement(Vector(x, y, z), Rotation(Vector(0, 0, 1), deg))`.

## Constrained Sketcher geometry

Sketcher indices match insertion order (`addGeometry` returns 0-based `idx`). Point indices inside constraints are: `1` = start point, `2` = end point, `3` = center (for circles/arcs):

```python
import Sketcher

sketch = doc.addObject("Sketcher::SketchObject", "Profile")
i0 = sketch.addGeometry(Part.LineSegment(FreeCAD.Vector(0, 0, 0), FreeCAD.Vector(20, 0, 0)))
sketch.addConstraint(Sketcher.Constraint("Horizontal", i0))
sketch.addConstraint(Sketcher.Constraint("DistanceX", i0, 1, i0, 2, 20.0))
doc.recompute()
```

## Parametric FeaturePython template

```python
class ParametricPlate:
    def __init__(self, obj):
        obj.Proxy = self
        obj.addProperty("App::PropertyLength", "Width", "Dimensions", "Plate width").Width = 50.0
        obj.addProperty("App::PropertyLength", "Height", "Dimensions", "Plate height").Height = 30.0
        obj.addProperty("App::PropertyLength", "Thickness", "Dimensions", "Plate thickness").Thickness = 5.0

    def execute(self, obj):
        obj.Shape = Part.makeBox(float(obj.Width), float(obj.Height), float(obj.Thickness))

    def dumps(self):
        return None

    def loads(self, state):
        return None
```
