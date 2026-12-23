# Raceme phenotyping protocol: inflorescence architecture from mother-plant photos

*Versions: pilot v1.0 and rollout v1.1, both run 2026-12-20. Full description rewritten 2026-12-22. The scoring rules (§6) and the agent instructions (§7) are word for word the text the scorers used. The exact protocol and scripts used are kept at commit `65a8e78` of this repository (see §10).*

This document describes how the number of racemes (flowering and fruiting axes) of slickspot peppergrass (*Lepidium papilliferum*) mother plants is scored from the existing field photos, checked, and stored in the LEPA database. It also explains how to trace any value in the database back to its photo, score file, protocol and code, and how to run the procedure again.

---

## 1. Purpose and what is measured

*L. papilliferum* carries its flowers in compound open racemes. Every stem and branch ends in a raceme: a spike-like axis that opens its flowers from the bottom up over several weeks and then carries the fruits (silicles). Each raceme is therefore a separate **mating window through time**. Counting racemes gives the number of reproductive units per mother plant, a trait that plant size (crown width, height) predicts only loosely.

The protocol records, for each photographed mother plant:

| Trait | Database field | Use |
|---|---|---|
| Visible raceme tips (capped at 40) | `nRacemeTips`, `tipsCapped` | **main trait**; a lower bound |
| Branching class (1 simple, 2 branched but countable, 3 dense mound) | `branchingClass` | **main trait**; marks plants whose count is unreliable |
| Whole plant in view? | `plantVisible` | quality flag |
| Scorer confidence in the count | `scoreConfidence` | quality flag |
| Stems from the base, maximum branch order | `nBasalStems`, `maxBranchOrder` | recorded but **not reliable** from photos (pilot, §8); not for analysis |

## 2. Overview

```
LEPA_SQL.db (Phenotyping + Multimedia + Occurrences)          read-only
      │  01 (pilot) / 03 (rollout): select, shuffle, batch, pick second reads
      ▼
sample / rollout tables  ──►  blind batch lists (ID + image path only)
      │  04: prepare views (whole photo, zoom), in waves, under `nice`
      ▼
Claude agents, one per batch, read-only  ──►  score_<batch>.csv
      │  05: check each wave · 06: first vs second read agreement · 07: human validation sheet
      ▼
08: load into InflorescencePhenotyping + Protocols (+ Terms, TableModules, vOccurrenceTraits)
```

All scripts are in this folder (`SQL_DB/Multimedia_pipeline/`). The raw data (samples, batch lists, score files) are in `SQL_DB/Phenotyping_data/raceme/` and are **not** in the public repository (§11).

## 3. Inputs

- **Photos:** the mother-plant phenotyping photos in `SQL_DB/Multimedia_main/` (linked through `Multimedia`). Each shows one plant in front of a whiteboard with the plant number, the date and two rulers. Photos are taken at fruiting (June–July).
  - 2025 photos are mostly small (about 1300 px wide). The 2025 boards show the plant number and date only.
  - 2026 photos are 6000 px. The 2026 boards also carry the field-written width and height (W/H) of the plant.
- **Size and size class:** `Phenotyping` (one row per photo measurement: `occurrenceSizeClass`, `occurrenceCrownSize`, `occurrenceHeight`).
- **Seed yield (for the sample tables only, never shown to scorers):** `vOccurrenceTraits` (`seedQuantityTotal`, `nAccessions`).

The scripts open the database read-only (`mode=ro`). Only script 08 writes to it.

## 4. Sampling

### 4.1 Pilot v1.0 (`phenotype_raceme_01_select_sample.py`)

