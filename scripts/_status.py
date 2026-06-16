import json, urllib.request
from collections import defaultdict

data = json.loads(urllib.request.urlopen("http://localhost:4444/api/batch-library").read())

by_topic = defaultdict(lambda: {"total": 0, "pass": 0, "fail": []})
for e in data:
    topic = e.get("topic", "unknown")
    score = e.get("score", 0)
    by_topic[topic]["total"] += 1
    if score >= 90:
        by_topic[topic]["pass"] += 1
    else:
        by_topic[topic]["fail"].append((e["id"], score))

total_all = len(data)
pass_all = sum(1 for e in data if e.get("score", 0) >= 90)

print(f"=== OVERALL: {pass_all}/{total_all} ({100*pass_all/total_all:.1f}%) ===\n")
print(f"{'Category':<25} {'Pass':>5} {'Total':>6} {'Rate':>7}")
print("-" * 48)
for topic in sorted(by_topic.keys(), key=lambda t: -by_topic[t]["pass"]/by_topic[t]["total"] if by_topic[t]["total"] else 0):
    info = by_topic[topic]
    rate = 100 * info["pass"] / info["total"] if info["total"] else 0
    marker = " *" if info["fail"] else ""
    print(f"{topic:<25} {info['pass']:>5} {info['total']:>6} {rate:>6.1f}%{marker}")

print(f"\n=== REMAINING BELOW 90 ===")
for topic in sorted(by_topic.keys()):
    fails = by_topic[topic]["fail"]
    if fails:
        print(f"\n  {topic} ({len(fails)}):")
        for eid, score in sorted(fails, key=lambda x: x[1]):
            print(f"    {eid:<35} score={score}")
