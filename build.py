#!/usr/bin/env python3
"""Build analysis.html from app_template.html, theorems_v2.json, and rendered_math.json."""

import json
import os
import sys


def main():
    template_file = sys.argv[1] if len(sys.argv) > 1 else "app_template.html"
    output_file = sys.argv[2] if len(sys.argv) > 2 else "analysis.html"
    data_file = "theorems_v2.json"
    math_file = "rendered_math.json"

    with open(template_file, "r", encoding="utf-8") as f:
        template = f.read()

    with open(data_file, "r", encoding="utf-8") as f:
        data = json.load(f)

    if os.path.exists(math_file):
        with open(math_file, "r", encoding="utf-8") as f:
            rendered = json.load(f)
    else:
        rendered = {"css": "", "math": {}}

    results = data.get("results", [])
    defs = data.get("defs", [])
    total = len(results) + len(defs)
    core_count = sum(1 for e in results + defs if e.get("importance") == "core")
    deps_count = len(data.get("proof_dependencies", []))
    stages_count = len(data.get("stages", []))

    stats = (
        f"{total} Einträge ({len(results)} Sätze/Lemmata/Korollare/Bemerkungen · {len(defs)} Definitionen) · "
        f"{core_count} Kernresultate im Überblick · {stages_count} Kursstufen · {deps_count} belegte Beweisabhängigkeiten"
    )

    # Escape </script> inside JSON payloads just in case
    data_json = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    math_json = json.dumps(rendered.get("math", {}), ensure_ascii=False).replace("</", "<\\/")
    typst_css = rendered.get("css", "")

    output = (
        template.replace("__STATS__", stats)
        .replace("__TYPST_CSS__", typst_css)
        .replace("__DATA__", data_json)
        .replace("__MATH_MAP__", math_json)
    )

    with open(output_file, "w", encoding="utf-8") as f:
        f.write(output)

    print(f"Built {output_file} ({len(output):,} bytes) from {template_file} + {data_file} + {math_file}")
    print(f"  {stats}")


if __name__ == "__main__":
    main()
