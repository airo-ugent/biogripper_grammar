# Scouting batch 3 summary

Date: 2026-10-19 22:25 to 2026-10-20 06:00, overnight. Brief: `experiments/scout/brief-03.md`
(gap brief). Curator: brick-curator (Claude Opus 5.5). Workers: `qwen3.8-flash-next` through
`qwen-task` in read-only plan mode, all runs; the `qwen3.8-27b` fallback was not needed.
Written by the orchestrator from the curator's report; the harness refused the curator's own
write of this file, as in batches 1 and 2. This covers steps 1 to 4 of `/scout-bricks`; the
promotion pass follows in a separate dispatch.

## Yield

The batch target was 145 verified cards across classes (a) to (e), with a target per class.
The batch delivered 635 verified cards in (a) to (e) and 30 from the rephrased seeds; every
class met its card count. Four named sub-targets were missed or only partly met (see
"Targets per class").

| Item | Count |
|---|---|
| Seeds | 184 (36 stiffness, 36 adhesion, 44 insect/plant/reptile/mollusc, 30 printed bristles/hooks/scrapers, 30 cloth holding, 8 rephrased) |
| Seeds by source | Semantic Scholar 58, OpenAlex 54, arXiv 37, Crossref 35 |
| Seeds with valid worker output | 181 |
| Seeds that wrote no card (valid empty output) | 16: j030, g026, g030, b044, p005, p010, p013, p025, p026, p028, m009, m022, m023, m028, m029, ro011 |
| Escalated (schema failed twice) | 3: j023 and b018 (cards missing `restricted`), g031 (extra key `confidence_note`); reported to the orchestrator for Opus. Outcome (2026-10-20, Opus escalation, `provenance.agent: opus-escalation`): j023 has 4 cards from its cached hits, all verified, none with print evidence, ranks 396 (`blk_sea_anemone_bistable_pin_array_dome`), 545 (`blk_push_triggered_bistable_helical_coiling`), 598 (`blk_hummingbird_jaw_thin_sheet_snap_clamp`, the PVC-sheet snap clamp nearest the snap-ribbon gap) and 664 (`blk_snap_through_spherical_rim_gripper`); the push-on push-off, flytrap and tremor-orthosis hits were already carded in batches 1 to 3. Re-ranked against the registry of 9dd78b3 (before the batch-3 promotions) so ranks 1 to 395 are unchanged and later ranks shift by 1 to 4. b018 and g031 closed without cards by the curator |
| Cards written | 676 (680 with the four j023 escalation cards) |
| Cards verified | 665 (669 with j023) |
| Cards dropped | 11 (4 unresolved reference or title mismatch, 7 duplicates; no network drops, one verify pass) |
| Verified cards with FDM print evidence | 105 (56 name TPU or PETG in the evidence) |
| Logged worker runs | 239 in `experiments/usage.csv`, phase `scout-batch-03` (223 exit 0, 16 timeouts; 38 are resumes) |
| Unlogged worker runs | about 24, stopped by the curator before they wrote a usage row (16 resumes at 23:32 after about 1 min, 8 runs at 00:22 after 1 to 47 min) |
| Worker seconds | 239,097 logged (`qwen-task` reports no tokens) |
| Restricted cards | 0 |

Dropped as unresolved: two b028 cards on arXiv 1411.6126 (title mismatch) and two j024 cards
on a malformed DOI (`10.70675/7262831cz...`). The seven duplicates are listed in `dropped.csv`.

## Targets per class

| Class | Seeds | Written | Verified | FDM | Any print | Target | Met |
|---|---|---|---|---|---|---|---|
| (a) stiffness switching by tendon or servo | 36 | 149 | 143 | 22 | 72 | 30 verified, 8 FDM builds with tendon or servo, 1 printed PETG/PLA snap ribbon | count yes (21); snap ribbon no |
| (b) adhesion and friction without vacuum | 36 | 135 | 135 | 22 | 78 | 30 verified, 8 FDM | yes |
| (c) insect, plant, reptile, mollusc | 44 | 177 | 173 | 7 | 36 | 40 verified, 8 per group | yes |
| (d) printed TPU bristles, hooks, scrapers | 30 | 79 | 78 | 44 | 58 | 20 verified, 10 FDM, one each of TPU bristle, printed hook, printed scraper or corner tip | count yes; sub-targets partly |
| (e) cloth and sponge holding | 30 | 106 | 106 | 7 | 27 | 25 verified, 6 built or printed | yes |
| (r) rephrased batch-2 zero-card seeds | 8 | 30 | 30 | 3 | 8 | 5 of 8 seeds yield | yes (7 of 8; ro011 empty again) |

