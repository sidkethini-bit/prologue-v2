import json, os
base = "media/batch-library"
ids = [53,4,57,371,58,54,61,376,370,59,373,55,369,375,1,2,372,56,60,3,374]
for d in ids:
    mp = os.path.join(base, f"{d:02d}-foundations" if d < 100 else f"{d}-foundations", "metadata.json")
    if not os.path.exists(mp):
        mp2 = os.path.join(base, f"{d}-foundations", "metadata.json")
        if os.path.exists(mp2):
            mp = mp2
    m = json.load(open(mp))
    print(f"=== {m.get('promptId',d)} ({os.path.basename(os.path.dirname(mp))}) score={m.get('score')} agentVis={m.get('agentVisualScore','N/A')} ===")
    print(f"  prompt: {m.get('prompt','')[:100]}")
    print(f"  class: {m.get('className','')}")
