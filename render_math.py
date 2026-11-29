#!/usr/bin/env python3
"""Compile all Typst $...$ math expressions in theorems_v2.json to MathML via Typst.

Outputs rendered_math.json:
  {
    "css": "... typst mathml stylesheet ...",
    "math": { "<expr_without_dollars>": "<math>...</math>", ... }
  }
"""

import json
import os
import re
import subprocess
import tempfile

MATH_RE = re.compile(r"\$([^$]+)\$")

EXTRA_EXPRESSIONS = [
    r"cal(P)(RR^d)",
    r"cal(M)_d",
    r"cal(B)_d",
    r'cal(B)_d subset.eq cal(M)_d subset.neq cal(P)(RR^d)',
    r'"Jordan-messbar" subset cal(M)_d',
    r'"Nullmengen" subset cal(M)_d',
    r'T(Omega) subset "einfach messbar" subset "messbar"',
    r"L^1(Omega)",
    r"L^p(Omega)",
    r"L^oo(Omega)",
    r"abs(det D Phi)",
    r"f^+ - f^-",
    r"f >= 0",
    r"ell_d(Omega) < oo",
    r"A -> B -> C -> D -> E",
]


def collect_expressions(data):
    """Find all unique $...$ math expressions across theorems_v2.json."""
    exprs = set(EXTRA_EXPRESSIONS)

    def scan(val):
        if isinstance(val, str):
            for m in MATH_RE.finditer(val):
                exprs.add(m.group(1))
        elif isinstance(val, list):
            for item in val:
                scan(item)
        elif isinstance(val, dict):
            for v in val.values():
                scan(v)

    scan(data)
    return sorted(exprs)


def compile_batch(exprs):
    """Compile a list of Typst math expressions into MathML in a single typst call."""
    preamble = (
        '#let esssup = math.op("ess sup", limits: true)\n'
        '#let vol = math.op("vol")\n'
        '#let dist = math.op("dist")\n'
        '#let supp = math.op("supp")\n'
        '#let m(k, body) = html.elem("span", attrs: ("data-m": k), body)\n'
    )
    lines = [preamble]
    for i, expr in enumerate(exprs):
        # Use inline math $expr$ inside #box[$expr$] or directly $expr$
        lines.append(f'#m("{i}")[${expr}$]')

    src = "\n".join(lines)
    with tempfile.TemporaryDirectory() as td:
        in_path = os.path.join(td, "all_math.typ")
        out_path = os.path.join(td, "all_math.html")
        with open(in_path, "w", encoding="utf-8") as f:
            f.write(src)
        proc = subprocess.run(
            ["typst", "compile", "--features", "html", "--format", "html", in_path, out_path],
            capture_output=True,
            text=True,
        )
        if proc.returncode != 0:
            raise RuntimeError(f"Typst compilation failed:\n{proc.stderr}")
        with open(out_path, "r", encoding="utf-8") as f:
            html_out = f.read()

    css_m = re.search(r"<style>(.*?)</style>", html_out, re.S)
    css = css_m.group(1) if css_m else ""

    math_map = {}
    for m in re.finditer(r'<span data-m="(\d+)">(.*?)</span>', html_out, re.S):
        idx = int(m.group(1))
        math_map[exprs[idx]] = m.group(2)

    missing = [e for e in exprs if e not in math_map]
    if missing:
        raise RuntimeError(f"Missing compiled expressions: {missing[:5]}")

    return css, math_map


def main():
    with open("theorems_v2.json", "r", encoding="utf-8") as f:
        data = json.load(f)

    exprs = collect_expressions(data)
    print(f"Found {len(exprs)} unique Typst math expressions")

    css, math_map = compile_batch(exprs)
    out = {"css": css, "math": math_map}
    with open("rendered_math.json", "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False)

    print(f"Compiled {len(math_map)} expressions to rendered_math.json ({os.path.getsize('rendered_math.json'):,} bytes)")


if __name__ == "__main__":
    main()
