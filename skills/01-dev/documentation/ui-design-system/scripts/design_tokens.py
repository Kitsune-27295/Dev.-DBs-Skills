#!/usr/bin/env python3
"""Deterministic design token generator and W3C WCAG 2.1 contrast checker.

Run:
  python scripts/design_tokens.py "#0066CC" [--style modern|classic|playful] [--format json|css|scss|summary]
  python scripts/design_tokens.py --contrast "#1F2937" "#FFFFFF"
  python scripts/design_tokens.py --selftest
Standard library only.
"""

from __future__ import annotations

import colorsys
import json
import re
import sys
from typing import Any

HEX_RE = re.compile(r"^#?([0-9a-fA-F]{6})$")

PRESETS: dict[str, dict[str, str]] = {
    "modern": {
        "fontSans": "Inter, system-ui, -apple-system, sans-serif",
        "fontMono": "'Fira Code', ui-monospace, monospace",
        "radiusDefault": "8px",
        "radiusLg": "12px",
    },
    "classic": {
        "fontSans": "Georgia, 'Times New Roman', serif",
        "fontMono": "'Courier New', monospace",
        "radiusDefault": "4px",
        "radiusLg": "6px",
    },
    "playful": {
        "fontSans": "Poppins, 'Nunito', sans-serif",
        "fontMono": "'Source Code Pro', monospace",
        "radiusDefault": "16px",
        "radiusLg": "24px",
    },
}

LIGHT_TINT_FRACTIONS: tuple[tuple[str, float, float], ...] = (
    ("50", 0.93, 0.25),
    ("100", 0.85, 0.35),
    ("200", 0.70, 0.50),
    ("300", 0.50, 0.65),
    ("400", 0.28, 0.82),
)

DARK_SHADE_FRACTIONS: tuple[tuple[str, float, float], ...] = (
    ("600", 0.18, 1.02),
    ("700", 0.36, 1.04),
    ("800", 0.56, 1.00),
    ("900", 0.76, 0.95),
)


def parse_hex(raw: str) -> tuple[int, int, int]:
    m = HEX_RE.match(raw.strip())
    if not m:
        raise ValueError(f"Expected 6-digit hex color like #0066CC, got {raw!r}")
    hx = m.group(1)
    return int(hx[0:2], 16), int(hx[2:4], 16), int(hx[4:6], 16)


def fmt_hex(r: float, g: float, b: float) -> str:
    clamp = lambda v: max(0, min(255, round(v * 255)))
    return f"#{clamp(r):02x}{clamp(g):02x}{clamp(b):02x}"


