#!/usr/bin/env python3
"""Statistics for AI evals, standard library only. Run it, do not read it.

    python eval_stats.py kappa --csv labels.csv --a reviewer1 --b reviewer2
    python eval_stats.py mcnemar --csv runs.csv --before v1 --after v2 [--fail FAIL]
    python eval_stats.py judge --csv test.csv --human human --judge judge [--pos PASS] [--neg FAIL]
    python eval_stats.py corrected --cal-csv test.csv --eval-csv prod.csv --human human --judge judge [--pos PASS] [--neg FAIL] [--boot 2000]
    python eval_stats.py retrieval --csv retrieval.csv [--k 5] [--dedup-section]   # columns: retrieved,relevant (;-separated)
    python eval_stats.py swap --csv pairs.csv --ab pick_ab --ba pick_ba
    python eval_stats.py failures --csv runs.csv --cols c1,c2 [--fail FAIL]
    python eval_stats.py rate --fails 8 --n 25
    python eval_stats.py passk --n 5 --c 4 --k 3
    python eval_stats.py gate --csv checks.csv [--suite 0.9] [--check name=1.0 ...]   # columns: case,check,passed
    python eval_stats.py split --csv labeled.csv --label human [--ratios 0.1,0.4,0.5] [--seed 0] --out split.csv
    python eval_stats.py --selftest

Every function is written from the textbook formula (Cohen 1960, McNemar exact test, Wilson 1927, Rogan-Gladen 1978,
the unbiased pass@k estimator), not copied from any repository. Output is JSON on stdout; exit 1 on a failed gate.
A small sample gives a wide interval: read the interval, not only the point value.
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import random
import re
import sys
from collections import Counter


def wilson_interval(fails: int, n: int, z: float = 1.96) -> tuple[float, float]:
    if n <= 0 or not 0 <= fails <= n:
        raise ValueError("need 0 <= fails <= n and n > 0")
    p = fails / n
    denom = 1 + z * z / n
    centre = (p + z * z / (2 * n)) / denom
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / denom
    return max(0.0, centre - half), min(1.0, centre + half)


def raw_agreement(a: list[str], b: list[str]) -> float:
    if len(a) != len(b) or not a:
        raise ValueError("two non-empty lists of the same length")
    return sum(x == y for x, y in zip(a, b)) / len(a)


def cohens_kappa(a: list[str], b: list[str]) -> float | None:
    """None when chance agreement is 1 (both reviewers used one single label): kappa is undefined there."""
    po = raw_agreement(a, b)
    n = len(a)
    ca, cb = Counter(a), Counter(b)
    pe = sum(ca[k] * cb[k] for k in set(ca) | set(cb)) / (n * n)
    return None if pe == 1 else (po - pe) / (1 - pe)


def mcnemar_exact(before_fail: list[bool], after_fail: list[bool]) -> dict:
    """Exact two-sided McNemar test on paired outcomes; only the items that flipped carry information."""
    if len(before_fail) != len(after_fail):
        raise ValueError("paired lists must have the same length")
    fixed = sum(b and not a for b, a in zip(before_fail, after_fail))
    broke = sum(a and not b for b, a in zip(before_fail, after_fail))
    m = fixed + broke
    if m == 0:
        return {"fixed": 0, "broke": 0, "p_value": 1.0}
    k = min(fixed, broke)
    tail = sum(math.comb(m, i) for i in range(k + 1)) / 2**m
    return {"fixed": fixed, "broke": broke, "p_value": min(1.0, 2 * tail)}


def tpr_tnr(human: list[str], judge: list[str], pos: str = "PASS", neg: str = "FAIL") -> dict:
    """True positive and true negative rate of a judge against human labels. A judge output that is neither label counts as an error."""
    tp = fn = tn = fp = err = 0
    for h, j in zip(human, judge):
        if j not in (pos, neg):
            err += 1
        if h == pos:
            tp += j == pos
            fn += j != pos
        elif h == neg:
            tn += j == neg
            fp += j != neg
    return {
        "TPR": tp / (tp + fn) if tp + fn else None,
        "TNR": tn / (tn + fp) if tn + fp else None,
        "counts": {"tp": tp, "fn": fn, "tn": tn, "fp": fp},
        "judge_errors": err,
        "human_pos": tp + fn,
        "human_neg": tn + fp,
    }


def rogan_gladen(observed: float, tpr: float, tnr: float) -> float | None:
    """Correct an observed pass rate for the judge's error rates. Undefined when TPR + TNR <= 1 (the judge is no better than a coin)."""
    if tpr + tnr <= 1:
        return None
    return min(1.0, max(0.0, (observed + tnr - 1) / (tpr + tnr - 1)))


