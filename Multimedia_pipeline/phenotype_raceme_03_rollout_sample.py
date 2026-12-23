"""Raceme rollout, step 1: list every small/medium mother-plant photo to score (PHENOTYPE_RACEME_PROTOCOL.md).

Scope: every Phenotyping record with an image and size class small or medium (case-insensitive),
2025 and 2026, with or without germplasm. Large plants and records without a size class are left out.
The 90 plants of the inflorescence pilot are kept in rollout.csv (pilot=yes) but not re-scored.
Read-only access to LEPA_SQL.db.

Outputs in OUTDIR:
  rollout.csv          full table: rolloutID, occurrenceID, sizeClass, year, metadata, image_path, pilot, pilotID,
                       batch, second_read (the ~10% random subset scored a second time, independently)
  rollout_blind.csv    rolloutID + image_path only, shuffled; this is all the scorers see
  batches/<batch>.csv  ~30 images per first-read batch, and R2_<batch>.csv for the second reads
  scores/              empty; scorers write score_<batch>.csv and score_R2_<batch>.csv here
Usage:  python3 SQL_DB/Multimedia_pipeline/phenotype_raceme_03_rollout_sample.py OUTDIR PILOT_SAMPLE_CSV
        e.g. OUTDIR = SQL_DB/Phenotyping_data/raceme/rollout, PILOT_SAMPLE_CSV = SQL_DB/Phenotyping_data/raceme/pilot/sample.csv
"""
import csv
import os
import random
import sqlite3
import sys

if len(sys.argv) != 3:
    sys.exit("usage: phenotype_raceme_03_rollout_sample.py OUTDIR PILOT_SAMPLE_CSV")
OUTDIR, PILOT = sys.argv[1], sys.argv[2]
SQL_DB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB = os.path.join(SQL_DB, "LEPA_SQL.db")
IMG_DIR = os.path.join(SQL_DB, "Multimedia_main")
BATCH = 30
SECOND_READ = 0.10
SEED = 20261220

con = sqlite3.connect(f"file:{DB}?mode=ro", uri=True)
rows = con.execute("""
    SELECT p.occurrenceID, lower(p.occurrenceSizeClass), m.fileYear, p.occurrenceCrownSize, p.occurrenceHeight,
           o.eventID, o.locationID, t.seedQuantityTotal, t.nAccessions, m.identifier
    FROM Phenotyping p
    JOIN Multimedia m USING (multimediaID)
    JOIN Occurrences o ON o.occurrenceID = p.occurrenceID
    LEFT JOIN vOccurrenceTraits t ON t.occurrenceID = p.occurrenceID
    WHERE lower(p.occurrenceSizeClass) IN ('small', 'medium') AND m.fileYear IN ('2025', '2026')
    ORDER BY p.occurrenceID
""").fetchall()
cols = ["occurrenceID", "sizeClass", "year", "crown_cm", "height_cm", "eventID", "locationID",
        "seed_yield", "nAccessions", "image"]
rows = [dict(zip(cols, r)) for r in rows]
missing = [r for r in rows if not os.path.exists(os.path.join(IMG_DIR, r["image"]))]
rows = [r for r in rows if os.path.exists(os.path.join(IMG_DIR, r["image"]))]
pilot = {r["occurrenceID"]: r["pilotID"] for r in csv.DictReader(open(PILOT))}

rng = random.Random(SEED)
rng.shuffle(rows)
for i, r in enumerate(rows, 1):
    r["rolloutID"] = f"R{i:04d}"
    r["image_path"] = os.path.join(IMG_DIR, r["image"])
    r["pilotID"] = pilot.get(str(r["occurrenceID"]), "")
    r["pilot"] = "yes" if r["pilotID"] else "no"
to_score = [r for r in rows if r["pilot"] == "no"]
for i, r in enumerate(to_score):
    r["batch"] = f"B{i // BATCH + 1:03d}"
second = set(r["rolloutID"] for r in rng.sample(to_score, round(SECOND_READ * len(to_score))))
r2 = [r for r in to_score if r["rolloutID"] in second]
for i, r in enumerate(r2):
    r["second_read"] = f"R2_{i // BATCH + 1:03d}"

os.makedirs(os.path.join(OUTDIR, "batches"), exist_ok=True)
os.makedirs(os.path.join(OUTDIR, "scores"), exist_ok=True)
head = ["rolloutID"] + cols + ["image_path", "pilot", "pilotID", "batch", "second_read"]
with open(os.path.join(OUTDIR, "rollout.csv"), "w", newline="") as fh:
    w = csv.DictWriter(fh, head, extrasaction="ignore", lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
with open(os.path.join(OUTDIR, "rollout_blind.csv"), "w", newline="") as fh:
    w = csv.writer(fh, lineterminator="\n")
    w.writerow(["rolloutID", "image_path"])
    w.writerows([(r["rolloutID"], r["image_path"]) for r in to_score])
for key in ("batch", "second_read"):
    groups = {}
    for r in to_score:
        if r.get(key):
            groups.setdefault(r[key], []).append(r)
    for b, rs in groups.items():
        with open(os.path.join(OUTDIR, "batches", f"{b}.csv"), "w", newline="") as fh:
            w = csv.writer(fh, lineterminator="\n")
            w.writerow(["rolloutID", "image_path"])
            w.writerows([(r["rolloutID"], r["image_path"]) for r in rs])
n_b = len({r["batch"] for r in to_score})
n_r2 = len({r["second_read"] for r in r2})
print(f"{len(rows)} plants ({len(rows) - len(to_score)} pilot, kept but not re-scored); "
      f"{len(to_score)} to score in {n_b} batches; second read {len(r2)} in {n_r2} batches; "
      f"{len(missing)} without an image file")
