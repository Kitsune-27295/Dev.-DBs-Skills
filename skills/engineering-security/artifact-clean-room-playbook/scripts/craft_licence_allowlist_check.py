#!/usr/bin/env python3
"""Check SPDX licence expressions against a dependency allow-list. Standard library only; reads no network, runs nothing.

    python -I scripts/craft_licence_allowlist_check.py --expr "MIT OR Apache-2.0" [--kind code|font|asset|tool]
    python -I scripts/craft_licence_allowlist_check.py --file LIST [--policy POLICY.json] [--json] [--fail-on review|denied]
    python -I scripts/craft_licence_allowlist_check.py --print-policy

LIST is a JSON array of {"name", "license", "kind"?, "package"?} or text lines `name | expression | kind` (a tab or a
comma also separates; `kind` is optional, `#` starts a comment). Kinds: code (linked or bundled, the default), font and
asset (fonts and media: the font licences are allowed here only), tool (a separate program you only run: any licence).

Verdicts: allowed, review (a human must decide), denied, invalid (the expression does not parse). An `OR` takes the best
alternative, an `AND` the worst; `WITH` keeps the base verdict when its exception is on the allow-list and drops an
allowed licence to review otherwise. Old-style `MIT/Apache-2.0` is read as `OR`. A `+` suffix means "or later".
Policy file keys (all optional, replace the defaults): allowed, asset_only, exceptions, denied_families,
review_ids, package_exceptions ({"package": ["MPL-2.0"]}). Copyleft is denied for linked code, never silently allowed
because a name looks harmless: an unknown id is `review`.

Exit codes: 0 nothing at or above --fail-on (default review); 1 findings; 2 usage error or unreadable input.
Not legal advice: it applies a written list to a written expression, nothing more.
"""

from __future__ import annotations

import argparse
import json
import pathlib
import re
import sys

sys.dont_write_bytecode = True

RANK = {"allowed": 0, "review": 1, "denied": 2, "invalid": 3}
DEFAULT_POLICY = {
    "allowed": [
        "MIT", "Apache-2.0", "BSD-2-Clause", "BSD-3-Clause", "ISC", "Zlib", "0BSD", "Unicode-3.0", "BSL-1.0",
        "CDLA-Permissive-2.0", "Unlicense", "CC0-1.0",
    ],
    "asset_only": ["OFL-1.1", "Ubuntu-font-1.0"],
    "exceptions": ["LLVM-exception"],
    "denied_families": ["GPL", "LGPL", "AGPL", "SSPL", "EUPL", "CC-BY-SA", "CC-BY-NC", "BUSL", "Elastic", "Commons-Clause"],
    "review_ids": ["MPL-2.0", "EPL-2.0", "CDDL-1.0", "CC-BY-4.0", "Python-2.0"],
    "package_exceptions": {},
}
TOKEN = re.compile(r"\s*(\(|\)|/|[A-Za-z0-9][A-Za-z0-9.+:_-]*)")


class ParseError(ValueError):
    pass


def tokenize(text: str) -> list[str]:
    tokens, pos = [], 0
    text = text.strip()
    while pos < len(text):
        match = TOKEN.match(text, pos)
        if not match:
            raise ParseError(f"unexpected character at offset {pos}")
        tokens.append(match.group(1))
        pos = match.end()
    if not tokens:
        raise ParseError("empty expression")
    return tokens