def bootstrap_corrected_pass_rate(test_human, test_judge, prod_judge, pos="PASS", neg="FAIL", n_boot=2000, seed=0) -> dict:
    rng = random.Random(seed)
    obs = sum(j == pos for j in prod_judge) / len(prod_judge)
    stats = tpr_tnr(test_human, test_judge, pos, neg)
    point = rogan_gladen(obs, stats["TPR"], stats["TNR"]) if stats["TPR"] is not None and stats["TNR"] is not None else None
    pairs = list(zip(test_human, test_judge))
    draws, dropped = [], 0
    for _ in range(n_boot):
        sample = [rng.choice(pairs) for _ in pairs]
        s = tpr_tnr([h for h, _ in sample], [j for _, j in sample], pos, neg)
        o = sum(j == pos for j in (rng.choice(prod_judge) for _ in prod_judge)) / len(prod_judge)
        if s["TPR"] is None or s["TNR"] is None:
            dropped += 1
            continue
        v = rogan_gladen(o, s["TPR"], s["TNR"])
        if v is None:
            dropped += 1
        else:
            draws.append(v)
    draws.sort()
    ci = (draws[int(0.025 * len(draws))], draws[int(0.975 * len(draws)) - 1]) if len(draws) >= 40 else None
    return {"observed": obs, "corrected": point, "ci95": ci, "resamples_dropped": dropped, "n_boot": n_boot}


def pass_at_k(n: int, c: int, k: int) -> float:
    """Unbiased estimate that at least one of k tries passes, from n runs with c passes."""
    if not 0 <= c <= n or not 1 <= k <= n:
        raise ValueError("need 0 <= c <= n and 1 <= k <= n")
    return 1.0 if n - c < k else 1 - math.comb(n - c, k) / math.comb(n, k)


def pass_hat_k(n: int, c: int, k: int) -> float:
    """Estimate that all k tries pass (consistency), from n runs with c passes."""
    if not 0 <= c <= n or not 1 <= k <= n:
        raise ValueError("need 0 <= c <= n and 1 <= k <= n")
    return math.comb(c, k) / math.comb(n, k)


def parse_verdict(text: str, pos: str = "PASS", neg: str = "FAIL") -> dict:
    """Read a judge reply. Order: first JSON object with `judgment` or `verdict`, then a `judgment: X` phrase, then one lone label, else ERROR."""
    dec = json.JSONDecoder()
    for m in re.finditer(r"\{", text):
        try:
            obj, _ = dec.raw_decode(text[m.start():])
        except ValueError:
            continue
        if isinstance(obj, dict):
            v = str(obj.get("judgment", obj.get("verdict", ""))).strip().upper()
            if v in (pos, neg):
                return {"judgment": v, "reasoning": str(obj.get("reasoning", "")), "via": "json"}
    m = re.search(rf"(?:judgment|verdict)\W+({pos}|{neg})\b", text, re.I)
    if m:
        return {"judgment": m.group(1).upper(), "reasoning": "", "via": "phrase"}
    found = set(re.findall(rf"\b({pos}|{neg})\b", text))
    if len(found) == 1:
        return {"judgment": found.pop(), "reasoning": "", "via": "lone-label"}
    return {"judgment": "ERROR", "reasoning": "", "via": "none"}


