#!/usr/bin/env python3
"""Check one Master + Style + Negative prompt set for ownership errors, contradictions and target-model mistakes.

RUN, do not read. Standard library only. Exit code 1 if any FAIL is found.

Usage:
  python check_prompt_pair.py --target tag --master-file m.txt --style-file s.txt --negative-file n.txt
  python check_prompt_pair.py --target midjourney --master-file m.txt --style-file s.txt \
      --settings-file params.txt --negative-file no.txt     (no.txt holds the '--no ...' line)
  python check_prompt_pair.py --selftest

Targets: midjourney, flux, gemini, gpt, tag, unknown.
For flux/gemini the negative file is the positive-phrased constraint block; for gpt the 'Constraints:' sentence.
"""

import argparse
import re
import sys

FRANCHISE = [
    "saint seiya",
    "bleach",
    "fate/stay night",
    "fate stay night",
    "ufotable",
    "studio pierrot",
    "shingo araki",
]
MJ_FLAGGED = {"nsfw", "nudity", "nude", "naked", "gore", "blood", "topless", "clothing", "clothes"}
GLOW_WORDS = ["bloom", "glow", "halo", "luminous", "radiant", "halation"]
STYLE_FORBIDDEN = (
    r"\b(woman|man|girl|boy|knight|mage|swordsman|swordswoman|warrior|queen|assassin|sword|cape|cloak|armou?r|"
    r"cathedral|rooftop|city|forest|mountain|sunrise|sunset|moonlit|kneeling|standing|crouching|leaping|pose|"
    r"portrait|full body|close-up|low angle|high angle|red|blue|green|teal|cyan|amber|crimson|gold|golden|"
    r"silver|navy|purple|orange|yellow|pink|slate)\b|#[0-9a-f]{6}|--ar"
)
MASTER_STYLE_WORDS = (
    r"cel[- ]shad|lineart|line art|linework|chiaroscuro|compositing|star glint|key visual|bokeh|volumetric|"
    r"film frame|masterpiece|best quality|rendering direction"
)

# (regex in positive, regex of an exact negative tag, message)
CONFLICTS = [
    (
        r"bokeh|depth of field|blurry background|defocus",
        r"blurry|out of focus",
        "positive asks for background blur but negative forbids blur; use 'blurry subject'",
    ),
    (r"film grain|\bgrain", r"noisy|grainy", "positive asks for grain but negative forbids it"),
    (
        r"close-?up|tight crop|cropped",
        r"cropped|cut off|out of frame",
        "deliberate crop vs 'cropped/cut off/out of frame' in negative (apply the exception)",
    ),
    (
        r"\"[^\"]+\"|lettering|caption|speech bubble|title text",
        r"text|caption|subtitles|speech bubble",
        "text wanted in the image but negative forbids text (apply the exception)",
    ),
    (r"chibi|super.?deformed", r"chibi|super deformed", "chibi requested but negative forbids it"),
    (
        r"asymmetric",
        r"asymmetrical [a-z ]+",
        "asymmetric design requested but negative forbids asymmetry",
    ),
    (
        r"slender neck|long neck|elegant neck",
        r"long neck",
        "elegant neck requested but negative forbids 'long neck'",
    ),
    (
        r"white-hot|overexposed|blown",
        r"overexposed",
        "bright core requested but negative forbids overexposure",
    ),
    (
        r"cel shad|flat color|flat tone",
        r"flat colors?( without shading)?",
        "cel/flat style requested but negative forbids flat colors",
    ),
    (
        r"hard side light|harsh|hard light",
        r"harsh [a-z ]*lighting",
        "hard light requested but negative forbids harsh lighting",
    ),
]


def tags(s):
    s = re.sub(r"^\s*--no\s+", "", s.strip())
    return [t.strip().lower() for t in re.split(r",|\n", s) if t.strip()]


def clauses(s):
    return {c.strip().lower() for c in re.split(r"[,.;\n]", s) if len(c.split()) >= 2}