def parse(tokens: list[str]):
    """Grammar: expr = and ('OR' and)*; and = with ('AND' with)*; with = atom ('WITH' id)?; atom = id | '(' expr ')'."""
    pos = 0

    def peek():
        return tokens[pos] if pos < len(tokens) else None

    def take():
        nonlocal pos
        pos += 1
        return tokens[pos - 1]

    def op(token, word):
        return token is not None and token.upper() == word

    def expr():
        node = conj()
        while op(peek(), "OR") or peek() == "/":
            take()
            node = ("or", node, conj())
        return node

    def conj():
        node = with_()
        while op(peek(), "AND"):
            take()
            node = ("and", node, with_())
        return node

    def with_():
        node = atom()
        if op(peek(), "WITH"):
            take()
            exc = take() if peek() not in (None, "(", ")") else None
            if exc is None or exc.upper() in ("AND", "OR", "WITH"):
                raise ParseError("WITH needs an exception id")
            node = ("with", node, exc)
        return node

    def atom():
        token = peek()
        if token is None:
            raise ParseError("expression ends early")
        if token == "(":
            take()
            node = expr()
            if peek() != ")":
                raise ParseError("missing closing parenthesis")
            take()
            return node
        if token in (")", "/") or token.upper() in ("AND", "OR", "WITH"):
            raise ParseError(f"unexpected `{token}`")
        return ("id", take())

    tree = expr()
    if pos != len(tokens):
        raise ParseError(f"unexpected `{tokens[pos]}`")
    return tree


def _fold(identifier: str) -> str:
    return identifier.lower()


def classify_id(identifier: str, kind: str, policy: dict, package: str | None) -> tuple[str, str]:
    """Verdict and reason for one licence id."""
    base = identifier[:-1] if identifier.endswith("+") else identifier
    folded = _fold(base)
    if identifier.upper().startswith(("LICENSEREF-", "DOCUMENTREF-")):
        return "review", f"{identifier}: custom licence reference, read the text"
    if kind == "tool":
        return "allowed", f"{identifier}: run-only program, not linked or shipped"
    for family in policy["denied_families"]:
        fam = _fold(family)
        if folded == fam or folded.startswith(fam + "-") or folded.startswith(fam + "."):
            if kind in ("font", "asset") and family.startswith("CC-BY-NC"):
                return "denied", f"{identifier}: non-commercial terms"
            return "denied", f"{identifier}: {family} family is not linked or bundled"
    if any(folded == _fold(i) for i in policy["allowed"]):
        return "allowed", f"{identifier}: on the allow-list"
    if any(folded == _fold(i) for i in policy["asset_only"]):
        if kind in ("font", "asset"):
            return "allowed", f"{identifier}: allowed for fonts and assets only"
        return "review", f"{identifier}: allowed for fonts and assets only, this item is {kind}"
    exceptions = policy["package_exceptions"].get(package or "", [])
    if any(folded == _fold(i) for i in exceptions):
        return "allowed", f"{identifier}: exception named for package {package}"
    if any(folded == _fold(i) for i in policy["review_ids"]):
        return "review", f"{identifier}: allowed only per named package; add a package exception or decide"
    return "review", f"{identifier}: not on the allow-list"


def evaluate(node, kind: str, policy: dict, package: str | None) -> tuple[str, list[str]]:
    tag = node[0]
    if tag == "id":
        verdict, reason = classify_id(node[1], kind, policy, package)
        return verdict, [reason]
    if tag == "with":
        verdict, reasons = evaluate(node[1], kind, policy, package)
        known = any(_fold(node[2]) == _fold(e) for e in policy["exceptions"])
        if verdict == "allowed" and not known:
            return "review", reasons + [f"exception {node[2]} is not on the exception list"]
        if verdict == "denied":
            return "review", reasons + [f"WITH {node[2]} on a denied licence: read the exception, it may allow linking"]
        return verdict, reasons + ([f"exception {node[2]} accepted"] if known else [])
    left, lr = evaluate(node[1], kind, policy, package)
    right, rr = evaluate(node[2], kind, policy, package)
    if tag == "or":
        chosen, reasons = (left, lr) if RANK[left] <= RANK[right] else (right, rr)
        return chosen, ["OR takes the better alternative"] + reasons
    chosen = left if RANK[left] >= RANK[right] else right
    return chosen, ["AND needs every part"] + lr + rr


def check_expression(expression: str, kind: str, policy: dict, package: str | None = None) -> dict:
    notes = []
    if "/" in expression:
        notes.append("old-style `/` read as OR")
    try:
        tree = parse(tokenize(expression))
    except ParseError as exc:
        return {"verdict": "invalid", "reasons": [str(exc)], "notes": notes}
    verdict, reasons = evaluate(tree, kind, policy, package)
    if "+" in expression:
        notes.append("`+` means this version or later; confirm every later version is acceptable")
    return {"verdict": verdict, "reasons": reasons, "notes": notes}


