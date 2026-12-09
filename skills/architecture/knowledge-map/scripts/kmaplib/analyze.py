"""Communities, central nodes, bridges, import cycles. Deterministic, standard library only."""
from __future__ import annotations

from collections import Counter, defaultdict
from dataclasses import dataclass

STRUCTURAL = {"defines", "contains"}
SKIP_GOD = {"external", "heading"}


@dataclass
class Analysis:
    community: dict[str, int]
    degree: dict[str, int]
    summary: dict


def _sccs(nodes: list[str], adj: dict[str, set[str]]) -> list[list[str]]:
    """Iterative Tarjan (no recursion limit)."""
    index: dict[str, int] = {}
    low: dict[str, int] = {}
    on: set[str] = set()
    stack: list[str] = []
    out: list[list[str]] = []
    counter = 0
    for root in nodes:
        if root in index:
            continue
        work = [(root, iter(sorted(adj.get(root, ()))))]
        index[root] = low[root] = counter
        counter += 1
        stack.append(root)
        on.add(root)
        while work:
            v, it = work[-1]
            advanced = False
            for w in it:
                if w not in index:
                    index[w] = low[w] = counter
                    counter += 1
                    stack.append(w)
                    on.add(w)
                    work.append((w, iter(sorted(adj.get(w, ())))))
                    advanced = True
                    break
                if w in on:
                    low[v] = min(low[v], index[w])
            if advanced:
                continue
            work.pop()
            if work:
                low[work[-1][0]] = min(low[work[-1][0]], low[v])
            if low[v] == index[v]:
                comp = []
                while True:
                    w = stack.pop()
                    on.discard(w)
                    comp.append(w)
                    if w == v:
                        break
                out.append(sorted(comp))
    return out


def analyze(nodes: list[tuple], edges: list[tuple]) -> Analysis:
    nmap = {n[0]: n for n in nodes}

    def fl(nid: str) -> str | None:
        n = nmap.get(nid)
        return None if n is None or n[1] == "external" else n[3]

    sem = [e for e in edges if e[1] not in STRUCTURAL]
    neigh: dict[str, set[str]] = defaultdict(set)
    for s, _, t, *_ in sem:
        neigh[s].add(t)
        neigh[t].add(s)
    degree = {nid: len(v) for nid, v in neigh.items()}

    w: dict[str, dict[str, float]] = defaultdict(lambda: defaultdict(float))
    for e in sem:
        a, b = fl(e[0]), fl(e[2])
        if a and b and a != b:
            w[a][b] += e[4]
            w[b][a] += e[4]
    files = sorted(w)
    labels = {f: i for i, f in enumerate(files)}
    for _ in range(25):
        changed = False
        for f in files:
            score: dict[int, float] = defaultdict(float)
            for nb, wt in w[f].items():
                score[labels[nb]] += wt
            best = min(score.items(), key=lambda kv: (-kv[1], kv[0]))[0]
            if best != labels[f]:
                labels[f] = best
                changed = True
        if not changed:
            break
    groups: dict[int, list[str]] = defaultdict(list)
    for f, lab in labels.items():
        groups[lab].append(f)
    ordered = sorted(groups.values(), key=lambda m: (-len(m), m[0]))
    fcomm = {f: cid for cid, members in enumerate(ordered) for f in members}

    community = {}
    for nid, n in nmap.items():
        f = fl(nid)
        community[nid] = fcomm.get(f, -1) if f else -1

    def comm_label(members: list[str]) -> str:
        dirs = Counter("/".join(m.split("/")[:-1][:2]) or "." for m in members)
        hub = max(members, key=lambda m: (degree.get(m, 0), m))
        return f"{dirs.most_common(1)[0][0]} · {hub.rsplit('/', 1)[-1]}"

    communities = [{"id": cid, "size": len(m), "label": comm_label(m),
                    "top": sorted(m, key=lambda x: (-degree.get(x, 0), x))[:3]} for cid, m in enumerate(ordered)]

    gods = sorted(((nid, nmap[nid][1], d) for nid, d in degree.items() if nid in nmap and nmap[nid][1] not in SKIP_GOD),
                  key=lambda x: (-x[2], x[0]))[:10]
    ext_use: Counter = Counter()
    for e in sem:
        if e[1] == "imports" and e[2].startswith("ext::"):
            ext_use[e[2][5:]] += 1

    bridge: dict[str, set[int]] = defaultdict(set)
    for f in files:
        for nb in w[f]:
            if fcomm[nb] != fcomm[f]:
                bridge[f].add(fcomm[nb])
    bridges = sorted(((f, len(c)) for f, c in bridge.items() if len(c) >= 2), key=lambda x: (-x[1], x[0]))[:5]

    cross = [(e, 1.0 / max(1, degree.get(e[0], 1) * degree.get(e[2], 1))) for e in sem
             if (fl(e[0]) and fl(e[2]) and fcomm.get(fl(e[0]), -1) != fcomm.get(fl(e[2]), -2))]
    surprising = [[e[0], e[1], e[2], e[3]] for e, _ in sorted(cross, key=lambda x: (-x[1], x[0][0], x[0][2]))[:5]]

    iadj: dict[str, set[str]] = defaultdict(set)
    for e in sem:
        a, b = fl(e[0]), fl(e[2])
        if e[1] == "imports" and a and b and a != b:
            iadj[a].add(b)
    cycles = sorted(c for c in _sccs(sorted(set(iadj) | {x for v in iadj.values() for x in v}), iadj) if len(c) > 1)

    file_ids = [n[0] for n in nodes if n[1] in ("file", "doc")]
    touched = {fl(x) for x in neigh}
    orphans = sorted(f for f in file_ids if f not in touched)
    tiers = Counter(e[3] for e in edges)
    summary = {"communities": communities, "gods": [list(g) for g in gods], "externals": ext_use.most_common(5),
               "bridges": [list(b) for b in bridges], "surprising": surprising, "cycles": cycles,
               "orphans": orphans[:50], "orphan_count": len(orphans), "tiers": dict(tiers)}
    return Analysis(community, degree, summary)
