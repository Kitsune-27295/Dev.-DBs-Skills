# Evidence, checks and stall signals

Contents: capture by target, website score, programs and games, stall signals.

## Capture by target

| Target | Clean room | Deep adds |
|---|---|---|
| Website | full-page screenshots at 3 widths (for example 1440, 768, 390 px) in a clean profile, two captures to find noise; menus and pop-ups opened one by one; a few linked pages; colors and fonts | page scripts and source maps, request and console log, HAR with bodies (holds secrets: keep private) |
| Desktop app | window screenshot after it settles; UI tree | decompilation, packaged resources |
| Console program | outputs and exit codes for fixed inputs (no args, `--help`, `--version`, samples), twice to find unstable values | as above |
| Game | screenshots and recordings | files, values with their source address |

Running the original uses the real user profile unless isolated; use a throwaway account or VM for untrusted programs.

## Website score

Compare per width, on the common area, with the noise mask, then average widths and pages. Combine a layout measure (colors of tiles) with a structural one (SSIM of brightness). A compact pixel check, a proxy and not a substitute for looking:

```python
from PIL import Image, ImageChops

def differing_share(original, build, tolerance=24):
    a, b = Image.open(original).convert("RGB"), Image.open(build).convert("RGB")
    w, h = min(a.width, b.width), min(a.height, b.height)
    diff = ImageChops.difference(a.crop((0, 0, w, h)), b.crop((0, 0, w, h)))
    r, g, bl = diff.split()
    worst = ImageChops.lighter(ImageChops.lighter(r, g), bl)
    over = worst.point(lambda v: 255 if v > tolerance else 0).histogram()[255]
    return over / (w * h), (a.size, b.size)    # report the size difference too
```

Claims that must hold, scored apart from similarity: no sideways scroll where the original has none; no new console errors; every requested file loads; the original's landmarks exist; declared language if asked. Text, spacing and structure differences feed the refine prompt.

## Programs and games

- A windowed build saves a screenshot through a flag and exits; a blank image (near-zero variance) fails.
- Console parity per input: same exit or "still running", and most words equal with stable numbers in order.
- A game self-test should show movement, an action and the HUD; a passing one does not show fidelity.
- Record values with a source, or mark them estimated.

## Stall signals

| Signal | Move |
|---|---|
| Same score and note twice | the builder ignores the numbers, or no oracle exists: rewrite with numbers, or accept and state the limit |
| Does not build repeatedly | read the failing note; fix the toolchain or license first |
| "Built" but the folder is empty | ask it to create files and show command output |
| Fewer checks than expected | an earlier failure stopped the rest: they never ran |
