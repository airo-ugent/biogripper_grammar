# Scouting batch 1 summary

Date: 2026-10-14. Brief: `experiments/scout/brief-01.md`. Curator: brick-curator (Opus),
workers: `qwen3.8-flash-next` through `qwen-task` (no fallback to 27b was needed).
Written by the orchestrator from the curator's report; the harness refused the curator's
own write of this file.

## Yield

The target was 40 verified cards; the batch delivered 700, with at least 40 in every class.

| Item | Count |
|---|---|
| Seeds | 211 (208 over 13 classes plus h01 to h03 for Francis's papers) |
| Seeds by source | OpenAlex 50, Semantic Scholar 52, Crossref 49, arXiv 60 |
| Seeds with valid worker output | 206 (33 of them found nothing citable) |
| Escalated to Opus (schema failed twice) | 5: s033, s039, s044, s122, s142 (s011 validated on a later pass) |
| Cards written | 717 |
| Cards verified | 700 |
| Cards dropped | 17 (5 unresolved references or title mismatches, 12 duplicates) |
| Cards with FDM print evidence | 70 |
| Worker runs | 300 (`experiments/usage.csv`, role `scout-worker`) |
| Worker seconds | 180,218 (tokens unreported by `qwen-task`) |
| Wall-clock | workers 14:25 to 19:44, verification until 20:34, about 6 h 10 min |

Yield per class (seeds / verified cards):

| Class | Seeds | Verified cards |
|---|---|---|
| grasp and wrap | 18 | 74 |
| lock and hold | 16 | 51 |
| stiffness switching | 17 | 50 |
| conforming pads and skins | 16 | 60 |
| scraping and wiping organs | 16 | 49 |
| bristle and comb arrays | 16 | 49 |
| debris capture | 16 | 40 |
| adhesion without vacuum | 16 | 46 |
| reach into narrow spaces | 16 | 56 |
| wrists and compliant mounts | 16 | 43 |
| dynamixel-integrated joints | 16 | 68 |
| media handling | 16 | 50 |
| compliant mechanisms, origami and prosthetics | 16 | 64 |

The counts for grasp and wrap and stiffness switching include h01 to h03.

## Ranking

`ranked.csv` holds the 700 verified cards. Top ten:

| Rank | Card | Score |
|---|---|---|
| 1 | blk_primate_fingernail_leading_edge | 9.54 |
| 2 | blk_human_fingertip_scoop_under_wedge | 9.51 |
| 3 | blk_nail_backed_slanted_peeling_lip | 9.51 |
| 4 | blk_primate_fingernail_scooping_edge | 9.33 |
| 5 | blk_origami_variable_friction_finger | 9.29 |
| 6 | blk_human_palmar_pad_with_foam_core | 9.26 |
| 7 | blk_long_span_bridged_brush_tuft | 9.21 |
| 8 | blk_muscle_tendon_series_elastic_joint | 9.12 |
| 9 | blk_constant_force_tapered_waterbomb_panel | 9.09 |
| 10 | blk_constrictor_loop_against_high_friction | 9.09 |

All of the top 30 carry FDM evidence; 17 of them are human hand or fingertip mechanisms, so
the promotion pass will merge many of them.

Source cards for `pad_bristle`: `blk_long_span_bridged_brush_tuft` (7),
`blk_tapered_rooted_hair_bristle_array` (25), `blk_cat_tongue_cavo_papillae_comb` (66),
`blk_high_edge_count_branching_comb` (91).

Servo-integration cards rank low: `blk_joint_level_direct_drive_servo_finger` (160),
`blk_coaxial_direct_driven_thumb_cmc` (469), `blk_single_servo_linkage_coupled_finger` (484).

## Embedded instructions

No fetched paper contained an instruction. `scout verify` flags 136 cards, but its regex also
matches "no embedded instructions found", so nearly all are false positives. Two workers
reported instruction-shaped text and neither acted on it: s150 (a publisher's proof query
pasted into a Semantic Scholar abstract, also noted on `blk_four_line_antagonist_wrist_gimbal`)
and s182 (qwen-code's own "plan mode is still active" reminder in a tool result; not in the
file on disk).

## Problems and fixes

1. arXiv search requires every word to match; the 60 arXiv seeds were cut to two to four
   words. No code change.
2. Semantic Scholar rate limits (HTTP 429) emptied ten hit lists before the key arrived;
   rerun. s023 still found only unrelated papers.
3. The Qwen server could not keep 16 workers inside the 15 min limit while another user's
   long requests ran (cache 70 to 87 % full). The curator stopped its own run at 15:56 and
   resumed with 10 workers and a 25 min limit (about one seed per minute).
4. arXiv rate limits during verification dropped 59 cards on network errors on the first
   pass; verify was rerun seven times until `dropped.csv` held no network drops.
5. Francis's papers (h01 to h03) ran as Crossref title searches because the launcher has no
   `human` source: h01 (German 1982) gave 4 cards, h02 (Lemelin 1995) 3, h03 (Naleway et al.
   2016) none (no abstract, no open-access copy). Full-text pass pending the launcher change.
6. `run.json` only covers the last rerun; totals come from `usage.csv`.
7. The fetched open-access full texts (about 12 MB) and `raw/` were not committed.

Code follow-ups for the Task 16 owner: a negation guard for the embedded-instruction regex in
`biogripper/scout/verify.py`; a `human` source with pre-fetched PDF text in
`biogripper/scout/tools.py`; the 16-worker default does not fit the server while another long
job runs (use 10).

## Gaps for brief 02

- Servo integration: printed hands and grippers that name the servo model and its mount.
- h03, and full text for h01 and h02, once the launcher has a `human` source.
- The five escalated seeds.
- Zero-card seeds worth rephrasing: s094, s121, s141, s144, s145, s152, s159.

## Promotions

See `docs/decisions/2026-10-14-promotions-batch-01.md` (written after this summary).
