# Icons and imagesets

Checked 2026-12-28. Licences change: read the current text.

## Which asset

| Need | Use |
|---|---|
| in-app glyph | `Image(systemName:)` directly; no export |
| custom glyph that scales with text | a custom symbol made in the SF Symbols app |
| third-party or own vector | SVG in an imageset (no 1x/2x/3x PNGs needed) |
| app icon | Icon Composer `.icon` (Xcode 26+) or `AppIcon.appiconset` with a 1024 px image; not a plain imageset |

## Licences

- SF Symbols: Apple's terms forbid symbols, or confusingly similar images, in app icons, logos and trademarks, and some symbols are restricted to the Apple feature they depict (shown in the SF Symbols app).
- Iconify is an aggregator: each set has its own licence. MIT, Apache and ISC sets differ from CC BY (attribution) and copyleft or non-commercial sets. Read the set's page before download and record set, icon, licence and attribution.
- Brand logos are trademarks whatever the file licence says.

Fetching from a public API sends the search words to it; do not put private product names in queries.

## SVG imageset

Python 3. The SVG needs a concrete size (Iconify: add `?height=24`). `template` lets `.foregroundStyle` tint it; drop that line for multicolor art.

```python
import json, pathlib, shutil, sys

def imageset(svg: str, catalog: str, name: str) -> pathlib.Path:
    out = pathlib.Path(catalog, f"{name}.imageset")
    out.mkdir(parents=True, exist_ok=False)   # never overwrite an asset
    shutil.copyfile(svg, out / f"{name}.svg")
    contents = {
        "images": [{"filename": f"{name}.svg", "idiom": "universal"}],
        "info": {"author": "xcode", "version": 1},
        "properties": {
            "preserves-vector-representation": True,
            "template-rendering-intent": "template",
        },
    }
    (out / "Contents.json").write_text(json.dumps(contents, indent=2), encoding="utf-8")
    return out

if __name__ == "__main__":
    print(imageset(*sys.argv[1:4]))
```

## Check

Match the neighbors' size, weight and padding. Open the catalog or build (`actool` runs as part of the build) and look at the asset in light and dark. Xcode's SVG support is a subset: filters, text and some masks may render wrongly, so convert text to paths.
