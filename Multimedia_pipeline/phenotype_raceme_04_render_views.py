"""Raceme rollout, step 2: prepare the scorer views for one or more batches (PHENOTYPE_RACEME_PROTOCOL.md).

For every rolloutID in OUTDIR/batches/<batch>.csv write, in VIEWS_DIR:
  <rolloutID>_full.jpg  whole photo, EXIF-oriented, longest side 1600 px
  <rolloutID>_zoom.jpg  only for large photos (longest side > 2500 px, i.e. the 2026 camera): crop x 12-88 %,
                        y 38-100 % (where the plant stands in front of the board), longest side 1600 px
Scorers (read-only agents) open only these views, never the originals. Views are temporary: delete them
after each wave. Run under `nice` and in waves of about 4 batches to keep the machine responsive.
Usage:  nice -n 15 python3 phenotype_raceme_04_render_views.py OUTDIR VIEWS_DIR BATCH [BATCH ...]
        e.g. ... SQL_DB/Phenotyping_data/raceme/rollout /tmp/views B001 B002 B003 B004   (or R2_001 ...)
"""
import csv
import os
import sys

from PIL import Image, ImageOps

if len(sys.argv) < 4:
    sys.exit("usage: phenotype_raceme_04_render_views.py OUTDIR VIEWS_DIR BATCH [BATCH ...]")
OUT, VIEWS = sys.argv[1], sys.argv[2]
os.makedirs(VIEWS, exist_ok=True)
for b in sys.argv[3:]:
    for r in csv.DictReader(open(os.path.join(OUT, "batches", f"{b}.csv"))):
        rid, p = r["rolloutID"], r["image_path"]
        if os.path.exists(os.path.join(VIEWS, f"{rid}_full.jpg")):
            continue
        im = ImageOps.exif_transpose(Image.open(p)).convert("RGB")
        W, H = im.size
        f = im.copy()
        f.thumbnail((1600, 1600))
        f.save(os.path.join(VIEWS, f"{rid}_full.jpg"), quality=85)
        if max(W, H) > 2500:
            z = im.crop((int(W * .12), int(H * .38), int(W * .88), H))
            z.thumbnail((1600, 1600))
            z.save(os.path.join(VIEWS, f"{rid}_zoom.jpg"), quality=85)
    print(b, "rendered")
