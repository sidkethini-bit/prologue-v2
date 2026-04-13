#!/usr/bin/env python3
"""
Save an agent-produced visual quality report into metadata.json and history.json.

Usage:
  python3 scripts/save_validation.py <prompt_id> '<json_report>'

The JSON report must have: score, overall, checks[]
Each check: name, score, maxPoints, status, deductions[], note
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BATCH_LIB = ROOT / "media" / "batch-library"
HISTORY = ROOT / "media" / "history" / "history.json"


def find_lib_dir(prompt_id: int) -> Path:
    for d in BATCH_LIB.iterdir():
        if d.is_dir() and d.name.split("-")[0].lstrip("0") == str(prompt_id):
            return d
    raise FileNotFoundError(f"No batch-library dir for prompt {prompt_id}")


def save(prompt_id: int, report: dict) -> None:
    lib_dir = find_lib_dir(prompt_id)
    meta_path = lib_dir / "metadata.json"
    dir_name = lib_dir.name

    if not meta_path.exists():
        raise FileNotFoundError(f"No metadata.json in {lib_dir}")

    meta = json.load(open(meta_path))

    meta["score"] = report["score"]
    meta["overall"] = report["overall"]
    meta["checks"] = report["checks"]
    meta["validationNote"] = "Agent visual validation — keyframes inspected by AI agent."

    with open(meta_path, "w") as f:
        json.dump(meta, f, indent=2)
    print(f"Updated {meta_path}")
    print(f"  Score: {report['score']}/100 ({report['overall']})")
    for c in report["checks"]:
        status_icon = {"pass": "+", "warn": "~", "fail": "-"}.get(c["status"], "?")
        print(f"  [{status_icon}] {c['name']}: {c['score']}/{c['maxPoints']}")
        for d in c.get("deductions", []):
            print(f"      - {d}")

    if HISTORY.exists():
        history = json.load(open(HISTORY))
        updated = False
        for entry in history:
            if entry.get("batchLibraryRef") == dir_name:
                entry["qualityReport"] = {
                    "overall": report["overall"],
                    "score": report["score"],
                    "checks": report["checks"],
                }
                updated = True

        if updated:
            with open(HISTORY, "w") as f:
                json.dump(history, f)
            print(f"Updated history.json (batchLibraryRef={dir_name})")
        else:
            print(f"No history entry for batchLibraryRef={dir_name}")


if __name__ == "__main__":
    pid = int(sys.argv[1])
    report_json = sys.argv[2]
    report = json.loads(report_json)

    required = {"score", "overall", "checks"}
    if not required.issubset(report.keys()):
        print(f"ERROR: report must have keys {required}", file=sys.stderr)
        sys.exit(1)

    save(pid, report)
