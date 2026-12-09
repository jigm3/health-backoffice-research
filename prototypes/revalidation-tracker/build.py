#!/usr/bin/env python3
"""Build index.html by embedding research/revalidation-data.json into template.html.

Keeps the tracker in sync with the Part 1 research: edit the JSON, re-run this.
    python3 build.py                 # uses research/revalidation-data.json
    python3 build.py other.json out.html
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE.parents[1] / "research" / "revalidation-data.json"
TYPES = ("home_care", "autism_aba", "behavioral_health", "other")


def validate(data: dict) -> list[str]:
    problems = []
    if not data.get("states"):
        problems.append("no states")
    if not isinstance(data.get("federal_default", {}).get("cycle_years"), (int, float)):
        problems.append("federal_default.cycle_years missing")
    for code, st in data.get("states", {}).items():
        if not st.get("name"):
            problems.append(f"{code}: missing name")
        pts = st.get("provider_types") or {}
        for t in TYPES:
            cy = (pts.get(t) or {}).get("cycle_years")
            if cy is not None and not (isinstance(cy, (int, float)) and 0 < cy <= 10):
                problems.append(f"{code}.{t}: odd cycle_years {cy!r}")
        dc = st.get("default_cycle_years")
        if dc is not None and not (isinstance(dc, (int, float)) and 0 < dc <= 10):
            problems.append(f"{code}: odd default_cycle_years {dc!r}")
    return problems


def main(argv=sys.argv[1:]):
    src = Path(argv[0]) if argv else DATA
    dest = Path(argv[1]) if len(argv) > 1 else HERE / "index.html"
    data = json.loads(src.read_text())
    problems = validate(data)
    if problems:
        raise SystemExit("Data problems:\n  " + "\n  ".join(problems))
    # Escape "</" so the JSON can't close the <script> tag early.
    blob = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    html = (HERE / "template.html").read_text().replace("/*__DATA__*/", blob)
    dest.write_text(html)
    print(f"Wrote {dest.name} with {len(data['states'])} states from {src.name}")


if __name__ == "__main__":
    main()
