import json
path = r"c:\Users\Admin\Agentic AI\airline-booking\build40-timeline.json"
with open(path, encoding="utf-8") as f:
    d = json.load(f)
for r in d.get("records", []):
    res = r.get("result")
    if res and res != "succeeded" and r.get("type") in ("Stage", "Job", "Task", "Phase"):
        print(f"{r.get('type')}: {r.get('name')} -> {res}")