def gate(rows: list[dict], suite: float = 0.9, per_check: dict[str, float] | None = None) -> dict:
    """CI gate: deploy only if the whole suite AND every named check clear their own threshold (a suite average can hide a failing check)."""
    per_check = per_check or {}
    ok = lambda r: str(r["passed"]).strip().lower() in ("1", "true", "pass", "yes")
    total = sum(ok(r) for r in rows) / len(rows)
    checks = {}
    for name in sorted({r["check"] for r in rows} | set(per_check)):
        sub = [r for r in rows if r["check"] == name]
        rate = sum(ok(r) for r in sub) / len(sub) if sub else None
        need = per_check.get(name)
        checks[name] = {"pass_rate": rate, "required": need, "gate": None if need is None else (rate is not None and rate >= need)}
    suite_ok = total >= suite
    return {"suite_pass_rate": total, "suite_required": suite, "suite_gate": suite_ok, "checks": checks,
            "deploy": suite_ok and all(c["gate"] in (True, None) for c in checks.values())}


def stratified_split(rows: list[dict], label: str, ratios=(0.1, 0.4, 0.5), seed: int = 0) -> list[dict]:
    """Assign train/dev/test inside each label so both labels appear in every split."""
    rng = random.Random(seed)
    names = ("train", "dev", "test")
    out = []
    for value in sorted({r[label] for r in rows}):
        group = [dict(r) for r in rows if r[label] == value]
        rng.shuffle(group)
        a = round(ratios[0] * len(group))
        b = a + round(ratios[1] * len(group))
        for i, r in enumerate(group):
            r["split"] = names[0 if i < a else 1 if i < b else 2]
            out.append(r)
    return out


def _dedup_keep_first(items: list[str]) -> list[str]:
    seen, out = set(), []
    for item in items:
        if item and item not in seen:
            seen.add(item); out.append(item)
    return out


def retrieval_metrics(rows: list[dict], k: int = 5, dedup_section: bool = False) -> dict:
    """Compute HitRate@k, Recall@k, Precision@k (padded to k), MRR@k, and nDCG@k."""
    if not rows or k <= 0:
        return {"n": 0, "k": k, "hit_rate": 0.0, "recall": 0.0, "precision": 0.0, "mrr": 0.0, "ndcg": 0.0}
    hits, recalls, precisions, mrrs, ndcgs = [], [], [], [], []
    for r in rows:
        raw_ret = [x.strip() for x in str(r.get("retrieved", "")).split(";") if x.strip()]
        rel = set(x.strip() for x in str(r.get("relevant", "")).split(";") if x.strip())
        ret = (_dedup_keep_first(raw_ret) if dedup_section else raw_ret)[:k]
        # A relevant chunk earns its hit once, however many copies were retrieved.
        rel_hits = [1 if item in rel and item not in ret[:i] else 0 for i, item in enumerate(ret)]
        n_rel_found = sum(rel_hits)
        hits.append(1.0 if n_rel_found > 0 else 0.0)
        recalls.append(n_rel_found / len(rel) if rel else 0.0)
        precisions.append(n_rel_found / k)
        rr = next((1.0 / (i + 1) for i, h in enumerate(rel_hits) if h), 0.0)
        mrrs.append(rr)
        dcg = sum(h / math.log2(i + 2) for i, h in enumerate(rel_hits) if h)
        ideal_n = min(len(rel), k)
        idcg = sum(1.0 / math.log2(i + 2) for i in range(ideal_n))
        ndcgs.append(dcg / idcg if idcg > 0 else 0.0)
    n = len(rows)
    return {
        "n": n, "k": k, "dedup_section": dedup_section,
        "hit_rate": sum(hits) / n, "recall": sum(recalls) / n,
        "precision": sum(precisions) / n, "mrr": sum(mrrs) / n, "ndcg": sum(ndcgs) / n,
    }


def _parse_pick(text: str) -> str:
    raw = str(text or "").strip()
    try:
        obj = json.loads(raw)
        if isinstance(obj, dict):
            raw = str(obj.get("winner") or obj.get("pick") or obj.get("choice") or raw).strip()
    except ValueError:
        pass
    up = raw.upper()
    if up in ("A", "B", "TIE"):
        return up
    m = re.search(r"\b(A|B|TIE)\b", up)
    return m.group(1) if m else "ERROR"


