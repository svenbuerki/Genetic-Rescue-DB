"""Raceme scoring, step 6: load the pilot (v1.0) and rollout (v1.1) scores into the database.

Creates (if missing) and fills:
  - Protocols: one row per method version, with the protocol document, the scripts, the code repository and
    git commit that hold them, and where the raw score files live (new Protocols columns, registered in Terms).
  - InflorescencePhenotyping: one row per scoring read (readType 'first' / 'second'), linked to
    occurrenceID, multimediaID (the photo scored), phenotypingID (that photo's size measurement) and protocolID.
    sourceRecord points back to the exact score file and row.
  - Terms / TableModules entries for the new table and columns; vOccurrenceTraits gains the first-read values.

Value rules: 'NA' or empty -> NULL; tips_capped yes/no -> 1/0. A read with no raceme count whose
branching_class is 1 is a scorer placeholder ("could not score"), so branchingClass is stored as NULL with a
remark (record kept, value missing). A board number that differs from the occurrenceID is noted in remarks.

Pilot reads: PILOT_DIR/scores/score_A*.csv (readType first) and score_B*.csv (second), keyed by
sample.csv. Rollout: ROLLOUT_DIR/scores/score_B###.csv (first) and score_R2_###.csv (second), keyed by
rollout.csv. scoreDeterminedDate = date of the score file.

Usage (dry run unless --apply; back up the DB first):
  python3 phenotype_raceme_08_load_db.py PILOT_DIR ROLLOUT_DIR --commit <git hash> [--apply]
  e.g. PILOT_DIR = SQL_DB/Phenotyping_data/raceme/pilot, ROLLOUT_DIR = SQL_DB/Phenotyping_data/raceme/rollout
"""
import argparse
import csv
import datetime
import glob
import os
import sqlite3
import sys

ap = argparse.ArgumentParser()
ap.add_argument("pilot_dir")
ap.add_argument("rollout_dir")
ap.add_argument("--commit", required=True, help="Genetic-Rescue-DB git commit holding these scripts")
ap.add_argument("--apply", action="store_true")
a = ap.parse_args()

SQL_DB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB = os.path.join(SQL_DB, "LEPA_SQL.db")
REPO = "https://github.com/svenbuerki/Genetic-Rescue-DB"
SCORER = "Claude agent (claude-opus-5-5), blind, read-only"
SCORER_PILOT = "Claude Code agent, blind"

PROTOCOLS = [
    dict(title="Raceme scoring pilot v1.0", version="1.0", date="2026-12-20",
         goal="Test whether raceme (inflorescence axis tip) counts and a branching class can be scored repeatably "
              "from mother-plant field photos: 90 plants (30 small/medium/large, 2025+2026), two blind reads each.",
         doc="Multimedia_pipeline/PHENOTYPE_RACEME_PROTOCOL.md (v1.0 section = scoring rules)",
         scripts="phenotype_raceme_01_select_sample.py; phenotype_raceme_02_analyse.R; phenotype_raceme_08_load_db.py",
         data="LEPA_fieldwork_protocol/SQL_DB/Phenotyping_data/raceme/pilot (sample.csv, scores/score_A*.csv, scores/score_B*.csv)",
         remarks="Scores made by Claude Code agents from the photos alone. 2026 boards show field-written W/H, so "
                 "2026 reads are not fully blind to plant size."),
    dict(title="Raceme scoring rollout v1.1", version="1.1", date="2026-12-20",
         goal="Score every remaining small/medium mother plant with a phenotyping photo (2025+2026): 1,893 first "
              "reads plus a random 10% blind second read (189).",
         doc="Multimedia_pipeline/PHENOTYPE_RACEME_PROTOCOL.md (rollout v1.1 section, incl. verbatim agent instructions)",
         scripts="phenotype_raceme_03_rollout_sample.py; phenotype_raceme_04_render_views.py; "
                 "phenotype_raceme_05_check_scores.py; phenotype_raceme_06_agreement.py; "
                 "phenotype_raceme_07_validation_sheet.py; phenotype_raceme_08_load_db.py",
         data="LEPA_fieldwork_protocol/SQL_DB/Phenotyping_data/raceme/rollout (rollout.csv, batches/, scores/score_B###.csv, scores/score_R2_###.csv)",
         remarks="One agent per 30-photo batch, prepared views only. Second-read agreement: branching class 86% "
                 "(kappa 0.75), raceme tips r = 0.96. Same scoring rules as v1.0; 2026 boards show W/H."),
]

