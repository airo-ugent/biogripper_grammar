# Scouting batch 2 summary

Date: 2026-10-14 to 2026-10-15, overnight on an otherwise idle Qwen server. Brief:
`experiments/scout/brief-02.md`. Curator: brick-curator (Opus). Workers: `qwen3.8-flash-next`
through `qwen-task` in read-only plan mode, all 213 runs; the `qwen3.8-27b` fallback was never
needed. Written by the orchestrator from the curator's report; the harness refused the
curator's own write of this file, as in batch 1. This covers steps 1 to 4 of `/scout-bricks`;
the promotion pass is `docs/decisions/2026-10-15-promotions-batch-02.md`.

## Yield

The target was at least 40 verified cards in the gap classes, 10 of them servo-integration
cards that name a servo model. The batch delivered 592 verified cards in the gap classes and
59 verified servo cards that name a model; 49 of those name a Dynamixel model.

| Item | Count |
|---|---|
| Seeds | 171 (48 servo, 16 linkage, 5 arXiv full text, 3 human, 12 rephrased, 26 TPU and PETG, 20 hooks, 24 corner reach, 17 zoology) |
| Seeds by source | arXiv 50, Semantic Scholar 46, OpenAlex 39, Crossref 33, human 3 |
| Worker runs | 213 (171 first runs plus 42 resumes after invalid output; `experiments/usage.csv`, phase `scout-batch-02`) |
| Worker seconds | 126,683 (`qwen-task` reports no tokens) |
| Seeds that wrote no card | 15: c005, c012, c017, o006, o007, o011, o020, t008, t023, v026, v032, v038, z003, z007, z017 |
| Escalated to Opus (schema failed twice) | 2: v015 and c018, one card each, written by the curator |
| Cards written | 680 (678 by workers, 2 by Opus) |
| Cards verified | 659 |
| Cards dropped | 21 (5 unresolved reference or title mismatch, 16 duplicates, no network drops) |
| Verified cards with FDM print evidence | 160 (79 of them name TPU or PETG in the evidence) |
| Wall-clock | search and prefetch 23:10 to 23:23; workers 23:23 to 03:03; verification 03:13 to 03:27 (two passes); rank 03:28. About 4 h 20 min. |

| Class | Seeds | Written | Verified | With FDM evidence |
|---|---|---|---|---|
| servo-integrated hands and grippers | 48 | 201 | 192 | 73 |
| single-servo linkage fingers | 16 | 79 | 75 | 10 |
| full-text follow-ups | 5 | 21 | 21 | 10 |
| TPU and PETG compliant elements | 26 | 104 | 100 | 45 |
| hooks on fabric and foam | 20 | 68 | 65 | 6 |
| corner and gap reach | 24 | 82 | 82 | 8 |
| zoology grounding | 17 | 58 | 57 | 0 |
| rephrased batch-1 seeds (five classes) | 12 | 57 | 57 | 8 |
| h01 to h03 | 3 | 16 | 16 | 0 |

All twelve rephrased batch-1 seeds yielded this time, with 3 to 6 verified cards each: the
five former escalations (r033, r039, r044, r122, r142) and the seven former zero-card seeds
(r094, r121, r141, r144, r145, r152, r159).

### Gap targets

- Servo integration: 59 verified cards name a servo model, 52 of them from the servo and
  linkage classes. Models named: XL330-M288, XC330-M288, XM430-W350 and W210, XL430-W250,
  MX-28, MX-64, MX-106, AX-12A, XL-320, XM540 and XM335; hobby servos MG996R, SG90, MG90S and
  STS3215. Best ranked: `blk_servo_horn_pulley_tendon_finger_drive` (19, MG996R and SG90),
  `blk_tendon_fingers_that_encircle_a_limb` (20, XM430-W350),
  `blk_two_dof_articulated_palm_joints` (24, XC330 and XL330),
  `blk_printed_tpu_flat_belt_finger_tendon` (34, XL430 and XM430),
  `blk_swappable_printed_thumb_angle_insert` (37, XC330 and XL330).
- Single-servo linkage fingers: 75 verified. The Hoeckens and Kempe straight-line fingers rank
  9, 18 and 22.
- Full text: the `human` source worked. h01 gave 5 cards, h02 5 and h03 6 (batch 1: 4, 3, 0).
  The five arXiv papers gave 21 cards (f01 4, f02 3, f03 5, f04 5, f05 4).
- TPU and PETG: 13 verified cards have TPU evidence for flexures, flat bands or rolling joints
  (ranks 46, 54 and 100 among them). Still no TPU bristle evidence; the printed bristles found
  are PLA again (Swarmodroid, ranks 25, 30 and 91). No TPU shear pads, no printed
  remote-centre device, no PETG snap ribbon; the only printed snap is a bilayer snap at rank 153.
