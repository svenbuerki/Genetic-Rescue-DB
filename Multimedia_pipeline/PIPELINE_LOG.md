
## 20260627-153403 — 01_ingest_register --apply
- source `/Users/sven/Documents/Current_projects/LEPA_fieldwork_protocol/SQL_DB/Multimedia_images` years ['2025', '2026']; copied 948 new files into `Multimedia_main/` (948 unique, 0 duplicate bytes)
- Multimedia identifiers migrated to `LEPA_<year>_<sha8>.jpg`: 809; new registered: 139; ambiguous: 0
- DB backup `LEPA_SQL.db.bak-ingest-20260627-153403`; registry `Multimedia_main/file_registry.csv`

## 20260627-154223 — 01_ingest_register --apply
- source `/Users/sven/Documents/Current_projects/LEPA_fieldwork_protocol/SQL_DB/Multimedia_images` years ['2025', '2026']; copied 948 new files into `Multimedia_main/` (948 unique, 0 duplicate bytes)
- Multimedia identifiers migrated to `LEPA_<year>_<sha8>.jpg`: 809; new registered: 139; ambiguous: 0
- DB backup `LEPA_SQL.db.bak-ingest-20260627-154223`; registry `Multimedia_main/file_registry.csv`

## 20260627-161313 — 03_phenotype --load phenotype_results.csv --apply
- inserted 21 Phenotyping rows; skipped 0 already-measured; backup `LEPA_SQL.db.bak-pheno-20260627-161313`

## 20260627-161645 — DB correction (occ 226-230)
- occ 226-230 EOID 1->9 (EO38->EO27), locationID 1->9, occurrenceDate 06-17-2025->07-08-2025; Multimedia.createDate->07-08-2025. Data-entry error confirmed by board OCR + EXIF + neighbours. Backup `LEPA_SQL.db.bak-fix226-20260627-161645`

## 20260627-161703 — 03_phenotype --load phenotype_results_226-230.csv --apply
- inserted 4 Phenotyping rows; skipped 0 already-measured; backup `LEPA_SQL.db.bak-pheno-20260627-161703`

## 20260627-162631 — flag occ 220 image lost
- Multimedia (occ 220) remarks set to IMAGE LOST (deleted from Drive, no local copy). Backup `LEPA_SQL.db.bak-occ220-20260627-162631`

## 20260627-163254 — flag un-phenotyped images
- GitHub issue svenbuerki/Genetic-Rescue-DB#5 filed; Multimedia.remarks tagged on 18 'plant below board' images + occ 220. Backup `LEPA_SQL.db.bak-noplant-20260627-163254`

## 20260627-222520 — add Events.measurementValuePlantArea
- new columns measurementValuePlantArea(+Unit) on Events; Terms 69/70 (tableID 2). 2026 forms map the crown/area field here; measurementValueCrownAvg kept for 2025 (215 rows). Backup `LEPA_SQL.db.bak-plantarea-20260627-222520`
- 20260627-222609 — REVERTED measurementValuePlantArea add (user: leave unchanged for now, investigate later)

## 20260627-222825 — add Events.measurementValuePlantArea (re-applied)
- new columns measurementValuePlantArea(+Unit) on Events; Terms 69/70 (tableID 2). Recorded from 2026 field campaign; measurementValueCrownAvg kept for 2025 (215 rows). Backup `LEPA_SQL.db.bak-plantarea-20260627-222825`

## 20260627-224231 — field_forms_ocr --load field_forms_results.json
- staged 6 locations (5 revisit / 1 new), 17 events, 83 occurrences; occurrenceID collisions: 0. Review staging_2026/ before load.

## 20260627-225019 — field_forms_ocr --load field_forms_results.json
- staged 6 locations (5 revisit / 1 new), 17 events, 83 occurrences; occ collisions 0. Table-only cols auto-filled (EOID, taxonID, basisOfRecord, reproductiveCondition, provenance, eventSizeUnit, stateProvince, country, locationCode/subEOID). Review staging_2026/.

## 20260627-225645 — field_forms_ocr --load field_forms_results.json
- staged 6 locations (5 revisit / 1 new), 17 events, 83 occurrences; occ collisions 0. Table-only cols auto-filled (EOID, taxonID, basisOfRecord, reproductiveCondition, provenance, eventSizeUnit, stateProvince, country, locationCode/subEOID). Review staging_2026/.

## 20260627-231531 — field_forms_ocr --load field_forms_results.json
- staged 6 locations (5 revisit / 1 new), 17 events, 84 occurrences; occ collisions 0. Table-only cols auto-filled (EOID, taxonID, basisOfRecord, reproductiveCondition, provenance, eventSizeUnit, stateProvince, country, locationCode/subEOID). Review staging_2026/.

## 20260627-232050 — field_forms_ocr --load field_forms_results.json
- staged 6 locations (5 revisit / 1 new), 17 events, 84 occurrences; occ collisions 0. Table-only cols auto-filled (EOID, taxonID, basisOfRecord, reproductiveCondition, provenance, eventSizeUnit, stateProvince, country, locationCode/subEOID). Review staging_2026/.

## 20260627-232425 — field_forms_ocr --load field_forms_results.json
- staged 6 locations (5 revisit / 1 new), 17 events, 84 occurrences; occ collisions 0. Table-only cols auto-filled (EOID, taxonID, basisOfRecord, reproductiveCondition, provenance, eventSizeUnit, stateProvince, country, locationCode/subEOID). Review staging_2026/.

## 20260627-233418 — field_forms_ocr --load field_forms_results.json
- staged 6 locations (5 revisit / 1 new), 17 events, 84 occurrences; occ collisions 0. Table-only cols auto-filled (EOID, taxonID, basisOfRecord, reproductiveCondition, provenance, eventSizeUnit, stateProvince, country, locationCode/subEOID). Review staging_2026/.

## 20260627-233612 — field_forms_ocr --commit --apply
- inserted 1 Locations, 17 Events, 84 Occurrences from Stage A staging. Backup `LEPA_SQL.db.bak-formsload-20260627-233612`.

## 20260627-233916 — field_forms_ocr --forms-mm --apply
- linked 40 field-form images to Multimedia (6 Location tableID 9, 34 Event tableID 11); copied to Multimedia_main. Backup `LEPA_SQL.db.bak-formsmm-20260627-233915`.

## 20260628-023623 — stageB_load --apply
- linked 80 2026 plant images to occurrences (Multimedia tableID 13) + 76 Phenotyping rows. Backup `LEPA_SQL.db.bak-stageB-20260628-023623`.

## 20260628-214255 — EO118 occ 2395-2403 -> event 266 (issue #8)
- inserted 9 occurrences (not seed-collected; event assigned by Sven). Backup `LEPA_SQL.db.bak-eo118occ-20260628-214255`

## 20260628-214537 — stageB_load --apply
- linked 9 2026 plant images to occurrences (Multimedia tableID 13) + 9 Phenotyping rows. Backup `LEPA_SQL.db.bak-stageB-20260628-214537`.

## 20260628-214848 — field_forms_ocr --load eo38_forms_results.json
- staged 1 locations (1 revisit / 0 new), 15 events, 39 occurrences; occ collisions 37. Table-only cols auto-filled (EOID, taxonID, basisOfRecord, reproductiveCondition, provenance, eventSizeUnit, stateProvince, country, locationCode/subEOID). Review staging_2026/.

## 20260628-215025 — field_forms_ocr --load eo38_forms_results.json
- staged 1 locations (1 revisit / 0 new), 15 events, 39 occurrences; occ collisions 39. Table-only cols auto-filled (EOID, taxonID, basisOfRecord, reproductiveCondition, provenance, eventSizeUnit, stateProvince, country, locationCode/subEOID). Review staging_2026/.

## 20260628-215114 — field_forms_ocr --load eo38_forms_results.json
- staged 1 locations (1 revisit / 0 new), 15 events, 36 occurrences; occ collisions 36. Table-only cols auto-filled (EOID, taxonID, basisOfRecord, reproductiveCondition, provenance, eventSizeUnit, stateProvince, country, locationCode/subEOID). Review staging_2026/.

## 20260628-215114 — field_forms_ocr --commit --apply
- inserted 0 Locations, 15 Events, 36 Occurrences from Stage A staging. Backup `LEPA_SQL.db.bak-formsload-20260628-215114`.

## 20260628-215155 — stageB_load --apply
- linked 33 2026 plant images to occurrences (Multimedia tableID 13) + 32 Phenotyping rows. Backup `LEPA_SQL.db.bak-stageB-20260628-215155`.

## 20260628-215156 — field_forms_ocr --forms-mm --apply
- linked 0 field-form images to Multimedia (0 Location tableID 9, 0 Event tableID 11); copied to Multimedia_main. Backup `LEPA_SQL.db.bak-formsmm-20260628-215156`.

## 20260628-215808 — field_forms_ocr --load eo38_forms_results.json
- staged 1 locations (1 revisit / 0 new), 15 events, 37 occurrences; occ collisions 37. Table-only cols auto-filled (EOID, taxonID, basisOfRecord, reproductiveCondition, provenance, eventSizeUnit, stateProvince, country, locationCode/subEOID). Review staging_2026/.

## 20260628-215831 — field_forms_ocr --forms-mm --apply
- linked 31 field-form images to Multimedia (1 Location tableID 9, 30 Event tableID 11); copied to Multimedia_main. Backup `LEPA_SQL.db.bak-formsmm-20260628-215831`.

## 20260628-215831 — stageB_load --apply
- linked 0 2026 plant images to occurrences (Multimedia tableID 13) + 0 Phenotyping rows. Backup `LEPA_SQL.db.bak-stageB-20260628-215831`.

## 20260628-220108 — stageB_load --apply
- linked 1 2026 plant images to occurrences (Multimedia tableID 13) + 1 Phenotyping rows. Backup `LEPA_SQL.db.bak-stageB-20260628-220108`.

## 20260628-230142 — Phenotyping occ 2404 from field board
- inserted H=23 W=30 cm (field tape, board-written; image senescent). Backup `LEPA_SQL.db.bak-pheno2404-20260628-230142`

## 20260630-201158 — Event renumber (barcode audit)
- Barcode-verified fixes (wrong->true): 265->263, 281->261, 282->262, 285->265, 288->269. Cascaded Events/Occurrences/Multimedia. Backup `LEPA_SQL.db.bak-eventfix-20260630-201158`

## 20260630-205756 — EO18-7 Stage A load
- +32 Events (270-302 gap 277), +103 Occurrences (2417-2519), loc 17 revisit, all 06-29-2026. Backup `LEPA_SQL.db.bak-eo18load-20260630-205756`

## 20260630-205852 — EO18-7 Stage B
- +103 Multimedia (tableID 13), +100 Phenotyping. Backup `LEPA_SQL.db.bak-eo18stageB-20260630-205849`

## 20260630-205946 — EO18-7 forms-mm
- +65 field-form images linked as evidence. Backup `LEPA_SQL.db.bak-eo18formsmm-20260630-205945`

## 20260630-210528 — EO18-7 no-plant boards phenotyped from field W/H
- occ 2444/2469/2482 entered from board values (field tape). Backup `LEPA_SQL.db.bak-eo18noplant-20260630-210528`

## 20260630-211242 — recovered occ 2379 (EO69) + Note on skipped 2387-2391
- +1 Occurrence, +1 Multimedia, +1 Phenotyping. Backup `LEPA_SQL.db.bak-recover2379-20260630-211242`

## 20260630-225501 — spelling fixes (locationRemarks)
- 4 fixes: hitoric/invasie/cracters/Plesant. Backup `LEPA_SQL.db.bak-spelling-20260630-225501`

## 20260630-232329 — associatedTaxa homogenization
- normalized 260 Events (34 standard names + group-a fixes; delimiter '; '). Backup `LEPA_SQL.db.bak-taxanorm-20260630-232329`

## 20260630-232813 — landscapeHealth spelling fixes
- 6 fixes: sagebrusgh/chetgrassland/encroched/encorched/encroching. Backup `LEPA_SQL.db.bak-locspell-20260630-232813`

## 20260630-233023 — understorey->understory (American)
- 5 rows. Backup `LEPA_SQL.db.bak-understory-20260630-233023`

## 20260630-234116 — Taxonomy populated + associatedTaxa->taxonID + associatedTaxaOriginal (Term 71)
- +34 Taxonomy rows. Backup `LEPA_SQL.db.bak-taxonomyload-20260630-234116`

## 20260701-025245 — Ian taxonomy corrections
- fescue merged into Vulpia (taxonID 19->18); globemallow->Sphaeralcea munroana; +squirreltail (Elymus elymoides, 36); 8 taxa confirmed-by-Ian; lexicon updated. Backup `LEPA_SQL.db.bak-iantaxa-20260701-025245`

## 20260701-025502 — Vulpia -> Vulpia microstachys (species) per Sven. Backup `LEPA_SQL.db.bak-vulpia-20260701-025502`

## 20260701-025644 — Note 9: EO18-7 field update (76 samples, EO18-8/EO25 plan). Backup `LEPA_SQL.db.bak-note-20260701-025644`

## 20260701-025945 — Leymus merge: wild rye(23) -> Leymus cinereus(13) per Sven. Backup `LEPA_SQL.db.bak-leymus-20260701-025945`

## 20260701-220750 — EO18-7 Location 16 Stage A (batch 2026-06-30)
- +25 Events (303-327, barcode-verified), +76 Occurrences (2520-2595), loc 16 revisit, associatedTaxa homogenized to taxonIDs. Backup `LEPA_SQL.db.bak-b0630A-20260701-220750`

## 20260701-220841 — EO18-7 Loc16 Stage B + forms-mm (batch 2026-06-30)
- +76 Multimedia plant images, +76 Phenotyping, +51 form-evidence images. Backup `LEPA_SQL.db.bak-b0630B-20260701-220841`

## 20260701-220932 — taxa fix ev306: run-together 'cheat sagebush tumble mustard' -> 2;4;7 (per Sven)

## 20260702-151516 — Genotyping foundation: +0 congener taxa, +1402 occurrences (lightweight). Artemisia/Astragalus deferred (Note 10). Backup `LEPA_SQL.db.bak-genofound-20260702-151516`

## 20260702-151840 — TissueBank + TissueTransactions (robust)
- +1699 TissueBank (131 Artemisia/Astragalus skipped), +33 TissueTransactions.

## 20260702-152059 — MolecularBank (DNA extractions)
- +662 MolecularBank (23 Artemisia/Astragalus skipped). Backup bak-molec-20260702-152059

## 20260702-152316 — occurrences: locationID from Master Sheet
- set locationID (+EOID) on 653 genotyping-import occurrences. Backup bak-occloc-20260702-152316

## 20260702-152520 — TissueBank tissueWeight backfill
- tissueWeight set on 1609 rows (604 computed from Weight+tube - tube_avg). Backup bak-tw-20260702-152520

## 20260702-153059 — Sequencing (+cols flowCellID/barcode/libraryNumber/ingroup/plate) + load
- +505 Sequencing from sampling_metadata; 0 had a DNA_Extraction not in MolecularBank (molecularID left NULL). Backup bak-seq-20260702-153059

## 20260702-154534 — MolecularBank fixes + tissue VOID weights
- [1] extractionProtocol<-Master Sheet Kit (580, 0 diffs); [2] recordedDate=2026-07-02; [3] 67 clone line IDs (66 w/ site_number); [4] 31 VOID tissueWeight=0 + 2 typo fixes; [5] 2 Notes. Backup bak-molfix-20260702-154534

## 20260702-155047 — MolecularBank Kit/buffer homogenization
- Omega variants->Omega; buffer DES->MP (68), EB->Omega (3); MP=DES, Omega=EB. Backup bak-kitbuffer-20260702-155047

## 20260702-155325 — MolecularBank quantity..remarks refreshed from DNA bank
- {'qty': 519, 'a280': 80, 'vol': 215, 'loc': 129, 'rem': 84}. Backup bak-molfill-20260702-155325

## 20260702-161018 — GenotypingStatus table (validated vs Peggy's Master; issue #11)
- +885 rows; derived stage flags + nextStep. Backup bak-genostatus-20260702-161018

## 20260702-162357 — Terms + TableModules for biobanking/genetics tables
- TableModules +2 (GenotypingStatus=Genetics, TissueTransactions=Biobanking); Terms +68 (TissueBank, MolecularBank, Sequencing, TissueTransactions, GenotypingStatus). Backup bak-terms-20260702-162357

## 20260702-171232 — TissueTransactions accurate-portrayal docs
- Honest TableModules/Terms definitions (derived table, snapshot not ledger, missing attribution) + provenance Note. Backup bak-ttprov-20260702-171232

## 20260702-171317 — TissueTransactions debit column
- +tissueWeightTaken (=start-remaining), backfilled 33; +Term; refined TableModules def. Backup bak-ttdebit-20260702-171317

## 20260702-172604 — vSequencingOccurrence view
- Sequencing LEFT JOIN MolecularBank -> exposes occurrenceID/tissueID/taxonID/kit off the library key (SampleID=libraryName). 505 rows, 491 occ resolved. Backup bak-vseqocc-20260702-172604

## 20260702-195507 — Event 265 occ-ID collision fix
- Renumber 2384/5/6->2894/5/6 (Occ/Multimedia/Pheno); detach 15 clone/outgroup GenotypingStatus rows; detach JCN_0050(occ2381)/JCN_0266(occ2385) mislinks; repoint 2381 pheno. TissueBank left intact. Backup bak-evt265fix-20260702-195507

## 20260702-202148 — Case 2 clone/outgroup occurrences + clone flags
- +Occ 2384(clone 26-3),2385/2386(fremontii); flagged 5 clones. Backup bak-clonesocc-20260702-202148

## 20260702-203450 — Event 265 wild renumber shift + BEA occ
- Cascade 2383->2894,2894->2895,2895->2896,2896->2897; BEA occ at 2383. Backup bak-cascade-20260702-203450

## 20260702-204902 — GenotypingStatus reconciled w/ new master + issue #12
- 4 rows updated (1708,1584,1714,1532); 1134 held. Backup bak-msreconcile-20260702-204902

## 20260702-205142 — fix occ 1532 dup rows (split to 2 distinct master entries)
- Backup bak-1532fix-20260702-205142

