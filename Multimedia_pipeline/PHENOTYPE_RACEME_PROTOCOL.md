# Scoring protocol: inflorescence architecture from mother-plant photos (pilot)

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