NEW_PROTOCOL_COLS = [
    ("protocolDocument", "Text", "Path (within the code repository) of the document that defines the protocol."),
    ("protocolScripts", "Text", "Scripts that implement the protocol, separated by '; ' (in the folder of protocolDocument)."),
    ("codeRepository", "Text", "URL of the code repository holding protocolDocument and protocolScripts."),
    ("codeCommit", "Text", "Git commit of codeRepository at which the protocol and scripts were used; check it out to reproduce the records."),
    ("dataLocation", "Text", "Where the raw files produced under this protocol are kept (project folder; not public)."),
    ("protocolRemarks", "Text", "Free-text notes on the protocol version (caveats, summary of quality checks)."),
]

TABLE_DEF = """CREATE TABLE InflorescencePhenotyping (
  inflorescenceID     INTEGER PRIMARY KEY AUTOINCREMENT,
  occurrenceID        INTEGER NOT NULL REFERENCES Occurrences(occurrenceID),
  multimediaID        INTEGER REFERENCES Multimedia(multimediaID),
  phenotypingID       INTEGER REFERENCES Phenotyping(phenotypingID),
  protocolID          INTEGER NOT NULL REFERENCES Protocols(protocolID),
  readType            TEXT,
  boardNumberRead     TEXT,
  plantVisible        TEXT,
  nBasalStems         INTEGER,
  nRacemeTips         INTEGER,
  tipsCapped          INTEGER,
  maxBranchOrder      INTEGER,
  branchingClass      INTEGER,
  scoreConfidence     TEXT,
  scoreDeterminedBy   TEXT,
  scoreDeterminedDate TEXT,
  sourceRecord        TEXT,
  remarks             TEXT
)"""

TABLE_TERMS = [
    ("inflorescenceID", "Integer", "Primary key: one row per scoring read of inflorescence architecture from one photo."),
    ("occurrenceID", "Integer", "Foreign key to the scored occurrence (see `Occurrences`)."),
    ("multimediaID", "Integer", "Foreign key to the photo that was scored (see `Multimedia`)."),
    ("phenotypingID", "Integer", "Foreign key to the size measurement made from the same photo (see `Phenotyping`)."),
    ("protocolID", "Integer", "Foreign key to the protocol version, scripts and code commit that produced the read (see `Protocols`)."),
    ("readType", "Text", "'first' = the read used for analysis; 'second' = an independent blind re-read of the same photo, for repeatability; 'human' = a read by a person (validation)."),
    ("boardNumberRead", "Text", "Plant number as read from the photo's whiteboard by the scorer, exactly as written; used only to check that the photo matches the occurrence."),
    ("plantVisible", "Text", "yes / partial / no: whether the whole plant is visible (partial = part out of frame or hidden by board, hand or grass)."),
    ("nBasalStems", "Integer", "Stems arising separately at or near ground level; NULL if the base is hidden."),
    ("nRacemeTips", "Integer", "Visible raceme (fruit-bearing axis) tips, a lower bound; capped at 40 (see tipsCapped). NULL if not countable."),
    ("tipsCapped", "Integer", "1 if more than 40 tips were visible and nRacemeTips was recorded as 40 (right-censored); 0 otherwise."),
    ("maxBranchOrder", "Integer", "0 = unbranched stems; 1 = stems carry branches; 2 = branches carry branches. NULL if not traceable."),
    ("branchingClass", "Integer", "1 = simple (1-3 traceable axes); 2 = branched, axes countable; 3 = dense mound, axes cannot be traced. NULL if the photo could not be scored."),
    ("scoreConfidence", "Text", "Scorer's confidence in nRacemeTips: high / medium / low."),
    ("scoreDeterminedBy", "Text", "Who or what made the read (e.g. Claude agent and model, or a person)."),
    ("scoreDeterminedDate", "Text", "Date the read was made (YYYY-MM-DD)."),
    ("sourceRecord", "Text", "Raw score file and row the read was loaded from (relative to Protocols.dataLocation), e.g. scores/score_B001.csv#R0001."),
    ("remarks", "Text", "Scorer notes and loading notes (placeholder class removed, board number differs, etc.)."),
]