## 20260702-210111 — occ 1134 identity fix (montanum)
- mol 93 taxon->37, occ->1134, clone flag removed. Backup bak-mol93fix-20260702-210111

## 20260702-211258 — clone tissue links supplied
- mol 116->48,103->1821,128->1822 from master. Backup bak-tissuelink-20260702-211258

## 20260703-205423 — field_forms_ocr --load forms0703_results.json
- staged 6 locations (6 revisit / 0 new), 45 events, 173 occurrences; occ collisions 173. Table-only cols auto-filled (EOID, taxonID, basisOfRecord, reproductiveCondition, provenance, eventSizeUnit, stateProvince, country, locationCode/subEOID). Review staging_2026/.

## 20260703-210136 — field_forms_ocr --load forms0703_results.json
- staged 6 locations (6 revisit / 0 new), 45 events, 172 occurrences; occ collisions 172. Table-only cols auto-filled (EOID, taxonID, basisOfRecord, reproductiveCondition, provenance, eventSizeUnit, stateProvince, country, locationCode/subEOID). Review staging_2026/.

## 20260703-210224 — field_forms_ocr --commit --apply
- inserted 0 Locations, 45 Events, 172 Occurrences from Stage A staging. Backup `LEPA_SQL.db.bak-formsload-20260703-210224`.

## 20260703-210253 — field_forms_ocr --forms-mm --apply
- linked 96 field-form images to Multimedia (6 Location tableID 9, 90 Event tableID 11); copied to Multimedia_main. Backup `LEPA_SQL.db.bak-formsmm-20260703-210252`.

## 20260703-210522 — 01_ingest_register --apply
- source `/Users/sven/Documents/Current_projects/LEPA_fieldwork_protocol/SQL_DB/Multimedia_images` years ['2025', '2026']; copied 172 new files into `Multimedia_main/` (1299 unique, 0 duplicate bytes)
- Multimedia identifiers migrated to `LEPA_<YYYY-MM-DD>_<sha8>.jpg`: 1083; new registered: 188; ambiguous: 28
- DB backup `LEPA_SQL.db.bak-ingest-20260703-210522`; registry `Multimedia_main/file_registry.csv`

## 20260703-220737 — 02_ocr --load ocr_results.csv
- staged 172 provisional occurrences (IDs 2898-3069); NEW_EO: 0; review staging_2026/ before load

## 20260703-221051 — stageB_load --apply
- linked 172 2026 plant images to occurrences (Multimedia tableID 13) + 172 Phenotyping rows. Backup `LEPA_SQL.db.bak-stageB-20260703-221051`.

## 20260703-221142 — field_forms_ocr --load forms0703_results.json
- staged 6 locations (6 revisit / 0 new), 45 events, 172 occurrences; occ collisions 172. Table-only cols auto-filled (EOID, taxonID, basisOfRecord, reproductiveCondition, provenance, eventSizeUnit, stateProvince, country, locationCode/subEOID). Review staging_2026/.

## 20260703-221650 — field_forms_ocr --load forms0703_results.json
- staged 6 locations (6 revisit / 0 new), 45 events, 172 occurrences; occ collisions 172. Table-only cols auto-filled (EOID, taxonID, basisOfRecord, reproductiveCondition, provenance, eventSizeUnit, stateProvince, country, locationCode/subEOID). Review staging_2026/.

## 20260703-222057 — re-scored 15 unclassed July1-2 occ from field board h/w
- 15 re-scored from board-written measurements; 0 no board h/w. Backup bak-rescore-20260703-222057

## 20260703-222730 — occ 2714 moved event 362->363 (issue #14, board evidence)
- Event 362=2710-2713, Event 363=2714-2717. Backup bak-2714move-20260703-222730

## 20260704-190620 — taxonRemarks updated w/ Ian's 2026-07-03 feedback (Descurainia genus confirmed; Physaria/Lesqu -> Teo)
- Backup bak-taxaremark-20260704-190620

## 20260706-231306 — field_forms_ocr --load forms0706_results.json
- staged 1 locations (1 revisit / 0 new), 36 events, 137 occurrences; occ collisions 125. Table-only cols auto-filled (EOID, taxonID, basisOfRecord, reproductiveCondition, provenance, eventSizeUnit, stateProvince, country, locationCode/subEOID). Review staging_2026/.

## 20260706-232636 — field_forms_ocr --load forms0706_results.json
- staged 1 locations (1 revisit / 0 new), 36 events, 137 occurrences; occ collisions 125. Table-only cols auto-filled (EOID, taxonID, basisOfRecord, reproductiveCondition, provenance, eventSizeUnit, stateProvince, country, locationCode/subEOID). Review staging_2026/.

## 20260707-044950 — field_forms_ocr --load forms0706_results.json
- staged 1 locations (1 revisit / 0 new), 36 events, 137 occurrences; occ collisions 125. Table-only cols auto-filled (EOID, taxonID, basisOfRecord, reproductiveCondition, provenance, eventSizeUnit, stateProvince, country, locationCode/subEOID). Review staging_2026/.

## 20260707-045000 — field_forms_ocr --commit --apply
- inserted 0 Locations, 36 Events, 137 Occurrences from Stage A staging. Backup `LEPA_SQL.db.bak-formsload-20260707-045000`.

## 20260707-045011 — field_forms_ocr --forms-mm --apply
- linked 73 field-form images to Multimedia (1 Location tableID 9, 72 Event tableID 11); copied to Multimedia_main. Backup `LEPA_SQL.db.bak-formsmm-20260707-045011`.

## 20260707-045347 — 01_ingest_register --apply
- source `/Users/sven/Documents/Current_projects/LEPA_fieldwork_protocol/SQL_DB/Multimedia_images` years ['2025', '2026']; copied 137 new files into `Multimedia_main/` (1436 unique, 0 duplicate bytes)
- Multimedia identifiers migrated to `LEPA_<YYYY-MM-DD>_<sha8>.jpg`: 1255; new registered: 153; ambiguous: 28
- DB backup `LEPA_SQL.db.bak-ingest-20260707-045347`; registry `Multimedia_main/file_registry.csv`

## 20260707-051333 — stageB_load --apply
- linked 137 2026 plant images to occurrences (Multimedia tableID 13) + 137 Phenotyping rows. Backup `LEPA_SQL.db.bak-stageB-20260707-051333`.

## 20260707-174835 — field_forms_ocr --load forms0706_EO30_results.json
- staged 2 locations (1 revisit / 1 new), 11 events, 50 occurrences; occ collisions 0. Table-only cols auto-filled (EOID, taxonID, basisOfRecord, reproductiveCondition, provenance, eventSizeUnit, stateProvince, country, locationCode/subEOID). Review staging_2026/.

## 20260707-174911 — field_forms_ocr --commit --apply
- inserted 1 Locations, 11 Events, 50 Occurrences from Stage A staging. Backup `LEPA_SQL.db.bak-formsload-20260707-174911`.

## 20260707-174912 — field_forms_ocr --forms-mm --apply
- linked 24 field-form images to Multimedia (2 Location tableID 9, 22 Event tableID 11); copied to Multimedia_main. Backup `LEPA_SQL.db.bak-formsmm-20260707-174912`.

## 20260707-175000 — 01_ingest_register --apply
- source `/Users/sven/Documents/Current_projects/LEPA_fieldwork_protocol/SQL_DB/Multimedia_images` years ['2025', '2026']; copied 137 new files into `Multimedia_main/` (1573 unique, 0 duplicate bytes)
- Multimedia identifiers migrated to `LEPA_<YYYY-MM-DD>_<sha8>.jpg`: 1392; new registered: 153; ambiguous: 28
- DB backup `LEPA_SQL.db.bak-ingest-20260707-175000`; registry `Multimedia_main/file_registry.csv`

## 20260707-180358 — stageB_load --apply
- linked 50 2026 plant images to occurrences (Multimedia tableID 13) + 50 Phenotyping rows. Backup `LEPA_SQL.db.bak-stageB-20260707-180358`.

## 20260708-214151 — field_forms_ocr --load forms0607_results.json
- staged 2 locations (1 revisit / 1 new), 43 events, 159 occurrences; occ collisions 159. Table-only cols auto-filled (EOID, taxonID, basisOfRecord, reproductiveCondition, provenance, eventSizeUnit, stateProvince, country, locationCode/subEOID). Review staging_2026/.

## 20260708-214422 — field_forms_ocr --load forms0607_results.json
- staged 2 locations (1 revisit / 1 new), 43 events, 159 occurrences; occ collisions 159. Table-only cols auto-filled (EOID, taxonID, basisOfRecord, reproductiveCondition, provenance, eventSizeUnit, stateProvince, country, locationCode/subEOID). Review staging_2026/.

## 20260708-214448 — field_forms_ocr --commit --apply
- inserted 1 Locations, 43 Events, 159 Occurrences from Stage A staging. Backup `LEPA_SQL.db.bak-formsload-20260708-214448`.

## 20260708-214450 — field_forms_ocr --forms-mm --apply
- linked 88 field-form images to Multimedia (2 Location tableID 9, 86 Event tableID 11); copied to Multimedia_main. Backup `LEPA_SQL.db.bak-formsmm-20260708-214449`.

## 20260708-214847 — 01_ingest_register --apply
- source `/Users/sven/Documents/Current_projects/LEPA_fieldwork_protocol/SQL_DB/Multimedia_images` years ['2025', '2026']; copied 74 new files into `Multimedia_main/` (1647 unique, 0 duplicate bytes)
- Multimedia identifiers migrated to `LEPA_<YYYY-MM-DD>_<sha8>.jpg`: 1442; new registered: 177; ambiguous: 28
- DB backup `LEPA_SQL.db.bak-ingest-20260708-214847`; registry `Multimedia_main/file_registry.csv`

## 20260708-214918 — stageB_load --apply
- linked 159 2026 plant images to occurrences (Multimedia tableID 13) + 159 Phenotyping rows. Backup `LEPA_SQL.db.bak-stageB-20260708-214918`.

## 20260709-191042 — field_forms_ocr --load forms0708_results.json
- staged 3 locations (2 revisit / 1 new), 32 events, 103 occurrences; occ collisions 0. Table-only cols auto-filled (EOID, taxonID, basisOfRecord, reproductiveCondition, provenance, eventSizeUnit, stateProvince, country, locationCode/subEOID). Review staging_2026/.

## 20260709-191230 — field_forms_ocr --load forms0708_results.json
- staged 3 locations (2 revisit / 1 new), 32 events, 103 occurrences; occ collisions 0. Table-only cols auto-filled (EOID, taxonID, basisOfRecord, reproductiveCondition, provenance, eventSizeUnit, stateProvince, country, locationCode/subEOID). Review staging_2026/.

## 20260709-191240 — field_forms_ocr --commit --apply
- inserted 1 Locations, 32 Events, 103 Occurrences from Stage A staging. Backup `LEPA_SQL.db.bak-formsload-20260709-191240`.

## 20260709-191252 — field_forms_ocr --forms-mm --apply
- linked 67 field-form images to Multimedia (3 Location tableID 9, 64 Event tableID 11); copied to Multimedia_main. Backup `LEPA_SQL.db.bak-formsmm-20260709-191252`.

## 20260709-191837 — 01_ingest_register --apply
- source `../Multimedia_images` years ['2025', '2026']; copied 103 new files into `Multimedia_main/` (1750 unique, 0 duplicate bytes)
- Multimedia identifiers migrated to `LEPA_<YYYY-MM-DD>_<sha8>.jpg`: 1603; new registered: 119; ambiguous: 28
- DB backup `LEPA_SQL.db.bak-ingest-20260709-191837`; registry `Multimedia_main/file_registry.csv`

## 20260709-191949 — stageB_load --apply
- linked 103 2026 plant images to occurrences (Multimedia tableID 13) + 103 Phenotyping rows. Backup `LEPA_SQL.db.bak-stageB-20260709-191949`.

## 20260710-200602 — field_forms_ocr --load forms0709fw_results.json
- staged 1 locations (1 revisit / 0 new), 32 events, 125 occurrences; occ collisions 0. Table-only cols auto-filled (EOID, taxonID, basisOfRecord, reproductiveCondition, provenance, eventSizeUnit, stateProvince, country, locationCode/subEOID). Review staging_2026/.

## 20260710-200730 — field_forms_ocr --load forms0709fw_results.json
- staged 1 locations (1 revisit / 0 new), 32 events, 125 occurrences; occ collisions 0. Table-only cols auto-filled (EOID, taxonID, basisOfRecord, reproductiveCondition, provenance, eventSizeUnit, stateProvince, country, locationCode/subEOID). Review staging_2026/.

## 20260710-200742 — field_forms_ocr --commit --apply
- inserted 0 Locations, 32 Events, 125 Occurrences from Stage A staging. Backup `LEPA_SQL.db.bak-formsload-20260710-200742`.

## 20260710-200748 — field_forms_ocr --forms-mm --apply
- linked 0 field-form images to Multimedia (0 Location tableID 9, 0 Event tableID 11); copied to Multimedia_main. Backup `LEPA_SQL.db.bak-formsmm-20260710-200748`.

## 20260710-200931 — field_forms_ocr --load forms0709fw_results.json
- staged 1 locations (1 revisit / 0 new), 32 events, 125 occurrences; occ collisions 125. Table-only cols auto-filled (EOID, taxonID, basisOfRecord, reproductiveCondition, provenance, eventSizeUnit, stateProvince, country, locationCode/subEOID). Review staging_2026/.

## 20260710-200932 — field_forms_ocr --forms-mm --apply
- linked 65 field-form images to Multimedia (1 Location tableID 9, 64 Event tableID 11); copied to Multimedia_main. Backup `LEPA_SQL.db.bak-formsmm-20260710-200931`.

## 20260710-201002 — 01_ingest_register --apply
- source `../Multimedia_images` years ['2025', '2026']; copied 125 new files into `Multimedia_main/` (1875 unique, 0 duplicate bytes)
- Multimedia identifiers migrated to `LEPA_<YYYY-MM-DD>_<sha8>.jpg`: 1706; new registered: 141; ambiguous: 28
- DB backup `LEPA_SQL.db.bak-ingest-20260710-201002`; registry `Multimedia_main/file_registry.csv`

## 20260710-201023 — stageB_load --apply
- linked 125 2026 plant images to occurrences (Multimedia tableID 13) + 125 Phenotyping rows. Backup `LEPA_SQL.db.bak-stageB-20260710-201022`.

- 2026-07-10 TAXA FIX (July-9 load): 'Ernst'→crust(35) on ev 507/509/510/511/512; 'stiff flax'→Atriplex(25) on ev 500. OCR artifacts confirmed against forms (Sven). 'blanketflower' (ev 503) still pending Teo. Backup LEPA_SQL.db.bak-taxafix-20260710-142312.

- 2026-07-10 TAXA FIX cont'd: 'blanketflower'→bur buttercup(9) on ev 503 (OCR artifact, Sven read the form). ALL 3 July-9 'unknown' taxa were OCR misreads of known taxa — no new Taxonomy rows needed. Backup LEPA_SQL.db.bak-taxafix503-20260710-142448.

## 20260713-210858 — field_forms_ocr --load forms0710fw_results.json
- staged 3 locations (1 revisit / 2 new), 11 events, 37 occurrences; occ collisions 0. Table-only cols auto-filled (EOID, taxonID, basisOfRecord, reproductiveCondition, provenance, eventSizeUnit, stateProvince, country, locationCode/subEOID). Review staging_2026/.

## 20260713-211118 — field_forms_ocr --load forms0710fw_results.json
- staged 3 locations (1 revisit / 2 new), 11 events, 37 occurrences; occ collisions 0. Table-only cols auto-filled (EOID, taxonID, basisOfRecord, reproductiveCondition, provenance, eventSizeUnit, stateProvince, country, locationCode/subEOID). Review staging_2026/.

## 20260713-211150 — field_forms_ocr --commit --apply
- inserted 2 Locations, 11 Events, 37 Occurrences from Stage A staging. Backup `LEPA_SQL.db.bak-formsload-20260713-211150`.

## 20260713-211226 — field_forms_ocr --forms-mm --apply
- linked 25 field-form images to Multimedia (3 Location tableID 9, 22 Event tableID 11); copied to Multimedia_main. Backup `LEPA_SQL.db.bak-formsmm-20260713-211226`.

## 20260713-211246 — 01_ingest_register --apply
- source `../Multimedia_images` years ['2025', '2026']; copied 37 new files into `Multimedia_main/` (1912 unique, 0 duplicate bytes)
- Multimedia identifiers migrated to `LEPA_<YYYY-MM-DD>_<sha8>.jpg`: 1831; new registered: 53; ambiguous: 28
- DB backup `LEPA_SQL.db.bak-ingest-20260713-211246`; registry `Multimedia_main/file_registry.csv`

## 20260716-201520 — stageB_load --apply
- linked 37 2026 plant images to occurrences (Multimedia tableID 13) + 37 Phenotyping rows. Backup `LEPA_SQL.db.bak-stageB-20260716-201520`.

## 20260716-204832 — field_forms_ocr --load forms0713fw_results.json
- staged 1 locations (1 revisit / 0 new), 54 events, 123 occurrences; occ collisions 0. Table-only cols auto-filled (EOID, taxonID, basisOfRecord, reproductiveCondition, provenance, eventSizeUnit, stateProvince, country, locationCode/subEOID). Review staging_2026/.

## 20260716-204919 — field_forms_ocr --load forms0713fw_results.json
- staged 1 locations (1 revisit / 0 new), 54 events, 123 occurrences; occ collisions 0. Table-only cols auto-filled (EOID, taxonID, basisOfRecord, reproductiveCondition, provenance, eventSizeUnit, stateProvince, country, locationCode/subEOID). Review staging_2026/.

## 20260716-205003 — field_forms_ocr --commit --apply
- inserted 0 Locations, 54 Events, 123 Occurrences from Stage A staging. Backup `LEPA_SQL.db.bak-formsload-20260716-205003`.

## 20260716-205014 — field_forms_ocr --forms-mm --apply
- linked 109 field-form images to Multimedia (1 Location tableID 9, 108 Event tableID 11); copied to Multimedia_main. Backup `LEPA_SQL.db.bak-formsmm-20260716-205014`.