def swap_consistency(a_first: list[str], b_first: list[str]) -> dict:
    """Measure order-swap consistency when pairs are judged in A-then-B and B-then-A order."""
    p_ab = [_parse_pick(x) for x in a_first]
    p_ba = [_parse_pick(x) for x in b_first]
    valid = [(u, v) for u, v in zip(p_ab, p_ba) if u != "ERROR" and v != "ERROR"]
    consistent = sum(1 for u, v in valid if u == v)
    return {
        "n": len(p_ab),
        "valid": len(valid),
        "errors": len(p_ab) - len(valid),
        "a_first_counts": dict(Counter(p_ab)),
        "b_first_counts": dict(Counter(p_ba)),
        "consistent": consistent,
        "consistency_rate": (consistent / len(valid)) if valid else 0.0,
        "position_bias_flips": len(valid) - consistent,
    }


def is_label(value: object, label: str) -> bool:
    """Spreadsheets mix cases and pad cells: "fail " is FAIL."""
    return str(value).strip().casefold() == label.strip().casefold()


def failure_rates(rows: list[dict], cols: list[str], fail: str = "FAIL") -> dict:
    """Summarize failure counts, rates, and Wilson 95% intervals across rubric columns."""
    n = len(rows)
    out = {}
    for col in cols:
        fails = sum(1 for r in rows if is_label(r.get(col, ""), fail))
        out[col] = {"fails": fails, "n": n, "rate": (fails / n) if n else 0.0, "wilson95": wilson_interval(fails, n)}
    return {"n": n, "fail_value": fail, "columns": out}


