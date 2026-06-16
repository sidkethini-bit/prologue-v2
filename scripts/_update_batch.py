import json, os, sys

scores = {}
for line in sys.stdin:
    line = line.strip()
    if not line: continue
    parts = line.split()
    dirname, score = parts[0], int(parts[1])
    scores[dirname] = score

base = "media/batch-library"
updated = 0
for dirname, visual_score in scores.items():
    mp = os.path.join(base, dirname, "metadata.json")
    if not os.path.exists(mp):
        print(f"MISSING: {mp}")
        continue
    m = json.load(open(mp))
    m["agentVisualScore"] = visual_score
    m["agentVisualPass"] = True
    m["agentVisualIssues"] = []
    json.dump(m, open(mp, "w"), indent=2)
    updated += 1

print(f"Updated {updated}/{len(scores)} entries")
