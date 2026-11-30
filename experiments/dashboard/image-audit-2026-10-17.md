# Dashboard inspiration images: audit and corrections

Asked by Francis on 2026-10-17. A proposal for Raman, who owns `~/tools/dashboard`; nothing in
the dashboard was changed and nothing was fetched from Wikipedia.

Inputs: the dashboard's `cache/inspiration/index.json` as of 2026-10-17 12:30 (1,395 keys),
the 1,362 block cards in `grammar/blocks/` and the 33 bricks in `grammar/bricks/`. Every card
has an index entry.

Files:

- `scripts/dashboard_image_audit.py`: `rate` (Qwen verdicts) and `build` (CSV and corrections).
- `experiments/dashboard/image-audit-2026-10-17.csv`: one row per card with the organism text,
  the query used, the Wikipedia title and page, the image file, Qwen's verdict, the final
  verdict, the reason, the proposed search term and whether Claude checked or changed the row.
- `experiments/dashboard/image-corrections-2026-10-17.json`: `{key: {query, reason}}` for 535
  cards. A `null` query (3 cards) means "show no image": the card names no organism and the
  current picture is unrelated.
- `experiments/dashboard/qwen-ratings-2026-10-17.json` (raw Qwen answers) and
  `image-review-2026-10-17.json` (Claude's 123 overrides and the list of 251 checked rows).

## Method

One Qwen one-shot JSON job per card (`QwenClient.json_many`, `qwen3.8-flash-next`, 24 streams,
1,395 calls, 910,336 prompt and 74,203 completion tokens, 189 s; logged in
`experiments/usage.csv`). The model saw the card title, the organism text, a 300-character
excerpt, the search term and the Wikipedia title, never the image itself. Verdicts: correct
(the organism at species, genus or family level, or the organ the card is about), generic (the
right lineage but too broad: an order, a class, an "Outline of" page), wrong (another organism
or not biology at all), missing (no image). All 1,395 answers passed the schema; 13 broke a
rule (a wrong verdict without a proposed term) and went to Claude.

Claude checked rows 1 to 150, all 33 bricks, the 13 rule failures and the 57 cards the fetcher
skips (organism "none") for which Qwen proposed an analogue: 251 rows, 94 verdicts or terms
changed. The main correction was Qwen calling family-level matches generic (Leaf-nosed bat for
Phyllostomidae, Hummingbird for Trochilidae, Carpenter ant for Camponotus); 21 of those became
correct in the checked rows. The same bias is likely in the 1,144 unchecked rows, so the
generic count is an upper bound. A sample of 50 unchecked "correct" rows had one error.

## Counts

| Verdict | Blocks | Bricks | Total |
|---|---|---|---|
| correct | 517 | 7 | 524 |
| generic | 288 | 2 | 290 |
| wrong | 164 | 12 | 176 |
| missing | 393 | 12 | 405 |
| total | 1,362 | 33 | 1,395 |

Of the 405 missing: 322 cards name no organism and stay without an image; 26 had a search that
found no image (25 now have a term); 57 name only an analogue (48 kept as optional terms
marked "analogue" in the reason, 9 dropped because the term was a handled object such as a
tomato or an engineering topic such as kirigami).

Bricks are worse than blocks: 12 of 21 bricks with an image show the wrong one, because the
`biology` field carries citations ("Nijs 2026, fig. 46C", "arXiv 2502.04190") inside the
parentheses that the fetcher searches first.

## Twenty worst examples

| Card | Organism text (start) | Wikipedia returned | Proposed term |
|---|---|---|---|
| block:blk_half_cycle_carpal_ligament_straps | Homo sapiens (fresh cadaver wrist joints, n = 5) | Bucha massacre | Wrist |
| block:blk_biofilm_lodges_in_print_corrugation | Streptococcus mutans UA159 (oral bacterium) | Anilingus | Streptococcus mutans |
| block:blk_intertransversarii_oblique_flexion_roll | Ateles geoffroyi (live stimulation), ... | Sexual stimulation | Ateles geoffroyi |
| block:blk_segmental_pressure_latch_behind_the_tip | Maturing plant axes and sclerotizing arthropod cuticle | National Front (UK) | Arthropod cuticle |
| block:blk_oil_retaining_mushroom_microstructure | Chrysomelidae leaf-beetle setae (artificial mushroom array tested in oil) | Terence McKenna | Chrysomelidae |
| brick:vertebra | brittle-star arm ossicle (Nijs 2026, pp. 30-31, 60-64) | 2026 in international kart racing | Brittle star |
| brick:jamming_string | beaded-string jamming joint (arXiv 2502.04190) | Multi-service tactical brevity code | null (no image) |
| brick:pad_scales | snake ventral scales (anisotropic friction) | Physical vapor deposition | Snake scale |
| brick:dxl_joint | intersegmental muscle (abstracted) | Standing | Skeletal muscle |
| block:blk_thumb_index_snap_pinch_fabric_cusp_grasp | Homo sapiens (thumb-index finger pinch) | Finger pinching conspiracy theory (also on blk_thumb_index_snap_pinch_for_limp_sheets) | Human hand |
| block:blk_slip_on_soft_fingertip_sleeve | Homo sapiens (fingertip pulp pad beneath a stiff ...) | Miniskirt | Fingertip |
| block:blk_series_double_rocker_four_bar_finger | Homo sapiens (adult finger chain: MCP ...) | Alice in Chains | Interphalangeal joints |
| block:blk_curved_beam_instrumented_compliant | Homo sapiens (fingertip pulp in series with a joint ...) | Mitsubishi Magna | Finger |
| block:blk_electrically_gated_active_hook_seam | Unnamed 'micro active hooks found in some species ...' | Denisovan | null (no image) |
| block:blk_locust_ovipositor_digging_valve_pair | Acrididae locust, female (genus/species not named in the abstract I read) | Metaphysics (Aristotle) | Acrididae |
| block:blk_bend_and_shorten_cable_joint_column | Octopoda and Elephantidae hydrostatic arm (analogy proposed by this scout ...) | Newcomb's problem | Octopus |
| block:blk_twisted_string_tendon_muscle | Vertebrata skeletal muscle-tendon unit (abstracted) | Allosaurus | Tendon |
| block:blk_figure_eight_tendon_three_joint_finger | Homo sapiens (human long finger, MCP-PIP-DIP chain) | Protein-protein interaction | Human finger |
| block:blk_duo_gland_switchable_adhesive_footprint | Asterias rubens and Leptasterias hexactis (sea stars) | Sea the Stars (a racehorse) | Asterias rubens |
| block:blk_annular_pulley_tendon_trochlea | Homo sapiens (finger flexor sheath, A1 and A3 bands) | Cephalopod | Tendon sheath |

The first four are titles nobody wants on a lab screen; they should be fixed before the
dashboard is shown to visitors.

## Proposed rules for `query_for()` and the fetcher

1. Read the corrections file. In `main()`, take `query = corrections[key]["query"]` when the
   key is present (a `null` there means no image), else `query_for(raw)`. The index already
   re-fetches when the stored query differs, so the 535 corrections take effect on the next
   hourly run (about six runs at `--limit 100`).
2. Reject a parenthetical detail that is metadata, not anatomy, and fall back to the taxon:
   words such as analogy, analogue, abstracted, source, named, not named, stated, benchmark,
   scout, "e.g.", "my", "tested", "used", "copied", "n =", a year, "fig.", "pp.", "arXiv",
   "et al.". 86 of the 1,016 searched queries contain one of these; 40 of them ended wrong.
3. Search the binomial before the common name when the organism field leads with one
   (`^[A-Z][a-z]+ [a-z]+`). "Congo rose chafer" returned Pedinorrhina cinctuta (twice), "sea
   stars" a racehorse, "blue-fronted damselfly" a different Ischnura species; the binomials
   name the exact page.
4. Reject a result whose title shares no word stem (first five letters, words of four or more
   letters) with the query, and retry with the next candidate (taxon, then the anatomy table).
   126 of the 176 wrong rows fail this test; 149 correct rows also fail it (common name to
   Latin title), so the check should trigger a retry, not a drop.
5. Reject "List of", "Outline of", "Glossary of" and "<year> in" pages and disambiguation
   pages (19 hits, none of them correct).
6. For Homo sapiens cards, try the `ANATOMY` table before the free search, not only after a
   generic hit, and extend it: knee, heel fat pad (Heel), tendon sheath, intervertebral disc,
   cervical vertebrae, tongue, nail (Nail (anatomy)), extensor hood (Extensor expansion). 57 of
   the 279 Homo sapiens cards ended wrong, mostly from free searches on joint chains such as
   "MCP-PIP-DIP chain". Map "Homo sapiens (finger joint)" to the joint article only when that
   article has a thumbnail; the existing `thumb` check already does this.
7. Treat a class or higher taxon as the last resort, never the first: "Vertebrata" found
   Allosaurus three times and Spinal column four times. For "Vertebrata (... muscle-tendon
   unit ...)" search Tendon or Skeletal muscle.
8. For bricks, strip citations from the `biology` field before the parenthetical rule (the
   cause of 3 of the 12 wrong bricks and of the missing image for `intervertebral`).

The proposed terms are search terms for the same `generator=search` call, not exact titles,
and they were not checked against Wikipedia (no fetch from this side). Some will land on a page
without a lead image; the existing taxon fallback covers those.