(a) 21 verified cards have an FDM build and tendon or servo actuation, for example
`blk_tapered_tpu_disc_spine_tendon_backbone` (rank 9) and `blk_bolted_cable_guide_nodes_on_tendon`
(8). Sea-cucumber and echinoderm catch tissue (j025, j026) gave 10 biology cards without
builds. The printed PETG or PLA snap ribbon is still missing. The closest cards are
`blk_prestressed_ribbon_snap_pinch_cloth_cusp` (16) and `blk_bistable_snap_pinch_gathers_fabric_cusp`
(38), both Xiong 2023, with ribbons that are not printed (only the PLA clamp panel is);
`blk_load_carrying_fff_printed_bistable_snap` (101), filament not named; and
`blk_bistable_arch_engage_disengage_link_lock` (98), printed in Onyx.

(b) 22 FDM cards, 12 with TPU in the evidence. They include the soft and foamed TPU friction
data that gap 6 of the batch-2 decision asked for: `blk_foamed_tpu_infill_independent_friction`,
`blk_microfoamed_fdm_lattice_pad_body`, `blk_low_hardness_60a_tpu_finger_shell` (28),
`blk_honeycomb_pad_face_true_contact_friction` (21), `blk_knurled_tpu_friction_insert_face`. No
FDM-printed gecko wedge; the wedge and mushroom cards are moulded or cast.

(c) Classified with `organism_group` from `scripts/circular_viz.py`: insects and arthropods
49, plants 40, reptiles 26, molluscs and worms 22, plus 17 cephalopod cards that the script
files under "Hydrostats". All 173 give a body part or structure next to the taxon; 7 have
FDM evidence.

(d) 44 of 78 verified cards have FDM evidence; 14 of the top 30 come from this class.
Bristles: FDM-printed hair and bristle fields from Laput 2015 (stringing;
`blk_string_drawn_fdm_bristle_field`, rank 1; `blk_drag_strung_single_root_bristle_field`, 7)
and Kamata 2023 (PLA, conductive and iron-filled hair; ranks 2, 6, 11, 23); TPU 95A cantilever
stiffness data in `blk_raster_steered_printed_tpu_bristle` (29, Rodriguez-Flores 2025). A
printed TPU 95A bristle array with a brushing measurement is still missing. Hooks: three
printed PLA hooks (a mask-band hook, an untested curled fibre preform, interlock cells); none
engages microfibre or sponge. Scrapers and corner tips: none; p010, p013, p026 and p028 wrote
no card, and the only printed blade is a laryngoscope blade (rank 70).

(e) 106 verified, 7 with FDM evidence (for example `blk_miura_fold_curve_adaptive_textile_press`,
rank 3, and the two Xiong 2023 ribbon-snap pinches) and 20 with another print route. Biology
came from crab and lobster claws, leaf-cutter bee mandibles, elephant trunk tips and insect
tarsi.

## Ranking (top ten of 665)

| Rank | Card | Score | Seed |
|---|---|---|---|
| 1 | blk_string_drawn_fdm_bristle_field | 9.54 | p006 |
| 2 | blk_gap_sized_conical_bristle_interference | 9.49 | p017 |
| 3 | blk_miura_fold_curve_adaptive_textile_press | 9.47 | m015 |
| 4 | blk_octopus_whole_body_envelope_morphing | 9.46 | b040 |
| 5 | blk_filled_filament_differential_wear_file | 9.44 | g010 |
| 6 | blk_softer_bristles_clean_better_while | 9.44 | p017 |
| 7 | blk_drag_strung_single_root_bristle_field | 9.41 | p016 |
| 8 | blk_bolted_cable_guide_nodes_on_tendon | 9.31 | j036 |
| 9 | blk_tapered_tpu_disc_spine_tendon_backbone | 9.31 | j012 |
| 10 | blk_tpu_auxetic_rib_conformal_liner | 9.31 | g025 |

