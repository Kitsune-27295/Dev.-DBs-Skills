"""GRAPH_REPORT.md: short, factual, top-of-everything (never a dump)."""
from __future__ import annotations

from datetime import datetime, timezone


def render(root_name: str, stats: dict, summary: dict) -> str:
    t = summary["tiers"]
    out = [f"# kmap report: {root_name}", "",
           f"Built {datetime.now(timezone.utc):%Y-%m-%d %H:%M}Z. {stats['files']} files "
           f"({stats['code']} code, {stats['docs']} docs), {stats['nodes']} nodes, {stats['edges']} edges "
           f"(extracted {t.get('extracted', 0)}, inferred {t.get('inferred', 0)}, ambiguous {t.get('ambiguous', 0)}).", ""]
    ex = ", ".join(f"{k} {v}" for k, v in sorted(stats["excluded"].items())) or "none"
    out.append(f"Left out: {ex}. Sensitive files skipped: {stats['sensitive']}. Need semantic extraction (pdf, images): {stats['needs_semantic']}.")
    out += ["", "## Communities (files grouped by how much they reference each other)"]
    for c in summary["communities"][:8]:
        out.append(f"- C{c['id']} {c['label']}: {c['size']} files; hubs {', '.join(c['top'])}")
    if not summary["communities"]:
        out.append("- none (no cross-file links found)")
    out += ["", "## Central nodes (most distinct neighbours)"]
    out += [f"- {nid} ({kind}, {deg})" for nid, kind, deg in summary["gods"][:10]] or ["- none"]
    if summary["externals"]:
        out += ["", "## Most imported external packages", "- " + ", ".join(f"{n} ({c})" for n, c in summary["externals"])]
    if summary["bridges"]:
        out += ["", "## Bridges (touch 2+ other communities)"] + [f"- {f} ({n})" for f, n in summary["bridges"]]
    if summary["cycles"]:
        out += ["", "## Import cycles"] + [f"- {' -> '.join(c)}" for c in summary["cycles"][:5]]
    if summary["surprising"]:
        out += ["", "## Cross-community links worth a look"] + [f"- {s} --{r}--> {d} [{tier}]" for s, r, d, tier in summary["surprising"]]
    out += ["", "## Gaps",
            f"- unresolved links/includes: {stats['unresolved']}; ambiguous edges: {t.get('ambiguous', 0)}; "
            f"files with no links: {summary['orphan_count']}; parse errors: {stats['parse_errors']}; stale semantic files: {stats['stale_semantic']}"]
    if summary["gods"]:
        top = summary["gods"][0][0]
        out += ["", "## Try next", f'- `kmap explain "{top}"`', f'- `kmap impact "{top}"`', "- `kmap health`"]
    return "\n".join(out) + "\n"