VIEW = """CREATE VIEW vOccurrenceTraits AS
SELECT  o.occurrenceID,
        o.taxonID,
        o.eventID,
        o.locationID,
        o.occurrenceDate,
        p.occurrenceHeight,
        p.occurrenceHeightUnit,
        p.occurrenceCrownSize,
        p.occurrenceCrownSizeUnit,
        p.occurrenceSizeClass,
        p.measurementMethod,
        p.measurementConfidence,
        g.seedQuantityTotal,
        g.nAccessions,
        i.nRacemeTips,
        i.tipsCapped,
        i.branchingClass,
        i.scoreConfidence AS racemeScoreConfidence
FROM Occurrences o
LEFT JOIN Phenotyping p ON p.occurrenceID = o.occurrenceID
LEFT JOIN (
    SELECT occurrenceID,
           SUM(germplasmQuantityEstimate) AS seedQuantityTotal,
           COUNT(*)                        AS nAccessions
    FROM Germplasm
    WHERE occurrenceID IS NOT NULL
    GROUP BY occurrenceID
) g ON g.occurrenceID = o.occurrenceID
LEFT JOIN InflorescencePhenotyping i ON i.inflorescenceID = (
    SELECT MIN(i2.inflorescenceID) FROM InflorescencePhenotyping i2
    WHERE i2.occurrenceID = o.occurrenceID AND i2.readType = 'first'
)"""
VIEW_TERMS = [
    ("nRacemeTips", "Integer", "First-read raceme tip count for the occurrence (from `InflorescencePhenotyping`)."),
    ("tipsCapped", "Integer", "First-read cap flag (1 = more than 40 tips, recorded as 40)."),
    ("branchingClass", "Integer", "First-read branching class (1 simple, 2 branched countable, 3 dense mound)."),
    ("racemeScoreConfidence", "Text", "First-read scorer confidence in nRacemeTips."),
]


def nz(v):
    v = (v or "").strip()
    return None if v in ("", "NA") else v


def to_int(v):
    v = nz(v)
    return None if v is None else int(v)


def file_date(path):
    return datetime.date.fromtimestamp(os.path.getmtime(path)).isoformat()


con = sqlite3.connect(DB)
cur = con.cursor()
mm = {ident: mid for mid, ident in cur.execute("SELECT multimediaID, identifier FROM Multimedia")}
ph = {}
for pid, occ, mid in cur.execute("SELECT phenotypingID, occurrenceID, multimediaID FROM Phenotyping"):
    ph.setdefault((occ, mid), []).append(pid)


def collect(key_csv, id_col, score_files, read_type, protocol_key, data_dir, scorer):
    key = {r[id_col]: r for r in csv.DictReader(open(key_csv))}
    out = []
    for f in score_files:
        rel = os.path.relpath(f, data_dir)
        d = file_date(f)
        for r in csv.DictReader(open(f)):
            k = key[r["pilotID"]]
            occ, img = int(k["occurrenceID"]), k["image"]
            mid = mm.get(img)
            pids = ph.get((occ, mid), [])
            tips, cls = to_int(r["n_raceme_tips"]), to_int(r["branching_class"])
            rem = [nz(r["notes"])] if nz(r["notes"]) else []
            if tips is None and cls == 1:
                cls = None
                rem.append("loader: no raceme count and branching_class 1 = scorer placeholder (could not score); class not loaded")
            board = nz(r["board_number"])
            if board is not None and board.lstrip("0") != str(occ):
                rem.append(f"loader: board number read '{board}' differs from occurrenceID {occ} (scorer misread or board error; photo link checked 2026-12-20, see PIPELINE_LOG)")
            capped = nz(r["tips_capped"])
            out.append(dict(
                occurrenceID=occ, multimediaID=mid, phenotypingID=pids[0] if len(pids) == 1 else None,
                protocol=protocol_key, readType=read_type, boardNumberRead=board, plantVisible=nz(r["plant_visible"]),
                nBasalStems=to_int(r["n_basal_stems"]), nRacemeTips=tips,
                tipsCapped=None if capped is None else int(capped.lower() == "yes"),
                maxBranchOrder=to_int(r["max_branch_order"]), branchingClass=cls,
                scoreConfidence=nz(r["confidence"]), scoreDeterminedBy=scorer, scoreDeterminedDate=d,
                sourceRecord=f"{rel}#{r['pilotID']}", remarks="; ".join(rem) or None, _npids=len(pids)))
    return out


P, R = a.pilot_dir, a.rollout_dir
rows = []
rows += collect(f"{P}/sample.csv", "pilotID", sorted(glob.glob(f"{P}/scores/score_A*.csv")), "first", 0, P, SCORER_PILOT)
rows += collect(f"{P}/sample.csv", "pilotID", sorted(glob.glob(f"{P}/scores/score_B*.csv")), "second", 0, P, SCORER_PILOT)
rows += collect(f"{R}/rollout.csv", "rolloutID", sorted(glob.glob(f"{R}/scores/score_B[0-9]*.csv")), "first", 1, R, SCORER)
rows += collect(f"{R}/rollout.csv", "rolloutID", sorted(glob.glob(f"{R}/scores/score_R2_*.csv")), "second", 1, R, SCORER)

