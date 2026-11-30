# Dashboard fetcher patch: corrections file and audit rules

Asked by the orchestrator on 2026-10-20 for Raman, who owns `~/tools/dashboard`. It follows the
image audit of 2026-10-17 (`image-audit-2026-10-17.md`, `image-corrections-2026-10-17.json`).
Nothing in `~/tools/dashboard` was changed and nothing was fetched from Wikipedia; the patch was
built and tested on copies.

Files:

- `experiments/dashboard/fetcher-patch-2026-10-20.diff`: unified diff against
  `fetch_inspiration.py` and `README.md` in `~/tools/dashboard` (base: its commit `c6bd7b0`).
- `experiments/dashboard/test_fetcher_patch.py`: offline test. It copies the two dashboard
  scripts and the README into a temp directory, applies the diff with `git apply`, stubs the
  HTTP call and checks the 20 worst examples. Skipped when the dashboard files are absent.
  `uv run pytest experiments/dashboard/test_fetcher_patch.py`: 26 passed. The dashboard's own
  `python3 -m unittest` (14 tests) also passes on a patched copy.

## What the patch does

1. Corrections file. A new `--corrections FILE` flag; by default the fetcher takes the newest
   `REPO/experiments/dashboard/image-corrections-*.json` (by file name, so by date), and
   `--corrections none` turns it off. For a key in the file the corrected `query` replaces
   `query_for(raw)`. A `null` query means no image: the key is written to the index with
   `query`, `title`, `page` and `file` all `null` and is not searched. A correction for a card
   whose organism is "none" is ignored, so such cards get no analogue image (50 of the 535
   corrections, the audit's optional analogue terms).
2. Index marker. Every entry written from a correction carries
   `"correction": "image-corrections-2026-10-17.json"`. The generator ignores the extra field.
3. `--refresh-corrected` redoes every corrected key whose entry does not yet carry that marker,
   even when its stored query already equals the corrected one. A second run does nothing, and
   a newer corrections file triggers it again.
4. `query_for()` rules (audit rules 2 to 8):
   - citations in parentheses are dropped clause by clause (`(Nijs 2026, pp. 30-31, 60-64)`,
     `(arXiv 2502.04190)`, `(SpiRobs, arXiv 2303.09861)`, `; Tang 2025 attributes ...`);
   - a detail that is metadata is not searched: analogy/analogue, abstracted, source, named,
     stated, benchmark, scout, e.g., my, tested, used, copied, `n =`, a year, fig., pp., arXiv,
     et al.;
   - a card whose lead text names only an analogue ("Robotics analogue of a snake spine") or
     starts with "Unnamed" gets no term, like "none";
   - a leading binomial ("Asterias rubens", "Streptococcus mutans UA159") is searched before a
     common name in the parentheses; family and order names (-idae, -aceae, -ptera, -poda,
     ...) and "Remora fishes"-type pairs do not count, and a Latin name in the parentheses
     ("Tree frogs (Rhacophoridae)") still wins;
   - Homo sapiens and Primates cards go to the `ANATOMY` article first; the table gains
     Extensor expansion, Tendon sheath, Carpal tunnel, Intervertebral disc, Cervical
     vertebrae, Nail (anatomy), Heel (also plantar and fat pad), Proprioception and Skeletal
     muscle, and "metacarpal" no longer maps to Wrist;
   - a class or higher taxon (Vertebrata, Mammalia, Insecta, Cephalopoda, ...) is searched
     last: "Vertebrata skeletal muscle-tendon unit" searches Tendon;
   - a brick-style "Title (Organism (detail))" text is unwrapped to its organism part.
5. Search loop (audit rules 4 and 5). The terms are tried in order: query, lead taxon, anatomy
   article (Homo sapiens and class-level cards only, so an octopus arm never becomes Arm),
   class-level taxon. A "List of", "Outline of", "Glossary of", "Index of", "<year> in" or
   disambiguation page (now read from `pageprops`) is never used. A hit whose title shares no
   word stem (first five letters of words of four or more letters) with its term triggers the
   next term; if no term gives a plausible illustrated hit, the first illustrated hit is kept
   (a retry, not a drop). The Human/Mammal anatomy refinement, the 429 handling, the
   incremental cache and the output line are unchanged apart from the count of corrected keys.

## The 20 worst examples

The test asserts both columns. With the corrections file, every key is searched with the
audit's term (two get no image). Without it, the new rules alone give the middle column; the
four rows marked `*` still depend on the correction or on the retry.

| Card | New `query_for()` term | Term used (with corrections) |
|---|---|---|
| blk_half_cycle_carpal_ligament_straps | Wrist | Wrist |
| blk_biofilm_lodges_in_print_corrugation | Streptococcus mutans | Streptococcus mutans |
| blk_intertransversarii_oblique_flexion_roll | Ateles geoffroyi | Ateles geoffroyi |
| blk_segmental_pressure_latch_behind_the_tip `*` | shape fixation just behind growing front | Arthropod cuticle |
| blk_oil_retaining_mushroom_microstructure | Chrysomelidae leaf-beetle setae | Chrysomelidae |
| brick:vertebra | brittle-star arm ossicle | Brittle star |
| brick:jamming_string `*` | beaded-string jamming joint | no image |
| brick:pad_scales `*` | anisotropic friction, then snake ventral scales on retry | Snake scale |
| brick:dxl_joint `*` | intersegmental muscle | Skeletal muscle |
| blk_thumb_index_snap_pinch_fabric_cusp_grasp | Thumb | Human hand |
| blk_slip_on_soft_fingertip_sleeve | Finger | Fingertip |
| blk_series_double_rocker_four_bar_finger | Finger | Interphalangeal joints |
| blk_curved_beam_instrumented_compliant | Finger | Finger |
| blk_electrically_gated_active_hook_seam | no term | no image |
| blk_locust_ovipositor_digging_valve_pair | Acrididae locust | Acrididae |
| blk_bend_and_shorten_cable_joint_column | Octopoda and Elephantidae hydrostatic arm | Octopus |
| blk_twisted_string_tendon_muscle | Tendon | Tendon |
| blk_figure_eight_tendon_three_joint_finger | Finger | Human finger |
| blk_duo_gland_switchable_adhesive_footprint | Asterias rubens | Asterias rubens |
| blk_annular_pulley_tendon_trochlea | Tendon sheath | Tendon sheath |

The stubbed run also checks that the old terms that hit the worst titles ("Nijs 2026, pp. 30-31,
60-64", "arXiv 2502.04190", "fresh cadaver wrist joints, n = 5", "live stimulation") are never
sent, that a list or disambiguation hit is discarded and that an implausible hit is retried.

On all 1,395 audited rows the new rules change the search term of 332 of the 524 correct rows
(mostly to the binomial or to the anatomy article that names the same organ), 146 of the 290
generic, 119 of the 176 wrong and 15 of the 405 missing. For the audited cards the corrections
override the rules anyway; the rules matter for cards added since the audit and for later ones.

## How Raman applies it

    cd ~/tools/dashboard
    git apply --check ~/projects/biogripper_grammar/experiments/dashboard/fetcher-patch-2026-10-20.diff
    git apply ~/projects/biogripper_grammar/experiments/dashboard/fetcher-patch-2026-10-20.diff
    python3 -m unittest -v                                   # the existing 14 tests
    git commit -am "Fetcher: audit corrections file and query rules (2026-10-17 audit)"
    python3 fetch_inspiration.py --refresh-corrected
    python3 build_dashboard.py

The diff is on `main` at `c6bd7b0` of the dashboard repo; `--check` fails cleanly if the file
has changed since. Once applied, the hourly cron picks up the corrections file on its own (it
re-fetches every key whose term changed), so the manual run only gets it done in one go. Start
it just after a `:07` cron run ends, or comment the cron line out for the run, so the two do
not write `index.json` at the same time. To undo: `git apply -R` with the same file; the old
fetcher then re-fetches every key whose stored term differs from its own on the next run.

## Dry-run estimate

Counted on 2026-10-20 15:40 against the live `~/tools/dashboard/cache/inspiration/index.json`
(2,062 keys, read only) and the 2,062 cards in the repo, with the patched
`query_for()` and the skip test of `main()`; no request was sent.

| Re-processed by `fetch_inspiration.py --refresh-corrected` | Keys |
|---|---|
| corrected keys, searched with the audit's term | 482 |
| corrected keys set to no image (`null`) | 3 |
| rule-driven term change, card rated correct in the audit | 332 |
| rule-driven term change, card added after the audit | 242 |
| rule-driven term change, other audited cards (2 wrong, 1 missing) | 3 |
| total | 1,062 |

Of the 1,062, 6 get no image without a request (3 null corrections, 3 cards that now count as
naming no organism) and 1,056 are searched. Corrections ignored because the card names no
organism: 50. `--refresh-corrected` adds nothing over a plain run today, because every applied
correction differs from the stored query; it matters for a later corrections file that repeats
a term.

Time: each searched key costs one to three searches plus one thumbnail download, each followed
by the 1.2 s delay, so about 3 to 6 s; 1,056 keys take roughly 55 to 105 minutes, or about 11
hourly cron runs at `--limit 100`. The 332 correct cards whose term changes will mostly land on
the same article; their images can change, so a look at the dashboard after the run is worth
it.

Old image files of keys that are now `null` stay in `cache/inspiration/` but are no longer
referenced by the index, so the generator does not show them.
