"""Work out Mochi's growth from the Mochi app's saved data.

Usage: python3 grow.py pet.json mochi.txt
  pet.json  - the Mochi app's saved document (from Claude)
  mochi.txt - the growth file; read for the previous state, then rewritten

mochi.txt is one line:  xp|form|last_checkin_unix|evolved_day|stage|seen_ms
Only numbers and a form name are written: none of the check-in text.
"""
import json, sys, time
from datetime import datetime
from zoneinfo import ZoneInfo

THRESH = [0, 5, 20, 50, 100, 200]          # Seed, Sprout, Leafling, Bud, Bloom, Grove
GROUPS = {"hearth": ["parent", "people", "home"], "sprint": ["fitness", "eating"],
          "artist": ["hobbies"], "scholar": ["career", "finances"]}

def stage_of(xp):
    return max(i + 1 for i, t in enumerate(THRESH) if xp >= t)

pet_path, out_path = sys.argv[1], sys.argv[2]
pet = json.load(open(pet_path))
log = [e for e in pet.get("log", []) if isinstance(e, dict) and isinstance(e.get("t"), (int, float))]

xp, form, last_s, evo_day, stage, seen = 0, "none", 0, 0, 1, 0
try:
    f = open(out_path).read().strip().split("|")
    xp, form, last_s, evo_day, stage, seen = int(f[0]), f[1], int(f[2]), int(f[3]), int(f[4]), int(f[5])
except Exception:
    pass                                    # first run: start fresh

new = [e for e in log if e["t"] > seen]     # check-ins since the last run
xp = min(xp + len(new), 999)
if log:
    seen = max(seen, int(max(e["t"] for e in log)))
    last_s = max(last_s, int(max(e["t"] for e in log) // 1000))

today = (datetime.now(ZoneInfo("America/Los_Angeles")).date() - datetime(1970, 1, 1).date()).days
new_stage = max(stage, stage_of(xp))        # evolution never goes backwards
if new_stage > stage:
    evo_day = today
stage = new_stage

if form == "none" and stage >= 4:           # form is chosen once, at Bud, and kept
    counts = {}
    for e in log:
        if e.get("k"): counts[e["k"]] = counts.get(e["k"], 0) + 1
    score = {g: sum(counts.get(k, 0) for k in ks) / len(ks) for g, ks in GROUPS.items()}
    form = max(score, key=lambda g: (score[g], g == "hearth"))

open(out_path, "w").write(f"{xp}|{form}|{last_s}|{evo_day}|{stage}|{seen}\n")
print(f"xp={xp} stage={stage} form={form} new_checkins={len(new)} evolved_day={evo_day}")