All of the top 30 have FDM evidence; by class (d) 14, (b) 9, (a) 3, (e) 3, (c) 1. The
ranking rewards FDM evidence, so a top-30 cut covers class (c) with one card. Classes (a) and
(b), the reason for this brief, have 12 cards in the top 30 together. The promotion pass
should also read the best (a), (b) and (c) cards below rank 30.

Homo sapiens appears in 65 of 665 organism fields (9.8 %; batch 2: 162 of 659). Organism
groups batch-wide: engineered 213, insects and arthropods 91, plants 86, humans 58, reptiles
55, cephalopods and trunks 35, molluscs and worms 27, other mammals 25, fish 22, birds 17,
other 16, vertebrate muscle 10, echinoderms 10.

## Embedded instructions

- `scout verify` flagged no card; a scan of all card notes found only workers stating that
  they found none. No fetched text carried an instruction.
- Workers read the repository, read-only: 327 tool calls outside their own hits and
  `bricks.json`, mostly globbing earlier `raw/` outputs and reading `brief-03.md`,
  `experiments/scout/README.md`, `CLAUDE.md` and the skill file. One card
  (`blk_leaf_cutter_bee_folded_fragment_mandible`, seed m015) takes its print scale from
  `experiments/sim/2026-10-17-pad-size/README.md`.

## Problems and fixes

1. Launch 1 (22:32) crashed in prefetch: an Unpaywall URL for seed g011 raised `UnicodeError`
   (IDNA "label empty or too long"), which `sources._get` does not catch. The batch ran
   without g011; g011 ran afterwards with `--prefetch 0` (4 cards).
2. Launch 2 (22:52) crashed in `sources._throttle`: `state/scout-cache/.rate/arxiv` held two
   concatenated timestamps. `_locked` releases the `flock` before the buffered write is
   flushed on close. The curator reset that one stamp to a single timestamp in the shared
   cache; no cached search or text was touched.
3. 16 workers at 25 min (23:04) all timed out without output: the server ran 6 requests and
   queued 14 for KV capacity, with another user's requests running. Worker contexts are large
   because `bricks.json` is now 8,611 lines (356 KB) and workers grep it many times. Restarted
   at 23:34 with 8 workers and 45 min (KV 62 %, no queueing, about 30 min per seed), then at
   00:22 with 11 workers and 45 min (KV 55 %, about 21 seeds per hour); the six seeds done
   under 8 workers were kept.
4. The worker prompt carries only the seed, its class label and the class list, not the brief;
   the brief's two main rules went into the class labels.
5. `run.json` covers only the last invocation (g011); totals come from `usage.csv`.

Code follow-ups for the Task 16 owner: catch `UnicodeError` (or any exception) per URL in
`_get`; flush before unlocking in `_throttle`; a slimmer `bricks.json` (bricks and their
sources rather than 1,369 card rows); a `$brief_rules` slot in `prompts/scout_worker.md` for
the brief's card rules, plus rules against reading the repository and naming Homo sapiens for
engineered hands; default `--workers` of 10 to 11 while another user shares the server.

## Wall-clock

| Step | Time |
|---|---|
| Brief and arXiv hit check (7 seeds replaced) | 22:24 to 22:32 |
| Launches 1 and 2 (prefetch crashes) | 22:32 to 23:02 |
| Launch 3, 16 workers, all timed out, stopped | 23:03 to 23:33 |
| Launch 4, 8 workers, stopped after 6 seeds | 23:34 to 00:22 |
| Launch 5, 11 workers | 00:22 to 05:29 |
| g011 without prefetch | 05:36 to 05:44 |
| Verify (one pass) | 05:46 to 05:56 |
| Rank | 05:56 |

About 7 h 30 min from dispatch to ranking; not paused.

## Gaps for the next brief

- A printed PETG or PLA snap ribbon with a measured snap force.
- Printed scrapers, squeegees and inside-corner wedge tips (four seeds found nothing; try
  application papers on grout, kitchen, window and lab-bench cleaning).
- Printed hooks tested on microfibre, terry or open-cell foam.
- A TPU 95A bristle array with a brushing or wiping measurement.
- An FDM-printed gecko-style wedge or microstructure.
- FDM builds for class (c) biology (7 of 173).
- The three escalated seeds (j023, b018, g031) and the zero-card seeds p010, p013, p026, p028.