## 20260716-205043 — 01_ingest_register --apply
- source `../Multimedia_images` years ['2025', '2026']; copied 208 new files into `Multimedia_main/` (2120 unique, 0 duplicate bytes)
- Multimedia identifiers migrated to `LEPA_<YYYY-MM-DD>_<sha8>.jpg`: 1868; new registered: 224; ambiguous: 28
- DB backup `LEPA_SQL.db.bak-ingest-20260716-205043`; registry `Multimedia_main/file_registry.csv`

## 20260716-205119 — stageB_load --apply
- linked 123 2026 plant images to occurrences (Multimedia tableID 13) + 123 Phenotyping rows. Backup `LEPA_SQL.db.bak-stageB-20260716-205119`.

## 20260720-100812 — field_forms_ocr --load forms0714fw_LOAD.json
- staged 2 locations (2 revisit / 0 new), 28 events, 55 occurrences; occ collisions 0. Table-only cols auto-filled (EOID, taxonID, basisOfRecord, reproductiveCondition, provenance, eventSizeUnit, stateProvince, country, locationCode/subEOID). Review staging_2026/.

## 20260720-100935 — field_forms_ocr --commit --apply
- inserted 0 Locations, 28 Events, 55 Occurrences from Stage A staging. Backup `LEPA_SQL.db.bak-formsload-20260720-100935`.

## 20260720-101047 — field_forms_ocr --forms-mm --apply
- linked 57 field-form images to Multimedia (1 Location tableID 9, 56 Event tableID 11); copied to Multimedia_main. Backup `LEPA_SQL.db.bak-formsmm-20260720-101047`.

## 20260720-101539 — stageB_load --apply
- linked 55 2026 plant images to occurrences (Multimedia tableID 13) + 55 Phenotyping rows. Backup `LEPA_SQL.db.bak-stageB-20260720-101539`.

## 20260720-1020 — manual EOID cleanup (EO8 occurrences)
- The Stage-A loader stages EO8 occurrences with `EOID='?'` (locationCode "EO8" ≠ EOs.EOCode "EO08"). Set July-14 EO8 occurrences (3506–3560) to the correct EOID 15 in staging, and ran `UPDATE Occurrences SET EOID='15' WHERE locationID IN (27,28,29) AND EOID='?'` to sweep the 123 July-13 loc-28 occurrences (3383–3505) in the same load. Backup `LEPA_SQL.db.bak-eoidfix-20260720-*`. All EO8 occurrences now carry EOID 15; `Occurrences.locationID → Locations.EOID` remains the authoritative join.

## 20260720-1030 — manual GPS corrections (Teo, manilla-verified)
- Corrected the event GPS on 12 events flagged by Teo while map-making and cross-checked against the field manilla envelopes (and prior-year points): events 242, 249, 255, 256, 258, 259, 260, 272, 293, 431, 432, 454. Each was a single- or two-field transcription slip (a wrong leading digit, a transposed digit, or a dropped sign). Backup `LEPA_SQL.db.bak-teo-gpsfix-20260720-*`. Values live in the DB only.

## 20260720-111440 — field_forms_ocr --load forms0715fw_LOAD.json
- staged 3 locations (2 revisit / 1 new), 40 events, 138 occurrences; occ collisions 0. Table-only cols auto-filled (EOID, taxonID, basisOfRecord, reproductiveCondition, provenance, eventSizeUnit, stateProvince, country, locationCode/subEOID). Review staging_2026/.

## 20260720-111828 — field_forms_ocr --load forms0715fw_LOAD.json
- staged 3 locations (2 revisit / 1 new), 40 events, 138 occurrences; occ collisions 0. Table-only cols auto-filled (EOID, taxonID, basisOfRecord, reproductiveCondition, provenance, eventSizeUnit, stateProvince, country, locationCode/subEOID). Review staging_2026/.

## 20260720-111920 — field_forms_ocr --commit --apply
- inserted 1 Locations, 40 Events, 138 Occurrences from Stage A staging. Backup `LEPA_SQL.db.bak-formsload-20260720-111920`.

## 20260720-112011 — field_forms_ocr --forms-mm --apply
- linked 82 field-form images to Multimedia (3 Location tableID 9, 79 Event tableID 11); copied to Multimedia_main. Backup `LEPA_SQL.db.bak-formsmm-20260720-112011`.

## 20260720-112207 — 01_ingest_register --apply
- source `/Users/sven/Documents/Current_projects/LEPA_fieldwork_protocol/SQL_DB/Multimedia_images` years ['2025', '2026']; copied 108 new files into `Multimedia_main/` (2228 unique, 0 duplicate bytes)
- Multimedia identifiers migrated to `LEPA_<YYYY-MM-DD>_<sha8>.jpg`: 2046; new registered: 154; ambiguous: 28
- DB backup `LEPA_SQL.db.bak-ingest-20260720-112207`; registry `Multimedia_main/file_registry.csv`

## 20260720-112659 — stageB_load --apply
- linked 138 2026 plant images to occurrences (Multimedia tableID 13) + 138 Phenotyping rows. Backup `LEPA_SQL.db.bak-stageB-20260720-112659`.

## 20260721-194823 — field_forms_ocr --load forms161720_LOAD.json
- staged 8 locations (5 revisit / 3 new), 56 events, 143 occurrences; occ collisions 0. Table-only cols auto-filled (EOID, taxonID, basisOfRecord, reproductiveCondition, provenance, eventSizeUnit, stateProvince, country, locationCode/subEOID). Review staging_2026/.

## 20260721-200031 — field_forms_ocr --load forms161720_LOAD.json
- staged 8 locations (5 revisit / 3 new), 56 events, 143 occurrences; occ collisions 0. Table-only cols auto-filled (EOID, taxonID, basisOfRecord, reproductiveCondition, provenance, eventSizeUnit, stateProvince, country, locationCode/subEOID). Review staging_2026/.

## 20260721-200110 — field_forms_ocr --commit --apply
- inserted 3 Locations, 56 Events, 143 Occurrences from Stage A staging. Backup `LEPA_SQL.db.bak-formsload-20260721-200110`.

## 20260721-200128 — field_forms_ocr --forms-mm --apply
- linked 120 field-form images to Multimedia (8 Location tableID 9, 112 Event tableID 11); copied to Multimedia_main. Backup `LEPA_SQL.db.bak-formsmm-20260721-200128`.

## 20260721-200219 — 01_ingest_register --apply
- source `/Users/sven/Documents/Current_projects/LEPA_fieldwork_protocol/SQL_DB/Multimedia_images` years ['2025', '2026']; copied 143 new files into `Multimedia_main/` (2371 unique, 0 duplicate bytes)
- Multimedia identifiers migrated to `LEPA_<YYYY-MM-DD>_<sha8>.jpg`: 2184; new registered: 159; ambiguous: 28
- DB backup `LEPA_SQL.db.bak-ingest-20260721-200219`; registry `Multimedia_main/file_registry.csv`

## 20260721-200836 — stageB_load --apply
- linked 143 2026 plant images to occurrences (Multimedia tableID 13) + 143 Phenotyping rows. Backup `LEPA_SQL.db.bak-stageB-20260721-200836`.

## 20260722-001146 — field_forms_ocr --load forms0721fw_LOAD.json
- staged 3 locations (0 revisit / 3 new), 8 events, 30 occurrences; occ collisions 0. Table-only cols auto-filled (EOID, taxonID, basisOfRecord, reproductiveCondition, provenance, eventSizeUnit, stateProvince, country, locationCode/subEOID). Review staging_2026/.

## 20260722-001449 — field_forms_ocr --commit --apply
- inserted 3 Locations, 8 Events, 30 Occurrences from Stage A staging. Backup `LEPA_SQL.db.bak-formsload-20260722-001449`.

## 20260722-001457 — field_forms_ocr --forms-mm --apply
- linked 19 field-form images to Multimedia (3 Location tableID 9, 16 Event tableID 11); copied to Multimedia_main. Backup `LEPA_SQL.db.bak-formsmm-20260722-001457`.

## 20260722-001910 — 01_ingest_register --apply
- source `Multimedia_images/2026/2026-07-21` (scoped to the July-21 boards) years ['2026']; copied 30 new files into `Multimedia_main/` (30 unique, 0 duplicate bytes)
- Multimedia identifiers migrated to `LEPA_<YYYY-MM-DD>_<sha8>.jpg`: 0; new registered: 30; ambiguous: 0
- DB backup `LEPA_SQL.db.bak-ingest-20260722-001910`; registry `Multimedia_main/file_registry.csv`

## 20260722-003246 — stageB_load --apply
- linked 30 2026 plant images to occurrences (Multimedia tableID 13) + 30 Phenotyping rows. Backup `LEPA_SQL.db.bak-stageB-20260722-003246`.

## 20260723-172619 — field_forms_ocr --load forms0721_ev718.json
- staged 1 locations (1 revisit / 0 new), 1 events, 0 occurrences; occ collisions 0. Table-only cols auto-filled (EOID, taxonID, basisOfRecord, reproductiveCondition, provenance, eventSizeUnit, stateProvince, country, locationCode/subEOID). Review staging_2026/.

## 20260723-172646 — field_forms_ocr --commit --apply
- inserted 0 Locations, 1 Events, 0 Occurrences from Stage A staging. Backup `LEPA_SQL.db.bak-formsload-20260723-172646`.

## 20260723-172646 — field_forms_ocr --forms-mm --apply
- linked 2 field-form images to Multimedia (0 Location tableID 9, 2 Event tableID 11); copied to Multimedia_main. Backup `LEPA_SQL.db.bak-formsmm-20260723-172646`.

## 20260723-175040 — DB correction: loc-50 event latitudes finalized (issue #18)
- Events 687/688/689 (EO27 loc 50) latitudes reviewed by Sven against the field forms/manilla. 687 & 688 confirmed correct (values unchanged); 689 corrected from its earlier provisional value (single-digit field-transcription error on the latitude). Longitudes unchanged throughout. eventRemarks promoted from 'provisional' to 'verified'. Backups `LEPA_SQL.db.bak-ev689lat-*`, `LEPA_SQL.db.bak-ev687-8verify-*`. Closes #18.

## 20261004-202450 — germplasm_seeds --load germplasm_results_20261004.json
- staged 123 rows (OK 120, FLAG 3, NO_SEED 0, LOADED 0, SKIP 0); acquisitionDate sources {'photo': 123}; 1 events incomplete. Review staging_2026/germplasm_staging.csv.

## 20261004-202502 — germplasm_seeds --load germplasm_results_20261004.json
- staged 123 rows (OK 120, FLAG 3, NO_SEED 0, LOADED 0, SKIP 0); acquisitionDate sources {'photo': 123}; 0 events incomplete. Review staging_2026/germplasm_staging.csv.

## 20261004-202540 — germplasm_seeds --load germplasm_results_20261004.json
- staged 123 rows (OK 122, FLAG 1, NO_SEED 0, LOADED 0, SKIP 0); acquisitionDate sources {'photo': 123}; 0 events incomplete. Review staging_2026/germplasm_staging.csv.

