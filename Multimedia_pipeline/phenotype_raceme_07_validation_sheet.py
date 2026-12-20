"""Raceme rollout, step 5: build the human validation sheet (30 photos to score by hand, blind).

From first-read rows that were scored (n_raceme_tips not NA), draw per year x size class:
2025 small 8 (1 agent class 3), 2025 medium 7 (2), 2026 small 7 (1), 2026 medium 8 (1); shuffle.
Writes OUTDIR/human_validation_sheet.csv: rolloutID, image_path and the protocol score columns left empty
(agent scores are not shown). Seed 20261221. Usage:  python3 phenotype_raceme_07_validation_sheet.py OUTDIR
"""
import csv
import glob
import os
import random
import sys

if len(sys.argv) != 2:
    sys.exit("usage: phenotype_raceme_07_validation_sheet.py OUTDIR")
O = sys.argv[1]
ro = {r["rolloutID"]: r for r in csv.DictReader(open(os.path.join(O, "rollout.csv")))}
sc = {r["pilotID"]: r for f in sorted(glob.glob(os.path.join(O, "scores", "score_B*.csv"))) for r in csv.DictReader(open(f))}
ok = [k for k, r in sc.items() if r["n_raceme_tips"] not in ("", "NA") and r["plant_visible"] != "no"]
rnd = random.Random(20261221)
quota = {("2025", "small"): (8, 1), ("2025", "medium"): (7, 2), ("2026", "small"): (7, 1), ("2026", "medium"): (8, 1)}
pick = []
for (y, s), (n, n3) in quota.items():
    pool = [k for k in ok if ro[k]["year"] == y and ro[k]["sizeClass"].lower() == s]
    c3 = sorted(k for k in pool if sc[k]["branching_class"] == "3")
    oth = sorted(k for k in pool if sc[k]["branching_class"] != "3")
    pick += rnd.sample(c3, n3) + rnd.sample(oth, n - n3)
rnd.shuffle(pick)
cols = ["board_number", "plant_visible", "n_basal_stems", "n_raceme_tips", "tips_capped", "max_branch_order",
        "branching_class", "confidence", "notes"]
with open(os.path.join(O, "human_validation_sheet.csv"), "w", newline="") as fh:
    w = csv.writer(fh, lineterminator="\n")
    w.writerow(["rolloutID", "image_path"] + cols)
    for k in pick:
        w.writerow([k, ro[k]["image_path"]] + [""] * len(cols))
print(len(pick), "rows written")