def check(target, master, style, negative, settings=""):
    out = []
    if target == "midjourney":
        positive = " ".join(x for x in (master, style) if x.strip())
        assembled = (positive + " " + settings).strip()
        if not re.search(r"--(niji|v|version)\s*\S+", settings.lower()):
            out.append(("WARN", "no --niji/--v parameter in settings"))
        if "--ar" not in settings.lower():
            out.append(("WARN", "no --ar aspect ratio in settings"))
        if re.search(r"--(sref|oref|cref)\s+\d{6,}", settings):
            out.append(
                ("WARN", "style code present: make sure the user supplied it (never invent codes)")
            )
    elif target == "tag":
        positive = ", ".join(x.strip().rstrip(",") for x in (style, master) if x.strip())
    else:
        positive = " ".join(x for x in (master, style) if x.strip())
    pos_l = positive.lower()
    neg_tags = tags(negative)

    # ownership
    if style.strip():
        bad = sorted({m.group(0) for m in re.finditer(STYLE_FORBIDDEN, style.lower())})
        if bad:
            out.append(
                (
                    "FAIL",
                    "content words in the Style prompt (belong in the Master): " + ", ".join(bad),
                )
            )
    leak = sorted({m.group(0) for m in re.finditer(MASTER_STYLE_WORDS, master.lower())})
    if leak and style.strip():
        out.append(("WARN", "style words in the Master (belong in the Style): " + ", ".join(leak)))
    names_in_master = [f for f in FRANCHISE if f in master.lower()]
    if names_in_master:
        out.append(
            (
                "FAIL",
                "reference names in the Master (belong in the Style): "
                + ", ".join(names_in_master),
            )
        )
    dup = sorted(clauses(master) & clauses(style))
    if dup:
        out.append(("WARN", "descriptor repeated in Master and Style: " + "; ".join(dup)))
    if not style.strip():
        out.append(("FAIL", "no Style prompt: the set must have Master, Style and Negative"))

    # target-specific
    if target == "midjourney":
        flagged = sorted({w for t in neg_tags for w in re.findall(r"[a-z]+", t) if w in MJ_FLAGGED})
        if flagged:
            out.append(("FAIL", "moderation-flagged words in --no: " + ", ".join(flagged)))
        if len(neg_tags) > 16:
            out.append(
                (
                    "WARN",
                    "--no list has %d items; keep the condensed list (about 14)" % len(neg_tags),
                )
            )
        if not negative.strip().lower().startswith("--no"):
            out.append(("WARN", "Negative for Midjourney should be a '--no ...' line"))
    if target in ("flux", "gemini"):
        if re.search(r"\b(no|not|avoid|without|never)\b", negative.lower()) or re.search(
            r"avoid:|negative prompt|--no\b", pos_l
        ):
            out.append(
                (
                    "FAIL",
                    "%s ignores negatives: the constraint block must be positive phrasing only"
                    % target,
                )
            )
    if target == "gpt" and "constraints:" not in negative.lower():
        out.append(("WARN", "GPT Image target without a 'Constraints:' sentence"))
    if target in ("midjourney", "tag"):
        hit = [f for f in FRANCHISE if f in pos_l]
        if hit:
            out.append(
                (
                    "FAIL",
                    "franchise names in a %s prompt (use name-free mode): %s"
                    % (target, ", ".join(hit)),
                )
            )
    if (
        target in ("flux", "gemini", "gpt", "unknown")
        and any(f in pos_l for f in FRANCHISE)
        and "original" not in style.lower()
    ):
        out.append(
            ("FAIL", "franchise names without the originality lock ('100% original') in the Style")
        )
    if target == "tag":
        if "solo" not in master.lower():
            out.append(("WARN", "no 'solo' tag in the Master; duplicates are more likely"))
        if not re.search(r"masterpiece|best quality|score_9", style.lower()):
            out.append(("WARN", "no quality prefix in the Style"))
        w = [float(x) for x in re.findall(r":\s*([0-9.]+)\)", positive)]
        if any(x > 1.5 for x in w):
            out.append(("FAIL", "emphasis weight above 1.5 distorts images"))
        both = sorted(set(tags(positive)) & set(neg_tags))
        if both:
            out.append(("FAIL", "tag in both positive and negative: " + ", ".join(both)))

    # conflicts and craft
    if target in ("midjourney", "tag", "unknown", "gpt"):
        for ppat, npat, msg in CONFLICTS:
            if re.search(ppat, pos_l) and any(re.fullmatch(npat, t) for t in neg_tags):
                out.append(("FAIL", msg))
    glow = {w for w in GLOW_WORDS if re.search(r"\b" + w, pos_l)}
    if len(glow) > 2:
        out.append(("WARN", "more than two glow words: " + ", ".join(sorted(glow))))
    if len(re.findall(r"star glint|star-shaped|starburst|four-point star", pos_l)) > 1:
        out.append(
            (
                "WARN",
                "star glint mentioned more than once; keep it on the single brightest specular",
            )
        )
    if re.search(r"wide-angle|24 ?mm", pos_l) and re.search(
        r"telephoto|compressed|flat background", pos_l
    ):
        out.append(("FAIL", "wide-angle and compressed/telephoto look in the same prompt"))
    if re.search(r"photorealistic|3d render|airbrush|soft shading", pos_l):
        out.append(
            (
                "FAIL",
                "off-paradigm word in Master or Style (photoreal, 3D render, airbrush, soft shading)",
            )
        )
    if not out:
        out.append(("OK", "no conflicts found"))
    return out


def selftest():
    r = check(
        "tag",
        "solo, 1boy, kneeling",
        "masterpiece, cel shading, depth of field, bokeh",
        "blurry, lowres",
    )
    assert any("blur" in m for _, m in r), r
    r = check("tag", "solo, 1boy, cel shading", "masterpiece, red cape", "lowres")
    assert any("content words" in m for _, m in r) and any("style words" in m for _, m in r), r
    r = check("flux", "A knight", "Rendering direction only, 100% original", "Avoid blur, no text")
    assert any("positive phrasing" in m for _, m in r), r
    r = check(
        "midjourney", "a knight, Bleach", "flat cel tones", "--no nudity, text", "--ar 2:3 --niji 7"
    )
    assert any("franchise" in m for _, m in r) and any("moderation" in m for _, m in r), r
    r = check(
        "tag",
        "solo, 1girl, kneeling, cathedral",
        "masterpiece, best quality, cel shading, sharp lineart",
        "lowres, blurry subject",
    )
    assert r == [("OK", "no conflicts found")], r
    print("selftest passed")


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def main():
    ap = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    ap.add_argument("--target", choices=["midjourney", "flux", "gemini", "gpt", "tag", "unknown"])
    ap.add_argument("--master-file")
    ap.add_argument("--style-file")
    ap.add_argument("--negative-file")
    ap.add_argument("--settings-file")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        selftest()
        return 0
    if not (a.target and a.master_file and a.style_file and a.negative_file):
        ap.error(
            "--target, --master-file, --style-file and --negative-file are required (or use --selftest)"
        )
    try:
        master, style, neg = read(a.master_file), read(a.style_file), read(a.negative_file)
        settings = read(a.settings_file) if a.settings_file else ""
    except OSError as e:
        print("cannot read input: %s" % e)
        return 2
    results = check(a.target, master, style, neg, settings)
    for sev, msg in results:
        print("%s: %s" % (sev, msg))
    return 1 if any(s == "FAIL" for s, _ in results) else 0


if __name__ == "__main__":
    sys.exit(main())
