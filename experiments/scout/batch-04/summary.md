# Scouting batch 4 summary

Date: 2026-10-20 20:02 to 2026-10-21 00:31, overnight. Brief: `experiments/scout/brief-04.md`
(gap brief, 117 seeds). Curator: brick-curator (Claude Opus 5.5). Workers: `qwen3.8-flash-next`
through `qwen-task` in read-only plan mode, 5 concurrent (Raman's cap of 2026-10-20 19:54),
`--time 30m`; the `qwen3.8-27b` fallback was not needed. Written by the orchestrator from the
curator's report, as in batches 1 to 3. This covers steps 1 to 4 of `/scout-bricks`; the
promotion pass follows in a separate dispatch.

## Yield

The batch target was at least 300 verified cards, at least 10 with FDM print evidence in the
five printed-tool classes, and a verdict per class on whether an FDM build exists in the
literature. The card count was met (433); the FDM-evidence count was met (42 in classes s to
g); only one of the five printed-tool sub-targets closed (a snap-through build with a measured
snap force). Every seed had at least one hit before the run (15 seeds with off-topic hits were
replaced while writing the brief).

| Item | Count |
|---|---|
| Seeds | 117 (s snap ribbons 20, k scrapers and corner tips 16, h hooks 15, w bristles 14, g gecko FDM 12, c class (c) biology 28, r rephrased batch-3 seeds 12) |
| Seeds that wrote no card (valid empty output) | 8: s016, h011, w005, w014, g009, g014, c006, rp013b |
| Escalated (schema failed twice) | 8: s005, s020, k022, h001 (missing `restricted`), s003 (missing `other_print_evidence`), w008 (missing `references`), s007 (flat doi/title/year keys), s014 (empty-string key). The curator wrote their 25 cards from the cached hits (`provenance.agent: opus-escalation`); all 25 verified |
| Cards written | 444 (419 by workers, 25 by escalation) |
| Cards verified | 433 |
| Cards dropped | 11 (1 unresolved reference: h007 on 10.3390/act13090624; 10 duplicates) |
| Verified cards with FDM print evidence | 64 (42 in classes s to g, 13 in c, 9 in r); 44 name TPU, PETG or PLA |
| Restricted cards | 0 |
| Cards with embedded instructions in `notes` | 0 (`scout verify` flagged none; the curator's own scan of every `notes` field found none) |
| Logged worker runs | 172 in `experiments/usage.csv`, phase `scout-batch-04`, all exit 0; 55 are resumes after invalid output |
| Worker minutes | 1,116 summed (about 9.5 min per seed; batch 3: 21.5) |
| Organism field naming Homo sapiens | 1 of 433 |

## Targets per class

| Class | Verified | FDM evidence | Names TPU, PETG or PLA | FDM build in the literature? |
|---|---|---|---|---|
| (s) snap ribbons | 80 | 16 | 11 | Partly. One FDM build with a measured snap force: TPU beams in PLA frames, 3 to 6 N (`blk_print_biased_tpu_sinusoidal_bistable`, rank 52). A printed PETG switch lasts 210 to 321 cycles, PLA 5 to 21, and TPU does not snap (`blk_filament_choice_for_printed_bistable`, rank 60). Still no PETG ribbon with a measured snap force, and no snap time |
| (k) scrapers, squeegees, corner tips | 60 | 0 | 0 | No. Application papers came back (window cleaning, wiper blades, scraping robots), none with a printed tool. Four batches, no source |
| (h) hooks | 55 | 8 | 7 | No. Printed hooks exist (mask hook, PLA and TPU interlocks); none tested on microfibre, terry or foam |
| (w) bristles | 43 | 10 | 9 | No. FDM hair and bristle builds exist, and TPU 95A hardness coupons; the only brushing measurement (2.5 N, 28 to 79 % cleaned) uses nylon brushes with a printed fixture (rank 7) |
| (g) gecko FDM | 37 | 8 | 6 | No. The FDM cards are about layer-line bonding and peel; the closest is FFF PMMA micropillars 0.8 x 2 mm (rank 43). No printed wedge |
| (c) biology: plants, reptiles, molluscs, insects | 113 | 13 | 3 | Yes. ABS claws (rank 2), filament tendrils (6, 10), snake-scale skins (5, 21), TPU A70 worm setae (1), a TPE flytrap lobe (61). Not tallied per organism group |
| (r) rephrased batch-3 seeds | 45 | 9 | 8 | 6 of 6 seed pairs yielded cards. rp026b gave a scraper in PLA and TPU (rank 15), but its source never says FDM; the worker flagged that |

## Ranking (top 30 of 433)

Every card in the top 30 carries FDM evidence. Class (k) has no card in the top 30 and class
(s) has two (16, 25); the promotion pass reads the best snap cards below rank 30 (52, 53, 59,
60, 65).

| Rank | Card | Seed, note |
|---|---|---|
| 1 | blk_backward_raked_bristle_friction_diode | c018, TPU A70 setae on a worm robot |
| 2 | blk_anisodactyl_and_zygodactyl_claw_digits | c005, ABS |
| 3 | blk_printed_rigid_tip_nail_prying_flat | rp028b, Onyx |
| 4 | blk_rough_face_miura_pinch_panels | h009, PLA panels with TPU hinges |
| 5 | blk_ball_python_ventral_scale_fibril_tread | c012 |
| 6 | blk_printed_polymer_paper_tendril_coil | c001 |
| 7 | blk_length_tuned_flat_bristle_field | w004, PLA fixture only |
| 8 | blk_impact_loaded_printed_clipper_guard_comb | w017 |
| 9 | blk_anchor_drop_printed_hairline_pile | w017 |
| 10 | blk_tendril_strain_programmed_printed | c005 |
| 11 | blk_z_lift_drawn_upright_printed_hair | w017 |
| 12 | blk_ferromagnetic_fdm_hair_brush_array | w017 |
| 13 | blk_layer_height_tuned_tpu_95a_bristle | w006, hardness only |
| 14 | blk_hook_and_loop_strap_mounts_printed_shell | h007 |
| 15 | blk_reciprocating_residue_gathering_scraper | rp026b, source does not say FDM |
| 16 | blk_tpu_leaf_spring_impact_snap_through | s018, no force measured |
| 17 | blk_raked_fdm_bristle_legs_vibration_drive | w010 |
| 18 | blk_fff_tpu_cellular_lamella_fatigue_array | w006 |
| 19 | blk_hook_and_loop_strap_joint_for_modules | h003 |
| 20 | blk_infill_density_tuned_tpu_friction_face | rg031a, TPU 82A |
| 21 | blk_overlapping_scale_shingle_fdm_skin | c012 |
| 22 | blk_rhombus_mesh_worm_skin_with_printed | c017 |
| 23 | blk_vacuum_jammed_honeycomb_conforming | h007 |
| 24 | blk_layer_groove_keyed_soft_pad_skin | g003 |
| 25 | blk_rod_pulled_monolithic_compliant_grasper | s004, PLA on a P1S |
| 26 | blk_dual_extrusion_tpu_e_tpu_mesh_face | w006 |
| 27 | blk_rhombic_bulge_texture_for_wet_sliding | rg031b |
| 28 | blk_filament_stroke_anisotropic_wipe_face | rg031a |
| 29 | blk_knurled_tpu_friction_insert | rg031a, overlaps pad_tread |
| 30 | blk_double_hook_soft_hard_printed_interface | h017 |

## Embedded instructions

None. The curator did not read the worker transcripts for repository reads.

## Problems and fixes

- Card id collisions (found by the promotion pass): three batch-4 cards reused the ids of
  earlier cards (`blk_buckling_rib_adhesive_suspension`, `blk_cat_tongue_filiform_papillae_array`,
  `blk_stink_bug_counter_hook_wing_coupling`); `scout verify` deduplicated only within the batch,
  so `scout promote` overwrote the earlier cards and one reference (10.1073/pnas.1620344114). The
  curator restored the earlier cards. Fix on 2026-10-21 (`biogripper/scout/verify.py`,
  `_resolve_collisions`): verify now reads the ids in `grammar/blocks/`, drops a batch card that
  repeats an existing mechanism and renames one that only reuses the id (`<id>_b<nn>`, old id in
  `provenance.renamed_from`). Re-run on batch 4 after the fix: the three copies are dropped as
  "duplicate of existing card", so 430 verified cards of batch 4 stand (433 in the tables above,
  which were written before the re-run). `ranked.csv` keeps the 00:31 ranking that the decision
  file cites; a re-rank after the merges would reorder it, since merged cards lose novelty.

- `--mode plan` produced 55 resumes after invalid output (32 % of the 172 runs), most of them
  a missing `restricted` key. Proposed code change: default `restricted` to false in the card
  schema at the worker boundary (the verify step still sets it from the source list). Open for
  the orchestrator; no code changed in this batch.
- `scout brief` warns that 117 seeds is below the template's 150 to 250; the batch was sized to
  the 5-worker cap so that it would finish before 09:30 (it finished at 00:12).
- Three full texts are reachable only by the PDF route (not implemented): TiBCLaG (s004), the
  FFF PLA bilayer (s009), the Fan 2020 multistable lattice (s013).

## Wall-clock

20:02 to 20:20 brief and query checks; 20:22 to 20:25 prefetch; 20:25 to 00:12 workers (3 h
47 min, 5 concurrent); 00:12 to 00:19 escalation cards; 00:20 to 00:25 verify; 00:31 rank.
Dispatch: 4 h 31 min, 268,811 tokens (`experiments/usage.csv`, 2026-10-21T00:33).

## Gaps for the next brief

- A PETG or PLA snap ribbon with a measured snap force and time (one TPU-in-PLA build so far).
- Printed scrapers, squeegees and corner tips: none in four batches. Decision for Francis
  (asked 2026-10-20, question 19): an engineered corner tip through the cad-engineer with a
  printed coupon as its evidence.
- Printed hooks tested on microfibre or foam, a TPU bristle array with a brushing measurement,
  an FDM gecko wedge: coupon work for Task 18 rather than more scouting.
- The PDF route for the three full texts above.
