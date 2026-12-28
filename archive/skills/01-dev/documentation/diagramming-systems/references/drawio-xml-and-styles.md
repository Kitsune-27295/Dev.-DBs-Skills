# Draw.io mxGraph XML & Semantic Styles

## Contents
- Minimal mxfile skeleton
- Semantic color palette
- Common style strings

## Minimal mxfile skeleton

```xml
<mxfile host="app.diagrams.net">
  <diagram id="diagram-1" name="Architecture">
    <mxGraphModel dx="1422" dy="762" grid="1" gridSize="10" guides="1" tooltips="1" connect="1" arrows="1" page="1" pageScale="1" pageWidth="1169" pageHeight="827">
      <root>
        <mxCell id="0" />
        <mxCell id="1" parent="0" />
      </root>
    </mxGraphModel>
  </diagram>
</mxfile>
```

## Semantic color palette

| Role | `fillColor` | `strokeColor` |
|---|---|---|
| Primary / Core service | `#dae8fc` | `#6c8ebf` |
| Success / Start / Input | `#d5e8d4` | `#82b366` |
| Warning / Decision / Queue | `#fff2cc` | `#d6b656` |
| Error / Critical / Data store | `#f8cecc` | `#b85450` |
| Neutral / Helper | `#f5f5f5` | `#666666` |
| External / Third-party | `#e1d5e7` | `#9673a6` |

## Common style strings

- Rounded process: `rounded=1;whiteSpace=wrap;html=1;fillColor=#dae8fc;strokeColor=#6c8ebf;`
- Decision diamond: `rhombus;whiteSpace=wrap;html=1;fillColor=#fff2cc;strokeColor=#d6b656;`
- Terminal ellipse: `ellipse;whiteSpace=wrap;html=1;fillColor=#d5e8d4;strokeColor=#82b366;`
- Database cylinder: `shape=cylinder3;whiteSpace=wrap;html=1;boundedLbl=1;size=15;fillColor=#f8cecc;strokeColor=#b85450;`
- Tier swimlane: `swimlane;startSize=30;fillColor=#dae8fc;strokeColor=#6c8ebf;fontStyle=1;`
- UML class: `swimlane;fontStyle=1;align=center;startSize=30;fillColor=#dae8fc;strokeColor=#6c8ebf;`
- ER table container: `shape=table;startSize=30;container=1;collapsible=1;childLayout=tableLayout;`
- Orthogonal connector: `edgeStyle=orthogonalEdgeStyle;rounded=0;orthogonalLoop=1;jettySize=auto;html=1;`
- ER crow's foot edge: `edgeStyle=entityRelationEdgeStyle;html=1;endArrow=ERmany;startArrow=ERone;`

Gotcha: child cells inside a swimlane or container use coordinates relative to the parent container's top-left corner, not global canvas coordinates.