## 20261004 — Stage C pilot (seed sheets PXL_20261004_*, location 28) — READ + VALIDATED, NOT YET LOADED
- 55 sheet photos moved from Multimedia_images/2026/2026-10-04 → Field_forms/2026 (checksums verified; they are event page-2 form pages).
- Read-only 5-agent sweep → work/germplasm_results_20261004.json (54 sheets; idx 51 = burst duplicate of idx 50, excluded). 123 rows.
- All rows resolve to location 28 (events 541–591 range read; events 592–610 = occ 3506–3545 not yet imaged). No sheet from locations 11/52/53 in this batch.
- Overrides: 4324→3424, 4325→3425 (digits transposed; event 553 = exactly 3424+3425). Held: occ 3412 weight 0.1317 g, no germplasmID → issue #21.
- Registry check: 0 duplicate germplasmIDs, 0 occurrences with >1 ID; IDs 1137–1273; acquisitionDate = photo date proxy (issue #20).

## 20261004-204228 — germplasm_seeds --load germplasm_results_20261004.json
- staged 123 rows (OK 122, FLAG 1, NO_SEED 0, LOADED 0, SKIP 0); acquisitionDate sources {'photo': 123}; 0 events incomplete. Review staging_2026/germplasm_staging.csv.

## 20261004-204240 — germplasm_seeds --commit --apply
- inserted 122 Germplasm rows (seed sheets → occurrenceID FK); 1 held as FLAG; 2 seed-quality notes appended to Events.eventRemarks; acquisitionDate = photo-date proxy for 122 rows (issue #20). Backup `LEPA_SQL.db.bak-germplasm-20261004-204240`.

## 20261004-204240 — germplasm_seeds --sheets-mm --apply
- linked 54 seed-sheet / location-form images to Multimedia (Event tableID 11 / Location tableID 9), copied as LEPA_<date>_<sha8>.jpg. Backup `LEPA_SQL.db.bak-germplasmmm-20261004-204240`.

## 20261004-204558 — germplasm_seeds --load germplasm_results_20261004b.json
- staged 49 rows (OK 49, FLAG 0, NO_SEED 0, LOADED 0, SKIP 0); acquisitionDate sources {'sheet': 11, 'photo': 38}; 0 events incomplete. Review staging_2026/germplasm_staging.csv.

## 20261004-204644 — germplasm_seeds --load germplasm_results_20261004b.json
- staged 49 rows (OK 47, FLAG 2, NO_SEED 0, LOADED 0, SKIP 0); acquisitionDate sources {'sheet': 11, 'photo': 38}; 1 events incomplete. Review staging_2026/germplasm_staging.csv.

## 20261004-204658 — germplasm_seeds --load germplasm_results_20261004b.json
- staged 49 rows (OK 47, FLAG 2, NO_SEED 0, LOADED 0, SKIP 0); acquisitionDate sources {'sheet': 11, 'photo': 38}; 0 events incomplete. Review staging_2026/germplasm_staging.csv.

## 20261004-204709 — germplasm_seeds --commit --apply
- inserted 47 Germplasm rows (seed sheets → occurrenceID FK); 2 held as FLAG; 3 seed-quality notes appended to Events.eventRemarks; acquisitionDate = photo-date proxy for 36 rows (issue #20). Backup `LEPA_SQL.db.bak-germplasm-20261004-204709`.

## 20261004-204709 — germplasm_seeds --sheets-mm --apply
- linked 20 seed-sheet / location-form images to Multimedia (Event tableID 11 / Location tableID 9), copied as LEPA_<date>_<sha8>.jpg. Backup `LEPA_SQL.db.bak-germplasmmm-20261004-204709`.

## 20261004 — Stage C batch 2 (PXL_20261004_202*, locations 3/10/19/39/42) — LOADED
- 20 photos = 5 location forms (first rule-compliant batch) + 15 seed sheets = all 15 events / 49 occurrences of these locations in the DB.
- +47 Germplasm (IDs 1171–1328); 11 rows with acquisitionDate written on the sheet (08-12/08-13/08-14-2026, initials SB), 36 photo-date proxy.
- Held (HOLD override): occ 3377 (.1794 vs .1774) and occ 3379 (.1044 vs .1844), overwritten weight digits on PXL_20261004_202403715 — check envelopes.
- Seed-quality notes appended to Events.eventRemarks: events 242, 493, 494. 20 images copied to Multimedia_main (5 Location tableID 9, 15 Event tableID 11).
- Issue #21 updated: germplasmID 1175 = occ 2318, not occ 3412.

## 20261004-205209 — germplasm_seeds --load germplasm_results_20261004b.json
- staged 49 rows (OK 2, FLAG 0, NO_SEED 0, LOADED 47, SKIP 0); acquisitionDate sources {'photo': 2}; 0 events incomplete. Review staging_2026/germplasm_staging.csv.

## 20261004-205224 — germplasm_seeds --commit --apply
- inserted 2 Germplasm rows (seed sheets → occurrenceID FK); 0 held as FLAG; 0 seed-quality notes appended to Events.eventRemarks; acquisitionDate = photo-date proxy for 2 rows (issue #20). Backup `LEPA_SQL.db.bak-germplasm-20261004-205224`.

## 20261004 — Stage C held rows resolved
- occ 3377 weight 0.1194 g and occ 3379 0.1044 g confirmed by Sven from the envelopes; loaded (germplasmID 1319/1324). All 956 Germplasm rows verified against the 1000-seed-weight equation (0 off).

## 20261004-205938 — germplasm_seeds --load germplasm_results_20261004c.json
- staged 127 rows (OK 127, FLAG 0, NO_SEED 0, LOADED 0, SKIP 0); acquisitionDate sources {'photo': 127}; 0 events incomplete. Review staging_2026/germplasm_staging.csv.

## 20261004-210136 — germplasm_seeds --load germplasm_results_20261004c.json
- staged 127 rows (OK 122, FLAG 5, NO_SEED 0, LOADED 0, SKIP 0); acquisitionDate sources {'photo': 127}; 0 events incomplete. Review staging_2026/germplasm_staging.csv.

## 20261004-210136 — germplasm_seeds --commit --apply
- inserted 122 Germplasm rows (seed sheets → occurrenceID FK); 5 held as FLAG; 2 seed-quality notes appended to Events.eventRemarks; acquisitionDate = photo-date proxy for 122 rows (issue #20). Backup `LEPA_SQL.db.bak-germplasm-20261004-210136`.

## 20261004-210137 — germplasm_seeds --sheets-mm --apply
- linked 36 seed-sheet / location-form images to Multimedia (Event tableID 11 / Location tableID 9), copied as LEPA_<date>_<sha8>.jpg. Backup `LEPA_SQL.db.bak-germplasmmm-20261004-210136`.

## 20261004 — Stage C batch 3 (PXL_20261004_1939–1945, re-transferred pilot: locs 11/52/53 + loc 28 form) — LOADED
- 36 photos = 4 location forms (11, 52, 53, 28 — the loc-28 form missing from batch 1) + 32 seed sheets. +122 Germplasm (IDs 1012–1353). Seed notes "many broken plants" → events 521, 524.
- Held (HOLD, ambiguous overwritten digits, check envelopes): occ 3248 (germ 1095/1085), 3276 (germ 1108/1109), 3293 (1.0402/1.0902 g), 3295 (1.1771/1.1741 g), 3299 (0.0657/0.6657 g).
- Loc 11: only 29/32 envelopes exist (Sven) → issue #22 (events 504, 516, 523; 12 plants; germplasmID leads 1053–1055, 1020–1022+1024, 1132–1136).
- 2026 Germplasm total 293; 0 occurrences with >1 accession; all estimates match the 1000-seed equation.

## 20261004-210851 — germplasm_seeds --load germplasm_results_20261004c.json
- staged 127 rows (OK 2, FLAG 3, NO_SEED 0, LOADED 122, SKIP 0); acquisitionDate sources {'photo': 5}; 0 events incomplete. Review staging_2026/germplasm_staging.csv.

## 20261004-210851 — germplasm_seeds --commit --apply
- inserted 2 Germplasm rows (seed sheets → occurrenceID FK); 3 held as FLAG; 0 seed-quality notes appended to Events.eventRemarks; acquisitionDate = photo-date proxy for 2 rows (issue #20). Backup `LEPA_SQL.db.bak-germplasm-20261004-210851`.

## 20261004 — Stage C held rows resolved
- occ 3293 = 1.042 g, occ 3295 = 1.1741 g (Sven, from envelope of event 517); loaded with germplasmID 1016/1018.

## 20261004-211013 — germplasm_seeds --load germplasm_results_20261004c.json
- staged 127 rows (OK 1, FLAG 2, NO_SEED 0, LOADED 124, SKIP 0); acquisitionDate sources {'photo': 3}; 0 events incomplete. Review staging_2026/germplasm_staging.csv.

## 20261004-211013 — germplasm_seeds --commit --apply
- inserted 1 Germplasm rows (seed sheets → occurrenceID FK); 2 held as FLAG; 0 seed-quality notes appended to Events.eventRemarks; acquisitionDate = photo-date proxy for 1 rows (issue #20). Backup `LEPA_SQL.db.bak-germplasm-20261004-211013`.

## 20261004 — Stage C held row resolved
- occ 3248 germplasmID = 1095 (Sven, from envelope of event 501); loaded.

## 20261004-211121 — germplasm_seeds --load germplasm_results_20261004c.json
- staged 127 rows (OK 1, FLAG 1, NO_SEED 0, LOADED 125, SKIP 0); acquisitionDate sources {'photo': 2}; 0 events incomplete. Review staging_2026/germplasm_staging.csv.

## 20261004-211121 — germplasm_seeds --commit --apply
- inserted 1 Germplasm rows (seed sheets → occurrenceID FK); 1 held as FLAG; 0 seed-quality notes appended to Events.eventRemarks; acquisitionDate = photo-date proxy for 1 rows (issue #20). Backup `LEPA_SQL.db.bak-germplasm-20261004-211121`.

## 20261004 — Stage C held row resolved
- occ 3276 germplasmID = 1108 (Sven, from envelope of event 512); loaded.

## 20261004-211215 — germplasm_seeds --load germplasm_results_20261004c.json
- staged 127 rows (OK 1, FLAG 0, NO_SEED 0, LOADED 126, SKIP 0); acquisitionDate sources {'photo': 1}; 0 events incomplete. Review staging_2026/germplasm_staging.csv.

## 20261004-211215 — germplasm_seeds --commit --apply
- inserted 1 Germplasm rows (seed sheets → occurrenceID FK); 0 held as FLAG; 0 seed-quality notes appended to Events.eventRemarks; acquisitionDate = photo-date proxy for 1 rows (issue #20). Backup `LEPA_SQL.db.bak-germplasm-20261004-211215`.

## 20261004 — Stage C held row resolved
- occ 3299 weight = 0.0657 g (Sven, from envelope of event 518); loaded. All envelope-check holds now resolved; only occ 3412 (issue #21) remains held.

## 20261004-211455 — germplasm_seeds --load germplasm_results_20261004.json
- staged 0 rows (OK 0, FLAG 0, NO_SEED 0, LOADED 0, SKIP 0); acquisitionDate sources {}; 0 events incomplete. Review staging_2026/germplasm_staging.csv.

## 20261004-211522 — germplasm_seeds --load germplasm_results_20261004.json
- staged 123 rows (OK 0, FLAG 1, NO_SEED 0, LOADED 122, SKIP 0); acquisitionDate sources {'photo': 1}; 0 events incomplete. Review staging_2026/germplasm_staging.csv.

## 20261004 — occ 3412 weight confirmed; issue #21 image
- occ 3412 weight = 0.1314 g (Sven, envelope); still HELD (no germplasmID). Seed-sheet photo (EXIF/GPS stripped, rotated) posted to issue #21 via branch `issue-assets` (not main).
- germplasm_seeds --load now resolves sheets of earlier batches directly from Field_forms/<year>/ (re-running an old results file no longer drops its rows from the registry).

## 20261004 — Germplasm.personID + seed-cleaner initials
- Added Germplasm.personID (FK Persons; Terms 141). Placeholder Persons JY (6), AS (7). SB = Sam Billingsley (Persons 4, Sven confirmed); fixed swapped first/last name on Persons 4. Mapping in staging_2026/initials_persons.csv (PM->2, IR->3 assumed).

## 20261004-224541 — germplasm_seeds --load germplasm_results_20261004d.json
- staged 40 rows (OK 39, FLAG 1, NO_SEED 0, LOADED 0, SKIP 0); acquisitionDate sources {'sheet': 12, 'photo': 28}; 0 events incomplete. Review staging_2026/germplasm_staging.csv.

## 20261004-224630 — germplasm_seeds --commit --apply
- inserted 39 Germplasm rows (seed sheets → occurrenceID FK); 1 held as FLAG; 0 seed-quality notes appended to Events.eventRemarks; 0 loaded rows backfilled (personID/acquisitionDate); new placeholder Persons none; acquisitionDate = photo-date proxy for 27 rows (issue #20). Backup `LEPA_SQL.db.bak-germplasm-20261004-224630`.

## 20261004-224630 — germplasm_seeds --sheets-mm --apply
- linked 15 seed-sheet / location-form images to Multimedia (Event tableID 11 / Location tableID 9), copied as LEPA_<date>_<sha8>.jpg. Backup `LEPA_SQL.db.bak-germplasmmm-20261004-224630`.

## 20261004-224712 — germplasm_seeds --load germplasm_results_20261004d.json
- staged 40 rows (OK 0, FLAG 1, NO_SEED 0, LOADED 39, SKIP 0); acquisitionDate sources {'photo': 1}; 0 events incomplete. Review staging_2026/germplasm_staging.csv.

## 20261004-224712 — germplasm_seeds --sheets-mm --apply
- linked 1 seed-sheet / location-form images to Multimedia (Event tableID 11 / Location tableID 9), copied as LEPA_<date>_<sha8>.jpg. Backup `LEPA_SQL.db.bak-germplasmmm-20261004-224712`.

## 20261004-224956 — germplasm_seeds --load germplasm_results_20261004.json
- staged 123 rows (OK 0, FLAG 1, NO_SEED 0, LOADED 122, SKIP 0); acquisitionDate sources {'photo': 1}; 0 events incomplete. Review staging_2026/germplasm_staging.csv.

## 20261004-224956 — germplasm_seeds --commit --apply
- inserted 0 Germplasm rows (seed sheets → occurrenceID FK); 1 held as FLAG; 0 seed-quality notes appended to Events.eventRemarks; 16 loaded rows backfilled (personID/acquisitionDate); new placeholder Persons none; acquisitionDate = photo-date proxy for 0 rows (issue #20). Backup `LEPA_SQL.db.bak-germplasm-20261004-224956`.

## 20261004-224956 — germplasm_seeds --load germplasm_results_20261004b.json
- staged 49 rows (OK 0, FLAG 0, NO_SEED 0, LOADED 49, SKIP 0); acquisitionDate sources {}; 0 events incomplete. Review staging_2026/germplasm_staging.csv.

## 20261004-224956 — germplasm_seeds --commit --apply
- inserted 0 Germplasm rows (seed sheets → occurrenceID FK); 0 held as FLAG; 0 seed-quality notes appended to Events.eventRemarks; 11 loaded rows backfilled (personID/acquisitionDate); new placeholder Persons none; acquisitionDate = photo-date proxy for 0 rows (issue #20). Backup `LEPA_SQL.db.bak-germplasm-20261004-224956`.

## 20261004-224956 — germplasm_seeds --load germplasm_results_20261004c.json
- staged 127 rows (OK 0, FLAG 0, NO_SEED 0, LOADED 127, SKIP 0); acquisitionDate sources {}; 0 events incomplete. Review staging_2026/germplasm_staging.csv.

## 20261004-224956 — germplasm_seeds --commit --apply
- inserted 0 Germplasm rows (seed sheets → occurrenceID FK); 0 held as FLAG; 0 seed-quality notes appended to Events.eventRemarks; 12 loaded rows backfilled (personID/acquisitionDate); new placeholder Persons none; acquisitionDate = photo-date proxy for 0 rows (issue #20). Backup `LEPA_SQL.db.bak-germplasm-20261004-224956`.

## 20261004 — Stage C batch 4 (locs 13/21/24/51) + who/when backfill
- Batch 4 (PXL_20261004_2135–2138): 4 location forms + 12 sheets; +39 Germplasm (IDs 1166–1369); held occ 3003 (0.1064 vs 0.0064 g). Loc 51 event 719 (occ 3847–3851) has no envelope (ID gap 1358–1362). Event 718 sheet (no plants) linked to its event; its note reads "cows", eventRemarks says "Lewisia" — asked Sven.
- Dedicated initials/date re-read of the 101 earlier sheets → 39 rows backfilled with personID (Sam Billingsley 30 incl. new batch, JY 16, PM 4, AS 1) and written dates. JY written after barcodes on PXL_20261004_194041304 (occ 3297–3300) left unassigned (collector or cleaner? asked Sven).
- 2026 Germplasm = 337; 0 duplicate IDs; 0 bad personID FKs; all estimates match the equation.

## 20261004-231107 — germplasm_seeds --load germplasm_results_20261004c.json
- staged 127 rows (OK 0, FLAG 0, NO_SEED 0, LOADED 127, SKIP 0); acquisitionDate sources {}; 0 events incomplete. Review staging_2026/germplasm_staging.csv.

## 20261004-231107 — germplasm_seeds --commit --apply
- inserted 0 Germplasm rows (seed sheets → occurrenceID FK); 0 held as FLAG; 0 seed-quality notes appended to Events.eventRemarks; 4 loaded rows backfilled (personID/acquisitionDate); new placeholder Persons none; acquisitionDate = photo-date proxy for 0 rows (issue #20). Backup `LEPA_SQL.db.bak-germplasm-20261004-231107`.

## 20261004 — initials confirmed
- PM = Peggy Martinez, IR = Ian Robertson (Sven confirmed). JY = cleaner for occ 3297–3300 (Sven) -> backfilled personID 6.

## 20261004-231149 — germplasm_seeds --load germplasm_results_20261004d.json
- staged 40 rows (OK 1, FLAG 0, NO_SEED 0, LOADED 39, SKIP 0); acquisitionDate sources {'photo': 1}; 0 events incomplete. Review staging_2026/germplasm_staging.csv.

## 20261004-231149 — germplasm_seeds --commit --apply
- inserted 1 Germplasm rows (seed sheets → occurrenceID FK); 0 held as FLAG; 0 seed-quality notes appended to Events.eventRemarks; 0 loaded rows backfilled (personID/acquisitionDate); new placeholder Persons none; acquisitionDate = photo-date proxy for 1 rows (issue #20). Backup `LEPA_SQL.db.bak-germplasm-20261004-231149`.
- occ 3003 = 0.1064 g (Sven); loaded.

## 20261004-231515 — germplasm_seeds --load germplasm_results_20261004e.json
- staged 59 rows (OK 57, FLAG 0, NO_SEED 2, LOADED 0, SKIP 0); acquisitionDate sources {'sheet': 5, 'photo': 52}; 0 events incomplete. Review staging_2026/germplasm_staging.csv.

## 20261004-231558 — germplasm_seeds --load germplasm_results_20261004e.json
- staged 59 rows (OK 54, FLAG 3, NO_SEED 2, LOADED 0, SKIP 0); acquisitionDate sources {'sheet': 5, 'photo': 52}; 0 events incomplete. Review staging_2026/germplasm_staging.csv.

## 20261004-231558 — germplasm_seeds --commit --apply
- inserted 54 Germplasm rows (seed sheets → occurrenceID FK); 3 held as FLAG; 0 seed-quality notes appended to Events.eventRemarks; 0 loaded rows backfilled (personID/acquisitionDate); new placeholder Persons none; acquisitionDate = photo-date proxy for 49 rows (issue #20). Backup `LEPA_SQL.db.bak-germplasm-20261004-231558`.

## 20261004-231558 — germplasm_seeds --sheets-mm --apply
- linked 19 seed-sheet / location-form images to Multimedia (Event tableID 11 / Location tableID 9), copied as LEPA_<date>_<sha8>.jpg. Backup `LEPA_SQL.db.bak-germplasmmm-20261004-231558`.

## 20261004 — Stage C location 18 (EO18) — LOADED
- 19 photos (1 location form + 18 sheets = all 18 events / 59 plants). +54 Germplasm (IDs 1507–1578); SB-dated sheets 09/24 and 09/25/2026 (Sam Billingsley).
- Event 328 (occ 2596, 2597): envelope in hand but seeds NOT cleaned (no Germ/Weight) → new issue #23 (general: uncleaned events by location).
- Held (HOLD): occ 2611 (0.0325 vs 0.6325), 2612 (0.1379 vs 0.379), 2604 (0.8210 vs 0.8240).
- Issue #22 generalised to missing envelopes by location (+ loc 51 event 719). 2026 Germplasm = 392.

## 20261004-233859 — germplasm_seeds --load germplasm_results_20261004e.json
- staged 59 rows (OK 3, FLAG 0, NO_SEED 2, LOADED 54, SKIP 0); acquisitionDate sources {'photo': 3}; 0 events incomplete. Review staging_2026/germplasm_staging.csv.

## 20261004-233859 — germplasm_seeds --commit --apply
- inserted 3 Germplasm rows (seed sheets → occurrenceID FK); 0 held as FLAG; 0 seed-quality notes appended to Events.eventRemarks; 0 loaded rows backfilled (personID/acquisitionDate); new placeholder Persons none; acquisitionDate = photo-date proxy for 3 rows (issue #20). Backup `LEPA_SQL.db.bak-germplasm-20261004-233859`.
- Loc 18 holds resolved (Sven): 2604 = 0.8210 g, 2611 = 0.0325 g, 2612 = 0.1379 g; loaded.

## 20261004-234003 — germplasm_seeds --load germplasm_results_20261004f.json
- staged 15 rows (OK 15, FLAG 0, NO_SEED 0, LOADED 0, SKIP 0); acquisitionDate sources {'photo': 15}; 0 events incomplete. Review staging_2026/germplasm_staging.csv.

## 20261004-234003 — germplasm_seeds --commit --apply
- inserted 15 Germplasm rows (seed sheets → occurrenceID FK); 0 held as FLAG; 0 seed-quality notes appended to Events.eventRemarks; 0 loaded rows backfilled (personID/acquisitionDate); new placeholder Persons none; acquisitionDate = photo-date proxy for 15 rows (issue #20). Backup `LEPA_SQL.db.bak-germplasm-20261004-234003`.

## 20261004-234003 — germplasm_seeds --sheets-mm --apply
- linked 10 seed-sheet / location-form images to Multimedia (Event tableID 11 / Location tableID 9), copied as LEPA_<date>_<sha8>.jpg. Backup `LEPA_SQL.db.bak-germplasmmm-20261004-234003`.

## 20261004 — Stage C location 27 (EO8) — LOADED
- 10 photos (1 location form + 9 sheets = all 9 events / 15 plants). +15 Germplasm (IDs 1523–1537), no holds, no initials/dates on sheets. 2026 Germplasm = 410.

## 20261004 — REPORT_2026_campaign.md updated
- Added Stage C: per-location seed-accession tally (cleaned 410 / remaining 1,171; loc 17 cleaned-not-imaged per Sven), cleaning priorities from SRK_bioinformatics Phase 5 (76-mother gap across 35 demes; pilot B1 anchor loc 8), §3b method, open issues #20–#23, data-product counts.
- Report: added Fertile plants column (Events.organismQuantityFertile) to the per-location events/occurrences tally and to the cleaning-priority table (Sven, 2026-10-04).
- Report: occurrence tally now separates Fertile plants (counted, all plants per event) from Occurrences (sampled) and adds % sampled (Sven).
- Report: per-location tally gains Completion (accessions/occurrences) and Priority (rank by fertile plants counted; done / finish / image only / blocked); cleaning-priority list re-ordered by size with Phase 5 gap as supporting info (Sven: prioritise large locations).

## 20261005 — Multimedia.type renamed
- 140 Stage C envelope-page images: type "seed sheet" -> "germplasm sheet" (Sven). Terms 44 (Multimedia.type) now documents "field form" and "germplasm sheet". germplasm_seeds.py --sheets-mm writes "germplasm sheet" from now on.

## 20261005 — loc 15 / loc 30 checklist resolved (Ian)
- Ian Robertson confirmed no samples were collected at loc 15 or loc 30 in 2026; checklist marks corrected ✓ → Ø in REPORT_2026_campaign.md §8 (EO26 occ total moved to 26-3 row; totals 43 ✓ / 13 Ø / 15 DNV). Locations.locationRemarks for 15 and 30 note the confirmation. No DB data change needed (no 2026 records).

## 20261005-230428 — germplasm_seeds --load germplasm_results_20261005a.json
- staged 103 rows (OK 102, FLAG 1, NO_SEED 0, LOADED 0, SKIP 0); acquisitionDate sources {'sheet': 25, 'photo': 78}; 0 events incomplete. Review staging_2026/germplasm_staging.csv.

## 20261005-230528 — germplasm_seeds --load germplasm_results_20261005a.json
- staged 103 rows (OK 94, FLAG 9, NO_SEED 0, LOADED 0, SKIP 0); acquisitionDate sources {'sheet': 25, 'photo': 78}; 0 events incomplete. Review staging_2026/germplasm_staging.csv.

## 20261005-230528 — germplasm_seeds --commit --apply
- inserted 94 Germplasm rows (seed sheets → occurrenceID FK); 9 held as FLAG; 2 seed-quality notes appended to Events.eventRemarks; 0 loaded rows backfilled (personID/acquisitionDate); new placeholder Persons none; acquisitionDate = photo-date proxy for 69 rows (issue #20). Backup `LEPA_SQL.db.bak-germplasm-20261005-230528`.

## 20261005-230529 — germplasm_seeds --sheets-mm --apply
- linked 33 seed-sheet / location-form images to Multimedia (Event tableID 11 / Location tableID 9), copied as LEPA_<date>_<sha8>.jpg. Backup `LEPA_SQL.db.bak-germplasmmm-20261005-230528`.

## 20261005-230928 — germplasm_seeds --load germplasm_results_20261005b.json
- staged 17 rows (OK 5, FLAG 12, NO_SEED 0, LOADED 0, SKIP 0); acquisitionDate sources {'photo': 12, 'sheet': 5}; 0 events incomplete. Review staging_2026/germplasm_staging.csv.

## 20261005-230952 — germplasm_seeds --load germplasm_results_20261005b.json
- staged 17 rows (OK 14, FLAG 3, NO_SEED 0, LOADED 0, SKIP 0); acquisitionDate sources {'override': 9, 'photo': 3, 'sheet': 5}; 0 events incomplete. Review staging_2026/germplasm_staging.csv.

## 20261005-230952 — germplasm_seeds --commit --apply
- inserted 14 Germplasm rows (seed sheets → occurrenceID FK); 3 held as FLAG; 0 seed-quality notes appended to Events.eventRemarks; 0 loaded rows backfilled (personID/acquisitionDate); new placeholder Persons none; acquisitionDate = photo-date proxy for 0 rows (issue #20). Backup `LEPA_SQL.db.bak-germplasm-20261005-230952`.

## 20261005-230953 — germplasm_seeds --sheets-mm --apply
- linked 4 seed-sheet / location-form images to Multimedia (Event tableID 11 / Location tableID 9), copied as LEPA_<date>_<sha8>.jpg. Backup `LEPA_SQL.db.bak-germplasmmm-20261005-230953`.

## 20261005-232014 — germplasm_seeds --load germplasm_results_20261005a.json
- staged 103 rows (OK 9, FLAG 0, NO_SEED 0, LOADED 94, SKIP 0); acquisitionDate sources {'photo': 9}; 0 events incomplete. Review staging_2026/germplasm_staging.csv.

## 20261005-232014 — germplasm_seeds --commit --apply
- inserted 9 Germplasm rows (seed sheets → occurrenceID FK); 0 held as FLAG; 0 seed-quality notes appended to Events.eventRemarks; 0 loaded rows backfilled (personID/acquisitionDate); new placeholder Persons none; acquisitionDate = photo-date proxy for 9 rows (issue #20). Backup `LEPA_SQL.db.bak-germplasm-20261005-232014`.

## 20261005-232015 — germplasm_seeds --load germplasm_results_20261005b.json
- staged 17 rows (OK 0, FLAG 3, NO_SEED 0, LOADED 14, SKIP 0); acquisitionDate sources {'photo': 3}; 0 events incomplete. Review staging_2026/germplasm_staging.csv.

## 20261005-232015 — germplasm_seeds --commit --apply
- inserted 0 Germplasm rows (seed sheets → occurrenceID FK); 3 held as FLAG; 0 seed-quality notes appended to Events.eventRemarks; 0 loaded rows backfilled (personID/acquisitionDate); new placeholder Persons none; acquisitionDate = photo-date proxy for 0 rows (issue #20). Backup `LEPA_SQL.db.bak-germplasm-20261005-232015`.

## 20261005-232036 — germplasm_seeds --load germplasm_results_20261005b.json
- staged 17 rows (OK 2, FLAG 1, NO_SEED 0, LOADED 14, SKIP 0); acquisitionDate sources {'override': 3}; 0 events incomplete. Review staging_2026/germplasm_staging.csv.

## 20261005-232036 — germplasm_seeds --commit --apply
- inserted 2 Germplasm rows (seed sheets → occurrenceID FK); 1 held as FLAG; 0 seed-quality notes appended to Events.eventRemarks; 0 loaded rows backfilled (personID/acquisitionDate); new placeholder Persons none; acquisitionDate = photo-date proxy for 0 rows (issue #20). Backup `LEPA_SQL.db.bak-germplasm-20261005-232036`.

## 20261005-232206 — germplasm_seeds --load germplasm_results_20261005b.json
- staged 17 rows (OK 1, FLAG 0, NO_SEED 0, LOADED 16, SKIP 0); acquisitionDate sources {'override': 1}; 0 events incomplete. Review staging_2026/germplasm_staging.csv.

## 20261005-232206 — germplasm_seeds --commit --apply
- inserted 1 Germplasm rows (seed sheets → occurrenceID FK); 0 held as FLAG; 0 seed-quality notes appended to Events.eventRemarks; 0 loaded rows backfilled (personID/acquisitionDate); new placeholder Persons none; acquisitionDate = photo-date proxy for 0 rows (issue #20). Backup `LEPA_SQL.db.bak-germplasm-20261005-232206`.

## 20261005 — Stage C: location 17 + Peggy's recovered envelopes (#22 closed)
- Location 17 (EO18-7): 33 photos (location form + 32 sheets) = all 32 events / 103 plants; loaded 103 (9 held cells settled by Sven, incl. 2486 → 1505 after a registry clash with 1509 = occ 2600). Seed notes → events 272 ("seed predation"), 284 ("~19 seeds"). Sheets initialled "SB/TG" and "SB/TG/IC" left unassigned (personID).
- Peggy's photos IMG_7463–7466 = the four missing envelopes of #22 (events 504, 516, 523 at loc 11; 719 at loc 51); germplasmIDs matched the sequence-gap leads. 17 rows loaded (3 event-516 cells settled by Sven: 3290 → 1020/0.0511, 3291 → 0.1418, 3289 → 1024/0.0921). No EXIF date on Peggy's copies → acquisitionDate 10-05-2026 (proxy). Occ 3851 confirmed in event 719 via board JCN_1798. #22 closed.
- 2026 Germplasm = 530 (16 locations, 14 complete). overrides CSV re-written with proper quoting (13 lines had spilled columns).

## 20261005-233447 — germplasm_seeds --load germplasm_results_20261005a.json
- staged 103 rows (OK 0, FLAG 0, NO_SEED 0, LOADED 103, SKIP 0); acquisitionDate sources {}; 0 events incomplete. Review staging_2026/germplasm_staging.csv.

## 20261005-233511 — germplasm_seeds --load germplasm_results_20261005a.json
- staged 103 rows (OK 0, FLAG 0, NO_SEED 0, LOADED 103, SKIP 0); acquisitionDate sources {}; 0 events incomplete. Review staging_2026/germplasm_staging.csv.

## 20261005 — Sven's answers: cleaners, seed count, old photos, event 718
- **One cleaner per germplasm** (germplasm = all seeds of one mother plant; an envelope/event may have several cleaners). germplasm_seeds.py now records envelope-level multi-initials ("SB/TG") as "envelope: …" and leaves personID empty (no placeholder Persons). 9 germplasm unassigned (1393–1397 "SB/TG/IC", 1458–1461 "SB/TG") → asked on #20, with TG/IC/JY/AS identities.
- germplasm 1437 (occ 2469): germplasmQuantityCount = 19 (envelope note "~19 seeds"; weight-based estimate 8.8 — the 1000-seed equation undercounts very light lots).
- Event 718 eventRemarks: "Lewisia" corrected to "cows (cattle)" per the envelope (Sven).
- Registered in Multimedia: IMG_6969.jpg (event 646 page 2, missed in the July-16 load), IMG_7194.jpg (2nd photo of the loc-46 Location form; form GPS matches DB), PXL_20260628_191919988.jpg (burst duplicate, event 250), PXL_20261004_195355721.jpg (burst duplicate, event 558). Every photo in Field_forms/2026 is now in Multimedia.

## 20261006 — Cleaner identities (Peggy, #20)
- Persons: JY=Jaden Yun (6), AS=Alex Scott (7) (placeholders filled); new TG=Teo Geisler (8), IC=Isaac Carretero (9), AZ=Ashley Zahurak (10). initials_persons.csv all confirmed. Lizzie initials pending. Loc-17 envelope photos (EXIF stripped) posted to #20 via issue-assets for per-germplasm cleaner assignment (1393–1397, 1458–1461).

## 20261007-002339 — germplasm_seeds --load germplasm_results_20261006a.json
- staged 89 rows (OK 89, FLAG 0, NO_SEED 0, LOADED 0, SKIP 0); acquisitionDate sources {'photo': 89}; 0 events incomplete. Review staging_2026/germplasm_staging.csv.

## 20261007-002411 — germplasm_seeds --load germplasm_results_20261006a.json
- staged 89 rows (OK 81, FLAG 8, NO_SEED 0, LOADED 0, SKIP 0); acquisitionDate sources {'photo': 89}; 0 events incomplete. Review staging_2026/germplasm_staging.csv.

## 20261007-002411 — germplasm_seeds --commit --apply
- inserted 81 Germplasm rows (seed sheets → occurrenceID FK); 8 held as FLAG; 4 seed-quality notes appended to Events.eventRemarks; 0 loaded rows backfilled (personID/acquisitionDate); new placeholder Persons none; acquisitionDate = photo-date proxy for 81 rows (issue #20). Backup `LEPA_SQL.db.bak-germplasm-20261007-002411`.

## 20261007-002411 — germplasm_seeds --sheets-mm --apply
- linked 26 seed-sheet / location-form images to Multimedia (Event tableID 11 / Location tableID 9), copied as LEPA_<date>_<sha8>.jpg. Backup `LEPA_SQL.db.bak-germplasmmm-20261007-002411`.

## 20261006 — Stage C locations 1, 5, 26 + cleaner tools
- 26 photos (3 location forms + 23 sheets = all 23 events / 89 plants); +81 Germplasm (IDs 923–1011, no gaps), 8 cells held. All 89 have a per-row/same-ink cleaner. Arrow-implied barcodes (2370–2372, 2375–2377, 2354–2357) matched DB events. Seed notes → events 246, 261, 263, 264. AS "7/21" (no year) on occ 2288 kept as photo-date proxy (asked Sven).
- Rule (Sven): single sheet-level initials go to all rows only if all entries share one pen colour (rows[].ink).
- New: seed_cleaners_report.py → SEED_CLEANERS_2026.md (leaderboard); germplasm_seeds.py --cleaner-worksheet / --assign-cleaners (staging_2026/cleaner_assignment.csv). 145 envelopes / 443 germplasm without a cleaner.

## 20261007-013233 — germplasm_seeds --assign-cleaners --apply
- assigned a cleaner to 41 germplasm from 12 envelopes (cleaner_assignment.csv, Sven). Backup `LEPA_SQL.db.bak-cleaners-20261007-013233`.

## 20261007-013901 — germplasm_seeds --assign-cleaners --apply
- assigned a cleaner to 120 germplasm from 67 envelopes (cleaner_assignment.csv, Sven). Backup `LEPA_SQL.db.bak-cleaners-20261007-013901`.
- Sven confirmed 55 envelopes as IR from a handwriting comparison against his page-01 reference (pages 02–13 judged by 4 read-only agents: 55 IR-likely, 28 IR-possible, 48 not-IR, 2 unclear).

## 20261007-014208 — germplasm_seeds --assign-cleaners --apply
- assigned a cleaner to 15 germplasm from 76 envelopes (cleaner_assignment.csv, Sven). Backup `LEPA_SQL.db.bak-cleaners-20261007-014208`.
- Sven assigned location 27 (9 envelopes, events 611–619, 15 germplasm; one consistent hand: blue germ / red weight, no headings) to Peggy Martinez.
- Issue #24 opened: assign cleaners to 69 envelopes / 267 germplasm without initials (by location, style groups A–E).
- Leaderboard SEED_CLEANERS_2026.md published (Sven) and linked from the campaign report (header, seed-accessions row, "Who cleaned" stats), the guide and DATA_QUALITY.

## 20261017-224015 — germplasm_seeds --load germplasm_results_20261017a.json
- staged 2 rows (OK 2, FLAG 0, NO_SEED 0, LOADED 0, SKIP 0); acquisitionDate sources {'sheet': 2}; 0 events incomplete. Review staging_2026/germplasm_staging.csv.

## 20261017-224020 — germplasm_seeds --commit --apply
- inserted 2 Germplasm rows (seed sheets → occurrenceID FK); 0 held as FLAG; 0 seed-quality notes appended to Events.eventRemarks; 0 loaded rows backfilled (personID/acquisitionDate); new placeholder Persons none; acquisitionDate = photo-date proxy for 0 rows (issue #20). Backup `LEPA_SQL.db.bak-germplasm-20261017-224019`.

## 20261017-224020 — germplasm_seeds --sheets-mm --apply
- linked 1 seed-sheet / location-form images to Multimedia (Event tableID 11 / Location tableID 9), copied as LEPA_<date>_<sha8>.jpg. Backup `LEPA_SQL.db.bak-germplasmmm-20261017-224020`.

## 20261017-224036 — event 328 front (manual, Stage C)
- registered envelope front event_328_front.jpeg as Multimedia 3627 (LEPA_2026-10-16_3c37f2bf.jpg, field form, event 328); annotated 3541 (pre-cleaning photo, #23).

## 20261020-132247 — issue #25 answers (Peggy) + 2025 envelope photos
- Events: coordinates 252/264/466/493/681 corrected; 244 counts swapped back (10/3); 179, 306 fertile → 2; 540/560/569/570 rosettes → 0; remarks for confirmed items (29, 301, 326, 424, 517, 329, 13, 6 same-GPS pairs); 246 duplicate remark removed. Backup `LEPA_SQL.db.bak-issue25-20261020-132247`.
- Occurrences 226–230 eventID 9 → 59; Germplasm 127–131 eventID 9 → 59, locationID 1 → 9.
- Multimedia 3628–3743: 116 photos of 2025 envelopes (Field_forms/2025 IMG_7520–7645, HEIC → JPEG, GPS stripped) as `field form` (6 location forms, 55 page 1, 55 page 2). Backup `LEPA_SQL.db.bak-mm2025forms-*`.
- Full OCR of the 2025 sheets vs DB: all plant barcodes and germplasmIDs match except 9/59; ambiguous values listed for Peggy (events 4, 12, 14 crown/size; area-in-crown-field events) — not changed.

## 20261020-192755 — germplasm_seeds --load germplasm_results_20261020a.json
- staged 99 rows (OK 99, FLAG 0, NO_SEED 0, LOADED 0, SKIP 0); acquisitionDate sources {'sheet': 96, 'photo': 3}; 0 events incomplete. Review staging_2026/germplasm_staging.csv.

## 20261020-192950 — germplasm_seeds --load germplasm_results_20261020a.json
- staged 99 rows (OK 92, FLAG 7, NO_SEED 0, LOADED 0, SKIP 0); acquisitionDate sources {'sheet': 96, 'photo': 3}; 0 events incomplete. Review staging_2026/germplasm_staging.csv.

## 20261020-192957 — germplasm_seeds --commit --apply
- inserted 92 Germplasm rows (seed sheets → occurrenceID FK); 7 held as FLAG; 1 seed-quality notes appended to Events.eventRemarks; 0 loaded rows backfilled (personID/acquisitionDate); new placeholder Persons ['CR', 'EB', 'KS']; acquisitionDate = photo-date proxy for 2 rows (issue #20). Backup `LEPA_SQL.db.bak-germplasm-20261020-192957`.

## 20261020-192957 — germplasm_seeds --sheets-mm --apply
- linked 36 seed-sheet / location-form images to Multimedia (Event tableID 11 / Location tableID 9), copied as LEPA_<date>_<sha8>.jpg. Backup `LEPA_SQL.db.bak-germplasmmm-20261020-192957`.

## 20261020-193049 — event page 1 photos (manual, Stage C batch 2026-10-20)
- registered 34 event page-1 photos photographed with the seed sheets (PXL_20261020_*; barcodes decoded, each matches the following sheet's event) as Multimedia 3780-3813 (field form, page 1).

## 20261020-133703 — issue #25 decisions (Sven)
- Event 13 coordinates estimated = midpoint of events 12 and 14 (remark flags the estimate); event 301 kept with its location (remark); measurementValuePlantArea (m2) set for events 16, 17, 19, 22, 23, 27, 29, 30, 92 from the area written in the 2025 crown field. Backup `LEPA_SQL.db.bak-issue25decisions-20261020-133703`.
- Multimedia.multimediaStorage 'Google Drive' → 'Local: SQL_DB/Multimedia_main' for the 3,812 files present there (MM 16 not present, unchanged); stageB_load.py, field_forms_ocr.py, germplasm_seeds.py now write the new value.
- Barcode check of today's 89 page-1 photos (MM 3628–3743 page 1, 3780–3813): 89 MATCH, 0 mismatch.
- IMAGE_PIPELINE_GUIDE.md: new "Data-entry checks" subsection (Stage A).

## 20261020-200125 — germplasm_seeds --assign-cleaners --apply
- assigned a cleaner to 26 germplasm from 83 envelopes (cleaner_assignment.csv, Sven). Backup `LEPA_SQL.db.bak-cleaners-20261020-200125`.

## 20261020-140715 — events 4, 12, 14 (Sven's reading of the 2025 sheets, #25)
- Event 4 crown: A = 4 (annuals), B = 15 (biennials) → stored average 9.5 (was 10), both values in remarks. Event 12 size 1 m2 and event 14 crown 10 confirmed (remarks). Backup `LEPA_SQL.db.bak-ev4-12-14-20261020-140715`.

## 20261023-150930 — full 2025 field-form check (Peggy's photos)
- 396 photos (Field_forms/2025 IMG_7646–8046) OCR'd and compared with the DB (scratchpad f2025b/compare2.py); flagged values re-read.
- Fixed from sheets: event 46 fertile 98→48; 203 size 10.5→20.5; 110 definition No→Yes; 35 rosettes 20→70. Backup `LEPA_SQL.db.bak-2025forms-20261023-150930`.
- Multimedia 3814–4209 (field form; 185 page 1, 184 page 2, 27 location forms; GPS removed). Relinked: 3934 → location 17, 4127 → location 34 (barcodes unreadable), 3972 → event 127 page 2. Backup `LEPA_SQL.db.bak-mm2025all-*`.
- Coordinates and other open items → GitHub issue #26 (no DB change).

## 20261023 — cleaner name spelling
- Persons 6 corrected by Sven to **Jayden** Yun (was "Jaden"); leaderboard regenerated, campaign report, DATA_QUALITY and initials_persons.csv updated. Older log entries keep the spelling used at the time.

## 20261025-212739 — germplasm_seeds --load germplasm_results_20261025a.json
- staged 15 rows (OK 13, FLAG 2, NO_SEED 0, LOADED 0, SKIP 0); acquisitionDate sources {'sheet': 15}; 0 events incomplete. Review staging_2026/germplasm_staging.csv.

## 20261025-212750 — germplasm_seeds --commit --apply
- inserted 13 Germplasm rows (seed sheets → occurrenceID FK); 2 held as FLAG; 0 seed-quality notes appended to Events.eventRemarks; 0 loaded rows backfilled (personID/acquisitionDate); new placeholder Persons none; acquisitionDate = photo-date proxy for 0 rows (issue #20). Backup `LEPA_SQL.db.bak-germplasm-20261025-212750`.

## 20261025-212751 — germplasm_seeds --sheets-mm --apply
- linked 3 seed-sheet / location-form images to Multimedia (Event tableID 11 / Location tableID 9), copied as LEPA_<date>_<sha8>.jpg. Backup `LEPA_SQL.db.bak-germplasmmm-20261025-212751`.

## 20261025 — loc 16 events 304 and 323 (Stage C)
- Photos IMG_5594–5598 (HEIC; JPEG copies placed in Field_forms/2026): loc 16 location form, events 304 and 323 (page 1 + seed sheet). +13 Germplasm (1727–1730, 1738–1748); HELD 2523 (4.4411 g, ~10x size prediction) and 2528 (overwritten digit); 2523/2524 have two cleaners' initials, 2525 initials "mm" (unknown) → unassigned. Multimedia 4210–4214. Location 16 now fully imaged (5 held cells).

## 20261025-224157 — germplasm_seeds --load germplasm_results_20261006a.json
- staged 89 rows (OK 5, FLAG 3, NO_SEED 0, LOADED 81, SKIP 0); acquisitionDate sources {'photo': 8}; 0 events incomplete. Review staging_2026/germplasm_staging.csv.

## 20261025-224208 — germplasm_seeds --commit --apply
- inserted 5 Germplasm rows (seed sheets → occurrenceID FK); 3 held as FLAG; 1 seed-quality notes appended to Events.eventRemarks; 0 loaded rows backfilled (personID/acquisitionDate); new placeholder Persons none; acquisitionDate = photo-date proxy for 5 rows (issue #20). Backup `LEPA_SQL.db.bak-germplasm-20261025-224208`.

## 20261025-224216 — germplasm_seeds --load germplasm_results_20261006a.json
- staged 89 rows (OK 1, FLAG 2, NO_SEED 0, LOADED 86, SKIP 0); acquisitionDate sources {'photo': 3}; 0 events incomplete. Review staging_2026/germplasm_staging.csv.

## 20261025-224216 — germplasm_seeds --commit --apply
- inserted 1 Germplasm rows (seed sheets → occurrenceID FK); 2 held as FLAG; 0 seed-quality notes appended to Events.eventRemarks; 0 loaded rows backfilled (personID/acquisitionDate); new placeholder Persons none; acquisitionDate = photo-date proxy for 1 rows (issue #20). Backup `LEPA_SQL.db.bak-germplasm-20261025-224216`.

## 20261025-224230 — germplasm_seeds --load germplasm_results_20261006a.json
- staged 89 rows (OK 1, FLAG 1, NO_SEED 0, LOADED 87, SKIP 0); acquisitionDate sources {'photo': 2}; 0 events incomplete. Review staging_2026/germplasm_staging.csv.

## 20261025-224230 — germplasm_seeds --commit --apply
- inserted 1 Germplasm rows (seed sheets → occurrenceID FK); 1 held as FLAG; 0 seed-quality notes appended to Events.eventRemarks; 0 loaded rows backfilled (personID/acquisitionDate); new placeholder Persons none; acquisitionDate = photo-date proxy for 1 rows (issue #20). Backup `LEPA_SQL.db.bak-germplasm-20261025-224230`.

## 20261025-224314 — germplasm_seeds --load germplasm_results_20261006a.json
- staged 89 rows (OK 1, FLAG 0, NO_SEED 0, LOADED 88, SKIP 0); acquisitionDate sources {'photo': 1}; 0 events incomplete. Review staging_2026/germplasm_staging.csv.

## 20261025-224315 — germplasm_seeds --commit --apply
- inserted 1 Germplasm rows (seed sheets → occurrenceID FK); 0 held as FLAG; 0 seed-quality notes appended to Events.eventRemarks; 0 loaded rows backfilled (personID/acquisitionDate); new placeholder Persons none; acquisitionDate = photo-date proxy for 1 rows (issue #20). Backup `LEPA_SQL.db.bak-germplasm-20261025-224315`.

## 20261025-224350 — germplasm_seeds --load germplasm_results_20261020a.json
- staged 99 rows (OK 1, FLAG 6, NO_SEED 0, LOADED 92, SKIP 0); acquisitionDate sources {'photo': 1, 'sheet': 6}; 0 events incomplete. Review staging_2026/germplasm_staging.csv.

## 20261025-224350 — germplasm_seeds --commit --apply
- inserted 1 Germplasm rows (seed sheets → occurrenceID FK); 6 held as FLAG; 0 seed-quality notes appended to Events.eventRemarks; 0 loaded rows backfilled (personID/acquisitionDate); new placeholder Persons none; acquisitionDate = photo-date proxy for 0 rows (issue #20). Backup `LEPA_SQL.db.bak-germplasm-20261025-224350`.

## 20261025-224423 — germplasm_seeds --load germplasm_results_20261020a.json
- staged 99 rows (OK 1, FLAG 5, NO_SEED 0, LOADED 93, SKIP 0); acquisitionDate sources {'photo': 1, 'sheet': 5}; 0 events incomplete. Review staging_2026/germplasm_staging.csv.

## 20261025-224423 — germplasm_seeds --commit --apply
- inserted 1 Germplasm rows (seed sheets → occurrenceID FK); 5 held as FLAG; 0 seed-quality notes appended to Events.eventRemarks; 0 loaded rows backfilled (personID/acquisitionDate); new placeholder Persons none; acquisitionDate = photo-date proxy for 0 rows (issue #20). Backup `LEPA_SQL.db.bak-germplasm-20261025-224423`.

## 20261025-224448 — germplasm_seeds --load germplasm_results_20261020a.json
- staged 99 rows (OK 1, FLAG 4, NO_SEED 0, LOADED 94, SKIP 0); acquisitionDate sources {'photo': 1, 'sheet': 4}; 0 events incomplete. Review staging_2026/germplasm_staging.csv.

## 20261025-224448 — germplasm_seeds --commit --apply
- inserted 1 Germplasm rows (seed sheets → occurrenceID FK); 4 held as FLAG; 0 seed-quality notes appended to Events.eventRemarks; 0 loaded rows backfilled (personID/acquisitionDate); new placeholder Persons none; acquisitionDate = photo-date proxy for 0 rows (issue #20). Backup `LEPA_SQL.db.bak-germplasm-20261025-224448`.

## 20261025-224508 — germplasm_seeds --load germplasm_results_20261020a.json
- staged 99 rows (OK 1, FLAG 3, NO_SEED 0, LOADED 95, SKIP 0); acquisitionDate sources {'photo': 1, 'sheet': 3}; 0 events incomplete. Review staging_2026/germplasm_staging.csv.

## 20261025-224508 — germplasm_seeds --commit --apply
- inserted 1 Germplasm rows (seed sheets → occurrenceID FK); 3 held as FLAG; 0 seed-quality notes appended to Events.eventRemarks; 0 loaded rows backfilled (personID/acquisitionDate); new placeholder Persons none; acquisitionDate = photo-date proxy for 1 rows (issue #20). Backup `LEPA_SQL.db.bak-germplasm-20261025-224508`.

## 20261025-224608 — germplasm_seeds --load germplasm_results_20261025a.json
- staged 15 rows (OK 0, FLAG 2, NO_SEED 0, LOADED 13, SKIP 0); acquisitionDate sources {'sheet': 2}; 0 events incomplete. Review staging_2026/germplasm_staging.csv.

## 20261025-224608 — germplasm_seeds --commit --apply
- inserted 0 Germplasm rows (seed sheets → occurrenceID FK); 2 held as FLAG; 0 seed-quality notes appended to Events.eventRemarks; 0 loaded rows backfilled (personID/acquisitionDate); new placeholder Persons none; acquisitionDate = photo-date proxy for 0 rows (issue #20). Backup `LEPA_SQL.db.bak-germplasm-20261025-224608`.

## 20261025-224632 — germplasm_seeds --load germplasm_results_20261025a.json
- staged 15 rows (OK 1, FLAG 1, NO_SEED 0, LOADED 13, SKIP 0); acquisitionDate sources {'sheet': 2}; 0 events incomplete. Review staging_2026/germplasm_staging.csv.

## 20261025-224632 — germplasm_seeds --commit --apply
- inserted 1 Germplasm rows (seed sheets → occurrenceID FK); 1 held as FLAG; 0 seed-quality notes appended to Events.eventRemarks; 0 loaded rows backfilled (personID/acquisitionDate); new placeholder Persons none; acquisitionDate = photo-date proxy for 0 rows (issue #20). Backup `LEPA_SQL.db.bak-germplasm-20261025-224632`.

## 20261025-224812 — germplasm_seeds --load germplasm_results_20261025a.json
- staged 15 rows (OK 1, FLAG 0, NO_SEED 0, LOADED 14, SKIP 0); acquisitionDate sources {'sheet': 1}; 0 events incomplete. Review staging_2026/germplasm_staging.csv.

## 20261025-224812 — germplasm_seeds --commit --apply
- inserted 1 Germplasm rows (seed sheets → occurrenceID FK); 0 held as FLAG; 0 seed-quality notes appended to Events.eventRemarks; 1 loaded rows backfilled (personID/acquisitionDate); new placeholder Persons none; acquisitionDate = photo-date proxy for 0 rows (issue #20). Backup `LEPA_SQL.db.bak-germplasm-20261025-224812`.

## 20261025-224941 — germplasm_seeds --load germplasm_results_20261020a.json
- staged 99 rows (OK 2, FLAG 1, NO_SEED 0, LOADED 96, SKIP 0); acquisitionDate sources {'sheet': 3}; 0 events incomplete. Review staging_2026/germplasm_staging.csv.

## 20261025-224941 — germplasm_seeds --commit --apply
- inserted 2 Germplasm rows (seed sheets → occurrenceID FK); 1 held as FLAG; 0 seed-quality notes appended to Events.eventRemarks; 0 loaded rows backfilled (personID/acquisitionDate); new placeholder Persons none; acquisitionDate = photo-date proxy for 0 rows (issue #20). Backup `LEPA_SQL.db.bak-germplasm-20261025-224941`.

## 20261025-225011 — germplasm_seeds --load germplasm_results_20261020a.json
- staged 99 rows (OK 1, FLAG 0, NO_SEED 0, LOADED 98, SKIP 0); acquisitionDate sources {'sheet': 1}; 0 events incomplete. Review staging_2026/germplasm_staging.csv.

## 20261025-225011 — germplasm_seeds --commit --apply
- inserted 1 Germplasm rows (seed sheets → occurrenceID FK); 0 held as FLAG; 0 seed-quality notes appended to Events.eventRemarks; 0 loaded rows backfilled (personID/acquisitionDate); new placeholder Persons none; acquisitionDate = photo-date proxy for 0 rows (issue #20). Backup `LEPA_SQL.db.bak-germplasm-20261025-225011`.

## 20261025 — all held seed cells settled (Sven, from the envelope photos)
- 17 HOLD overrides resolved: 2298 0.4994; 2315 germ 946; 2316 0.3363; 2303 0.7011; 2304 0.2755; 2361 0.0911; 2362 0.1295; 2349 0.1278; 2548 2.0382; 2562 1.8797; 2574 0.0314; 2707 1.1909; 2523 4.4411 (confirmed real); 2528 0.6416; 2745 0.4082; 2747 0.6960; 2751 0.0812. Occ 2525 initials "mm" → PM (Peggy).
- germplasm_seeds.py: a weight confirmed in germplasm_overrides.csv is no longer flagged by the 0.0001–3.0 g range check.
- 2026: 735 accessions (175.8 g), 491 with a cleaner; locations 1, 16 and 26 now complete (19 complete, 2 partial: 20, 28).

## 20261028-094406 — issue #26 answers (Peggy) + 13 more 2025 photos
- Events 53 (latitude) and 99 (longitude) corrected from the forms; remarks on 38, 51, 116, 180, 192, 217, 150, 68, 114, 153; locationRemarks on 3 (coordinates from Teo's email 2025-10-14, DMS → DD) and 37. Backup `LEPA_SQL.db.bak-issue26-20261028-094406`.
- IMG_8048–8060 (HEIC → JPEG, GPS removed) → Multimedia 4215–4227: event 127 page 1, location forms 22–25, events 106, 134–136 (re-photos). All values match the DB. Only event 9's page 1 is still unphotographed.

## 20261028-215858 — germplasm_seeds --load germplasm_results_20261028a.json
- staged 38 rows (OK 38, FLAG 0, NO_SEED 0, LOADED 0, SKIP 0); acquisitionDate sources {'sheet': 36, 'photo': 2}; 0 events incomplete. Review staging_2026/germplasm_staging.csv.

## 20261028-215931 — germplasm_seeds --load germplasm_results_20261028a.json
- staged 38 rows (OK 36, FLAG 2, NO_SEED 0, LOADED 0, SKIP 0); acquisitionDate sources {'sheet': 36, 'photo': 2}; 0 events incomplete. Review staging_2026/germplasm_staging.csv.

## 20261028-215931 — germplasm_seeds --commit --apply
- inserted 36 Germplasm rows (seed sheets → occurrenceID FK); 2 held as FLAG; 0 seed-quality notes appended to Events.eventRemarks; 0 loaded rows backfilled (personID/acquisitionDate); new placeholder Persons none; acquisitionDate = photo-date proxy for 2 rows (issue #20). Backup `LEPA_SQL.db.bak-germplasm-20261028-215931`.

## 20261028-215931 — germplasm_seeds --sheets-mm --apply
- linked 18 seed-sheet / location-form images to Multimedia (Event tableID 11 / Location tableID 9), copied as LEPA_<date>_<sha8>.jpg. Backup `LEPA_SQL.db.bak-germplasmmm-20261028-215931`.

## 20261028-220358 — germplasm_seeds --load germplasm_results_20261028a.json
- staged 38 rows (OK 2, FLAG 0, NO_SEED 0, LOADED 36, SKIP 0); acquisitionDate sources {'sheet': 2}; 0 events incomplete. Review staging_2026/germplasm_staging.csv.

## 20261028-220358 — germplasm_seeds --commit --apply
- inserted 2 Germplasm rows (seed sheets → occurrenceID FK); 0 held as FLAG; 0 seed-quality notes appended to Events.eventRemarks; 0 loaded rows backfilled (personID/acquisitionDate); new placeholder Persons none; acquisitionDate = photo-date proxy for 0 rows (issue #20). Backup `LEPA_SQL.db.bak-germplasm-20261028-220358`.

## 20261028 — event 9 page 1, location 1 form; location 37 seed sheets
- IMG_8083 (loc 1 form, clearer photo; latitude matches DB) and IMG_8084 (event 9 page 1; all fields match) → Multimedia 4228–4229. All 2025 forms now photographed and checked.
- IMG_8065–8082 (loc 37, 2026): +38 Germplasm (1749–1786); 3800 and 3802 held then settled by Sven (0.1050, 0.0871); Multimedia 18 sheets. Location 37 complete. Reply posted on #26.

## 20261103-011724 — germplasm_seeds --load germplasm_results_20261102a.json
- staged 78 rows (OK 77, FLAG 1, NO_SEED 0, LOADED 0, SKIP 0); acquisitionDate sources {'sheet': 78}; 0 events incomplete. Review staging_2026/germplasm_staging.csv.

## 20261103-011812 — germplasm_seeds --load germplasm_results_20261102a.json
- staged 78 rows (OK 75, FLAG 3, NO_SEED 0, LOADED 0, SKIP 0); acquisitionDate sources {'sheet': 78}; 0 events incomplete. Review staging_2026/germplasm_staging.csv.

## 20261103-011820 — germplasm_seeds --commit --apply
- inserted 75 Germplasm rows (seed sheets → occurrenceID FK); 3 held as FLAG; 1 seed-quality notes appended to Events.eventRemarks; 0 loaded rows backfilled (personID/acquisitionDate); new placeholder Persons none; acquisitionDate = photo-date proxy for 0 rows (issue #20). Backup `LEPA_SQL.db.bak-germplasm-20261103-011820`.

## 20261103-011820 — germplasm_seeds --sheets-mm --apply
- linked 24 seed-sheet / location-form images to Multimedia (Event tableID 11 / Location tableID 9), copied as LEPA_<date>_<sha8>.jpg. Backup `LEPA_SQL.db.bak-germplasmmm-20261103-011820`.

## 20261103-012059 — germplasm_seeds --load germplasm_results_20261102a.json
- staged 78 rows (OK 3, FLAG 0, NO_SEED 0, LOADED 75, SKIP 0); acquisitionDate sources {'sheet': 3}; 0 events incomplete. Review staging_2026/germplasm_staging.csv.

## 20261103-012059 — germplasm_seeds --commit --apply
- inserted 3 Germplasm rows (seed sheets → occurrenceID FK); 0 held as FLAG; 1 seed-quality notes appended to Events.eventRemarks; 0 loaded rows backfilled (personID/acquisitionDate); new placeholder Persons none; acquisitionDate = photo-date proxy for 0 rows (issue #20). Backup `LEPA_SQL.db.bak-germplasm-20261103-012059`.

## 20261102 — location 9 seed sheets (Stage C)
- IMG_8122–8145 (HEIC → JPEG copies in Field_forms/2026): loc 9 location form + 23 seed sheets → +78 Germplasm (1787–1864); 3165 '0:0675' read as 0.0675; 3189, 3169, 3171 held then settled by Sven (0.0887, 0.2404, 0.5864). First germplasm credited to Teo (TG). Event 485's Section 5 field note relabelled (it had been appended as a seed-processing note). Event 472 (occ 3143) envelope not in the batch. Multimedia 24 sheets.
- Issue #27 opened (assigned Peggy): event 472 envelope (occ 3143) missing from the loc 9 batch.

## 20261103-213808 — germplasm_seeds --load germplasm_results_20261103a.json
- staged 1 rows (OK 1, FLAG 0, NO_SEED 0, LOADED 0, SKIP 0); acquisitionDate sources {'sheet': 1}; 0 events incomplete. Review staging_2026/germplasm_staging.csv.

## 20261103-213808 — germplasm_seeds --commit --apply
- inserted 1 Germplasm rows (seed sheets → occurrenceID FK); 0 held as FLAG; 0 seed-quality notes appended to Events.eventRemarks; 0 loaded rows backfilled (personID/acquisitionDate); new placeholder Persons none; acquisitionDate = photo-date proxy for 0 rows (issue #20). Backup `LEPA_SQL.db.bak-germplasm-20261103-213808`.

## 20261103-213808 — germplasm_seeds --sheets-mm --apply
- linked 2 seed-sheet / location-form images to Multimedia (Event tableID 11 / Location tableID 9), copied as LEPA_<date>_<sha8>.jpg. Backup `LEPA_SQL.db.bak-germplasmmm-20261103-213808`.

## 20261103 — event 472 (location 9), issue #27
- IMG_8146 (loc 9 form) + IMG_8147 (event 472 seed sheet): occ 3143 → germplasm 1865, 1.0652 g, 11-02-2026, PM. Location 9 complete (79/79). Multimedia 2 sheets.

## 20261110-180817 — germplasm_seeds --load germplasm_results_20261110a.json
- staged 25 rows (OK 20, FLAG 5, NO_SEED 0, LOADED 0, SKIP 0); acquisitionDate sources {'photo': 10, 'sheet': 15}; 0 events incomplete. Review staging_2026/germplasm_staging.csv.

## 20261110-194928 — germplasm_seeds --load germplasm_results_20261110a.json
- staged 25 rows (OK 25, FLAG 0, NO_SEED 0, LOADED 0, SKIP 0); acquisitionDate sources {'photo': 10, 'sheet': 15}; 0 events incomplete. Review staging_2026/germplasm_staging.csv.

## 20261110-194931 — germplasm_seeds --commit --apply
- inserted 25 Germplasm rows (seed sheets → occurrenceID FK); 0 held as FLAG; 0 seed-quality notes appended to Events.eventRemarks; 0 loaded rows backfilled (personID/acquisitionDate); new placeholder Persons none; acquisitionDate = photo-date proxy for 10 rows (issue #20). Backup `LEPA_SQL.db.bak-germplasm-20261110-194931`.

## 20261110-194931 — germplasm_seeds --sheets-mm --apply
- linked 6 seed-sheet / location-form images to Multimedia (Event tableID 11 / Location tableID 9), copied as LEPA_<date>_<sha8>.jpg. Backup `LEPA_SQL.db.bak-germplasmmm-20261110-194931`.

## 20261110 — location 4 seed sheets (Stage C)
- PXL_20261110_175718042–175819190: loc 4 location form + 5 seed sheets (events 266–269, 277) → +25 Germplasm (1337–1338, 1589–1596, 1898–1912; 5.45 g). Weights of 2408, 2405, 2406, 2407, 2393 held, then settled by Sven from the envelope photos (0.0034, 0.0348, 0.0624, 0.1364, 0.1240). Event 266 (15) cleaned by PM; 10 without initials. Field notes kept out of seed notes. Location 4 complete (25/25). Multimedia 6.
- Occurrence remarks of 2395–2403 corrected (per Sven): "not seed-collected" (issue #8) replaced — their seeds were in the event 266 envelope and are now loaded. Backup `LEPA_SQL.db.bak-remark266-20261110`.

## 20261120-214757 — germplasm_seeds --load germplasm_results_20261120a.json
- staged 110 rows (OK 103, FLAG 7, NO_SEED 0, LOADED 0, SKIP 0); acquisitionDate sources {'sheet': 110}; 0 events incomplete. Review staging_2026/germplasm_staging.csv.

## 20261121-193205 — germplasm_seeds --load germplasm_results_20261120a.json
- staged 110 rows (OK 110, FLAG 0, NO_SEED 0, LOADED 0, SKIP 0); acquisitionDate sources {'sheet': 110}; 0 events incomplete. Review staging_2026/germplasm_staging.csv.

## 20261121-193210 — germplasm_seeds --commit --apply
- inserted 110 Germplasm rows (seed sheets → occurrenceID FK); 0 held as FLAG; 0 seed-quality notes appended to Events.eventRemarks; 0 loaded rows backfilled (personID/acquisitionDate); new placeholder Persons none; acquisitionDate = photo-date proxy for 0 rows (issue #20). Backup `LEPA_SQL.db.bak-germplasm-20261121-193210`.

## 20261121-193210 — germplasm_seeds --sheets-mm --apply
- linked 23 seed-sheet / location-form images to Multimedia (Event tableID 11 / Location tableID 9), copied as LEPA_<date>_<sha8>.jpg. Backup `LEPA_SQL.db.bak-germplasmmm-20261121-193210`.

## 20261121 — location 6 seed sheets, first part (Stage C)
- PXL_20261119_194918643–195434613: loc 6 location form + 22 seed sheets → +110 Germplasm (1870–1999 minus 1898–1912 and 1935–1939; 25.16 g). Weights of 2899, 2853, 2809, 2808, 2878, 2875, 2897 held, then settled by Sven from envelope photos (0.0840, 0.1817, 0.0387, 0.01369, 0.0791, 0.0508, 0.0384). 2835 initials 'mm' (green) → PM per Sven. Per-row initials: PM 70, EB 21, AZ 13, JY 4, AS 2. "very far gone" (Section 5) kept out of seed notes. Loc 6: 110/137; 27 plants not yet imaged. Multimedia 23.
- Correction (Sven): 'mm' on germplasm 1886 (occ 2835) = Megan Marty, not PM. New Persons row 14 (Marty, Megan); initials MM added to initials_persons.csv; Germplasm 1886 personID 2 → 14. Backup `LEPA_SQL.db.bak-megan-20261121`.
- Same correction for germplasm 1740 (occ 2525, loc 16; 'mm' green, assigned PM on 2026-10-25): personID 2 → 14 (Megan Marty). Backup `LEPA_SQL.db.bak-megan2-20261121`.

## 20261124-175948 — germplasm_seeds --load germplasm_results_20261124a.json
- staged 27 rows (OK 27, FLAG 0, NO_SEED 0, LOADED 0, SKIP 0); acquisitionDate sources {'sheet': 27}; 0 events incomplete. Review staging_2026/germplasm_staging.csv.

## 20261124-175954 — germplasm_seeds --commit --apply
- inserted 27 Germplasm rows (seed sheets → occurrenceID FK); 0 held as FLAG; 0 seed-quality notes appended to Events.eventRemarks; 0 loaded rows backfilled (personID/acquisitionDate); new placeholder Persons none; acquisitionDate = photo-date proxy for 0 rows (issue #20). Backup `LEPA_SQL.db.bak-germplasm-20261124-175954`.

## 20261124-175954 — germplasm_seeds --sheets-mm --apply
- linked 15 seed-sheet / location-form images to Multimedia (Event tableID 11 / Location tableID 9), copied as LEPA_<date>_<sha8>.jpg. Backup `LEPA_SQL.db.bak-germplasmmm-20261124-175954`.

## 20261124 — location 6 seed sheets, rest (Stage C); location 6 complete
- IMG_8190–8204 (Peggy; HEIC → JPEG copies in Field_forms/2026): loc 6 location form + 14 seed sheets → +27 Germplasm (2000–2005, 2009–2029; 3.54 g). No held cells. Per-row initials: PM 19, KS 5, EB 2, TG 1. Field notes "most too far gone (dropped seeds)" / "very far gone plants" kept out of seed notes. Loc 6 complete (137/137, 28.70 g). Multimedia 15.
- Multimedia check (Sven's request) for batches 2026-11-10 (loc 4, 6 photos), 2026-11-21 (loc 6, 23) and 2026-11-24 (loc 6, 15): every photo has exactly one Multimedia row, renamed LEPA_<date>_<sha8>.jpg, file present in Multimedia_main with matching sha256, storage 'Local: SQL_DB/Multimedia_main'; seed sheets typed 'germplasm sheet' and linked to their event, location forms 'field form' linked to the location.
- Issue #28 opened (assigned Peggy): germplasm IDs 1935–1939 and 2006–2008 not on any location 6 envelope — record only, no DB change.

## 20261124 — Persons.initials
- New column `Persons.initials` (Terms 224), filled from the cleaner initials already in use: PM 2, IR 3, SB 4 (Sam), JY 6, AS 7, TG 8, IC 9, AZ 10, CR 11 (placeholder), EB 12, KS 13, MM 14; Sven = **SBu** (chosen 2026-11-24 to differ from Sam's SB). Backup `LEPA_SQL.db.bak-persons-initials-20261124`.
- Issue #29 opened (assigned Peggy): who cleaned germplasm 1721 (initials "CR", event 314, occ 2563).

## 20261126-220906 — germplasm_seeds --load germplasm_results_20261126a.json
- staged 49 rows (OK 45, FLAG 4, NO_SEED 0, LOADED 0, SKIP 0); acquisitionDate sources {'sheet': 49}; 0 events incomplete. Review staging_2026/germplasm_staging.csv.

## 20261126-221100 — germplasm_seeds --load germplasm_results_20261126a.json
- staged 49 rows (OK 49, FLAG 0, NO_SEED 0, LOADED 0, SKIP 0); acquisitionDate sources {'sheet': 49}; 0 events incomplete. Review staging_2026/germplasm_staging.csv.

## 20261126-221100 — germplasm_seeds --commit --apply
- inserted 49 Germplasm rows (seed sheets → occurrenceID FK); 0 held as FLAG; 0 seed-quality notes appended to Events.eventRemarks; 0 loaded rows backfilled (personID/acquisitionDate); new placeholder Persons none; acquisitionDate = photo-date proxy for 0 rows (issue #20). Backup `LEPA_SQL.db.bak-germplasm-20261126-221100`.

## 20261126-221100 — germplasm_seeds --sheets-mm --apply
- linked 7 seed-sheet / location-form images to Multimedia (Event tableID 11 / Location tableID 9), copied as LEPA_<date>_<sha8>.jpg. Backup `LEPA_SQL.db.bak-germplasmmm-20261126-221100`.

## 20261126-221119 — germplasm_seeds --load germplasm_results_20261126a.json
- staged 49 rows (OK 0, FLAG 0, NO_SEED 0, LOADED 49, SKIP 0); acquisitionDate sources {}; 0 events incomplete. Review staging_2026/germplasm_staging.csv.

## 20261126-221119 — germplasm_seeds --commit --apply
- inserted 0 Germplasm rows (seed sheets → occurrenceID FK); 0 held as FLAG; 1 seed-quality notes appended to Events.eventRemarks; 0 loaded rows backfilled (personID/acquisitionDate); new placeholder Persons none; acquisitionDate = photo-date proxy for 0 rows (issue #20). Backup `LEPA_SQL.db.bak-germplasm-20261126-221119`.

## 20261126 — location 20 seed sheets (Stage C)
- IMG_8205–8211 (Peggy; HEIC → JPEG copies): loc 20 location form + seed sheets of events 364, 357, 352, 358, 348, 350 → +49 Germplasm (1597–1623, 1668–1677, 2030–2038, 2042–2044; 18.35 g). Event 364 weights of 2732, 2734, 2738, 2743 held, then confirmed by Sven (0.2752, 1.3177, 0.4479, 0.2242). Per-row initials: IC 16, TG 14, PM 7, MM 5, EB 3, IR 3, AZ 1. Event 364 seed notes appended to eventRemarks. Multimedia 7 (check OK). Loc 20: 87/98; events 351, 362, 363 (11 plants) not yet imaged. REPORT §1 priority column re-synced.
- Issue #30 opened (assigned Peggy): loc 20 events 351, 362, 363 (11 plants) not yet photographed; germplasm IDs 2039–2041 and 1624–1627 not found.
- Ian's confirmed cleaning list (email to Sven 2026-11-26; 197 IDs, kept in staging_2026/ian_confirmed_germplasm_20261126.csv): 152 already IR, **38 unassigned → personID 3** (1023, 1025, 1036–1040, 1077–1080, 1110–1119, 1147–1153, 1161–1165, 1292–1296), 7 not yet loaded (2055–2056, 2059–2060, 2063–2065), 0 conflicts. 32 germplasm credited to IR are not on his list (962, 979–988 minus 984, 992–1001, 1053–1055, 1098–1100, 1297, 1308–1312) — left as is pending Sven. Backup `LEPA_SQL.db.bak-ian-list-20261126`.

## 20261126-224647 — germplasm_seeds --assign-cleaners --apply
- assigned a cleaner to 21 germplasm from 9 envelopes (cleaner_assignment.csv, Sven). Backup `LEPA_SQL.db.bak-cleaners-20261126-224647`.

## 20261126-224813 — germplasm_seeds --assign-cleaners --apply
- assigned a cleaner to 10 germplasm from 12 envelopes (cleaner_assignment.csv, Sven). Backup `LEPA_SQL.db.bak-cleaners-20261126-224813`.
- Handwriting round 3 (2026-11-26): reference boards for all 11 cleaners; 59 unassigned envelopes compared (4 read-only agents). Applied: 21 high-confidence (AS 8, JY 8, SB 5) + 10 two-cleaner rows incl. SB → Sam (Sven's decision; 1739 set directly). 184 remain → issue #31 (images per proposed cleaner on the issue-assets branch) for the team to confirm. 1738 (AZ-EB) left open. germplasm_seeds.py --cleaner-worksheet now archives the previous cleaner_assignment.csv before overwriting (the 2026-10 fill-in notes were overwritten once; DB assignments and logs intact; 5 rows recovered to cleaner_assignment_20261007_recovered.csv).

## 20261130 — issue #31 replies (Ian, Isaac)
- Ian +7 (1042, 1128, 1129, 1131, 1156, 1401, 1405); Isaac +62 (all of #6; #11 non-red rows; blue-ink weights on #12, #13, #19, #21, #22, #23, #34, #35, #42; 1464, 1404, 1172–1174, 1325). Rows kept in staging_2026/cleaner_confirmations_issue31.csv. #47 not Ian, #40 not Isaac → back to no match. 1406 claimed by both → open. Teo inference (no leading zero: 1316–1319, 1324, 1333, 1334, 1348) not applied — asked Teo on #31. Issue #31 updated (comment + body banner + title). Backup `LEPA_SQL.db.bak-ian-isaac-31-20261130`. 948/1063 assigned, 115 open.
- 1406 resolved (Ian's pen-colour read, photo confirms): 1406 red → Ian, 1407 blue → Isaac. #31 comment + title updated. 950/1063 assigned, 113 open. Backup `LEPA_SQL.db.bak-1406-20261130`.
- Peggy: 1158–1160 (event 541, proposed JY) → PM. Kylie: 1563 (event 343) not hers → no match. #31 comment + title updated. 953/1063 assigned, 110 open. Backup `LEPA_SQL.db.bak-peggy-kylie-20261130`.

## 20261201 — issue #31 replies (Teo, Alex, Sam)
- Teo +30: open rows of events 267, 268, 299, 300, 302, 431, 432, 536, 537 + 1155, 1157, 1545, 1462, 1463, 1465, 1466. Teo wrote "whole event" for 431/432/536, but their blue-ink rows were already confirmed by Isaac → left with Isaac, Teo asked on #31. Alex +5 (1467–1471). Sam: 1545, 1155, 1157 (→ Teo) and 1351 not his → 1351 to No match; Sam asked to confirm the rest of his proposals (14 germplasm). Backup `LEPA_SQL.db.bak-teo-alex-20261201`. 988/1063 assigned, 75 open. #31 comment + body/title rebuilt with new `work/issue31_rebuild.py` (proposals now kept in `staging_2026/issue31_proposals.json`).
- Sam +14 (1132–1136, 1541–1544, 1546, 1349, 1350, 1352, 1353): his reply listed only what is not his; Sven: the rest are his. Backup `LEPA_SQL.db.bak-sam-20261201`. 1002/1063 assigned, 61 open. #31 body/title rebuilt (v4) + comment.
- #30 updated 2026-12-01: events 351, 362, 363 confirmed loc 20 (barcodes, dates, GPS, plant photos) but not in the loc 20 bundle (Sven) — likely misfiled; Peggy asked to check loc 21/19 bundles and the cleaning queue.
- Sven searched: envelopes of events 351, 362, 363 not found. Remark 'SEED ENVELOPE NOT FOUND (searched 2026-12-01; issue #30)' added to occ 2665–2667, 2710–2717 (11). #30 comment. Backup `LEPA_SQL.db.bak-envmissing-20261201`.

## 20261201-201525 — germplasm_seeds --load germplasm_results_20261201a.json
- staged 69 rows (OK 22, FLAG 47, NO_SEED 0, LOADED 0, SKIP 0); acquisitionDate sources {'sheet': 69}; 1 events incomplete. Review staging_2026/germplasm_staging.csv.

## 20261201-201532 — germplasm_seeds --load germplasm_results_20261201a.json
- staged 69 rows (OK 58, FLAG 11, NO_SEED 0, LOADED 0, SKIP 0); acquisitionDate sources {'sheet': 69}; 1 events incomplete. Review staging_2026/germplasm_staging.csv.

## 20261201-202043 — germplasm_seeds --load germplasm_results_20261201a.json
- staged 69 rows (OK 66, FLAG 3, NO_SEED 0, LOADED 0, SKIP 0); acquisitionDate sources {'sheet': 69}; 1 events incomplete. Review staging_2026/germplasm_staging.csv.

## 20261201-202418 — germplasm_seeds --load germplasm_results_20261201a.json
- staged 69 rows (OK 69, FLAG 0, NO_SEED 0, LOADED 0, SKIP 0); acquisitionDate sources {'sheet': 69}; 0 events incomplete. Review staging_2026/germplasm_staging.csv.

## 20261201-202433 — germplasm_seeds --commit --apply
- inserted 69 Germplasm rows (seed sheets → occurrenceID FK); 0 held as FLAG; 3 seed-quality notes appended to Events.eventRemarks; 0 loaded rows backfilled (personID/acquisitionDate); new placeholder Persons none; acquisitionDate = photo-date proxy for 0 rows (issue #20). Backup `LEPA_SQL.db.bak-germplasm-20261201-202433`.

## 20261201-202433 — germplasm_seeds --sheets-mm --apply
- linked 27 seed-sheet / location-form images to Multimedia (Event tableID 11 / Location tableID 9), copied as LEPA_<date>_<sha8>.jpg. Backup `LEPA_SQL.db.bak-germplasmmm-20261201-202433`.

## 20261201 — locations 50, 8, 28 (part 2) and event 351 (Stage C)
- PXL_20261201_194757075–195629705 (28 photos; transcribed by 2 read-only agents, checked against the DB): loc 50 + loc 8 location forms, loc 28 "Part 2" folder cover (not registered), 25 seed sheets → **+69 Germplasm** (15.8 g). Loc 50 complete (17), loc 8 complete (9), loc 28 162/163 (only 3412, #21), loc 20 event 351 (2665–2667 → 2039–2041, MM; envelope misfiled in loc 28 bundle; SEED ENVELOPE NOT FOUND remark replaced). Issue #28 answered (1935–1939, 2006–2008 = loc 50).
- **Event 604 correction (Sven):** sheet + July field form page 2 list plants 3552–3554; boards read OC 3532–3534 EV 0604 L#28 (photos 11:21–11:25, 2026-07-14), and 3552–3554 are loc 27 plants (events 614/615) with germplasm 1532/1533/1529. Germplasm 2078–2080 loaded on 3532–3534 via `correctedOccurrenceID` in germplasm_overrides.csv; remark on each plant. Evidence sheet built from the sheet, both form pages and 10 board photos.
- Weights confirmed by Sven: 3759 0.1556, 3760 0.2691, 3538 0.1365, 3542 0.0534, 3509 0.0060, 3510 0.0216, 3839 0.0650, 3842 0.1003. Seed notes → events 601, 605, 715. Location-form check waived (--allow-missing-location-form) for locs 28/20 (forms photographed with earlier batches). Multimedia check OK (27 registered). 1132/1581; 1071 with cleaner, 61 open.
- #28 answered (comment); #30: event 351 found (comment + title → events 362, 363).
- #28 closed. #30: refiling note for event 351 (from loc 28 part 2 folder, between events 595 and 596, back to loc 20).
- Germplasm 1721 (occ 2563, 'CR') → Alex Scott (personID 7), Sven 2026-12-01; placeholder Persons 11 (CR) now has 0 germplasm. #29 comment. Backup `LEPA_SQL.db.bak-cr-alex-20261201`.

## 20261201-222718 — germplasm_seeds --load germplasm_results_20261201b.json
- staged 8 rows (OK 8, FLAG 0, NO_SEED 0, LOADED 0, SKIP 0); acquisitionDate sources {'sheet': 4, 'photo': 4}; 0 events incomplete. Review staging_2026/germplasm_staging.csv.

## 20261201-222722 — germplasm_seeds --commit --apply
- inserted 8 Germplasm rows (seed sheets → occurrenceID FK); 0 held as FLAG; 0 seed-quality notes appended to Events.eventRemarks; 0 loaded rows backfilled (personID/acquisitionDate); new placeholder Persons none; acquisitionDate = photo-date proxy for 4 rows (issue #20). Backup `LEPA_SQL.db.bak-germplasm-20261201-222722`.

## 20261201-222722 — germplasm_seeds --sheets-mm --apply
- linked 2 seed-sheet / location-form images to Multimedia (Event tableID 11 / Location tableID 9), copied as LEPA_<date>_<sha8>.jpg. Backup `LEPA_SQL.db.bak-germplasmmm-20261201-222722`.

## 20261201 — location 20 events 362 and 363 found (Stage C)
- PXL_20261201_203252689 (event 362) + 203247819 (event 363), found by Sven. +8 via germplasm_seeds: 1635–1638 → 2710–2713 (EB), 1624–1627 → 2714–2717 (no initials). Weights 0.8502 (2714) and 0.2012 (2717) confirmed by Sven.
- **Germplasm 1639** (event 362 row 5, plant 2714, weight written "missing"): on Sven's decision inserted directly with NULL weight/estimates (EB, 10-02-2026). Plant 2714 therefore has two germplasm records (1624 = its seeds, 1639 = no weight); occurrence 2714 and event 362 remarks explain why; override row added. Backup `LEPA_SQL.db.bak-1639-20261201`.
- SEED ENVELOPE NOT FOUND remarks removed from 2710–2717. Location 20 complete (98/98). 1141 accessions on 1140 plants; 1076 with cleaner, 65 open.
- #29 and #30 closed (2026-12-01).

## 20261203-210657 — germplasm_seeds --load germplasm_results_20261203a.json
- staged 18 rows (OK 15, FLAG 3, NO_SEED 0, LOADED 0, SKIP 0); acquisitionDate sources {'sheet': 18}; 0 events incomplete. Review staging_2026/germplasm_staging.csv.

## 20261203-211040 — germplasm_seeds --load germplasm_results_20261203a.json
- staged 18 rows (OK 18, FLAG 0, NO_SEED 0, LOADED 0, SKIP 0); acquisitionDate sources {'sheet': 18}; 0 events incomplete. Review staging_2026/germplasm_staging.csv.

## 20261203-211040 — germplasm_seeds --commit --apply
- inserted 18 Germplasm rows (seed sheets → occurrenceID FK); 0 held as FLAG; 1 seed-quality notes appended to Events.eventRemarks; 0 loaded rows backfilled (personID/acquisitionDate); new placeholder Persons none; acquisitionDate = photo-date proxy for 0 rows (issue #20). Backup `LEPA_SQL.db.bak-germplasm-20261203-211040`.

## 20261203-211040 — germplasm_seeds --sheets-mm --apply
- linked 8 seed-sheet / location-form images to Multimedia (Event tableID 11 / Location tableID 9), copied as LEPA_<date>_<sha8>.jpg. Backup `LEPA_SQL.db.bak-germplasmmm-20261203-211040`.

## 20261203 — location 34 seed sheets (Stage C); location 34 complete
- IMG_8227–8234 (Peggy; HEIC → JPEG): loc 34 location form + 7 seed sheets (events 665–671) → +18 Germplasm (2108–2125; 1.49 g). Cleaners IC 7, AZ 6, JY 4, SB 1. Event 667: cleaner's "* Swapped Germplasm" correction of rows 1/8 accepted (3721 → 2111, 3714 → 2118; Sven confirmed), remark on both plants (backup `LEPA_SQL.db.bak-swap667-20261203`). 3728 weight 0.0542 confirmed by Sven. Seed note → event 671. Multimedia check OK (8). Loc 34 complete (18/18). 1159 accessions on 1158 plants; 1094 with cleaner, 65 open.

## 20261209-222034 — germplasm_seeds --load germplasm_results_20261209a.json
- staged 36 rows (OK 34, FLAG 2, NO_SEED 0, LOADED 0, SKIP 0); acquisitionDate sources {'sheet': 36}; 0 events incomplete. Review staging_2026/germplasm_staging.csv.

## 20261209-222350 — germplasm_seeds --load germplasm_results_20261209a.json
- staged 36 rows (OK 36, FLAG 0, NO_SEED 0, LOADED 0, SKIP 0); acquisitionDate sources {'sheet': 36}; 0 events incomplete. Review staging_2026/germplasm_staging.csv.

## 20261209-222350 — germplasm_seeds --commit --apply
- inserted 36 Germplasm rows (seed sheets → occurrenceID FK); 0 held as FLAG; 0 seed-quality notes appended to Events.eventRemarks; 0 loaded rows backfilled (personID/acquisitionDate); new placeholder Persons none; acquisitionDate = photo-date proxy for 0 rows (issue #20). Backup `LEPA_SQL.db.bak-germplasm-20261209-222350`.

## 20261209-222350 — germplasm_seeds --sheets-mm --apply
- linked 22 seed-sheet / location-form images to Multimedia (Event tableID 11 / Location tableID 9), copied as LEPA_<date>_<sha8>.jpg. Backup `LEPA_SQL.db.bak-germplasmmm-20261209-222350`.

## 20261209 — locations 33, 48, 49 seed sheets (Stage C); all three complete
- PXL_20261209_220122285–220436792 (22 photos, Sven; transcribed by 2 read-only agents, every row validated vs DB): 3 location forms (33, 48, 49) + 19 seed sheets → +36 Germplasm (2126–2161, continuous; 4.21 g). Loc 33 (11), 48 (18), 49 (7) complete. Cleaners EB 19, AZ 8, MM 4, IC 3, JY 2. Weights confirmed by Sven: 3703 0.0736, 3748 0.0483. Germ 2138 plant number written '373/' → 3731 (Sven; event 673's only plant). Multimedia check OK (22). 1195 accessions on 1194 plants; 1130 with cleaner, 65 open.
- Wording (Sven 2026-12-09): envelopes are photographed right after cleaning, so 'not photographed' = 'not yet cleaned'. REPORT §1 tables/status and DATA_QUALITY relabelled from 'not yet imaged' to 'not yet cleaned'.

## 20261220 — phenotyping scripts collected in Multimedia_pipeline/
- Sven: all phenotyping scripts live in SQL_DB/Multimedia_pipeline/. Added the raceme (inflorescence) pilot from LEPA_bet-hedging/Inflorescence_pilot/: `phenotype_raceme_01_select_sample.py`, `phenotype_raceme_02_analyse.R`, `PHENOTYPE_RACEME_PROTOCOL.md`; they read the DB read-only and take the pilot folder as an argument (data/scores/results stay in LEPA_bet-hedging). Verified: R analysis reproduces the pilot's 4 results CSVs exactly; sample script = original on the same DB (same 90 plants). No DB writes. Originals in LEPA_bet-hedging left in place pending Sven's decision; bet-hedging session informed.

## 20261220 — Events cleanup requested by the LEPA_bet-hedging session (approved by Sven in this session)
- **eventCondition half points → more encroached class (floor):** 26 Events rows (2026): 1.5→1 ×15, 2.5→2 ×9, 2.25→2 ×1, 3.5→3 ×1. Original value appended to eventRemarks ("eventCondition X recorded; rounded to Y (more encroached), 2026-12-20, approved S. Buerki"). Change list: LEPA_bet-hedging/Data_cleaning/changes_condition_halfpoints.csv.
- **eventDefinition case:** 129 Events rows (2026): 'yes'→'Yes' ×97, 'no'→'No' ×32 (case only, no remark). Change list: LEPA_bet-hedging/Data_cleaning/changes_definition_case.csv.
- Both lists verified against the DB before applying (every row matched its stated old value). Backup `LEPA_SQL.db.bak-eventcleanup-20261220`. Stage A data-entry checks (IMAGE_PIPELINE_GUIDE) gained both rules. Not changed: 13 eventCondition text values 'NA'/'N/A' and 15 NULL, 14 NULL eventDefinition (missing values under review by Sven/bet-hedging).

## 20261220 — raceme rollout photo-link checks (Sven)
- Raceme rollout (LEPA_bet-hedging/Raceme_rollout; 1893 plants + 189 second reads, read-only on the DB) compared each board number with the linked occurrence. Two needed a look:
- **multimediaID 2196 (JCN_1052, linked to occ 3143):** board reads OC 3142 but EV 0472, W24/H17, which match occ 3143 (event 472); occ 3142 has its own photo (2195, EV 0471, H18) and is a different plant. Crew wrote the wrong OC number; link kept, remark added to Multimedia.remarks. Backup `LEPA_SQL.db.bak-R1238remark-20261221`.
- **multimediaID 7 (BC-G-EDIT.jpg, linked to occ 342):** digitally added "0842" on the board; EO 26-1 and 6/24/25 match occ 342. Occ 842 is a genotyping-import placeholder (2023 leaf tissue, no field metadata). Sven: keep the link to 342, no change; open an issue only if needed.

## 20261220 — raceme scores loaded: new table InflorescencePhenotyping + traceable Protocols (Sven)
- Sven's decisions: a new linked table (not columns on Phenotyping); load the pilot and rollout first and second reads; trace every record to its protocol, scripts and git commit through `Protocols`.
- **Scripts:** the rollout helpers moved from the session scratchpad into this folder as `phenotype_raceme_04_render_views.py`, `05_check_scores.py`, `06_agreement.py`, `07_validation_sheet.py` (05–07 re-run and reproduce the rollout checks, agreement and validation sheet exactly), plus the loader `phenotype_raceme_08_load_db.py`. `PHENOTYPE_RACEME_PROTOCOL.md` now records the versions (pilot v1.0, rollout v1.1), the pipeline and the verbatim agent instructions. Committed to Genetic-Rescue-DB as 65a8e78 before loading.
- **Schema:** `Protocols` +6 columns (protocolDocument, protocolScripts, codeRepository, codeCommit, dataLocation, protocolRemarks); new table `InflorescencePhenotyping` (tableID 35, Demography); `vOccurrenceTraits` +4 first-read columns (nRacemeTips, tipsCapped, branchingClass, racemeScoreConfidence; row count unchanged at 3,797). Terms +28 (18 table, 6 Protocols, 4 view). Same schema and Terms added to the blank `Genetic_Rescue_SQL.db` (no data).
- **Records:** Protocols 1 = "Raceme scoring pilot v1.0", 2 = "Raceme scoring rollout v1.1", both codeCommit 65a8e788ebbae48f9510064a9d56123b78ff3eb5. InflorescencePhenotyping 2,262 reads: pilot 90 first + 90 second; rollout 1,893 first + 189 second. 1,983 occurrences have a first read. 0 orphans; every multimediaID/phenotypingID pair matches Phenotyping. Counts match the score files (rollout first: 647 class 3, 166 capped, 9 without a tip count).
- **Value rules:** 'NA' → NULL; tips_capped → 1/0. 7 reads with no tip count and branching_class 1 were scorer placeholders: kept with branchingClass NULL and a remark (rollout R0498, R0516, R0874, R0882, R0892, R0988, R1213; pilot P064). The 5 reads whose board number differs from the occurrenceID carry a remark (R0691, R0906, R0988, R1238, R1778).
- Backup `LEPA_SQL.db.bak-raceme-load-20261220`. Raw score files stay in LEPA_bet-hedging (Protocols.dataLocation), not in the repo. Human validation reads (readType 'human') to be added once Sven has scored `human_validation_sheet.csv`.
- **Occ 3318 (Phenotyping 2290) size filled (Sven):** board W/H left blank and no height/crown in the DB (found when the raceme analysis dropped the plant). Measured from its photo (multimediaID 2436) against the board rulers: height 10 cm, crown 15 cm, method 'image scale', confidence 'low' (was the non-standard value '0.4'); size class small unchanged. Backup `LEPA_SQL.db.bak-occ3318-20261220`.

## 20261222 — raceme data moved to SQL_DB; full protocol description (Sven)
- **Move:** the raceme phenotyping raw files (166 files) were moved from `LEPA_inflorescence_theory/` (until 2026-12-22 `LEPA_bet-hedging/`) into `SQL_DB/Phenotyping_data/raceme/pilot/` and `.../rollout/`, keeping the internal layout and the file dates. This folder is local only and is never synced. Every `InflorescencePhenotyping.sourceRecord` file was checked to exist at the new path. The analyses (theory doc, `raceme_*.R`, `Raceme_rollout/results/`) stay in `LEPA_inflorescence_theory`, which now reads the scores from the DB (read-only) and reproduces its results byte-identically.
- **DB:** `Protocols.dataLocation` for protocols 1 and 2 was updated to the new path, with a note on the move. Backup `LEPA_SQL.db.bak-dataLocation-20261222`; integrity ok. No other change.
- **Docs and scripts:** `PHENOTYPE_RACEME_PROTOCOL.md` was rewritten as a full protocol description: purpose, sampling, blinding and machine load, scoring rules and agent instructions (both verbatim, unchanged), QC and its results, DB loading, the traceability chain, the data folder, how to use the data, and re-running for a new season. The example paths in the docstrings of scripts 01, 03, 04 and 08 (and the loader's `dataLocation` strings) now point to `SQL_DB/Phenotyping_data/raceme/`. The method is unchanged: protocols 1 and 2 still cite codeCommit 65a8e78.

## 20261224 — events 536 and 537 condition set to fully invaded (Sven)
- **Events 536 and 537** (location barcode 0039, 2026-07-10): `eventCondition` NULL → **1** ("fully invaded – no hardpan left"). The field forms (Multimedia_main/LEPA_2026-07-13_eac4de29.jpg and LEPA_2026-07-13_c57b52ba.jpg) record condition "N/A" with a circled Ø, slick spot size 0 m² and no defined area. Sven reads this as no hardpan left. The crew did not write "1" themselves.
- `eventDefinition` left as 'No'. Remark added to each: "eventCondition set to 1 on 2026-12-24 (S. Buerki): form records N/A, slick spot size 0, no defined area; read as fully invaded".
- Requested by the bet-hedging session (missing-condition review) and confirmed by Sven in this session. Backup `LEPA_SQL.db.bak-ev536-537-20261224`; integrity ok. The 13 other events with condition 'NA' or 'N/A' were not changed.
