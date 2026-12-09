# LEPA 2026 — field season processing (campaign report)

**Prepared for:** Buerki Lab team
**Subject:** Digitizing the 2026 field sheets, plant photos, and genotyping data into `LEPA_SQL.db`
**Pipeline:** three stages — **A: forms → records**, **B: plant images → multimedia + phenotyping**, then **C: seed sheets → seed accessions (`Germplasm`)**
(full method: [`IMAGE_PIPELINE_GUIDE.md`](IMAGE_PIPELINE_GUIDE.md); live data-quality status: [`DATA_QUALITY.md`](DATA_QUALITY.md); **seed-cleaner leaderboard: [`SEED_CLEANERS_2026.md`](SEED_CLEANERS_2026.md)**)

**Companion project — SRK genotyping & mate limitation:** [`svenbuerki/SRK_bioinformatics`](https://github.com/svenbuerki/SRK_bioinformatics) analyses the self-incompatibility (SRK) genotypes of the plants recorded here. Its **Phase 5** uses this database's occurrences and seed accessions to test **fragmentation → genetic drift → mate limitation**. Start with the [Phase 5 summary for colleagues](https://github.com/svenbuerki/LEPA_mate_limitation/blob/main/Project_outline.md); full method in [Phase 5 — sampling and prediction](https://github.com/svenbuerki/LEPA_mate_limitation/blob/main/archive/Sampling_and_prediction.md). The seed-cleaning priorities in §1 are linked to that design.

*Last refreshed: 2026-10-20 — **seed sheets of loc 16 and loc 20 loaded (92 accessions); issue #25 answers and the 2025 envelopes applied (§ 9)**. Earlier, 2026-10-17 — **data sweep + corrections** (dates, counts, coordinates, photo links; § 9, issue #25). **seed processing (Stage C)**: 613 of the 1,581 plants (event 328 at loc 18 cleaned and loaded; #23 closed) now have a seed accession; the cleaned-vs-remaining tally and the Phase 5 (SRK) cleaning priorities are below. Field-season figures unchanged since 2026-07-21 (through the FINAL July-21 load — EO30 Simco Rd loc 51/52 + a new 2026 population loc 53, 30 plants. The 2026 collection season is COMPLETE: 20 field days, 1,581 occurrences, 19 EOs, 13 new locations. §8 has Ian's full 2026 site-visit checklist with occurrence yields folded in.)*

---

## 1. The 2026 field season so far (DB deltas)

| | 2026 total | Notes |
|---|---|---|
| **Occurrences** (field-collected) | **1,581** | across 19 EOs (below) |
| **Events** (slick spots) | **486** | each with GPS + habitat/condition + associated taxa (incl. a few data-only, seedless slick spots at EO61 and EO30-3) |
| **Locations** | revisits + 13 new: EO69 (41), EO30-2 (42), EO27-5 (43), EO27 (44), EO27-1 (45, 46), EO8 (47), EO26 (48, 49), EO27 (50), EO30-3 (51), EO30-4 (52), new 2026 population (53) | thirteen genuinely new sites this season; the rest are revisits (link, no insert). |
| **Plant images** phenotyped | **1,571 / 1,581 (99%)** | each has a linked board image; measured height/crown/size class |
| **Seed accessions** (`Germplasm`) | **1,194 / 1,581 (76%)** | seeds cleaned, weighed and given a germplasmID (1,195 accessions: plant 2714 has two); 274.8 g ≈ 645,000 seeds. 31 of 43 locations started (30 complete); the other 12 are not yet cleaned. Tally and priorities: below; who cleaned what: [leaderboard](SEED_CLEANERS_2026.md). |

The **1,581 occurrences span 19 EOs**; the full per-EO yield, together with every site the crew visited or skipped and its location number, is in the single season-coverage roster in **§8** (Ian's 2026 checklist, with the occurrence counts folded in). The season's largest EO was **EO27** (Red Tie South, EO27-5, Figgins, Pleasant Valley, Region 3 loc 37/50, and new sites); the eastern **EO8** (Hammett Hills) was next. The 19th EO is a **new 2026 population (loc 53)** with no official EO number yet — databased under a provisional code (`EO_NEW2026`).

The 2026 story from the field (Ian Robertson's reports): the **New Plymouth EOs** (70/68/69, late June), **EO118** near Firebird Raceway, then the large **EO18 complex** (EO18-7 severely cheatgrass/harvester-ant degraded; EO18-8 productive), **EO25** (Melba Butte, EO25-B badly cheatgrass-invaded) and **EO24** (Kuna Butte, very low) in early July, **EO32** ("10 Mile Creek", July 3 — 137 plants across 36 slick spots), and then a sustained week-long push through the **EO27 complex** (Red Tie, EO27-5, Figgins, Pleasant Valley and a new site) that made EO27 the season's largest EO at 418 plants (Red Tie South, EO27-5, Figgins, Pleasant Valley, plus new locations 44/45/46), finishing 2026-07-10 with a Range-Fire-burned wrap-up (loc 45/46) and a brief EO67 revisit. The crew then moved to the **eastern populations**, starting 2026-07-13 with a big single-day haul at **EO8 (Hammett Hills, loc 28 — 123 plants across 54 slick spots)**, continuing 2026-07-14 by completing **loc 28 and loc 27** (55 more plants) and opening a **new location 47**, and finishing **EO8** on 2026-07-15 by completing loc 47 (94 plants total, spanning both days) before moving to **EO26 (Glenns Ferry)** — loc 30 was visited but its plants had all dropped seed (nothing to sample), while loc 31 and loc 32 yielded 44 plants. loc 29 (07-14) was likewise visited-but-not-sampled. **EO26 was completed 2026-07-16** (loc 33/34 + new loc 48/49, 54 plants). The crew then worked **EO27 "Region 3" on 2026-07-17** (new loc 50 + loc 37, 55 plants — no field email that day), and closed out at **Mountain Home on 2026-07-20**: **EO61 (loc 38)** and **EO29 (loc 8)** where the plants were far gone (34 plants; at EO61 several occupied slick spots were documented with full data but no collectable seed, for effective-population-size analysis). The season **ended 2026-07-21 in the Simco Rd area (EO30)**: two new sub-EO sites, **EO30-3 (loc 51)** and **EO30-4 (loc 52)**, plus a **brand-new population (loc 53)** found on a BLM tip (nearest EO112 held no Lepa in 2026 or 2013) — 30 plants (occ 3843–3872) across three new locations, closing the 2026 collection at **20 field days**. Recurring theme all season: cheatgrass inundation of slick spots — and, at the OCTC, the 2025 Range Fire.

### Per-location tally — 2026 events & occurrences, by EO

Every location with 2026 records, ordered by EO, with its event, fertile-plant and occurrence counts, seed-processing completion and cleaning priority (from the database; a data-only slick spot with no seed collected still counts as an event). Subtotals shown for EOs spanning more than one location.

| EO | Location | Events | Fertile plants (counted) | Occurrences (sampled) | % sampled | Seed accessions | Completion | Priority |
|---|---|---:|---:|---:|---:|---:|---:|---|
| **EO8** | loc 27 (EO8) | 9 | 39 | 15 | 38% | 15 | 100% | done |
|  | loc 28 (EO8) | 73 | 681 | 163 | 24% | 162 | 99% | **2** (finish) |
|  | loc 47 (EO8) | 27 | 1,494 | 94 | 6% | — | 0% | **1** |
| | *EO8 subtotal — 3 locations* | **109** | **2,214** | **272** | **12%** | **177** | **65%** | |
| **EO18** | loc 16 (EO18-7) | 25 | 365 | 76 | 21% | 76 | 100% | done |
|  | loc 17 (EO18-7) | 32 | 409 | 103 | 25% | 103 | 100% | done |
|  | loc 18 (EO18-8) | 18 | 264 | 59 | 22% | 59 | 100% | done |
|  | loc 19 (EO18-7) | 1 | 2 | 1 | 50% | 1 | 100% | done |
| | *EO18 subtotal — 4 locations* | **76** | **1,040** | **239** | **23%** | **239** | **100%** | |
| **EO24** | loc 23 (EO24-2) | 1 | 2 | 1 | 50% | — | 0% | **13** |
|  | loc 24 (EO24) | 2 | 27 | 5 | 19% | 5 | 100% | done |
| | *EO24 subtotal — 2 locations* | **3** | **29** | **6** | **21%** | **5** | **83%** | |
| **EO25** | loc 20 (EO25-A) | 20 | ≥ 887 | 98 | ≤ 11% | 98 | 100% | done |
|  | loc 21 (EO25-B) | 3 | 16 | 8 | 50% | 8 | 100% | done |
| | *EO25 subtotal — 2 locations* | **23** | **≥ 903** | **106** | **≤ 12%** | **106** | **100%** | |
| **EO26** | loc 31 (EO26-3) | 4 | 12 | 7 | 58% | — | 0% | **12** |
|  | loc 32 (EO26-3) | 9 | 258 | 37 | 14% | — | 0% | **5** |
|  | loc 33 (EO26-3) | 5 | 14 | 11 | 79% | 11 | 100% | done |
|  | loc 34 (EO26-3) | 7 | 82 | 18 | 22% | 18 | 100% | done |
|  | loc 48 (EO26) | 10 | 35 | 18 | 51% | 18 | 100% | done |
|  | loc 49 (EO26) | 4 | 19 | 7 | 37% | 7 | 100% | done |
| | *EO26 subtotal — 6 locations* | **39** | **420** | **98** | **23%** | **54** | **55%** | |
| **EO27** | loc 9 (EO27) | 24 | 301 | 79 | 26% | 79 | 100% | done |
|  | loc 10 (EO27-3) | 2 | 44 | 7 | 16% | 7 | 100% | done |
|  | loc 11 (EO27-1) | 32 | 784* | 125 | 16%* | 125 | 100% | done |
|  | loc 12 (EO27RT) | 34 | 455* | 126 | 28%* | — | 0% | **4** |
|  | loc 37 (EO27-1) | 17 | 191 | 38 | 20% | 38 | 100% | done |
|  | loc 43 (EO27-5) | 9 | 173 | 33 | 19% | — | 0% | **6** |
|  | loc 44 (EO27) | 6 | 85 | 17 | 20% | — | 0% | **7** |
|  | loc 45 (EO27-1) | 7 | 44 | 21 | 48% | — | 0% | **9** |
|  | loc 46 (EO27-1) | 2 | 53 | 10 | 19% | — | 0% | **8** |
|  | loc 50 (EO27) | 4 | 42 | 17 | 40% | 17 | 100% | done |
| | *EO27 subtotal — 10 locations* | **137** | **2,172*** | **473** | **22%*** | **266** | **56%** | |
| **EO29** | loc 8 (EO29) | 1 | 167 | 9 | 5% | 9 | 100% | done |
| **EO30** | loc 13 (EO30-1) | 2 | 154 | 16 | 10% | 16 | 100% | done |
|  | loc 42 (EO30-2) | 9 | 138 | 34 | 25% | 34 | 100% | done |
|  | loc 51 (EO30-3) | 6 | 152 | 16 | 11% | 16 | 100% | done |
|  | loc 52 (EO30-4) | 2 | 27 | 7 | 26% | 7 | 100% | done |
| | *EO30 subtotal — 4 locations* | **19** | **471** | **73** | **15%** | **73** | **100%** | |
| **EO32** | loc 6 (EO32) | 36 | 1,285 | 137 | 11% | 137 | 100% | done |
| **EO38** | loc 1 (EO38) | 15 | 254 | 37 | 15% | 37 | 100% | done |
| **EO52** | loc 3 (EO52) | 1 | 3 | 1 | 33% | 1 | 100% | done |
| **EO61** | loc 38 (EO61) | 8 | 523 | 25 | 5% | — | 0% | **3** |
| **EO67** | loc 39 (EO67) | 2 | 12 | 6 | 50% | 6 | 100% | done |
| **EO68** | loc 5 (EO68-3) | 2 | 23 | 10 | 43% | 10 | 100% | done |
| **EO69** | loc 41 (EO69) | 1 | 26 | 7 | 27% | — | 0% | **10** |
| **EO70** | loc 26 (EO70) | 6 | 334 | 42 | 13% | 42 | 100% | done |
| **EO76** | loc 2 (EO76) | 2 | 16 | 8 | 50% | — | 0% | **11** |
| **EO118** | loc 4 (EO118) | 5 | 50 | 25 | 50% | 25 | 100% | done |
| **EO_NEW2026** | loc 53 (EO_NEW2026) | 1 | 27 | 7 | 26% | 7 | 100% | done |
| | **TOTAL — 43 locations across 19 EOs** | **486** | **≥ 9,969*** | **1581** | **≤ 16%*** | **1194** | **76%** | |

*Completion* = seed accessions ÷ occurrences: the share of sampled plants whose seeds are cleaned, weighed and loaded with a germplasmID (Stage C). *Priority* = cleaning order for the locations still to finish, **ranked by fertile plants counted** (1 = largest population), so large locations come first. "done" = all sampled plants have a seed accession. "finish" = partly loaded, with the rest actionable. "not yet cleaned" = no envelope of the location has been cleaned yet. Envelopes are photographed right after cleaning, so *not photographed* means *not cleaned* (Sven, 2026-12-09). "envelopes missing" = the remaining plants' event envelopes are not in hand, so there is nothing to clean or image until they are found (none at present; see #22).

**Two different numbers.** *Fertile plants (counted)* = **every** fertile (flowering/fruiting) plant counted at the event, summed per location (`Events.organismQuantityFertile`). This is the local census of potential mothers and pollen donors. *Occurrences (sampled)* = the plants we actually **sampled** (barcoded, photographed and seed-collected), one row each in `Occurrences`. *% sampled* = occurrences ÷ fertile plants: the share of the breeding population we hold seed from. ≥ = one event recorded as ">200" (loc 20, event 356), counted as 200. \* = total excludes events with no fertile count on the form (loc 11: events 503, 504, 520, 521; loc 12: event 424). Their sampled plants are still counted, so % sampled for \* rows is an **overestimate**. For ≥ rows, % sampled is an upper bound. Free-text counts were read from their leading number (loc 26, e.g. "98 - 17 failed, 81 fruited" → 98).

*Locations visited in 2026 but with no collection (0 events, 0 occurrences — not in the table above): loc 15 (EO18-7, no plants found), loc 29 (EO8), loc 30 (EO26-1), loc 36 (EO26-4, 2 plants too far gone). loc 35 (EO26-2) was not visited. **Resolved (Ian Robertson, 2026-10-05):** no samples were collected at **loc 15 or loc 30** in 2026. Ian's checklist had marked both as seeds-collected (✓) in error; both now read **Ø** in §8, matching the database (no 2026 records) and his field emails (loc 15, June 29: "found no plants to sample"; loc 30, July 15: seeds already dropped).*

### Per-location tally — 2026 seed accessions (cleaned vs remaining)

Seed processing runs after the season: each plant's seeds are cleaned and weighed, given a **germplasmID**, and both are written on the event envelope. The envelope pages are then photographed and loaded (Stage C, §3b). *Seed accessions* = plants with a germplasmID and seed weight in the database. *Remaining* = 2026 plants without one yet. *Phase 5 gap* = mothers still needed at that location under the [SRK Phase 5 design](https://github.com/svenbuerki/LEPA_mate_limitation/blob/main/Project_outline.md) (next subsection).

| EO | Location | Occurrences (sampled) | Seed accessions | Remaining | Seed (g) | Status | Phase 5 gap |
|---|---|---:|---:|---:|---:|---|---:|
| **EO8** | loc 27 (EO8) | 15 | 15 | 0 | 2.29 | complete | 3 |
|  | loc 28 (EO8) | 163 | 162 | 1 | 21.74 | partial — occ 3412 no germplasmID (#21) | 5 |
|  | loc 47 (EO8) | 94 | — | 94 | — | not yet cleaned |  |
| | *EO8 subtotal — 3 locations* | **272** | **177** | **95** | **24.03** | | |
| **EO18** | loc 16 (EO18-7) | 76 | 76 | 0 | 34.06 | complete | 1 |
|  | loc 17 (EO18-7) | 103 | 103 | 0 | 24.36 | complete |  |
|  | loc 18 (EO18-8) | 59 | 59 | 0 | 14.10 | complete | 2 |
|  | loc 19 (EO18-7) | 1 | 1 | 0 | 0.18 | complete |  |
| | *EO18 subtotal — 4 locations* | **239** | **239** | **0** | **72.70** | | |
| **EO24** | loc 23 (EO24-2) | 1 | — | 1 | — | not yet cleaned |  |
|  | loc 24 (EO24) | 5 | 5 | 0 | 0.23 | complete |  |
| | *EO24 subtotal — 2 locations* | **6** | **5** | **1** | **0.23** | | |
| **EO25** | loc 20 (EO25-A) | 98 | 98 | 0 | 34.49 | complete (plant 2714 also has germplasm 1639 with no weight) | 1 |
|  | loc 21 (EO25-B) | 8 | 8 | 0 | 1.01 | complete |  |
| | *EO25 subtotal — 2 locations* | **106** | **106** | **0** | **35.50** | | |
| **EO26** | loc 31 (EO26-3) | 7 | — | 7 | — | not yet cleaned |  |
|  | loc 32 (EO26-3) | 37 | — | 37 | — | not yet cleaned | 7 |
|  | loc 33 (EO26-3) | 11 | 11 | 0 | 2.36 | complete |  |
|  | loc 34 (EO26-3) | 18 | 18 | 0 | 1.49 | complete | 1 |
|  | loc 48 (EO26) | 18 | 18 | 0 | 1.10 | complete |  |
|  | loc 49 (EO26) | 7 | 7 | 0 | 0.75 | complete |  |
| | *EO26 subtotal — 6 locations* | **98** | **54** | **44** | **5.70** | | |
| **EO27** | loc 9 (EO27) | 79 | 79 | 0 | 20.27 | complete | 1 |
|  | loc 10 (EO27-3) | 7 | 7 | 0 | 0.03 | complete |  |
|  | loc 11 (EO27-1) | 125 | 125 | 0 | 30.26 | complete | 5 |
|  | loc 12 (EO27RT) | 126 | — | 126 | — | not yet cleaned | 7 |
|  | loc 37 (EO27-1) | 38 | 38 | 0 | 7.03 | complete | 14 |
|  | loc 43 (EO27-5) | 33 | — | 33 | — | not yet cleaned |  |
|  | loc 44 (EO27) | 17 | — | 17 | — | not yet cleaned |  |
|  | loc 45 (EO27-1) | 21 | — | 21 | — | not yet cleaned |  |
|  | loc 46 (EO27-1) | 10 | — | 10 | — | not yet cleaned |  |
|  | loc 50 (EO27) | 17 | 17 | 0 | 3.27 | complete |  |
| | *EO27 subtotal — 10 locations* | **473** | **266** | **207** | **60.86** | | |
| **EO29** | loc 8 (EO29) | 9 | 9 | 0 | 0.32 | complete |  |
| **EO30** | loc 13 (EO30-1) | 16 | 16 | 0 | 2.43 | complete |  |
|  | loc 42 (EO30-2) | 34 | 34 | 0 | 7.91 | complete |  |
|  | loc 51 (EO30-3) | 16 | 16 | 0 | 0.60 | complete |  |
|  | loc 52 (EO30-4) | 7 | 7 | 0 | 0.79 | complete |  |
| | *EO30 subtotal — 4 locations* | **73** | **73** | **0** | **11.73** | | |
| **EO32** | loc 6 (EO32) | 137 | 137 | 0 | 28.70 | complete | 6 |
| **EO38** | loc 1 (EO38) | 37 | 37 | 0 | 17.90 | complete | 2 |
| **EO52** | loc 3 (EO52) | 1 | 1 | 0 | 0.25 | complete |  |
| **EO61** | loc 38 (EO61) | 25 | — | 25 | — | not yet cleaned |  |
| **EO67** | loc 39 (EO67) | 6 | 6 | 0 | 0.53 | complete | 2 |
| **EO68** | loc 5 (EO68-3) | 10 | 10 | 0 | 3.10 | complete |  |
| **EO69** | loc 41 (EO69) | 7 | — | 7 | — | not yet cleaned |  |
| **EO70** | loc 26 (EO70) | 42 | 42 | 0 | 7.13 | complete |  |
| **EO76** | loc 2 (EO76) | 8 | — | 8 | — | not yet cleaned | 10 |
| **EO118** | loc 4 (EO118) | 25 | 25 | 0 | 5.45 | complete |  |
| **EO_NEW2026** | loc 53 (EO_NEW2026) | 7 | 7 | 0 | 0.61 | complete |  |
| | **TOTAL — 43 locations** | **1581** | **1194** | **387** | **274.75** | | **76** |

*Phase 5 gap total (76) also counts locations with no 2026 records: loc 35 (EO26-2, 5), loc 29 (EO8, 2), loc 30 (EO26-1, 2).*

**Status at a glance (2026-11-26):**
- **1,194 plants cleaned and loaded, 387 remaining.**
- **30 locations complete:** loc 1, 3, 4, 5, 6, 8, 9, 10, 11, 13, 16, 17, 18, 19, 20, 21, 24, 26, 27, 33, 34, 37, 39, 42, 48, 49, 50, 51, 52, 53. No cells are held: every ambiguous value was settled against the envelope photos.
- **1 partial:** loc 28, only occ 3412 is left; it has a weight but no germplasmID (#21).
- **12 locations not yet cleaned** (386 plants). Envelopes are photographed as soon as they are cleaned, so a location with no photographed envelopes has not been cleaned yet.
- **Who cleaned:** each germplasm (one mother plant) has exactly one cleaner, recorded in `Germplasm.personID`. **1,130 of 1,195** have one so far: Ian Robertson 268, Peggy Martinez 191, Isaac Carretero 122, Sam Billingsley 115, Lizzie Berrier 105, Alex Scott 82, Ashley Zahurak 82, Jayden Yun 79, Teo Geisler 50, Kylie Stear 22, Megan Marty 14. (The "CR" envelope was credited to Alex on 2026-12-01.) Full ranking with grams, estimated seeds and a per-location breakdown: **[seed-cleaner leaderboard](SEED_CLEANERS_2026.md)**.
  - **Where these come from:** mostly the initials written on the envelopes. A single set of initials covers every row only when all entries are in the same pen colour.
  - **Handwriting samples:** Ian's envelopes were identified against a confirmed sample of his handwriting, and location 27 was credited to Peggy the same way. On 2026-10-20, samples from the newly initialled sheets attributed 7 more envelopes to Lizzie (4) and Jayden (3). All were confirmed by Sven.
  - **The remaining 65** are listed by proposed cleaner, with images, in #31 for the team to confirm (Ian's confirmed list of 2026-11-26 resolved 38; see also #24), together with how the handwriting-sample method can resolve them.

### Where to clean next — priorities from the SRK Phase 5 design

The SRK pipeline's Phase 5 ([`svenbuerki/SRK_bioinformatics`](https://github.com/svenbuerki/SRK_bioinformatics); read the [Phase 5 summary for colleagues](https://github.com/svenbuerki/LEPA_mate_limitation/blob/main/Project_outline.md), or the [full Phase 5 method](https://github.com/svenbuerki/LEPA_mate_limitation/blob/main/archive/Sampling_and_prediction.md) for formulas and scripts) tests the chain **fragmentation → drift → mate limitation**. Its key outcome regresses **per-mother seed set on predicted pollen compatibility**, within 50 m demes. The design genotypes **15 seedlings per mother** (25 seeds germinated at ~60 %). It needs **505 mothers across 39 locations**. The 2025 seed bank already supplies 431 of them, leaving **76 mothers short across 35 demes**, which Phase 5 flags as the **2026 top-up**.

**Fertile plants** (from the event forms) is shown alongside, because it is the local census that Phase 5's deme model uses (`component_N_fertile`). Where the 2026 fertile count is small, the gap may not be closable from 2026 alone. Every cleaned 2026 envelope gives exactly the data this analysis needs: a mother (`occurrenceID`), its seed lot (`germplasmID`), and its **seed set**, as weight and estimated seed number. **Cleaning order:** largest locations first, ranked by **fertile plants counted** (the same ranks as the Priority column above). Large populations hold the most mothers and the most of the local SRK allele pool, so each envelope from them adds the most to the seed bank and the Phase 5 analyses. The Phase 5 gap and pilot roles are shown alongside, to break ties or move a location up when a specific analysis needs it (e.g. loc 8 for the B1 pilot).

| Rank | Location | Fertile plants counted | Sampled plants still to process | Phase 5 gap (mothers) | Note |
|---:|---|---:|---:|---:|---|
| **1** | loc 47 (EO8) | 1,494 | 94 | — | New 2026 location (not in Phase 5's 2025 list) |
| **2** | loc 28 (EO8) | 681 | 1 | 5 | only occ 3412 left (#21) |
| **3** | loc 38 (EO61) | 523 | 25 | — |  |
| **4** | loc 12 (EO27RT) | 455* | 126 | 7 | One of the six locations Phase 5 names as short |
| **5** | loc 32 (EO26-3) | 258 | 37 | 7 | Same EO as pilot partner B2 (loc 34) |
| **6** | loc 43 (EO27-5) | 173 | 33 | — |  |
| **7** | loc 44 (EO27) | 85 | 17 | — |  |
| **8** | loc 46 (EO27-1) | 53 | 10 | — |  |
| **9** | loc 45 (EO27-1) | 44 | 21 | — |  |
| **10** | loc 41 (EO69) | 26 | 7 | — |  |
| **11** | loc 2 (EO76) | 16 | 8 | 10 | EO76 validation site; only 16 fertile plants in 2026, so the gap can't close this year |
| **12** | loc 31 (EO26-3) | 12 | 7 | — |  |
| **13** | loc 23 (EO24-2) | 2 | 1 | — |  |
| — | loc 35 (EO26-2, pilot partner **B1**), loc 29, loc 30 | — | 0 | 5 / 2 / 2 | **No 2026 collection** (loc 35 not visited; 29 and 30 had no seed). B1 still relies on its 8 mothers from 2025 |

*Phase 5 gap "—" = no shortfall, or a location not in Phase 5's 2025 list (new 2026 locations 41–53).*

**Caveats.**
- **2026 mothers only close a gap if they fall in a short deme.** Phase 5's 50 m demes come from 2025 event positions (`step29c_event_to_component_50m.tsv`), so each 2026 event needs mapping to its 50 m component before the counts are final. The next step is to re-run the Phase 5 selection with 2026 accessions included.
- **Locations missing from the tally.** The Phase 5 location list is a 2025 snapshot of the Snake River Plain range, so new 2026 locations (41–53) aren't in it.

## 2. Stage A — field forms → Locations / Events / Occurrences

Paper Location + Event forms (2 pages each) are OCR'd by a **read-only agent sweep** (subscription, no API cost), pages classified by their printed header, and the hierarchy rebuilt from barcodes + capture order. **Event IDs are ground-truthed by decoding the CODE128 sticker barcode** (`verify_event_barcodes.py`) — the printed/handwritten event numbers are frequently wrong, so the decoded barcode is authoritative (this caught mis-entries all season). Table-only columns auto-fill; human fixes go through three persistent override files (occurrence ranges, reused event stickers, new-site GPS). Form photos are filed into `Multimedia` as evidence (`type='field form'`).

**`associatedTaxa`** is auto-homogenized to `Taxonomy.taxonID` lists (verbatim kept in `associatedTaxaOriginal`); the season added several taxa to the lexicon (Descurainia, Physaria, and spelling variants).

## 3. Stage B — plant images → multimedia + phenotyping

Board photos are ingested under collision-proof content-addressed names (`LEPA_<date>_<sha8>.jpg`; camera `JCN_####` names reset yearly and are **not** a stable key). A read-only sweep reads each board (OC# = occurrenceID) + measures the plant against the board's own ruler, cross-checking the written date to catch stray images from other field days. `stageB_load.py` links each image to its **existing** Stage-A occurrence (`tableID 13`) and inserts Phenotyping.

### 3a. h/w validation (the headline result)

Where boards carry **field-written height/width**, the **image-measured** value matches the **field tape** to a **median of ≈±1 cm** (the large majority within ±2 cm) for both height and width — a true ground-truth check, not self-consistency. Conclusion: the low-cost photo phenotyping reproduces the tape; keep using it, with **size class as the primary metric and cm as supporting**. (Boards with no clear image scale are scored straight from the field-written h/w — `measurementMethod = field tape`.)

### 3b. Stage C — seed sheets → seed accessions (added 2026-10-04)

After seed processing, the back of each event envelope (form page 2) carries each plant's **germplasmID** and **seed weight (g)**, and ideally a date and the cleaner's initials. These pages are photographed into `Field_forms/2026/`, with each location's **location form first**, and read by the same read-only agent sweep as Stage A. `germplasm_seeds.py` then:
- validates every row against the DB: the plant exists, belongs to the sheet's event, and sits at the right location;
- keeps a cumulative **germplasmID registry**, so an ID used twice or a plant given two IDs is caught across batches;
- **holds ambiguous handwriting** (overwritten digits) until someone checks the physical envelope, rather than guessing;
- computes seed-number estimates from the 1000-seed-weight equation;
- records the **cleaner** (`Germplasm.personID`, from the initials) and the written **acquisition date**;
- appends seed-quality notes (e.g. "many broken plants") to the event remarks.

Each sheet photo is copied under a collision-proof name and linked to its event as evidence. Method: Stage C section of [`IMAGE_PIPELINE_GUIDE.md`](IMAGE_PIPELINE_GUIDE.md).

## 4. Genotyping data integrated (2026-07-02)

The biobanking→genetics chain was loaded and validated against Peggy's master sheet:
**Occurrence → TissueBank (1,699) → MolecularBank (662 DNA extractions) → Sequencing (505 Nanopore libraries) → GenotypingStatus (885)**. `GenotypingStatus` tracks where each occurrence sits in the pipeline (DNA extraction → PCR → sequencing) with a derived next step; the `vSequencingOccurrence` view is the join point for the SRK genotyping pipeline (`SampleID` = `Sequencing.libraryName`). See `DATA_QUALITY.md` and the database documentation for detail.

## 5. Reused-ID handling

The recurring 2026 theme — IDs reused across years and across field days — kept appearing and was caught by the gated loads: event stickers reassigned to free IDs; the EO69 barcode as a genuinely new location; and **reused field envelopes** (e.g. occ 2714 written on two event forms → resolved to event 363 from the board evidence; occ **2897** written on an EO32 plant but already a wild EO69 plant → reassigned to fresh 2909). A companion failure mode surfaced at EO32: **OCR digit-errors on the plant numbers** (a looped hand-written 9 read as 4: 2404→2904, 2744→2794) — caught by reading the physical forms and cross-checking the plant boards, which carry the same number. Every ID is collision-checked against the DB before insert.

**Which source wins?** Neither, categorically. On July 6 the Red Tie *forms* were unreadable and the *boards* settled the occurrence↔event mapping; on July 8 a *board* was mis-written (JCN_1052 hand-labelled `3142`, a duplicate) and the *form* settled it as 3143. The rule the season has converged on: **cross-check forms against boards on every load, and treat the physical envelope number as the tie-breaker** — which is exactly what Ian confirmed for the July-8 case. Two independent, error-prone records of the same number are what make the errors visible at all.

## 6. Open items (tracked on GitHub — svenbuerki/Genetic-Rescue-DB)

- **#6** — a handful of collected occurrences without a plant image (un-photographed / board# mis-read).
- **#10** — 57 tissue samples missing a weight (lab to supply or confirm blank).
- **#11** — 6 tissue-sample cell errors in the master sheet (lab to correct online).
- **#13** — 5 impossible negative tissue weights + missing who/when/experiment metadata.
- **#20** — seed processing protocol: write the **date and initials** on every envelope (most 2026 envelopes carry neither, so the photo date stands in as the acquisition date).
- **#21** — occ 3412 (loc 28): seed weight recorded but **no germplasmID**.
- **#22** — missing event envelopes (loc 11: events 504, 516, 523; loc 51: event 719): **all found by Peggy and loaded; closed 2026-10-05.**
- **#24** — **cleaners to assign** for 242 germplasm (63 envelopes) without usable initials, by location, with handwriting groups. Ian's and Peggy's envelopes were resolved from handwriting samples.
- **#23** — events whose **seeds are not yet cleaned**: loc 18 event 328 was cleaned on 2026-10-15 (Sam and Isaac) and loaded 2026-10-17 (germplasm 1712–1713); **closed**.
- **#25** — event records to check after the 2026-10-17 data sweep (updated 2026-10-18 with count checks): 1 event without coordinates, 6 same-year pairs at one GPS point (2025), 8 spatial outliers, event 424's fruiting count, 4 events without rosette counts, and the photo-link check for other batches (see § 9).
- *Resolved this season:* #7, #8 (EO38/EO118 forms located), #12 (genotyping status gaps), #14 (occ 2714 envelope reuse), **#18** (loc-50 event latitudes finalized against the manilla), **#19** (event 718 page-1 recovered → loaded as a data-only event).

## 7. Data products

- `LEPA_SQL.db` — **Locations 52, Events 723, Occurrences 3,797, Multimedia 4,383, Phenotyping 2,312, Germplasm 1,980** (785 from 2025 + 1,195 from 2026), including all prior-year data, the full 2026 season, the genotyping integration and the 2026 seed accessions so far.
- `staging_2026/` — reviewed staging + the 3 override files + `stageB_*` staging.
- Scripts: `germplasm_seeds.py` (Stage C, seed sheets → `Germplasm`, with registry, `--report`, and `--cleaner-worksheet` / `--assign-cleaners` for cleaner attribution), `seed_cleaners_report.py` (cleaner leaderboard), `field_forms_ocr.py` (Stage A), `stageB_load.py` (Stage B linking — the forms-first loader), `verify_event_barcodes.py` (event barcode ground-truthing), `01_ingest_register.py` (image ingest).

## 8. 2026 season coverage & collections (Ian Robertson's checklist)

The single authoritative roster for the season — reproduced from Ian's *2026 Checklist of Seed Collections* and merged with the DB occurrence yield (this replaces the separate per-EO count table; the information appears once, here). Every EO / location the crew considered in 2026, with its outcome, location number, and — for sampled EOs — the occurrences collected. A blank **EO # (Name)** cell means the row is another location of the EO named in the row above. **Map** = a region map thumbnail accompanies that row in the source document (multi-region EOs).

**Legend:** ✓ = seeds collected · Ø = visited, but no samples collected (no plants found, or seed already dropped / plants too far gone) · **DNV** = did not visit. **occ** = occurrences collected, given as the whole-EO total on that EO's first sampled row (blank on its other rows and on Ø/DNV rows); `—` = none.

**Totals:** **43** locations with seeds collected · **13** visited, no samples collected (Ø) · **15** did-not-visit (DNV). Occurrence total = **1,581** across 19 EOs (season complete through 2026-07-21).

| Status | EO # (Name) | Location | occ | Map |
|---|---|---|---|---|
| ✓ | 68 (S of New Plymouth) | 0005 | 10 | |
| ✓ | 69 (S of New Plymouth) | 0041 | 7 | |
| ✓ | 70 (W of Graveyard Gulch) | 0026 | 42 | |
| ✓ | 118 (Firebird Raceway) | 0004 | 25 | |
| ✓ | 76 (Hartley Rd) | 0002 | 8 | |
| ✓ | 52 (Woods Gulch) | 0003 | 1 | |
| ✓ | 38 (Eagle Bike Park) | 0001 | 37 | |
| ✓ | 32 (Ten Mile Creek) | 0006 | 137 | map |
| DNV | 48 (East Kuna Rd) | 0007 | — | |
| Ø | 24-1 (Kuna Butte) | 0022 | | map |
| ✓ | 24-2 (Kuna Butte) | 0023 | 6 | map |
| ✓ | 24- (Kuna Butte: no subEO) | 0024 | | map |
| Ø | 24-7 (Kuna Butte) | 0025 | | map |
| DNV | 24-12 (Kuna Butte) | | — | map |
| ✓ | 25 (Melba Butte) | 0020 | 106 | |
| ✓ | | 0021 | | |
| DNV | 18-2 | | — | map |
| Ø | 18-4 (Past Initial Point) | | | map |
| Ø | 18-5 | | | map |
| Ø | 18-6 (Swan Falls Rd) | | | map |
| ✓ | 18-7 (Kuna Butte SW) | 0019 | 239 | map |
| Ø | | 0015 | | map |
| ✓ | | 0017 | | map |
| ✓ | | 0016 | | map |
| ✓ | 18-8 (W of EO18-7) | 0018 | | map |
| DNV | 18-9 | | — | map |
| DNV | 18-12 | | — | map |
| ✓ | 27-1 (Red Tie area OCTC) | 0012 | 473 | map |
| ✓ | | 0011 | | map |
| ✓ | | 0037 | | map |
| ✓ | | 0045 | | map |
| ✓ | | 0046 | | map |
| ✓ | | 0050 | | map |
| ✓ | 27-? (between Figgins and PV) | 0044 | | map |
| ✓ | 27-2 (Figgins OCTC) | 0009 | | map |
| ✓ | 27-3 (Pleasant Valley OCTC) | 0010 | | map |
| ✓ | 27-5 | 0043 | | map |
| ✓ | 67 (Powerline OCTC) | 0039 | 6 | map |
| Ø | 77 (Sand Creek) | | | |
| DNV | 104 (S of Leone) | | — | |
| DNV | 72-1 (SW of Leone) | | — | |
| DNV | 72-2 (SW of Leone) | | — | |
| DNV | 72-3 (SW of Leone) | 0040 | — | |
| Ø | 15 (Simco Rd) | | | |
| ✓ | 30-1 (Soles Rest Creek) | 0013 | 73 | map |
| ✓ | 30-2 | 0042 | | map |
| ✓ | 30-3 | 0051 | | map |
| ✓ | 30-4 | 0052 | | map |
| Ø | 112 | | | map |
| ✓ | New 2026 (no EO → prov. EO_NEW2026) | 0053 | 7 | map |
| DNV | 31 (Bown's Creek) | | — | |
| DNV | 20 (Soles Rest Creek) | | — | |
| DNV | 51-5 (Hot Creek) | | — | |
| ✓ | 29 (Mountain Home SE) | 0008 | 9 | |
| DNV | 120 (N of Transfer Station) | | — | |
| DNV | 121 (Gailey Reservoir) | | — | |
| ✓ | 61 (SE of Reverse) | 0038 | 25 | |
| Ø | 116 (I-84/Bennett Rd) | | | |
| ✓ | 8 (Hammett Hills) | 0027 | 272 | map |
| ✓ | | 0028 | | |
| Ø | | 0029 | | |
| ✓ | | 0047 | | |
| Ø | 26-1 (Alkali Creek) | 0030 | | |
| DNV | 26-2 (Alkali Creek) | 0035 | — | |
| ✓ | 26-3 (Alkali Creek) | 0031 | 98 | map |
| ✓ | | 0032 | | map |
| ✓ | | 0033 | | map |
| ✓ | | 0034 | | map |
| ✓ | | 0048 | | map |
| ✓ | | 0049 | | map |
| Ø | 26-4 (Alkali Creek) | 0036 | | map |

**Reconciliation notes (checklist vs. the loaded DB):**
- The checklist groups **location 50 under EO27-1 (Red Tie area OCTC)**, whereas the July-17 load labelled loc 50 as EO27 "Region 3" (reconstructed with no field email). Ian's roster is the authoritative sub-EO assignment. *(The loc-50 event latitudes flagged in GitHub **#18** were finalized against the manilla 2026-07-23 — 687/688 confirmed, 689 corrected; #18 resolved.)*
- **Location 44** is resolved by the checklist as **EO27-? "between Figgins and Pleasant Valley"** (previously flagged as within EO27 but outside any official sub-EO boundary).
- **Loc 15 (EO18-7) and loc 30 (EO26-1)** were visited but **no samples were collected** in 2026. Ian confirmed this on 2026-10-05, correcting two ✓ marks on his checklist to **Ø** (EO26's occurrence total now sits on the 26-3 row).
- **EO48 (loc 7)** and **EO26-2 (loc 35)** are confirmed **DNV** (time-skipped, both low-prospect) — matching Ian's July-21 email.
- **EO30-3 (loc 51)**, **EO30-4 (loc 52)**, and the **New-2026 BLM-found population (loc 53)** are the July-21 final-day additions (30 plants, occ 3843–3872), now loaded; **EO112 was visited but held no Lepa** (Ø).
- **loc 53 has no official EO** (Ian marked "No EO"; nearest EO112 held no Lepa in 2026 or 2013). It is databased under a **provisional EO, EOID 21 / `EO_NEW2026`** so its 7 plants (occ 3866–3872) are fully attributed — rename the EOCode when IDFG assigns an official number.
- **One seedless slick spot on 2026-07-21 (loc 51, event 718)** was initially unrecordable (only its page 2 had been imaged). Peggy provided the missing page 1 (2026-07-22), and it is now loaded as a **data-only event** — 62 fruiting individuals, 25 rosettes, condition 2.5, 0 seed collections (the EO61-style effective-population-size case). GitHub **#19 resolved**.

## 9. Data-integrity log

### 2026-10-17 — sweep and corrections from the envelope photos

A read-only sweep of all 723 `Events` rows (run from
[`LEPA_mate_limitation`](https://github.com/svenbuerki/LEPA_mate_limitation),
which uses these records to build its populations and demes) checked dates,
fruiting and rosette counts, coordinates and envelope-photo links. Each fix
was checked against the envelope photo; previous values are kept in the
record's `eventRemarks` (`Multimedia.remarks` for photos), and a database
backup was taken before every change (`SQL_DB/LEPA_SQL.db.bak-20261017-*`).
No coordinates are given here: this repository is public.

| What | Events | Fix |
|---|---|---|
| Date without a year (`MM-DD`) | 65 (660 – 724: EO26, EO26-3, EO27, EO27-1, EO29, EO30-3, EO30-4, EO61, EO_NEW2026) | `MM-DD-2026` (photos all dated 2026-07-21). These events were previously left out of every population and deme. |
| Coordinates malformed or mistyped | 11 (71, 246, 262, 270, 271, 275, 278, 283, 286, 341, 566) | Corrected from the sheets. 283's sheet is itself wrong; set to the nearest-cluster reading (confirmed by S. Buerki). 566 had 565's coordinates copied. |
| Fruiting count stored as text | 4 (246, 248, 261, 356) | Number kept in `organismQuantityFertile` (`>200` → 200); fruited / failed note moved to remarks. |
| Fruiting count missing or wrong | 7 (424, 499, 503, 504, 513, 520, 521) | From the sheets. 520, 521 had the count in the rosette column; 499 had the two columns swapped; 424 is overwritten on the sheet (83, possibly 88 — #25). |
| Rosette count missing or wrong | 15 (281, 499, 505, 509, 513, 514, 516, 519, 520, 521, 526, 528, 531, 532, 533) | From the sheets. "Ø" had been entered as blank → 0; 519 had a dropped digit (210); 281 `30 TINY` → 30. |
| Envelope photos linked to the wrong event | 42 photos, events 495 – 515 (loc 11) | Photo filed under event N showed event N − 2's barcode (first two: 514, 515). Re-linked to the barcode on the sheet; event 262's photo titles corrected (said "event 282"). |

**After these fixes:** every event has a date with a year and a numeric
fruiting count; every event except 13 has numeric coordinates; rosette counts
are complete except 540, 560, 569, 570 (blank or illegible on the sheet).

**Still open (issue #25):** event 13 (no coordinates); 6 same-year pairs at
one GPS point in 2025 (EO76, EO118, EO70 — no 2025 envelope photos); 8
events far from the rest of their location; 424's fruiting count; 517's
rosette count; the four missing rosette counts; a barcode check of the other
photo batches.

**Downstream.** `LEPA_mate_limitation` re-ran its full pipeline on the
corrected data. Its populations were renumbered (two EO18-7 populations
merge once the corrected EO18-7 / EO18-8 events are placed), so
`Events.populationID` / `demeID` and the `Populations` / `Demes` tables here
need refreshing from its `tables/step29a_event_to_deme.tsv`. The "Phase 5 gap"
columns in § 1 come from the earlier location-level design and should be
regenerated from its per-population sampling tables
(`step29c_sampling_per_population_2025.tsv` / `_2026.tsv`).

### 2026-10-18 — fruiting counts vs plants sampled; population/deme refresh

A second check compared each event's fruiting count with the number of
plants sampled (a sampled plant must be fruiting). **18 events** had wrong
counts and were corrected from the envelope photos (previous values in
`eventRemarks`; backup `SQL_DB/LEPA_SQL.db.bak-20261018-153546`):

| Error | Events |
|---|---|
| Fruiting and rosette counts swapped | 266, 272, 280, 291, 297, 384, 443 |
| Fruiting count entered as 0 or 1 though the sheet shows a number | 269, 287, 290, 299, 305, 318, 412, 434, 632, 672 |
| Fruiting area (`0.02`) typed into the rosette field | 329 |

Most are EO18-7 / EO18-8 (loc 16–18), the large population used as the
BIG side of the mate-limitation pilot. Event 269's photo titles were
corrected ("event 288" → 269).

**Recorded-only slickspots.** Six events have a fruiting count but no
occurrences: 709, 710, 711, 713 (EO61) and 718 (EO30-3), where the crew
arrived too late to collect seed, and 59 (EO27, 2025, no remark). The
mate-limitation pipeline now counts their plants in its demes; they supply
no seed.

**Population / deme refresh.** `Events.populationID` / `demeID` /
`eventYear` and the `Populations`, `Demes` and `BottleneckLineages` tables
were refreshed from `LEPA_mate_limitation` (48 populations, 5 BLs) with the
updated `Analyses/populations_and_demes/01_create_populations_demes_tables.py`.

**Still open** (issue #25 comment of 2026-10-18): 244 and 306 (sheets show
fewer fruiting plants than sampled), 9 and 179 (2025, no envelope photos),
59 (why not sampled), 329 (envelope note about a plant-photo link), 246
(duplicated remark).


### 2026-10-22 — new 2026 site (loc 53) assigned to EO112

Location 53, found in 2026 on a BLM tip and databased under the provisional
code `EO_NEW2026`, is assigned to **EO112** for now (Sven): it is the nearest
EO (which held no Lepa in 2013 or 2026), new to our sampling. Changed
`EOs.EOCode` of EOID 21 and `Locations.locationCode` of location 53 from
`EO_NEW2026` to `EO112`; the location remark keeps the previous values and
notes that the assignment is pending a check against the EO112 boundary.
Backup `SQL_DB/LEPA_SQL.db.bak-eo112-20261022-082336`; integrity and foreign
keys OK. The eight photo titles in `Multimedia` that contain `EO_NEW2026` are
left unchanged. `LEPA_mate_limitation` was re-run and `Populations` refreshed.

### 2026-10-20 — populations and demes refreshed (48 → 44 populations)

`LEPA_mate_limitation` re-ran its pipeline on today's corrections and the 92
new accessions; the loader then refreshed `Populations`, `Demes` and
`BottleneckLineages` and every event's population / deme. Backup
`SQL_DB/LEPA_SQL.db.bak-units44-20261020-140914`. Verified event by event
(723 events, none unassigned), foreign keys and integrity OK.

- **48 → 44 populations.** Four single-event populations existed only because
  of the mistyped coordinates; with events 466, 681, 252 and 264 corrected
  they rejoin EO27, EO26, EO38 and EO68-3. Event 13 (estimated position)
  joins EO76.
- **Demes:** 99 in 2025 (was 100) and 189 in 2026 (was 193).
- **No population split and no BL changed**, but population IDs are
  renumbered (1 … N within BL). Old → new IDs and the new results are in
  `LEPA_mate_limitation/Project_outline.md`.

### 2026-10-20 — issue #25 answers (Peggy) and the 2025 envelopes

Peggy checked the paper envelopes and the field team for every item still
open on #25, and photographed the 2025 envelopes of six locations (EO38 loc 1,
EO76 loc 2, EO118 loc 4, EO27 loc 9, EO27RT loc 12, EO70 loc 26: 6 location
forms, 54 events, both pages). Previous values are kept in `eventRemarks` /
`occurrenceRemarks`; backup `SQL_DB/LEPA_SQL.db.bak-issue25-20261020-132247`.

| What | Events | Change |
|---|---|---|
| Coordinates mistyped (one digit) | 252, 264, 466, 493, 681 | Corrected from the field team's GPS; each now sits with the other events of its location. |
| Coordinates confirmed correct | 29, 301, 326 | Remark only. 301 is a plant collected in the road on the way back to the truck and may belong with another location (open). |
| Same GPS point on two sheets | 15 / 17, 20 / 21, 31 / 32, 34 / 92, 90 / 91, 109 / 138 | Confirmed as separate slick spots; remark only (the sheets carry one point, so no better coordinate exists). |
| Fruiting / rosettes swapped | 244 | 10 fruiting / 3 rosettes (the sheet's 3 / 10 were transposed; 6 plants sampled). |
| Fruiting count too low | 179, 306 | 2 each (2 plants collected). |
| Rosettes blank or scribbled out | 540, 560, 569, 570 | 0 (field team: most likely none). |
| Confirmed as entered | 424 (83 fruiting), 517 (19 rosettes), 329 (plant-photo links) | Remark only. |
| Plants under the wrong event | 9 → 59 | Occurrences 226 – 230 (germplasm 127 – 131) belong to event 59, as listed on its envelope; their `Germplasm` rows also carried event 9 / location 1 and now carry event 59 / location 9. Event 9 keeps its one plant (occ 21, germplasm 7). |
| Duplicated remark | 246 | The seed-processing copy of the field note was removed. |
| Coordinates missing | 13 | Confirmed missing on the sheet; left blank (not inferred). |

**Full check of the 2025 envelopes.** Every field on the photographed sheets
was read and compared with the database: dates, location, coordinates, slick
spot size, defined area, condition, fruiting and rosette counts, crown,
associated plants, and on page 2 every plant barcode (= `occurrenceID`) and
germplasmID. All plant barcodes and germplasmIDs match, apart from the event
9 / 59 error above. A few sheet values are ambiguous and were **not**
changed; they are listed on #25 for Peggy:

- event 12 slick spot size: the sheet's digit reads as a crossed 7 (DB 1);
- event 14 crown: the sheet may read 20 (DB 10);
- event 4 crown: the sheet gives two values, "A = 4, B = 15", circled with a "?" (DB 10);
- events 16, 17, 19, 22, 23, 27, 29, 30, 92: the crown field holds a total
  fruiting area ("1.5 m² total" etc.), and the DB crown is blank — these could
  go to `measurementValuePlantArea`;
- events 107 – 109, 138, 139: crown written in cm² (DB keeps the number).

**Envelope photos.** The 116 photos are in `Multimedia` (3628 – 3743, type
`field form`, renamed `LEPA_<photo date>_<sha8>.jpg`, photo GPS removed):
location forms on their location, pages 1 and 2 on their event. Event 9's
page 1 was not photographed (event 8's page 1 was photographed twice).

**Downstream.** Event 59 is no longer a recorded-only slick spot (it has its
5 sampled plants), and five events moved back into their location's cluster,
so `LEPA_mate_limitation` should re-run its pipeline and the populations /
demes should be refreshed here afterwards.

**Decisions on the open #25 items (Sven, 2026-10-20).** Backup
`SQL_DB/LEPA_SQL.db.bak-issue25decisions-20261020-133703`.

- **Event 13:** coordinates **estimated** as the midpoint of events 12 and 14 (57 m apart), as
  Peggy proposed; the remark says it is an estimate, not a field GPS reading.
- **Event 301:** kept with its location (remark added).
- **Fruiting area in the 2025 crown field:** events 16, 17, 19, 22, 23, 27, 29, 30, 92 now carry
  that value in `measurementValuePlantArea` (m²); crown left blank.
- **Ambiguous sheet values** (events 4, 12, 14), checked by Sven: event 4's crown was written as two values, A = 4 (annuals) and B = 15 (biennials); the stored crown is their average, 9.5, with both values in the remark. Event 12's slick spot size (1 m²) and event 14's crown (10) are confirmed as entered.
- **Photo barcodes:** the 89 event page-1 photos registered today (2025 envelopes and the
  2026-10-20 seed-sheet batch) were decoded; every one matches its event.
- **Data-entry checks** are now listed in `IMAGE_PIPELINE_GUIDE.md` (Stage A, "Data-entry checks").
- **`Multimedia.multimediaStorage`** now reads `Local: SQL_DB/Multimedia_main` for the 3,812 photos
  stored there (it said "Google Drive"); the loaders write this value from now on. One 2025 plant
  photo of occurrence 220 (multimedia 16) is not in that folder and keeps the old value.

### 2026-10-23 — full check of the 2025 field forms

Peggy photographed the remaining 2025 field forms (396 photos: 185 event envelopes, both pages, and
27 location forms; with the 2026-10-20 set, every 2025 event except 127's page 1, and every 2025
location except 22–25). Every field was read and compared with the database; differences were read a
second time. **All plant barcodes and germplasmIDs match.** Four clear entry errors were corrected
from the sheets (backup `SQL_DB/LEPA_SQL.db.bak-2025forms-20261023-150930`, previous values in
`eventRemarks`): event 46 fruiting 98 → 48; event 203 slick spot 10.5 → 20.5 m²; event 110 defined
area No → Yes; event 35 rosettes 20 → 70. Coordinate differences (events 38, 53, 99, 116, 150, 180,
217; location 37; location 3 blank on its sheet), event 68's location (sheet 16, DB 15), two
ambiguous fruiting counts (114, 153) and the missing photos are listed for later examination in
**[#26](https://github.com/svenbuerki/Genetic-Rescue-DB/issues/26)** — the database was not changed
for them. The 396 photos are in `Multimedia` (3814–4209, type `field form`).

### 2026-10-28 — issue #26 answers (Peggy) and the last 2025 photos

Peggy checked every item on [#26](https://github.com/svenbuerki/Genetic-Rescue-DB/issues/26)
against the paper forms and the field team (backup `SQL_DB/LEPA_SQL.db.bak-issue26-20261028-094406`):

- **Corrected from the form:** event 53 latitude and event 99 longitude (the forms were right, the
  database wrong; previous values in `eventRemarks`).
- **Database confirmed:** events 38, 51, 116, 180, 192, 217 (coordinates), 68 (location 15),
  114 (46 fruiting) and 153 (8 fruiting); event 150's form says "42." — a field-team error.
- **Location 3:** its coordinates are not on the form; they come from Teo Geisler's email of
  2025-10-14, converted from degrees-minutes-seconds (noted in `locationRemarks`). Location 37's form
  lacks the minus sign only.
- **New photos** (13): event 127 page 1, and the location forms of locations 22–25 with their events
  (106, 134–136). All match the database. With these, **every 2025 location form and every 2025 event
  page 1 is photographed except event 9's page 1.** Multimedia 4215–4227.


### 2026-10-28 (later) — event 9 page 1; location 37 seeds

Peggy's last 2025 photos — **event 9's page 1** and a clearer photo of **location 1's form** — match the
database in every field (location 1's latitude matches exactly; the earlier small difference was a misread
digit). **Every 2025 location form and both pages of every 2025 event are now photographed and checked.**
Location 37's seed envelopes (38 plants, germplasm 1749–1786) were loaded; location 37 is complete.


### 2026-11-10 — location 4 seeds

Location 4's envelopes (6 photos: the location form and the seed sheets of events 266–269 and 277) were
loaded: **25 plants, germplasm 1337–1338, 1589–1596 and 1898–1912, 5.45 g**. Location 4 is complete. Five
weights were checked by Sven against the envelope photos (germplasm 1337, 1589, 1590, 1591, 1594).
Event 266's 15 accessions were cleaned by Peggy (PM, 2026-11-09); the other 10 carry no readable initials.
The field notes on the sheets (plant sizes, a plant still flowering) were kept out of the seed notes.


### 2026-11-21 — location 6 seeds (first part)

Location 6 (EO32) envelopes, first part: 23 photos (the location form and 22 seed sheets) were loaded,
**110 plants, germplasm 1870–1999 (except 1898–1912, used at location 4, and 1935–1939, not on these
sheets), 25.16 g**. 27 plants are still to come. Seven weights with overwritten or extra digits were
checked by Sven against the envelope photos; germplasm 1944 is recorded as written, 0.01369 g. Cleaners from
the per-row initials: Peggy 69, Lizzie 21, Ashley 13, Jayden 4, Alex 2, and Megan Marty 1 (germplasm 1886,
initialled "mm" in green ink; identified by Sven, new person 14). The same "mm" on germplasm 1740 (occ 2525, location 16), credited to
Peggy on 2026-10-25, was also moved to Megan. Occurrence 2897 (germplasm 1934) is the EO32
event-404 plant; its earlier reassignment to 2909 was reversed in the database, as recorded in its remark.


### 2026-11-24 — location 6 seeds (rest); location 6 complete

Peggy photographed the remaining location 6 (EO32) envelopes: 15 photos (the location form and 14 seed
sheets), **27 plants, germplasm 2000–2005 and 2009–2029, 3.54 g**. No cell needed checking. **Location 6
is complete: 137 of 137 plants, 28.70 g.** Cleaners from the per-row initials: Peggy 19, Kylie 5,
Lizzie 2, Teo 1. Germplasm numbers 1935–1939 and 2006–2008 were not used at location 6. The field notes
"most too far gone (dropped seeds)" and "very far gone plants" were kept out of the seed notes.


### 2026-11-26 — location 20 seeds (most of the rest)

Peggy photographed location 20 (EO25-A) envelopes: 7 photos (the location form and the seed sheets of
events 364, 357, 352, 358, 348 and 350), **49 plants, germplasm 1597–1623, 1668–1677 and 2030–2044 (except
2039–2041), 18.35 g**. Location 20 now has 87 of 98 plants; events 351, 362 and 363 (11 plants) are still to
be photographed. Four overwritten weights on event 364's sheet were confirmed by Sven from the photo.
Cleaners: Isaac 16, Teo 14, Peggy 7, Megan 5 ("mm"), Lizzie 3, Ian 3, Ashley 1. Event 364's seed notes
("very small seeds" on plants 2721–2724, "small aborted fruits" on 2730) were added to its event remarks.
Numbers 1597–1623 and 1668–1677 had been unused gaps in the series; they turned out to be these location 20
envelopes. The priority column of the first table was re-synced with the cleaning-priority list.

On the same day, Ian sent the list of germplasm he confirms he cleaned (197 IDs, signed envelopes). 152 were
already credited to him, 38 were unassigned and are now credited to him, 7 (2055–2065) are not loaded yet, and
none was credited to anyone else. Ian is now at 222; 216 germplasm remain unassigned. The list is kept in
`staging_2026/ian_confirmed_germplasm_20261126.csv`.

**Handwriting round 3 (2026-11-26).** With reference sheets for all 11 cleaners (2–3 envelopes each with
per-row initials), the 59 envelopes still holding unassigned germplasm were compared by handwriting.
- **21 germplasm, high confidence, applied:** Alex 8 (1231–1236, 1313–1314), Jayden 8 (1016–1019, 1593–1596),
  Sam 5 (1093–1094, 1370–1372).
- **10 more credited to Sam (Sven's decision):** rows initialled by two cleaners including SB, in Sam's hand
  (1393–1397, 1458–1461, 1689, 1739).
- **The other 184** are listed by proposed cleaner, with images, in
  [#31](https://github.com/svenbuerki/Genetic-Rescue-DB/issues/31) for the team to confirm. This includes
  1738 (row initialled "AZ-EB"), which is left open.

**Team replies on #31 (2026-11-30).** Ian and Isaac reviewed the proposals: **+7 Ian, +62 Isaac** (Isaac's
are the blue-ink weights in the envelopes that could not be separated by handwriting). #47 is not Ian's and
#40 is not Isaac's. 1406 was claimed by both; Ian then read the envelope by pen colour and the photo agrees (1406 red → Ian, 1407 blue → Isaac). Their suggestion that weights without a leading
zero are Teo's (1316–1319, 1324, 1333, 1334, 1348) waits for Teo. Peggy then claimed 1158–1160 (proposed for Jayden), and Kylie said 1563 is not hers. On 2026-12-01 Teo claimed the open germplasm of nine envelopes plus seven more (+30), Alex claimed 1467–1471 (+5), and Sam said 1351, 1545, 1155 and 1157 are not his, so the rest of his proposals were credited to him (+14). 61 germplasm remain open.


### 2026-12-01 — locations 50 and 8 complete; location 28 part 2; event 351 found

28 photos (Sven): 25 seed sheets, the location forms of locations 50 and 8, and the cover of the
"Location 0028, Part 2" folder. **69 plants, 15.8 g**, all with per-row or per-sheet initials.
- **Location 50 (EO27) and location 8 (EO29) are complete** (17 and 9 plants).
- **Location 28:** the July-14 events are loaded; 162 of 163 plants, only occ 3412 (#21) left.
- **Location 20:** event 351's envelope (2665–2667, germplasm 2039–2041) was misfiled in the location 28
  bundle. Events 362 and 363 (8 plants) are still not found (#30).
- **Issue #28 answered:** germplasm 1935–1939 and 2006–2008 are on location 50's envelopes.
- **Event 604 correction (Sven):** its envelope lists plants 3552–3554, a field-form error (5 written for 3)
  copied by the cleaner. The board photos read OC 3532–3534, EV 0604, L#28, while 3552–3554 are location 27
  plants with their own germplasm. Germplasm 2078–2080 were loaded on 3532–3534, with a remark on each plant.
- Eight weights were confirmed by Sven from the photos. The location-form check was waived for locations 28
  and 20, whose forms were photographed with earlier batches.

**Later the same day — events 362 and 363 found; location 20 complete.** Sven found both envelopes.
Event 362: 2710–2713 → germplasm 1635–1638 (Lizzie). Event 363: 2714–2717 → 1624–1627 (no initials).
Event 362's envelope also lists plant 2714 (the reused field envelope of #14) as germplasm **1639** with
the weight written as "missing". 2714's seeds are germplasm 1624 (0.8502 g) in event 363's envelope.
**On Sven's decision, 1639 is kept in the database with no weight**, so plant 2714 has two germplasm
records; both are explained in its occurrence remark and in event 362's remarks. Location 20 is complete
(98 of 98). The "CR" envelope (germplasm 1721) was credited to Alex.


### 2026-12-03 — location 34 complete

Peggy photographed location 34 (EO26-3): the location form and 7 seed sheets (IMG_8227–8234), **18 plants,
germplasm 2108–2125, 1.49 g**. Cleaners: Isaac 7, Ashley 6, Jayden 4, Sam 1. On event 667's sheet the cleaner
wrote "* Swapped Germplasm" and corrected rows 1 and 8 (field order 3714 first, 3721 last). It was loaded as
corrected (3721 → 2111, 3714 → 2118), confirmed by Sven, with a remark on both plants. Event 671 note: "lots of
small red flaky seeds" (plant 3727).


### 2026-12-09 — locations 33, 48 and 49 complete

Sven photographed the envelopes of three EO26 locations: 3 location forms and 19 seed sheets (22 photos,
PXL_20261209_*), **36 plants, germplasm 2126–2161, 4.21 g**: location 33 (11 plants), 48 (18) and 49 (7).
Cleaners: Lizzie 19, Ashley 8, Megan 4, Isaac 3, Jayden 2. Two weights were confirmed by Sven (3703 0.0736,
3748 0.0483), and germplasm 2138's plant number, written "373/", was confirmed as 3731.