def load_policy(path: str | None) -> dict:
    policy = json.loads(json.dumps(DEFAULT_POLICY))
    if path:
        data = json.loads(pathlib.Path(path).read_text(encoding="utf-8"))
        if not isinstance(data, dict):
            raise ValueError("policy file must hold a JSON object")
        for key, value in data.items():
            if key not in policy:
                raise ValueError(f"unknown policy key: {key}")
            policy[key] = value
    return policy


def read_items(path: str) -> list[dict]:
    text = pathlib.Path(path).read_text(encoding="utf-8")
    if text.lstrip().startswith("["):
        data = json.loads(text)
        items = []
        for entry in data:
            if not isinstance(entry, dict) or "license" not in entry:
                raise ValueError("each JSON entry needs a `license` field")
            items.append({"name": str(entry.get("name", "?")), "expression": str(entry["license"]),
                          "kind": str(entry.get("kind", "code")), "package": entry.get("package") or entry.get("name")})
        return items
    items = []
    for number, line in enumerate(text.splitlines(), 1):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        parts = [p.strip() for p in re.split(r"\t|\||,", line, maxsplit=2)]
        if len(parts) < 2 or not parts[1]:
            raise ValueError(f"line {number}: expected `name | expression [| kind]`")
        items.append({"name": parts[0], "expression": parts[1], "kind": parts[2] if len(parts) > 2 and parts[2] else "code",
                      "package": parts[0]})
    return items


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Check SPDX licence expressions against an allow-list.")
    parser.add_argument("--expr", action="append", default=[], help="an expression to check (repeatable)")
    parser.add_argument("--file", help="a list of items (JSON array or text lines)")
    parser.add_argument("--kind", default="code", choices=["code", "font", "asset", "tool"], help="kind for --expr items")
    parser.add_argument("--policy", help="JSON file that replaces parts of the default policy")
    parser.add_argument("--package", help="package name for --expr, so a package exception applies")
    parser.add_argument("--fail-on", choices=["review", "denied"], default="review")
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--print-policy", action="store_true")
    args = parser.parse_args(argv)
    try:
        policy = load_policy(args.policy)
        if args.print_policy:
            print(json.dumps(policy, indent=2))
            return 0
        items = [{"name": e, "expression": e, "kind": args.kind, "package": args.package} for e in args.expr]
        if args.file:
            items += read_items(args.file)
    except (OSError, ValueError, UnicodeDecodeError) as exc:
        print(f"craft_licence_allowlist_check: {exc}", file=sys.stderr)
        return 2
    if not items:
        print("craft_licence_allowlist_check: give --expr or --file", file=sys.stderr)
        return 2
    for item in items:
        if item["kind"] not in ("code", "font", "asset", "tool"):
            print(f"craft_licence_allowlist_check: unknown kind `{item['kind']}` for {item['name']}", file=sys.stderr)
            return 2
        item.update(check_expression(item["expression"], item["kind"], policy, item.get("package")))
    threshold = RANK["review"] if args.fail_on == "review" else RANK["denied"]
    failing = [i for i in items if RANK[i["verdict"]] >= threshold]
    summary = {v: sum(1 for i in items if i["verdict"] == v) for v in RANK}
    if args.json:
        print(json.dumps({"tool": "craft_licence_allowlist_check", "summary": summary, "items": items}, indent=2))
    else:
        for i in items:
            print(f"{i['verdict']:<8} {i['name']}  [{i['expression']}] ({i['kind']})")
            if i["verdict"] != "allowed":
                for reason in i["reasons"][:3]:
                    print(f"           {reason}")
        print(f"allowed {summary['allowed']}, review {summary['review']}, denied {summary['denied']}, invalid {summary['invalid']}")
    return 1 if failing else 0


if __name__ == "__main__":
    raise SystemExit(main())
