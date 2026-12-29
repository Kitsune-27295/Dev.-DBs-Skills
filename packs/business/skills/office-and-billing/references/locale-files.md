# Locale files (JSON)

1. Fix project, source locale, target locales and files; resolve symlinks and stay inside them.
2. Worklist: missing keys, plus keys whose source changed. Without a stored source hash or history you cannot know which translations are stale: say so.
3. Find each key's use in code before translating: button, heading, error, aria label, sentence fragment, length limit, meaning of each variable.
4. Follow the glossary and do-not-translate list. Keep placeholders and markup byte for byte; reorder them as grammar needs.
5. Plurals: categories differ by language. List them with `new Intl.PluralRules("ar").resolvedOptions().pluralCategories` and supply each form your library expects. Suffixes attached to variables (Turkish) and concatenated fragments usually need the source string restructured.
6. Edit with the project's serializer or targeted edits. Do not build JSON through shell `echo` or heredocs, and do not rebuild a file from a flat key list: arrays, numbers and dotted literal keys get lost.
7. Parse and check placeholders, then review the diff against the worklist:

```python
import json, re, sys
PH = re.compile(r"\{\{.*?\}\}|\{[^{}]*\}|%(?:\d+\$)?[sd@]|</?\w+[^>]*>")
def leaves(o, p=()):
    if isinstance(o, dict):
        for k, v in o.items(): yield from leaves(v, p + (k,))
    elif isinstance(o, list):
        for i, v in enumerate(o): yield from leaves(v, p + (i,))
    else: yield p, o
src, dst = (dict(leaves(json.load(open(f, encoding="utf-8")))) for f in sys.argv[1:3])
bad = [(k, "missing") for k in src if k not in dst]
bad += [(k, "placeholders") for k, v in src.items() if k in dst and isinstance(v, str)
        and sorted(PH.findall(v)) != sorted(PH.findall(str(dst[k])))]
for k, why in bad: print(".".join(map(str, k)), why)
sys.exit(1 if bad else 0)
```
Run as `python check.py en.json pt.json`. It does not parse ICU plural syntax or judge quality or layout. Flag legal, marketing and culture-sensitive strings for a native reviewer.