def _read(path: str) -> list[dict]:
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def selftest() -> int:
    near = lambda x, y, t=1e-9: abs(x - y) < t
    checks = []
    a = list("PPPPFF")
    b = list("PPPFFP")
    checks.append(("kappa 0.25", near(cohens_kappa(a, b), 0.25)))
    checks.append(("agreement 4/6", near(raw_agreement(a, b), 4 / 6)))
    checks.append(("kappa undefined on one label", cohens_kappa(list("PPPP"), list("PPPP")) is None))
    r = mcnemar_exact([True] * 4 + [False] * 21, [False] * 25)
    checks.append(("mcnemar 4-0 p=0.125", r["fixed"] == 4 and r["broke"] == 0 and near(r["p_value"], 0.125)))
    checks.append(("mcnemar no flips p=1", mcnemar_exact([True, False], [True, False])["p_value"] == 1.0))
    lo, hi = wilson_interval(8, 25)
    checks.append(("wilson brackets 0.32", lo < 0.32 < hi and 0.17 < lo < 0.18 and 0.51 < hi < 0.52))
    checks.append(("wilson 0/10 lower 0", wilson_interval(0, 10)[0] == 0.0))
    h = list("PPPPFFFF")
    j = list("PPPFFFFP")
    s = tpr_tnr(h, j, "P", "F")
    checks.append(("tpr tnr 0.75", near(s["TPR"], 0.75) and near(s["TNR"], 0.75)))
    checks.append(("judge error counted", tpr_tnr(["PASS"], ["maybe"])["judge_errors"] == 1))
    checks.append(("rogan-gladen 0.8816", near(rogan_gladen(0.80, 0.89, 0.87), 0.67 / 0.76)))
    checks.append(("rogan-gladen coin flip None", rogan_gladen(0.8, 0.5, 0.5) is None))
    checks.append(("pass@k all fail 0", pass_at_k(5, 0, 3) == 0.0))
    checks.append(("pass@k 4 of 5, k=3", near(pass_at_k(5, 4, 3), 1.0)))
    checks.append(("pass^k 3 of 4, k=3", near(pass_hat_k(4, 3, 3), 0.25)))
    checks.append(("pass^k 5 of 5", pass_hat_k(5, 5, 3) == 1.0))
    checks.append(("verdict json", parse_verdict('x {"reasoning": "r", "judgment": "FAIL"} y')["judgment"] == "FAIL"))
    checks.append(("verdict phrase", parse_verdict("verdict: pass")["via"] == "phrase"))
    checks.append(("verdict lone label", parse_verdict("It should FAIL here.")["via"] == "lone-label"))
    checks.append(("verdict both labels is error", parse_verdict("PASS or FAIL?")["judgment"] == "ERROR"))
    rows = [{"case": str(i), "check": "a", "passed": "1"} for i in range(9)] + [{"case": "x", "check": "a", "passed": "0"}] + \
           [{"case": str(i), "check": "b", "passed": "0"} for i in range(5)]
    g = gate(rows, 0.5, {"b": 1.0})
    checks.append(("gate blocks failing check even if suite passes", g["suite_gate"] and not g["deploy"]))
    g2 = gate([r for r in rows if r["check"] == "a"], 0.9, {"a": 0.9})
    checks.append(("gate passes", g2["deploy"]))
    data = [{"id": i, "human": "PASS" if i % 3 else "FAIL"} for i in range(60)]
    sp = stratified_split(data, "human", seed=1)
    ok = all(any(r["split"] == n and r["human"] == v for r in sp) for n in ("train", "dev", "test") for v in ("PASS", "FAIL"))
    checks.append(("split has both labels everywhere, deterministic", ok and sp == stratified_split(data, "human", seed=1)))
    big = bootstrap_corrected_pass_rate(list("P" * 40 + "F" * 20), list("P" * 36 + "F" * 4 + "F" * 18 + "P" * 2), list("PPPPF" * 20), pos="P", neg="F", n_boot=300)
    checks.append(("bootstrap returns an interval around the point", big["ci95"] is not None and big["ci95"][0] <= big["corrected"] <= big["ci95"][1]))
    ret = retrieval_metrics([{"retrieved": "s1;s1;s2", "relevant": "s2;s3"}], k=2, dedup_section=True)
    checks.append(("retrieval dedup + precision@k", near(ret["hit_rate"], 1.0) and near(ret["recall"], 0.5) and near(ret["precision"], 0.5) and near(ret["mrr"], 0.5)))
    sw = swap_consistency(["A", "B", "TIE"], ["A", "A", "TIE"])
    checks.append(("swap consistency 2/3", sw["consistent"] == 2 and sw["position_bias_flips"] == 1))
    fr = failure_rates([{"c1": "FAIL", "c2": "PASS"}, {"c1": "PASS", "c2": "PASS"}], ["c1", "c2"])
    checks.append(("failure rates multi-col", fr["columns"]["c1"]["fails"] == 1 and fr["columns"]["c2"]["fails"] == 0))
    dup = retrieval_metrics([{"retrieved": "s2;s2;s2", "relevant": "s2"}], k=3)
    checks.append(("a chunk retrieved twice counts once", near(dup["recall"], 1.0) and dup["ndcg"] <= 1.0))
    low = failure_rates([{"c1": "fail"}, {"c1": " Pass "}], ["c1"])
    checks.append(("labels compare without case", low["columns"]["c1"]["fails"] == 1 and is_label("fail", "FAIL")))
    bad = [name for name, passed in checks if not passed]
    print(f"selftest {'FAILED: ' + ', '.join(bad) if bad else 'OK'} ({len(checks) - len(bad)}/{len(checks)})")
    return 1 if bad else 0