def relative_luminance(rgb: tuple[int, int, int]) -> float:
    def lin(c: int) -> float:
        s = c / 255.0
        return s / 12.92 if s <= 0.04045 else ((s + 0.055) / 1.055) ** 2.4

    r, g, b = (lin(ch) for ch in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast_ratio(fg_hex: str, bg_hex: str) -> float:
    l1 = relative_luminance(parse_hex(fg_hex))
    l2 = relative_luminance(parse_hex(bg_hex))
    hi, lo = max(l1, l2), min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


def wcag_report(fg_hex: str, bg_hex: str) -> dict[str, Any]:
    ratio = round(contrast_ratio(fg_hex, bg_hex), 2)
    return {
        "foreground": "#" + HEX_RE.match(fg_hex.strip()).group(1).lower(),  # type: ignore[union-attr]
        "background": "#" + HEX_RE.match(bg_hex.strip()).group(1).lower(),  # type: ignore[union-attr]
        "ratio": ratio,
        "aa_normal": ratio >= 4.5,
        "aa_large": ratio >= 3.0,
        "aaa_normal": ratio >= 7.0,
        "aaa_large": ratio >= 4.5,
    }


def _color_scale(base_hex: str) -> dict[str, str]:
    r, g, b = (c / 255.0 for c in parse_hex(base_hex))
    h, l_orig, s_orig = colorsys.rgb_to_hls(r, g, b)
    scale: dict[str, str] = {}
    top_l = max(l_orig, 0.97)
    floor_l = min(l_orig, 0.06)
    for step, frac, sat_mul in LIGHT_TINT_FRACTIONS:
        target_l = l_orig + frac * (top_l - l_orig)
        s_new = max(0.0, min(1.0, s_orig * sat_mul))
        scale[step] = fmt_hex(*colorsys.hls_to_rgb(h, target_l, s_new))
    scale["500"] = fmt_hex(r, g, b)
    for step, frac, sat_mul in DARK_SHADE_FRACTIONS:
        target_l = l_orig - frac * (l_orig - floor_l)
        s_new = max(0.0, min(1.0, s_orig * sat_mul))
        scale[step] = fmt_hex(*colorsys.hls_to_rgb(h, target_l, s_new))
    return scale


def _neutral_scale(base_hex: str) -> dict[str, str]:
    r, g, b = (c / 255.0 for c in parse_hex(base_hex))
    h, _, _ = colorsys.rgb_to_hls(r, g, b)
    levels = {
        "50": 0.98, "100": 0.95, "200": 0.89, "300": 0.80, "400": 0.62,
        "500": 0.45, "600": 0.34, "700": 0.25, "800": 0.17, "900": 0.10,
    }
    return {k: fmt_hex(*colorsys.hls_to_rgb(h, lv, 0.06)) for k, lv in levels.items()}


def generate_tokens(brand_hex: str, style: str = "modern") -> dict[str, Any]:
    if style not in PRESETS:
        raise ValueError(f"Unknown style {style!r}; expected one of {', '.join(PRESETS)}")
    r, g, b = (c / 255.0 for c in parse_hex(brand_hex))
    h, l_val, s_val = colorsys.rgb_to_hls(r, g, b)
    sec_hex = fmt_hex(*colorsys.hls_to_rgb((h + 0.5) % 1.0, l_val, s_val))
    preset = PRESETS[style]
    return {
        "meta": {"brand": fmt_hex(r, g, b), "style": style},
        "colors": {
            "primary": _color_scale(brand_hex),
            "secondary": _color_scale(sec_hex),
            "neutral": _neutral_scale(brand_hex),
            "semantic": {
                "success": "#15803d",
                "warning": "#b45309",
                "error": "#b91c1c",
                "info": "#0369a1",
            },
        },
        "typography": {
            "fontFamily": {"sans": preset["fontSans"], "mono": preset["fontMono"]},
            "fontSize": {
                "xs": "10px", "sm": "13px", "base": "16px", "lg": "20px",
                "xl": "25px", "2xl": "31px", "3xl": "39px", "4xl": "49px", "5xl": "61px",
            },
            "fluid": {
                "h1": "clamp(2rem, 1rem + 3.6vw, 4rem)",
                "h2": "clamp(1.75rem, 1rem + 2.3vw, 3rem)",
                "h3": "clamp(1.5rem, 1rem + 1.4vw, 2.25rem)",
                "body": "clamp(1rem, 0.95rem + 0.2vw, 1.125rem)",
            },
        },
        "spacing": {
            "0": "0px", "1": "4px", "2": "8px", "3": "12px",
            "4": "16px", "6": "24px", "8": "32px", "12": "48px", "16": "64px",
        },
        "borders": {"radiusDefault": preset["radiusDefault"], "radiusLg": preset["radiusLg"]},
        "breakpoints": {"xs": "0px", "sm": "480px", "md": "640px", "lg": "768px", "xl": "1024px", "2xl": "1280px"},
    }


def _flatten(obj: dict[str, Any], prefix: list[str] | None = None) -> list[tuple[str, str]]:
    prefix = prefix or []
    out: list[tuple[str, str]] = []
    for k, v in obj.items():
        if isinstance(v, dict):
            out.extend(_flatten(v, [*prefix, k]))
        else:
            out.append(("-".join([*prefix, k]), str(v)))
    return out


def format_output(tokens: dict[str, Any], fmt: str) -> str:
    if fmt == "json":
        return json.dumps(tokens, indent=2)
    flat = _flatten({k: v for k, v in tokens.items() if k != "meta"})
    if fmt == "css":
        lines = [":root {"] + [f"  --{k}: {v};" for k, v in flat] + ["}"]
        return "\n".join(lines)
    if fmt == "scss":
        return "\n".join(f"${k}: {v};" for k, v in flat)
    if fmt == "summary":
        p500 = tokens["colors"]["primary"]["500"]
        p700 = tokens["colors"]["primary"]["700"]
        aa = wcag_report("#ffffff", p700)
        return (
            f"Brand {tokens['meta']['brand']} ({tokens['meta']['style']}): "
            f"primary-500={p500}, primary-700={p700}, white-on-700 contrast={aa['ratio']}:1 (AA={aa['aa_normal']})"
        )
    raise ValueError(f"Unknown format {fmt!r}; expected json, css, scss, or summary")


def selftest() -> int:
    black_white = wcag_report("#000000", "#FFFFFF")
    assert black_white["ratio"] == 21.0 and black_white["aaa_normal"] is True
    low = wcag_report("#9CA3AF", "#FFFFFF")
    assert low["aa_normal"] is False
    ordered_stops = ("50", "100", "200", "300", "400", "500", "600", "700", "800", "900")
    for sample_hex in ("#0066CC", "#FACC15", "#1E3A8A"):
        ramp = _color_scale(sample_hex)
        lums = [relative_luminance(parse_hex(ramp[k])) for k in ordered_stops]
        assert all(lums[i] >= lums[i + 1] for i in range(len(lums) - 1)), f"Non-monotonic luminance for {sample_hex}: {lums}"
    tokens = generate_tokens("#0066CC", style="modern")
    assert tokens["colors"]["primary"]["500"] == "#0066cc"
    assert wcag_report("#FFFFFF", tokens["colors"]["primary"]["700"])["aa_normal"] is True
    css = format_output(tokens, "css")
    assert ":root {" in css and "--colors-primary-500: #0066cc;" in css
    print("design_tokens --selftest: OK")
    return 0


def main(argv: list[str]) -> int:
    if argv == ["--selftest"]:
        return selftest()
    if len(argv) == 3 and argv[0] == "--contrast":
        try:
            print(json.dumps(wcag_report(argv[1], argv[2]), indent=2))
            return 0
        except ValueError as exc:
            print(f"Error: {exc}", file=sys.stderr)
            return 2
    if not argv or argv[0].startswith("--"):
        print("Usage: python scripts/design_tokens.py <#RRGGBB> [--style modern|classic|playful] [--format json|css|scss|summary] | --contrast <#fg> <#bg> | --selftest", file=sys.stderr)
        return 2
    brand = argv[0]
    style = "modern"
    fmt = "json"
    i = 1
    while i < len(argv):
        if argv[i] == "--style" and i + 1 < len(argv):
            style = argv[i + 1]
            i += 2
        elif argv[i] == "--format" and i + 1 < len(argv):
            fmt = argv[i + 1]
            i += 2
        else:
            print(f"Unknown or incomplete option: {argv[i]}", file=sys.stderr)
            return 2
    try:
        print(format_output(generate_tokens(brand, style), fmt))
        return 0
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