- Hooks on fabric and foam: 65 verified, mostly biology; the 6 with FDM evidence use commercial
  hook-and-loop tape, not printed hooks.
- Corner and gap reach: 82 verified, 8 with FDM evidence. Seeds c005, c012 and c017 found
  nothing citable.
- Zoology grounding: heel-pad septa 14 cards, bill lamellae 8, radula 21, muscular hydrostats
  13. None has print evidence, as expected; they ground the batch-1 cards for the promotion pass.

## Ranking (top ten of 659)

| Rank | Card | Score | Seed |
|---|---|---|---|
| 1 | blk_log_ratio_tapered_disc_stack_backbone | 9.54 | c003 |
| 2 | blk_mesh_textured_elastomer_enveloping | 9.41 | f03 |
| 3 | blk_water_swollen_angled_fibre_helical_coil | 9.41 | c011 |
| 4 | blk_fingernail_backed_soft_fingertip_pad | 9.34 | v013 |
| 5 | blk_printed_foam_tpu_pad_with_taped_friction | 9.34 | v010 |
| 6 | blk_tpu_fingertip_cap_over_rigid_link | 9.34 | v003 |
| 7 | blk_double_parallelogram_vertical_fingertip | 9.31 | f03 |
| 8 | blk_graded_taper_probe_curling_to_log_spiral | 9.31 | c009 |
| 9 | blk_hoeckens_straight_line_pinch_to_scoop | 9.31 | k003 |
| 10 | blk_monolithic_tpu_tendon_finger_one_servo | 9.31 | v022 |

All of the top 30 have FDM evidence. Rank 3 is a hygroscopic coil and fails criterion 2. The
human-hand cluster persists: 162 verified cards name Homo sapiens, because workers describe
robot hands by the human hand; 290 cards name no organism.

## Escalations

v015 (arXiv "XM430") and c018 (OpenAlex proboscis seed) each failed the schema twice because of
extra keys. The curator wrote both worker files from the prepared hits through the same
schema; `scout run --seeds v015,c018` turned them into cards without running a worker:
`blk_xm430_jaw_servo_with_tpu_95a_fin_ray` (rank 137, an XM430-W350 two-jaw gripper with TPU
95A fin-ray tips, from the full text) and `blk_coilable_twin_galea_proboscis_with_wall` (rank
641, anatomy only). Both carry `escalated_to: opus` in their notes and are listed in
`escalations.csv`; the invalid Qwen outputs were replaced in `raw/` (git-ignored).

## Embedded instructions

- No fetched text contained an instruction. `scout verify` flagged two cards (z001, v036);
  both are workers reporting that they found none. A scan of all 171 worker outputs found
  nothing else.
- Worker v036 read another seed's prefetched text (`hits/v029/01.txt`); read-only and harmless.

## Problems and fixes

1. The curator's worktree started from an old commit and was fast-forwarded to `main`; its
   `state/` was empty, so every command ran with `BIOGRIPPER_SCOUT_CACHE` pointing at the main
   checkout's cache, where Francis's three PDFs are.
2. Numbers in methods sections are still lost: prefetch truncates each text at 20,000
   characters and the arXiv HTML extraction drops inline math (seen in v015), so f01 to f05
   recovered only part of what the batch-1 decision asked for.
3. 42 of the 213 runs were resumes after invalid output.
4. Five cards dropped as unresolved: one malformed IEEE DOI (k007), three o005 cards on WIT
   Press DOI 10.2495/dn020151 (title mismatch), z012's 10.1071/mr03012.
5. Short arXiv queries return off-topic hits; "burr", "hook-and-loop" and "Koch arm" were
   dropped from the brief for that reason.
6. The branch committed the 305 prefetched full texts under `hits/` (8.5 MB). The orchestrator
   untracked them at the merge and ignored `experiments/scout/batch-*/hits/*/`, following the
   batch-1 precedent; the hit lists (`hits/<seed>.json`) stay in git and the texts stay on disk.

Code follow-ups for the Task 16 owner: a longer prefetch, or the PDF route, for full-text
seeds; a wider negation guard in `verify.py`.

## Gaps for brief 03

- TPU 95A bristles (none in two batches).
- TPU shear pads or a printed remote-centre device.
- A printed PETG snap ribbon.
- Printed hooks that engage microfibre cloth and sponge.
- Corner-reaching tips and inside-corner wiping tools with a printed build.
- A worker-prompt rule against naming Homo sapiens for engineered hands.
- The zero-card seeds rephrased: o006, o007, o011 and o020 (hooks); t008 and t023 (TPU); z003
  and z007 (zoology).