def main(argv: list[str]) -> int:
    if argv == ["--selftest"]:
        return selftest()
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    for name in ("kappa", "mcnemar", "judge", "gate", "split", "retrieval", "swap", "failures"):
        s = sub.add_parser(name)
        s.add_argument("--csv", required=True)
        if name == "kappa":
            s.add_argument("--a", required=True); s.add_argument("--b", required=True)
        if name == "mcnemar":
            s.add_argument("--before", required=True); s.add_argument("--after", required=True); s.add_argument("--fail", default="FAIL")
        if name == "judge":
            s.add_argument("--human", required=True); s.add_argument("--judge", required=True)
            s.add_argument("--pos", default="PASS"); s.add_argument("--neg", default="FAIL")
        if name == "gate":
            s.add_argument("--suite", type=float, default=0.9); s.add_argument("--check", action="append", default=[])
        if name == "split":
            s.add_argument("--label", required=True); s.add_argument("--ratios", default="0.1,0.4,0.5")
            s.add_argument("--seed", type=int, default=0); s.add_argument("--out", required=True)
        if name == "retrieval":
            s.add_argument("--k", type=int, default=5); s.add_argument("--dedup-section", action="store_true")
        if name == "swap":
            s.add_argument("--ab", required=True); s.add_argument("--ba", required=True)
        if name == "failures":
            s.add_argument("--cols", required=True); s.add_argument("--fail", default="FAIL")
    c = sub.add_parser("corrected")
    c.add_argument("--cal-csv", required=True); c.add_argument("--eval-csv", required=True)
    c.add_argument("--human", required=True); c.add_argument("--judge", required=True)
    c.add_argument("--pos", default="PASS"); c.add_argument("--neg", default="FAIL")
    c.add_argument("--boot", type=int, default=2000); c.add_argument("--seed", type=int, default=0)
    r = sub.add_parser("rate"); r.add_argument("--fails", type=int, required=True); r.add_argument("--n", type=int, required=True)
    k = sub.add_parser("passk")
    for f in ("n", "c", "k"):
        k.add_argument(f"--{f}", type=int, required=True)
    a = p.parse_args(argv)
    if a.cmd == "kappa":
        rows = _read(a.csv)
        x, y = [r[a.a] for r in rows], [r[a.b] for r in rows]
        out = {"n": len(rows), "raw_agreement": raw_agreement(x, y), "kappa": cohens_kappa(x, y),
               "disagreements": [i + 2 for i, (u, v) in enumerate(zip(x, y)) if u != v]}
    elif a.cmd == "mcnemar":
        rows = _read(a.csv)
        out = mcnemar_exact([is_label(r[a.before], a.fail) for r in rows], [is_label(r[a.after], a.fail) for r in rows])
    elif a.cmd == "judge":
        rows = _read(a.csv)
        out = tpr_tnr([r[a.human] for r in rows], [r[a.judge] for r in rows], a.pos, a.neg)
    elif a.cmd == "corrected":
        cal_rows, eval_rows = _read(a.cal_csv), _read(a.eval_csv)
        out = bootstrap_corrected_pass_rate(
            [r[a.human] for r in cal_rows], [r[a.judge] for r in cal_rows], [r[a.judge] for r in eval_rows],
            pos=a.pos, neg=a.neg, n_boot=a.boot, seed=a.seed,
        )
    elif a.cmd == "retrieval":
        out = retrieval_metrics(_read(a.csv), k=a.k, dedup_section=a.dedup_section)
    elif a.cmd == "swap":
        rows = _read(a.csv)
        out = swap_consistency([r[a.ab] for r in rows], [r[a.ba] for r in rows])
    elif a.cmd == "failures":
        out = failure_rates(_read(a.csv), [c.strip() for c in a.cols.split(",") if c.strip()], fail=a.fail)
    elif a.cmd == "rate":
        out = {"rate": a.fails / a.n, "wilson95": wilson_interval(a.fails, a.n)}
    elif a.cmd == "passk":
        out = {"pass_at_k": pass_at_k(a.n, a.c, a.k), "pass_hat_k": pass_hat_k(a.n, a.c, a.k)}
    elif a.cmd == "gate":
        out = gate(_read(a.csv), a.suite, {c.split("=")[0]: float(c.split("=")[1]) for c in a.check})
        print(json.dumps(out, indent=2))
        return 0 if out["deploy"] else 1
    else:
        rows = _read(a.csv)
        res = stratified_split(rows, a.label, tuple(float(x) for x in a.ratios.split(",")), a.seed)
        with open(a.out, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(res[0].keys()))
            w.writeheader(); w.writerows(res)
        out = {"written": a.out, "counts": dict(Counter(r["split"] for r in res))}
    print(json.dumps(out, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