# ---- checks
from collections import Counter
print("reads:", Counter((("pilot", "rollout")[x["protocol"]], x["readType"]) for x in rows))
print("missing multimediaID:", sum(x["multimediaID"] is None for x in rows))
print("phenotypingID not unique / missing:", Counter(x["_npids"] for x in rows if x["_npids"] != 1))
firsts = Counter(x["occurrenceID"] for x in rows if x["readType"] == "first")
print("occurrences with first read:", len(firsts), "; with >1 first read:", [o for o, n in firsts.items() if n > 1])
print("placeholder class removed:", [x["sourceRecord"] for x in rows if x["remarks"] and "placeholder" in x["remarks"]])
print("board differs:", [x["sourceRecord"] for x in rows if x["remarks"] and "differs" in x["remarks"]])
print("dates:", Counter(x["scoreDeterminedDate"] for x in rows))
print("example:", {k: v for k, v in rows[-1].items() if not k.startswith("_")})
if not a.apply:
    sys.exit("dry run: nothing written (add --apply)")

# ---- schema
cols = [c[1] for c in cur.execute("PRAGMA table_info(Protocols)")]
for c, _, _ in NEW_PROTOCOL_COLS:
    if c not in cols:
        cur.execute(f"ALTER TABLE Protocols ADD COLUMN {c} TEXT")
if not cur.execute("SELECT 1 FROM sqlite_master WHERE name='InflorescencePhenotyping'").fetchone():
    cur.execute(TABLE_DEF)
if cur.execute("SELECT COUNT(*) FROM InflorescencePhenotyping").fetchone()[0]:
    sys.exit("InflorescencePhenotyping already has rows: not loading twice")
cur.execute("DROP VIEW IF EXISTS vOccurrenceTraits")
cur.execute(VIEW)

# ---- documentation tables
tid = cur.execute("SELECT tableID FROM TableModules WHERE tableName='InflorescencePhenotyping'").fetchone()
if tid is None:
    tid = cur.execute("SELECT MAX(tableID) + 1 FROM TableModules").fetchone()[0]
    cur.execute("INSERT INTO TableModules (tableID, tableName, tableModule, definition) VALUES (?,?,?,?)",
                (tid, "InflorescencePhenotyping", "Demography",
                 "Stores image-based scores of inflorescence architecture (raceme tip count, branching class) of "
                 "individual occurrences, one row per scoring read (first read, blind second read, human read), "
                 "each linked to the photo (`Multimedia`), its size measurement (`Phenotyping`) and the protocol "
                 "version, scripts and code commit that produced it (`Protocols`). Added 2026-12-20."))
else:
    tid = tid[0]
protocols_tid = cur.execute("SELECT tableID FROM TableModules WHERE tableName='Protocols'").fetchone()[0]
traits_tid = None
added = f" Added {datetime.date.today().isoformat()}."


def add_term(table_id, table, term, dtype, definition):
    if cur.execute("SELECT 1 FROM Terms WHERE tableName=? AND term=?", (table, term)).fetchone():
        return
    nid = cur.execute("SELECT MAX(termID) + 1 FROM Terms").fetchone()[0]
    cur.execute("INSERT INTO Terms (termID, tableID, tableName, term, dataType, standard, definitionDB) "
                "VALUES (?,?,?,?,?,?,?)", (nid, table_id, table, term, dtype, "Local", definition + added))


for term, dtype, d in TABLE_TERMS:
    add_term(tid, "InflorescencePhenotyping", term, dtype, d)
for term, dtype, d in NEW_PROTOCOL_COLS:
    add_term(protocols_tid, "Protocols", term, dtype, d)
for term, dtype, d in VIEW_TERMS:
    add_term(traits_tid, "vOccurrenceTraits", term, dtype, d)

# ---- protocols + reads
pids = []
for p in PROTOCOLS:
    cur.execute("INSERT INTO Protocols (protocolTitle, protocolGoal, prtocolVersion, personID, submissionDate, "
                "protocolDocument, protocolScripts, codeRepository, codeCommit, dataLocation, protocolRemarks) "
                "VALUES (?,?,?,?,?,?,?,?,?,?,?)",
                (p["title"], p["goal"], p["version"], 1, p["date"], p["doc"], p["scripts"], REPO, a.commit,
                 p["data"], p["remarks"]))
    pids.append(cur.lastrowid)
fields = ["occurrenceID", "multimediaID", "phenotypingID", "protocolID", "readType", "boardNumberRead",
          "plantVisible", "nBasalStems", "nRacemeTips", "tipsCapped", "maxBranchOrder", "branchingClass",
          "scoreConfidence", "scoreDeterminedBy", "scoreDeterminedDate", "sourceRecord", "remarks"]
for x in rows:
    x["protocolID"] = pids[x["protocol"]]
    cur.execute(f"INSERT INTO InflorescencePhenotyping ({','.join(fields)}) VALUES ({','.join('?' * len(fields))})",
                [x[f] for f in fields])
con.commit()
print("applied:", len(rows), "reads; protocolIDs", pids, "; tableID", tid)
