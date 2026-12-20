"""Inflorescence-architecture pilot, step 1: draw a stratified sample of mother-plant photos.

90 plants = 3 size classes x 2 years (2025, 2026) x 15, each with a phenotyping photo, crown width
and a seed-yield estimate (one germplasm accession). Read-only access to LEPA_SQL.db.
Outputs: sample.csv (with metadata, for analysis) and sample_blind.csv (image paths + a pilot ID
only, given to the scorers so they do not see plant size or yield).
Moved 2026-12-20 from LEPA_bet-hedging/Inflorescence_pilot/01_select_sample.py so that all phenotyping
scripts live in SQL_DB/Multimedia_pipeline/ (next to 03_phenotype.py). The pilot's data stay in OUTDIR.
Usage:  python3 SQL_DB/Multimedia_pipeline/phenotype_raceme_01_select_sample.py OUTDIR
        OUTDIR (required) is the pilot's data folder, e.g. LEPA_bet-hedging/Inflorescence_pilot.
        Never point it at an existing pilot folder: it overwrites sample.csv.
"""
import csv
import os
import random
import sqlite3
import sys

SQL_DB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB = os.path.join(SQL_DB, "LEPA_SQL.db")
IMG_DIR = os.path.join(SQL_DB, "Multimedia_main")
if len(sys.argv) != 2:
    sys.exit("usage: phenotype_raceme_01_select_sample.py OUTDIR   (e.g. LEPA_bet-hedging/Inflorescence_pilot)")
OUTDIR = sys.argv[1]
N_PER_STRATUM = 15
SEED = 20261220

con = sqlite3.connect(f"file:{DB}?mode=ro", uri=True)
rows = con.execute("""
    SELECT p.occurrenceID, lower(p.occurrenceSizeClass) AS sizeClass, p.occurrenceCrownSize,
           p.occurrenceHeight, m.identifier, m.fileYear, o.eventID, o.locationID,
           t.seedQuantityTotal, t.nAccessions
    FROM Phenotyping p
    JOIN Multimedia m USING (multimediaID)
    JOIN Occurrences o ON o.occurrenceID = p.occurrenceID
    JOIN vOccurrenceTraits t ON t.occurrenceID = p.occurrenceID
    WHERE lower(p.occurrenceSizeClass) IN ('small','medium','large')
      AND m.fileYear IN ('2025','2026')
      AND t.nAccessions = 1 AND t.seedQuantityTotal > 0
      AND p.occurrenceCrownSize IS NOT NULL
""").fetchall()
cols = ["occurrenceID", "sizeClass", "crown_cm", "height_cm", "image", "year", "eventID",
        "locationID", "seed_yield", "nAccessions"]
rows = [dict(zip(cols, r)) for r in rows if os.path.exists(os.path.join(IMG_DIR, r[4]))]

rng = random.Random(SEED)
sample = []
for year in ("2025", "2026"):
    for sc in ("small", "medium", "large"):
        pool = [r for r in rows if r["year"] == year and r["sizeClass"] == sc]
        print(f"{year} {sc}: {len(pool)} eligible")
        sample += rng.sample(pool, N_PER_STRATUM)

rng.shuffle(sample)  # blind order: size class and year not grouped
for i, r in enumerate(sample, 1):
    r["pilotID"] = f"P{i:03d}"
    r["image_path"] = os.path.join(IMG_DIR, r["image"])

with open(os.path.join(OUTDIR, "sample.csv"), "w", newline="") as fh:
    w = csv.DictWriter(fh, ["pilotID"] + cols + ["image_path"], lineterminator="\n")
    w.writeheader()
    w.writerows(sample)
with open(os.path.join(OUTDIR, "sample_blind.csv"), "w", newline="") as fh:
    w = csv.writer(fh, lineterminator="\n")
    w.writerow(["pilotID", "image_path"])
    w.writerows([(r["pilotID"], r["image_path"]) for r in sample])
print(f"wrote {len(sample)} plants")