- **Eligible plants:** a `Phenotyping` row with a photo file, size class small, medium or large, year 2025 or 2026, crown width recorded, exactly one germplasm accession and seed yield above 0.
- **Sample:** 15 plants at random in each of 3 size classes × 2 years = **90 plants** (seed `20261220`), then shuffled so year and size are mixed. Each plant gets a pilot ID (P001–P090).
- **Outputs:** `sample.csv` (with metadata, for analysis) and `sample_blind.csv` (pilot ID and image path only, for scorers).
- **Reads:** every photo was scored twice, independently. Read A is the batches `batch_A1–A3`, loaded as `readType` 'first'. Read B is the batches `batch_B1–B3`, in a different order and by different agents, loaded as 'second'.
- **Do not re-run** script 01 over an existing `sample.csv`. The database has grown since, so the metadata would change.

### 4.2 Rollout v1.1 (`phenotype_raceme_03_rollout_sample.py`)

- **Scope:** every `Phenotyping` row with a photo file and size class **small or medium**, 2025 and 2026, with or without germplasm.
  - **Large plants are left out.** In the pilot only 13–33 % of them could be counted; most are dense mounds.
  - Rows without a size class are also left out.
- **Pilot plants:** the 60 small/medium pilot plants are kept in `rollout.csv` (`pilot` = yes, with their pilot ID) but not scored again.
- **To score:** **1,893 plants**:

  | Year | Small | Medium |
  |---|---|---|
  | 2025 | 372 | 226 |
  | 2026 | 464 | 831 |

- **Order and batches:** the rows are shuffled (seed `20261220`) and given rollout IDs (R0001…). Plants to score are cut into batches of 30 (B001–B064).
- **Second reads:** a random 10 % (**189 plants**, same random generator) is scored again, blind, in batches R2_001–R2_007.
- **Outputs:**
  - `rollout.csv`: full table with metadata, pilot flag, batch and second-read batch.
  - `rollout_blind.csv`: rollout ID and image path only.
  - `batches/B###.csv` and `batches/R2_###.csv`: rollout ID and image path only.
  - an empty `scores/` folder.

## 5. Scorers, blinding and machine load

- **Scorers.** One Claude agent (model `claude-opus-5-5`) scores each batch.
  - The pilot used Claude Code agents.
  - The agents may use **only** the Read tool, to see the protocol, the batch list and the prepared views, and the Write tool, to write one score file. No shell, Python or image tools.
  - Second-read agents may not open the `scores/` folder.
  - The verbatim instructions are in §7.
- **Blinding.** Scorers see an ID and the photo only, never size class, measurements, location or seed yield.
  - **Caveat:** the 2026 boards show W/H, so 2026 reads are not fully blind to plant size. 2025 is the fully blind subset.
- **Views (rollout).** `phenotype_raceme_04_render_views.py` writes, for each plant in a batch:
  - `<ID>_full.jpg`: the whole photo, EXIF-oriented, longest side 1600 px.
  - `<ID>_zoom.jpg`: only when the photo's longest side is over 2500 px (the 2026 camera). It crops 12–88 % across and 38–100 % down, where the plant stands in front of the board, then resizes to 1600 px.
  - Scorers open at most these 2 views and never the original.
  - The pilot agents made their own views with ImageMagick, following §6.
- **Machine load.** Work in waves of about 4 batches.
  - Render the views for a wave under `nice -n 15` in a scratch folder.
  - Run 4 agents in parallel.
  - Check the wave (script 05), then delete the views before the next wave.

## 6. Scoring rules (as given to the scorers)

**Goal.** Score, from the existing field photos of slickspot peppergrass (*Lepidium papilliferum*) mother plants, how many flowering axes and racemes each plant has. Each raceme is a separate mating window through time, so the count approximates the number of reproductive units per mother.

**Scorers are blind.** Score from the image alone. You get a pilot ID and an image path, not the plant's size or seed yield. Two scorers score every image independently, so do not discuss or compare.

### The plant and the photo

