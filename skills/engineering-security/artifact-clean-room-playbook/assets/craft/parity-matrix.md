# Parity matrix with widths and opened states

Extends the plain matrix with a width and state grid. Measure the reference once, keep the numbers in a JSON file, measure the rebuild with the same instrument, then run `python -I scripts/craft_parity_matrix.py --reference REF.json --rebuild REBUILD.json --require-widths 390,768,1440 --require-states menu-open,dialog`.

## Grid to fill

Widths: one phone width below 768 (390 is a common choice), one tablet (768), one desktop (1280 or 1440; write which). Per width measure the start page, then each linked page you chose (a bounded list: say how many existed and how many you took), then each menu, dialog or tab of the start page opened one at a time. Record the same measures at phone and desktop widths.

| Width | State | Check ids | Measured with | Result | Note |
|---|---|---|---|---|---|
| 390 | default | EXAMPLE h1-height, text-count | headless browser, fixed locale and clock | pass | - |
| 390 | menu-open | EXAMPLE nav-items | same | unknown | not captured: needs a click script |
| 1440 | default | EXAMPLE h1-height | same | fail | builder asked to fix |

Layout similarity percentages are advisory. A table of numbers per check decides; a percentage never turns a check green.

## Reference file shape

```
{"checks": [
  {"id": "w390-h1-height", "dimension": "layout", "width": 390, "state": "default", "value": 64, "unit": "px", "tolerance": 2, "ref": "F12"},
  {"id": "w390-nav-items", "dimension": "layout", "width": 390, "state": "menu-open", "value": 5}
]}
```

The rebuild file holds the same ids (or a plain id-to-value map). Write `null` for what you could not measure. Keep the JSON report of each round and pass the last one with `--previous` and `--round` to get fixed, regressions and the stop reason. Examples: `parity-reference.example.json`, `parity-rebuild.example.json`.
