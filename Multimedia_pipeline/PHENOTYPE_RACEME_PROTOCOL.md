# Scoring protocol: inflorescence architecture from mother-plant photos (pilot v1.0, rollout v1.1)

*Moved 2026-12-20 from LEPA_bet-hedging/Inflorescence_pilot/SCORING_PROTOCOL.md. Scripts: `phenotype_raceme_01_select_sample.py` (sample) and `phenotype_raceme_02_analyse.R` (analysis), in this folder.*

**Goal.** Score, from the existing field photos of slickspot peppergrass (*Lepidium papilliferum*) mother plants, how many flowering axes and racemes each plant has. Each raceme is a separate mating window through time, so the count approximates the number of reproductive units per mother.

**Scorers are blind.** Score from the image alone. You get a pilot ID and an image path, not the plant's size or seed yield. Two scorers score every image independently, so do not discuss or compare.

## The plant and the photo

- Each photo shows one plant in front of a whiteboard with a handwritten 4-digit plant number (top left), a date (top right) and two rulers. Plants are photographed at fruiting (June–July): racemes carry rounded, flattened fruits (silicles), sometimes a few flowers at the tip.
- **The inflorescence is a compound open raceme.** Each axis ends in a raceme: an unbranched spike-like cluster of fruits on short stalks, crowded at the tip. Racemes sit at the ends of the main stem and of every branch.
- Stems often arise several together from the base ("stems several from base"); each stem branches in its upper part.
- Ignore other plants: grasses (cheatgrass, with awned spikelets), and neighbouring peppergrass plants that are not the focal plant directly in front of the board. If two plants touch, score only the one centred on the board; note it.

## How to look at the image

Use ImageMagick and **always** `-auto-orient` (some photos are stored rotated):

```bash
# whole view
magick IMG -auto-orient -resize 1600x1600 /path/to/scratch/PXXX_full.jpg
# zoom on the plant (adjust the geometry; WxH+X+Y in pixels of the auto-oriented image)
magick IMG -auto-orient info:            # prints the oriented size
magick IMG -auto-orient -crop 2400x2000+1500+3200 -resize 1600x1600 /path/to/scratch/PXXX_zoom.jpg
```

2025 photos are mostly small (1300 px wide): a zoom will not add detail. 2026 photos are 6000 px: zoom on the plant before counting. Look at a maximum of 3 views per image.

## What to record (one row per image)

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

## Output

CSV with exactly this header, one row per assigned image, in the order given:

```
pilotID,board_number,plant_visible,n_basal_stems,n_raceme_tips,tips_capped,max_branch_order,branching_class,confidence,notes
```

## Versions and the rollout (v1.1)

| Version | Run | Scope | Database |
|---|---|---|---|
| v1.0 pilot | 2026-12-20 | 90 plants (30 small, 30 medium, 30 large; 2025 + 2026), two independent reads A and B | `Protocols` row "Raceme scoring pilot v1.0" |
| v1.1 rollout | 2026-12-20 | every other small/medium plant with a phenotyping photo: 1,893 first reads (batches B001–B064) + 189 blind second reads (R2_001–R2_007, a random 10 %) | `Protocols` row "Raceme scoring rollout v1.1" |

Scoring rules (the table above) are the same in both versions. v1.1 changes only how views are made and adds one board rule:

- **Views are prepared, not made by the scorer.** `phenotype_raceme_04_render_views.py` writes `<ID>_full.jpg` (whole photo, auto-oriented, 1600 px) and, for 2026 photos only, `<ID>_zoom.jpg` (lower-middle crop where the plant stands). The scorer opens only these, at most 2 per plant, and never the original.
- **Board number:** record exactly as written (2025 boards may have 3 digits). From batch B061 on: if a digit is hidden, write `NA` rather than guess.

Pipeline (all scripts in this folder; OUTDIR = `LEPA_bet-hedging/Raceme_rollout`):

1. `phenotype_raceme_03_rollout_sample.py OUTDIR PILOT_SAMPLE_CSV`: list, shuffle and batch the photos (seed 20261220); pick the second-read subset.
2. `phenotype_raceme_04_render_views.py OUTDIR VIEWS_DIR B001 …`: views for a wave of about 4 batches, under `nice`. Delete the views after each wave.
3. Scoring: one Claude agent (model `claude-opus-5-5`) per batch, with the agent instructions below.
4. `phenotype_raceme_05_check_scores.py OUTDIR` after each wave: rows and order, board vs linked occurrence, class-3 share.
5. `phenotype_raceme_06_agreement.py OUTDIR`: first vs second read agreement.
6. `phenotype_raceme_07_validation_sheet.py OUTDIR`: 30-photo sheet for blind human scoring.
7. `phenotype_raceme_08_load_db.py`: load the pilot and rollout scores into `InflorescencePhenotyping`, with their `Protocols` rows.

### Agent instructions (v1.1, verbatim apart from the batch name)

> You are scoring inflorescence architecture of Lepidium papilliferum mother plants from photos. STRICT RULES: use ONLY the Read tool (to view the protocol, batch list and images) and the Write tool to write ONE output file. Do NOT use Bash, Python, ImageMagick or any other tool, and modify no other file. [second reads only:] Do NOT open anything in the scores/ folder.
>
> 1. Read the protocol: …/SQL_DB/Multimedia_pipeline/PHENOTYPE_RACEME_PROTOCOL.md. Follow it exactly, EXCEPT the "How to look at the image" ImageMagick commands: the views are already prepared for you (see 3).
> 2. Read your batch list: …/Raceme_rollout/batches/<BATCH>.csv (columns rolloutID, image_path). You are blind: score from the image only.
> 3. For each rolloutID, Read VIEWS_DIR/<rolloutID>_full.jpg (whole photo, auto-oriented) and, when it exists, <rolloutID>_zoom.jpg (the lower-middle part of the photo where the plant stands in front of the board, higher resolution). Do not open the original image_path. At most these 2 views per plant.
> 4. Use the protocol's `pilotID` column for the rolloutID (header stays exactly as the protocol says). Record board_number (the plant number written on the board, top left, exactly as written — 2025 boards may have only 3 digits; [from B061:] if a digit is hidden, write NA rather than guessing) for every image, or NA. Priority fields: n_raceme_tips and branching_class; fill the other columns as well as you can.
>
> Write the CSV (exact protocol header, one row per batch row, in batch order, "\n" line endings, no commas inside notes) to: …/Raceme_rollout/scores/score_<BATCH>.csv. Final message: number of rows written, how many class 3, how many board_number NA, and any image you could not score.