- Each photo shows one plant in front of a whiteboard with a handwritten 4-digit plant number (top left), a date (top right) and two rulers. Plants are photographed at fruiting (June–July): racemes carry rounded, flattened fruits (silicles), sometimes a few flowers at the tip.
- **The inflorescence is a compound open raceme.** Each axis ends in a raceme: an unbranched spike-like cluster of fruits on short stalks, crowded at the tip. Racemes sit at the ends of the main stem and of every branch.
- Stems often arise several together from the base ("stems several from base"); each stem branches in its upper part.
- Ignore other plants: grasses (cheatgrass, with awned spikelets), and neighbouring peppergrass plants that are not the focal plant directly in front of the board. If two plants touch, score only the one centred on the board; note it.

### How to look at the image

Use ImageMagick and **always** `-auto-orient` (some photos are stored rotated):

```bash
# whole view
magick IMG -auto-orient -resize 1600x1600 /path/to/scratch/PXXX_full.jpg
# zoom on the plant (adjust the geometry; WxH+X+Y in pixels of the auto-oriented image)
magick IMG -auto-orient info:            # prints the oriented size
magick IMG -auto-orient -crop 2400x2000+1500+3200 -resize 1600x1600 /path/to/scratch/PXXX_zoom.jpg
```

2025 photos are mostly small (1300 px wide): a zoom will not add detail. 2026 photos are 6000 px: zoom on the plant before counting. Look at a maximum of 3 views per image.

*(Rollout v1.1: this step is replaced by the prepared views of §5; scorers do not run ImageMagick.)*

### What to record (one row per image)

| Column | Values | Rule |
|---|---|---|
| `pilotID` | e.g. P001 | from the list |
| `board_number` | the 4-digit plant number written on the board, or `NA` | used only to check image alignment |
| `plant_visible` | `yes` / `partial` / `no` | `partial` = part of the plant out of frame or hidden by the board, hand or grass |
| `n_basal_stems` | integer or `NA` | stems arising separately at or near ground level. `NA` if the base is hidden |
| `n_raceme_tips` | integer, or `NA` | count every visible raceme (fruit-bearing axis tip). Count each distinct cluster once. If you would need to count more than 40, record `40` and set `tips_capped = yes` |
| `tips_capped` | `yes` / `no` | |
| `max_branch_order` | `0` / `1` / `2` / `NA` | 0 = unbranched stem(s), each ending in a single raceme; 1 = stems carry branches; 2 = branches carry branches. `NA` if not traceable |
| `branching_class` | `1` / `2` / `3` | 1 = simple: 1–3 axes, every axis traceable. 2 = branched, axes separable and countable. 3 = dense mound: axes overlap and cannot be traced or counted reliably |
| `confidence` | `high` / `medium` / `low` | your confidence in `n_raceme_tips` |
| `notes` | free text, no commas | e.g. "two plants touching", "base hidden by grass", "image blurred" |

Counts are of **visible** axes: a side view hides some, so they are lower bounds. Do not guess hidden racemes.

**Board number (v1.1).** Record exactly as written (2025 boards may have 3 digits). From batch B061 on: if a digit is hidden, write `NA` rather than guess.

### Output

CSV with exactly this header, one row per assigned image, in the order given:

```
pilotID,board_number,plant_visible,n_basal_stems,n_raceme_tips,tips_capped,max_branch_order,branching_class,confidence,notes
```

