"""Raceme rollout, step 3: check the scorers' output after each wave (PHENOTYPE_RACEME_PROTOCOL.md).

For OUTDIR/scores/score_B*.csv (first reads) and score_R2_*.csv (second reads):
  - each score file has exactly the rows of its batch, in batch order;
  - board_number read by the scorer vs the occurrenceID the photo is linked to in the DB
    (mismatches are listed for a human look; they are often scorer misreads, sometimes photo mislinks);
  - running share of branching_class 3 (dense mound) by year x size class (first reads);
  - rows with n_raceme_tips = NA (unscored, or uncountable class-3 mounds).
Read-only. Usage:  python3 phenotype_raceme_05_check_scores.py OUTDIR
"""
import collections
import csv
import glob
import os
import sys

if len(sys.argv) != 2:
    sys.exit("usage: phenotype_raceme_05_check_scores.py OUTDIR")
O = sys.argv[1]
ro = {r["rolloutID"]: r for r in csv.DictReader(open(os.path.join(O, "rollout.csv")))}
for label, pat in (("first reads", "score_B*.csv"), ("second reads", "score_R2_*.csv")):
    rows, bad = [], []
    for f in sorted(glob.glob(os.path.join(O, "scores", pat))):
        b = os.path.basename(f)[len("score_"):-4]
        exp = [r["rolloutID"] for r in csv.DictReader(open(os.path.join(O, "batches", f"{b}.csv")))]
        got = list(csv.DictReader(open(f)))
        if [r["pilotID"] for r in got] != exp:
            bad.append((b, "rows/order"))
        rows += got
    if not rows:
        continue
    mm = [(r["pilotID"], r["board_number"], ro[r["pilotID"]]["occurrenceID"]) for r in rows
          if r["board_number"].lstrip("0") != ro[r["pilotID"]]["occurrenceID"]]
    print(f"{label}: {len(rows)} rows; batch problems: {bad}; board mismatches: {mm}")
    print("  tips NA:", [r["pilotID"] for r in rows if r["n_raceme_tips"] in ("", "NA")])
    if label == "first reads":
        c = collections.Counter((ro[r["pilotID"]]["year"], ro[r["pilotID"]]["sizeClass"].lower(),
                                 r["branching_class"] == "3") for r in rows)
        print("  class 3 share:", " ".join(f"{y} {s}: {c[(y, s, True)]}/{c[(y, s, True)] + c[(y, s, False)]}"
                                           for y in ("2025", "2026") for s in ("small", "medium")))
