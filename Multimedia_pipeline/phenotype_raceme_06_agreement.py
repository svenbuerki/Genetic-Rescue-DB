"""Raceme rollout, step 4: agreement between first reads (score_B*) and blind second reads (score_R2_*).

Reports branching_class agreement, confusion counts and Cohen's kappa (overall and by year), and for
n_raceme_tips the Pearson and rank correlations, median absolute difference and share within 20 % or 2 tips.
Read-only. Usage:  python3 phenotype_raceme_06_agreement.py OUTDIR
"""
import collections
import csv
import glob
import os
import statistics as st
import sys

if len(sys.argv) != 2:
    sys.exit("usage: phenotype_raceme_06_agreement.py OUTDIR")
O = sys.argv[1]
ro = {r["rolloutID"]: r for r in csv.DictReader(open(os.path.join(O, "rollout.csv")))}


def load(pat):
    return {r["pilotID"]: r for f in sorted(glob.glob(os.path.join(O, "scores", pat))) for r in csv.DictReader(open(f))}


a, b = load("score_B*.csv"), load("score_R2_*.csv")
ids = [k for k in b if k in a]
n = len(ids)
print("pairs", n)
cm = collections.Counter((a[k]["branching_class"], b[k]["branching_class"]) for k in ids)
agree = sum(v for (x, y), v in cm.items() if x == y)
print("branching_class agreement %d/%d = %.0f%%" % (agree, n, 100 * agree / n))
print("confusion (first, second):", dict(sorted(cm.items())))
cats = sorted({c for p in cm for c in p})
pe = sum(sum(v for (x, _), v in cm.items() if x == c) * sum(v for (_, y), v in cm.items() if y == c) for c in cats) / n / n
print("kappa %.2f" % ((agree / n - pe) / (1 - pe)))
t = [(int(a[k]["n_raceme_tips"]), int(b[k]["n_raceme_tips"])) for k in ids
     if a[k]["n_raceme_tips"].isdigit() and b[k]["n_raceme_tips"].isdigit()]
x, y = zip(*t)
rank = lambda v: [sorted(v).index(i) for i in v]
print("tip pairs %d; pearson r %.2f; rank r %.2f" % (len(t), st.correlation(x, y), st.correlation(rank(x), rank(y))))
print("median |diff| %.1f; within 20%% or 2 tips: %d/%d" % (st.median(abs(i - j) for i, j in t),
      sum(abs(i - j) <= max(2, .2 * max(i, j)) for i, j in t), len(t)))
for yr in ("2025", "2026"):
    s = [k for k in ids if ro[k]["year"] == yr]
    print(yr, "class agreement %d/%d" % (sum(a[k]["branching_class"] == b[k]["branching_class"] for k in s), len(s)))