In the rollout the `pilotID` column holds the rollout ID (R####).

## 7. Agent instructions (v1.1, verbatim apart from the batch name)

> You are scoring inflorescence architecture of Lepidium papilliferum mother plants from photos. STRICT RULES: use ONLY the Read tool (to view the protocol, batch list and images) and the Write tool to write ONE output file. Do NOT use Bash, Python, ImageMagick or any other tool, and modify no other file. [second reads only:] Do NOT open anything in the scores/ folder.
>
> 1. Read the protocol: …/SQL_DB/Multimedia_pipeline/PHENOTYPE_RACEME_PROTOCOL.md. Follow it exactly, EXCEPT the "How to look at the image" ImageMagick commands: the views are already prepared for you (see 3).
> 2. Read your batch list: …/Raceme_rollout/batches/<BATCH>.csv (columns rolloutID, image_path). You are blind: score from the image only.
> 3. For each rolloutID, Read VIEWS_DIR/<rolloutID>_full.jpg (whole photo, auto-oriented) and, when it exists, <rolloutID>_zoom.jpg (the lower-middle part of the photo where the plant stands in front of the board, higher resolution). Do not open the original image_path. At most these 2 views per plant.
> 4. Use the protocol's `pilotID` column for the rolloutID (header stays exactly as the protocol says). Record board_number (the plant number written on the board, top left, exactly as written — 2025 boards may have only 3 digits; [from B061:] if a digit is hidden, write NA rather than guessing) for every image, or NA. Priority fields: n_raceme_tips and branching_class; fill the other columns as well as you can.
>
> Write the CSV (exact protocol header, one row per batch row, in batch order, "\n" line endings, no commas inside notes) to: …/Raceme_rollout/scores/score_<BATCH>.csv. Final message: number of rows written, how many class 3, how many board_number NA, and any image you could not score.

(The folder `…/Raceme_rollout/` was the rollout data folder at the time. It is now `SQL_DB/Phenotyping_data/raceme/rollout/`, §11.)

## 8. Quality control

### 8.1 Every wave (`phenotype_raceme_05_check_scores.py OUTDIR`)

Run after each wave, for first and second reads:

1. **Rows.** Each score file has exactly the rows of its batch, in batch order. An agent's own report of its counts is not trusted; the check uses the file.
2. **Board number vs linked plant.** The number the scorer read on the board is compared with the `occurrenceID` the photo is linked to. Each mismatch is looked at by a person on the photo. Rollout outcome:
   - **Scorer misreads, link correct:** R0589, R0906, R0988, R1778.
   - **Crew board error, link correct:** R1238. The board was labelled with the neighbouring plant's number; the event and W/H on the board match the linked plant. A remark was added to that `Multimedia` row.
   - **Edited photo, link kept:** R0691. A number was added to the photo digitally; the date and site on the board match the linked plant.

   Every mismatch keeps its read. The loader adds a remark with the number read.
3. **Unscored rows.** Rows with `n_raceme_tips` = NA are listed. They are either a genuine uncountable mound (class 3) or a placeholder, where the agent wrote class 1 but did not score. Placeholders: rollout R0498, R0516, R0874, R0882, R0892, R0988, R1213, and pilot P064.
4. **Class-3 share** by year × size class, to catch a drifting scorer.

### 8.2 Agreement between reads (`phenotype_raceme_06_agreement.py OUTDIR`)

It compares first and blind second reads of the same plant. It reports:
- branching-class agreement, the confusion table and Cohen's kappa, overall and by year;
- for raceme tips, Pearson and rank correlation, the median absolute difference, and the share of reads within 20 % or 2 tips.

| | Pilot (A vs B, n = 90) | Rollout (first vs second, n = 189) |
|---|---|---|
| Branching class | 93 % exact, weighted κ 0.88 | 86 % exact, κ 0.75 (most disagreements: 2 → 3) |
| Raceme tips | ICC 0.94 (log scale, countable plants) | r 0.96, rank r 0.97, median difference 1 tip, 159/189 within ±20 % or ±2 |
| Stems from base | ICC 0.51 (0.24 in 2025) | not used |
| Branch order | κ 0.68 | not used |

Stems from the base and branch order are not repeatable enough from photos and are not used in analyses.

### 8.3 Human validation (`phenotype_raceme_07_validation_sheet.py OUTDIR`)

The agents agree with each other, but that does not show they are right. A person therefore scores 30 photos blind, using the same rules (§6).
- The photos are drawn from scored first reads (seed `20261221`), by year × size class: 2025 small 8, 2025 medium 7, 2026 small 7, 2026 medium 8.
- Each stratum includes 1–2 agent class-3 plants.
- `human_validation_sheet.csv` lists the rollout ID and image path, with empty score columns; the agent scores are not shown.
- **Status (2026-12-22):** not yet scored. Once done, the reads are loaded as `readType` 'human'.

### 8.4 Results of the rollout first reads

| Year, size | Plants | Class 3 (dense mound) |
|---|---|---|
| 2025 small | 372 | 104 (28 %) |
| 2025 medium | 226 | 111 (49 %) |
| 2026 small | 464 | 69 (15 %) |
| 2026 medium | 831 | 363 (44 %) |

- Counts capped at 40: 166.
- `plant_visible` partial: 382.
- Confidence: 1,129 low, 723 medium, 41 high.

## 9. Loading into the database (`phenotype_raceme_08_load_db.py`)

```bash
cp LEPA_SQL.db LEPA_SQL.db.bak-<label>-<date>          # always back up first
python3 Multimedia_pipeline/phenotype_raceme_08_load_db.py PILOT_DIR ROLLOUT_DIR --commit <git hash>          # dry run
python3 Multimedia_pipeline/phenotype_raceme_08_load_db.py PILOT_DIR ROLLOUT_DIR --commit <git hash> --apply  # write
```

The script refuses to run if `InflorescencePhenotyping` already has rows. It does the following:

- **`Protocols`:** adds one row per method version (1 = pilot v1.0, 2 = rollout v1.1). Each row records:
  - `protocolDocument`: this file;
  - `protocolScripts`;
  - `codeRepository` and `codeCommit`: the git commit holding that document and those scripts;
  - `dataLocation`: the folder with the raw score files;
  - `protocolRemarks`.

  These six columns (`protocolDocument` to `protocolRemarks`) were added to `Protocols` for this protocol and are registered in `Terms`.
- **`InflorescencePhenotyping`:** one row per read.
  - `readType`: 'first' is the read used for analysis; 'second' is a blind re-read, for agreement checks only.
  - Links: `occurrenceID`, `multimediaID` (the photo scored), `phenotypingID` (that photo's size measurement) and `protocolID`.
- **Value rules:**
  - 'NA' or empty becomes NULL.
  - `tips_capped` yes/no becomes 1/0.
  - A placeholder (no count, class 1) is kept with `branchingClass` NULL and a remark. The record is kept and the value is missing.
  - A board number that differs from the `occurrenceID` is kept in `boardNumberRead`, with a remark.
- **Provenance fields:**
  - `scoreDeterminedBy`: the agent and model, e.g. "Claude agent (claude-opus-5-5), blind, read-only".
  - `scoreDeterminedDate`: the date of the score file.
  - `sourceRecord`: the score file and row, relative to `dataLocation` (e.g. `scores/score_B001.csv#R0001`).
- **`vOccurrenceTraits`:** gains `nRacemeTips`, `tipsCapped`, `branchingClass` and `racemeScoreConfidence` from the plant's first read.
- **`Terms` and `TableModules`:** every new field is defined in `Terms` (termIDs 225–252), and the table is in the Demography module.

Loaded on 2026-12-20: 2,262 reads.

| Run | First reads | Second reads |
|---|---|---|
| Pilot | 90 | 90 |
| Rollout | 1,893 | 189 |

1,983 plants have a first read. No plant has more than one first read.

**Later edits** are logged in `PIPELINE_LOG.md`. Each comes with a backup and a remark on the changed row.

## 10. Traceability

Any value can be followed from the database back to its source:

```
InflorescencePhenotyping row
  ├─ occurrenceID / multimediaID / phenotypingID ─► the plant, the photo scored, its size measurement
  ├─ sourceRecord  "scores/score_B001.csv#R0001" ─┐
  └─ protocolID ─► Protocols row                   │
        ├─ dataLocation ─► SQL_DB/Phenotyping_data/raceme/rollout/  ◄┘  raw score file + row
        ├─ protocolDocument + protocolScripts ─► this file and the scripts
        └─ codeRepository + codeCommit ─► the exact version used (git checkout 65a8e78)
```

- Protocols 1 and 2 record `codeCommit` **65a8e788ebbae48f9510064a9d56123b78ff3eb5**. That commit holds this protocol and the scripts that produced and loaded the scores; cite it, not a later commit.
- Later changes to this document, such as this rewrite or new paths, do not change the method. They are in the repository history.
- `dataLocation` was updated on 2026-12-22, when the raw files moved from `LEPA_bet-hedging/` to `SQL_DB/Phenotyping_data/raceme/`. A backup and a `PIPELINE_LOG.md` entry go with that update.

## 11. Data folder (not public)

```
SQL_DB/Phenotyping_data/raceme/
  pilot/    sample.csv, sample_blind.csv, batch_A1–A3.csv, batch_B1–B3.csv,
            scores/score_A1–A3.csv (first), score_B1–B3.csv (second),
            SCORING_PROTOCOL.md (v1.0 rules as used), REPORT_pilot.md, results/
  rollout/  rollout.csv, rollout_blind.csv, batches/B001–B064.csv, R2_001–R2_007.csv,
            scores/score_B###.csv (first), score_R2_###.csv (second),
            human_validation_sheet.csv
```

- These files hold plant, event and location IDs and local image paths. They are kept with the database, and only `.md`, `.py` and `.R` files from `Multimedia_pipeline/` are copied to the public repository.
- Do not edit the score files. Corrections go in the database, with a remark and a log entry, so that `sourceRecord` always points to what the scorer wrote.

## 12. Using the data

- Use `readType = 'first'` (or `vOccurrenceTraits`) for analysis. Use second reads only for agreement checks, and human reads for validation.
- `nRacemeTips` is a **lower bound**: one side view at one date, capped at 40 (`tipsCapped` = 1). `plantVisible` = 'partial' also means a lower bound.
- `branchingClass` 3 means a dense mound: the count is unreliable. "Countable" plants are class 1–2 and not capped.
- 2026 counts may be influenced by the W/H written on the board. Analyse 2025 (fully blind) separately or as a check.
- Large plants were not scored beyond the 30 pilot plants.
- Use `nBasalStems` and `maxBranchOrder` only with care; they are not repeatable from photos.
- The analyses that use these scores are kept in the separate project *LEPA_inflorescence_theory*: the bet-hedging theory, raceme count vs seed yield, and population-level mate limitation.

## 13. Running the procedure for a new season or a new batch

1. Load the new photos and size measurements first (see `IMAGE_PIPELINE_GUIDE.md`).
2. Make a new data folder, e.g. `SQL_DB/Phenotyping_data/raceme/rollout_2027/`. Never overwrite an existing one.
3. Sample and batch with script 03, or with a copy restricted to the new plants. Excluding plants already in `InflorescencePhenotyping` needs a small change to the selection query.
4. For each wave of about 4 batches:
   - `nice -n 15 python3 phenotype_raceme_04_render_views.py OUTDIR VIEWS_DIR B001 B002 B003 B004`
   - run 4 read-only agents with the §7 instructions;
   - `python3 phenotype_raceme_05_check_scores.py OUTDIR`;
   - check every board mismatch on the photo;
   - delete VIEWS_DIR.
5. Run the second reads the same way, then `phenotype_raceme_06_agreement.py OUTDIR`.
6. Commit this protocol and the scripts, and note the commit hash.
7. Add a new `Protocols` row (new version) and load the reads with that `protocolID`. Script 08 handles the first load only. Adapt it to append, keeping the same value rules and `sourceRecord` format.
8. Back up the database before any write, and log the load in `PIPELINE_LOG.md`.

## 14. Version history

| Version | Date | Change |
|---|---|---|
| v1.0 pilot | 2026-12-20 | 90 plants, two reads; agents made their own views |
| v1.1 rollout | 2026-12-20 | all small/medium plants; prepared views; board-number NA rule from B061; 10 % blind second reads |
| document | 2026-12-22 | full description added (sampling, blinding, QC, loading, traceability, re-running); raw data moved to `SQL_DB/Phenotyping_data/raceme/`. Method unchanged |
