#!/usr/bin/env python3
"""Re-run the 16-frame visual review on every batch-library entry whose current
displayed score (agentVisualScore if present, else rubric score) is below 90.

The server endpoint POST /api/batch-library/<dir>/revalidate does the actual
review and persists a fresh agentVisualScore into each metadata.json. This
driver just selects targets, triggers them sequentially, and writes a summary.

Usage:
  .venv/bin/python scripts/revalidate_all.py [--base http://localhost:4444] [--threshold 90]
"""
from __future__ import annotations

import argparse
import json
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LIB = ROOT / "media" / "batch-library"
SUMMARY = ROOT / "media" / "revalidation-summary.json"


def display_score(meta: dict):
    avs = meta.get("agentVisualScore")
    return avs if isinstance(avs, (int, float)) else meta.get("score", 0)


def targets(threshold: float):
    out = []
    for d in sorted(LIB.iterdir()):
        mp = d / "metadata.json"
        vp = d / "animation.mp4"
        if not mp.exists() or not vp.exists():
            continue
        try:
            meta = json.loads(mp.read_text())
        except Exception:
            continue
        if display_score(meta) < threshold:
            out.append(d.name)
    return out


def revalidate(base: str, dir_id: str, timeout: int = 240):
    req = urllib.request.Request(
        f"{base}/api/batch-library/{dir_id}/revalidate", method="POST")
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read().decode())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", default="http://localhost:4444")
    ap.add_argument("--threshold", type=float, default=90)
    ap.add_argument("--ids", help="comma-separated dir names to limit to")
    args = ap.parse_args()

    todo = targets(args.threshold)
    if args.ids:
        wanted = set(args.ids.split(","))
        todo = [t for t in todo if t in wanted]

    total = len(todo)
    print(f"Re-reviewing {total} entries below {args.threshold}…", flush=True)

    results = []
    passed = failed = errored = 0
    t_start = time.time()
    for i, dir_id in enumerate(todo, 1):
        t0 = time.time()
        try:
            res = revalidate(args.base, dir_id)
            score = res.get("agentVisualScore")
            ok = isinstance(score, (int, float)) and score >= args.threshold
            passed += ok
            failed += (not ok)
            results.append({"id": dir_id, "score": score,
                            "overall": res.get("overall"),
                            "passed": ok,
                            "issues": len(res.get("issues", []) or [])})
            tag = "PASS" if ok else "LOW "
            print(f"[{i}/{total}] {tag} {dir_id}: {score} ({time.time()-t0:.1f}s)", flush=True)
        except Exception as e:
            errored += 1
            results.append({"id": dir_id, "error": str(e)[:200]})
            print(f"[{i}/{total}] ERR  {dir_id}: {str(e)[:120]}", flush=True)
        # checkpoint summary every entry so progress survives interruption
        SUMMARY.write_text(json.dumps({
            "threshold": args.threshold,
            "total": total, "done": i,
            "passed": passed, "failed": failed, "errored": errored,
            "results": results,
        }, indent=2))

    dt = time.time() - t_start
    print(f"\nDone in {dt/60:.1f} min. "
          f"passed(>= {args.threshold})={passed} low={failed} errored={errored}", flush=True)
    print(f"Summary: {SUMMARY}")


if __name__ == "__main__":
    main()
