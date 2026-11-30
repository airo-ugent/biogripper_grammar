# Bio-source audit of ten bricks

Date: 2026-11-14, 13:50. Brick-curator (Claude Opus 5.5) for the Fable orchestrator, following
`docs/decisions/2026-11-14-bio-inspired-bricks-only.md` (Raman Talwar, 2026-11-14: every
mechanism brick needs a real biological source). No brick YAML, template, library status or card
reference was changed. The actions below are proposals for review; they take effect through
`biogripper scout promote` and the cad-engineer.

## Method

Search order as directed, per brick:

1. Existing cards: `grammar/blocks/index.yaml` and the `blk_*.md` front matter, searched by
   organism, structure, function and mechanism for the brick's mechanical function.
2. Qwen scout workers: `experiments/scout/brief-05.md`, 9 seeds (3 per gap: corner scraper,
   constant force, Miura folds), 3 workers, `qwen3.8-flash-next` (served; no fallback needed),
   633 s wall, 24 cards, 0 escalations. `scout verify --batch 5` resolved every reference
   (24 verified, 0 dropped, no embedded instructions flagged); `scout rank --batch 5` wrote
   `experiments/scout/batch-05/ranked.csv`. The cards are in `experiments/scout/batch-05/cards/`,
   not promoted. Not run for `wrist_cross_flexure` (step 1 found a card).
3. My own search with `biogripper scout search` (OpenAlex, Semantic Scholar, Crossref), only for
   `wrist_waterbomb`, where steps 1 and 2 found nothing usable. Every new DOI below was resolved
   on Crossref with `biogripper.scout.sources.lookup_doi`; the two step-3 cards are listed as
   proposed cards at the end, not written as a batch (two cards do not justify one).

The knee DOIs for `wrist_cross_flexure` came up while I tested seed queries before the Qwen run;
I record them as step 3 because that is what they are (my search, not a card or a worker).

## Summary

| Brick | Verdict | Organism and structure | Cards | DOIs | Step |
|---|---|---|---|---|---|
| `pad_miura` | weak analogy | Hornbeam and beech leaf corrugation folds (*Carpinus betulus*, *Fagus sylvatica*); ladybird and horn-beetle hind-wing creases; armadillo banded osteoderms for the conforming function | `blk_hornbeam_leaf_parallel_fold_lamina` (batch 5), `blk_beetle_hindwing_fold_crease_pattern`, `blk_armadillo_banded_plate_chain` | 10.1098/rspb.1998.0276; 10.1038/s41598-021-98242-y; 10.1002/jmor.10475 | 2 (leaf), 1 (wing, armadillo) |
| `tip_corner_scraper` | weak analogy | Flexible scraping teeth of suckermouth catfishes (Loricariidae) for the TPU lip; fused parrotfish beak (Scarini) for the PETG lip; no organism found that seats a scraping edge in a concave corner | `blk_catfish_soft_dentin_bending_scraper` (batch 5), `blk_fused_parrotfish_beak_scraping_edge`, `blk_limpet_radular_rasp_band` | 10.1086/667532; 10.1002/jmor.10547; 10.1201/9781315118079; 10.1016/j.jsb.2015.09.021 | 2 (catfish), 1 (parrotfish, limpet) |
| `wrist_cross_flexure` | biological source found (partial) | Crossed cruciate ligaments of the mammalian knee, a crossed four-bar | `blk_cruciate_crossed_four_bar_finger_joint`; proposed card `blk_knee_cruciate_crossed_four_bar` | 10.1243/pime_proc_1989_203_043_01; 10.1006/jtbi.1993.1051; 10.1006/jtbi.1998.0719; 10.1016/j.sna.2025.116567 | 1 (card), 3 (biology DOIs) |
| `wrist_waterbomb` | none found (weak analogy only) | Hedgehog spines (Erinaceidae) bend under axial load and absorb fall energy; no biological source for a constant-force fold pattern | proposed card `blk_hedgehog_spine_axial_buckling_limiter`; `blk_proleg_flexural_buckling_spine_pad` rejected as source | 10.1111/j.1469-7998.1986.tb03620.x; 10.1016/j.actbio.2022.05.027 | 3 |
| `flexure` | biological source found (weak refs) | Resilin hinge lines between stiff hind-wing panels (*Harmonia axyridis*); notched insect tarsus | `blk_ladybird_resilin_wing_fold_hinge`, `blk_print_in_place_notched_tarsal_chain`, `blk_insect_tarsus_pad_finger_chain` | 10.1007/s10853-019-04326-6; 10.1109/robio66223.2025.11376158 | 1 |
| `pad_plain` | weak analogy | Mammalian digital pulp and paw pad, compliance only | `blk_paw_pad_trilayer_hydrostatic_cushion`, `blk_mammalian_fingertip_digital_pulp` | 10.1242/bio.024828 | 1 |
| `pad_pocket` | engineered support part | Hall-sensor housing; the palmar-pad card is a sensing analogy | `blk_human_palmar_pad_with_foam_core` | arXiv 2308.05386 (robot paper) | 1 |
| `pad_tread` | biological source found (2 of 3 patterns) | Tree-frog toe-pad hexagonal cells and channels (`hex_channel`); human friction-ridge skin (`ridge`); `knurl` has none | `blk_tree_frog_hexagonal_drainage_pad`, `blk_fingerprint_ridge_moisture_softened_skin` (neither cited yet), `blk_tree_frog_hexagon_channel_fdm_tread` | 10.1021/acsnano.7b04994; 10.1098/rsif.2016.0935 | 1 |
| `spool` | engineered support part | Servo winch; the muscle-tendon card says "no biological function" | `blk_constant_ratio_servo_winch_cable_drum` | 10.3390/act11100290 (engineering) | 1 |
| `finger_root` | engineered support part | Fixed mount block; the thumb saddle card describes a joint the root does not have | `blk_thumb_saddle_cmc_opposition_joint` | arXiv only (robot hands) | 1 |

Under the 2026-11-14 direction a weak analogy is not a pass; it is reported as weak so the
reviewers can decide. On the evidence, one of the four Group A bricks (`wrist_cross_flexure`)
has a biological source that does the same mechanical job.

## Group A

### pad_miura

Analogy. Hornbeam and beech leaves sit folded in the bud along straight parallel creases between
the lateral veins, which run at 30 to 50 deg from the midrib (Kobayashi 1998, 10.1098/rspb.1998.0276).
The fold is a flat-foldable corrugation of the Miura family, and the brick's `acute_deg` range of
35 to 55 deg lies over the measured vein angles. Ladybird and horn-beetle hind wings fold along
crease patterns that the Saito 2021 print copies with facet edges reinforced and a gap left on each
crease (10.1038/s41598-021-98242-y). For the brick's job, many stiff facets on compliant creases
that follow a curved surface under jaw load, the closer biology is armadillo armour: quasi-rigid
osteoderm rows in unmineralised dermis bend only in the skin between rows and stop by plate contact
(10.1002/jmor.10475). That matches the brick's TPU sheet, PLA panels and concave and convex stops.

Limit. Leaves and wings fold to stow and deploy; neither organism presses its fold onto an object
or grips with it. Armadillo bands conform and stop, but they are parallel rows with one bending
direction, not a two-way Miura cell. No single organism does both, so the brick joins a real fold
geometry to a real conforming function from two different animals. The chiton girdle scales
(Connors 2019, 10.1038/s41467-019-13215-0; the existing parked card
`blk_chiton_girdle_imbricated_scale_armor`) are a second conforming-armour source with a printed
analogue, but the print process is not stated and they are overlapping tiles, not folds.

Action. Keep the brick at `template`; its coupon already makes it `unavailable` if it beats
`pad_plain` on no pick and no hold. Add `blk_hornbeam_leaf_parallel_fold_lamina` (once batch 5 is
promoted), `blk_beetle_hindwing_fold_crease_pattern` and `blk_armadillo_banded_plate_chain` to
`sources`. Keep the engineering cards as secondary sources. Proposed `biology:` line: "hornbeam leaf
and beetle hind-wing Miura-type folds (geometry) with armadillo banded osteoderms (stiff plates
in a compliant sheet, contact stops); weak analogy: the folds do not grip in nature".

Geometry question for the cad-engineer, not answered here: is the two-column, one-zigzag cell
honest to the leaf corrugation (my reading says yes: straight creases at the vein angle), and
would an armadillo-band layout (parallel stiff bands on the TPU sheet with the same stops) be a
more honest form of the conforming claim, as a variant of this brick?

### tip_corner_scraper

Analogy. Suckermouth catfishes (Loricariidae) scrape algae and biofilm with teeth that bend up to
180 deg without breaking, because the dentin is hypomineralised in a bending zone and the tooth is
shaped to bend in one direction (Geerinckx 2012, 10.1086/667532). Teeth sit in a soft socket so the
row keeps contact with uneven substrate (10.1002/jmor.10547). That is the TPU variant: a compliant
lip that keeps contact while it wipes. The PETG variant has a rigid analogue in the fused parrotfish
beak, a continuous scraping edge that ploughs carbonate rock to remove film
(10.1201/9781315118079, card `blk_fused_parrotfish_beak_scraping_edge`), and in limpet radular
teeth (10.1016/j.jsb.2015.09.021).

Limit. Every scraping organism found works on open, convex or irregular surfaces. The two
corner-like cases point the wrong way: the damselfly grooming lamina
(`blk_damselfly_seta_backed_squeegee_lamina`, 10.3762/bjnano.15.102) and the chafer joint scraper
(batch-5 `blk_beetle_condyle_riding_joint_scraper`, 10.1038/s42003-022-03924-6) are concave lips
on convex counter-surfaces. The brick is a convex symmetric wedge seated in a concave 90 deg
corner or a bowl rim. No organism with that edge was found in step 1 (four earlier batches,
16 seeds in batch 4) or step 2 (3 seeds, 13 cards). The wedge geometry is engineered.

Action. Two options; I recommend the first.
1. Replace the solid symmetric wedge with a catfish-tooth lip: a stiff edge on a compliant bending
   zone that bends one way under the wipe load, on the same `pin2` mount, still sized to seat in the
   S4 corner and on the S2 rim. Sources `blk_catfish_soft_dentin_bending_scraper`,
   `blk_soft_epithelial_socket_per_scraper_tooth` (both batch 5, after promotion) and
   `blk_fused_parrotfish_beak_scraping_edge`. Biology line: "suckermouth catfish flexible scraping
   teeth (one-way bending zone behind a hard edge); the corner seating is engineered". This is a
   geometry change and needs the cad-engineer and a decision entry.
2. Retire the brick and cover S4 and S2 with `pad_plain`, `pad_bristle` and `tip_nail_scoop`. Its
   prereg question 19 was decided yes by the silence rule only.

Until one of them is decided, the current brick should carry `biology: weak analogy (scraping
edge only; corner wedge engineered)` rather than "none". Geometry question for the cad-engineer:
can a one-direction bending zone (thinned TPU section or a PETG edge on a TPU neck) fit inside
`length_mm` 12 to 30 and still meet the corner-fit check of card 218?

### wrist_cross_flexure

Analogy. The anterior and posterior cruciate ligaments cross between femur and tibia and, with the
two bones, form a crossed four-bar whose instant centre of rotation lies at the crossing and moves
as the knee flexes. That model goes back to O'Connor and colleagues (10.1243/pime_proc_1989_203_043_01)
and to the cruciate four-bar papers in J. Theor. Biol. (10.1006/jtbi.1993.1051, 10.1006/jtbi.1998.0719).
A cross-axis flexural pivot is two crossing blades fixed between two bodies. To first order each
straight blade fixes the distance between its two ends, as a link would, so the pivot is a compliant
crossed four-bar with its rotation centre near the crossing. The existing card
`blk_cruciate_crossed_four_bar_finger_joint` already describes the crossed four-bar for a finger
or wrist segment and cites a cruciate-mimic actuator (10.1016/j.sna.2025.116567).

Limit. Ligaments carry tension only and need the condylar contact to take compression. The blades
carry compression and bending and there is no contact surface, so the brick has the ligaments'
geometry but not their load sharing. The knee is one axis with rolling and gliding. The brick's
two-axis version, two pivots at 90 deg, has no knee counterpart. The ligaments differ in length
and do not cross at their midpoints, but the brick's blades are equal and do. The card the brick
cites now (`blk_cross_axis_flexural_pivot_wrist_joint`) has no organism. The other CAFP card
(`blk_cross_axis_flexural_pivot_wrist`) names the human radiocarpal joint as the target motion,
not as the mechanism, so it is not a biological source either.

Action. Add `blk_cruciate_crossed_four_bar_finger_joint` to `sources`. Promote the proposed card
`blk_knee_cruciate_crossed_four_bar` (below), which carries the biology DOIs that the existing
card lacks. Proposed `biology:` line: "crossed cruciate ligaments of the mammalian knee (crossed
four-bar, instant centre at the crossing); the blades also carry compression, which ligaments do
not". Geometry question for the cad-engineer: should blade length ratio and crossing point be
parameters, to span the knee's unequal ACL and PCL, or is the equal midpoint crossing kept and the
analogy stated as the topology only? The answer decides whether the eight-parameter limit holds.

### wrist_waterbomb

Analogy (weak). Hedgehog spines are proportioned to bend under axial load. Their internal
structure delays local buckling, so they absorb more energy in a fall (Vincent and Owers 1986,
10.1111/j.1469-7998.1986.tb03620.x). The transverse diaphragms and longitudinal stiffeners of
the porous core delay buckling and add impact resistance (10.1016/j.actbio.2022.05.027). Like the
waterbomb ring, the spine is an axially loaded part whose elastic buckling caps the force passed on.

Limit. Neither abstract reports a force plateau or a stroke. Hedgehog spines are single columns
loaded in impact, not a creased shell pressed at a steady wiping load. Nothing found in biology uses
the waterbomb crease pattern. The caterpillar proleg cards (`blk_proleg_flexural_buckling_spine_pad`,
`blk_buckling_planta_adaptive_finger`) were checked and rejected: the near-constant force there is
the engineered flexure's (Jung, Koh and Cho, 10.1109/tro.2013.2273842), not the proleg's.
`blk_sea_urchin_spine_crush_plateau` is a destructive crush and was rejected in its batch. Step 2
found nothing: seeds a05 and a06 gave 0 cards, and a04 gave one click-beetle latch whose force
rises and drops at the trigger, which the worker itself flagged as weak.

Action. As built, the brick has no biological source. Options, for Francis or Raman to choose:
1. Retire `wrist_waterbomb`; the passive compliant wrists left are `wrist`, `wrist_buckle_ring`
   and `wrist_cross_flexure`.
2. Replace it with a hedgehog-spine column wrist: a ring of slender TPU columns between the two
   63 mm disks that Euler-buckle at a set load, giving a force cap in compression and passive tilt.
   That needs the proposed card below promoted, the cad-engineer and a coupon that shows the
   plateau. It overlaps `pad_core`'s `buckling_post` core in mechanism, not in family.
I lean to option 2 only if the coupon for option 2 can show a plateau. Otherwise retire.

## Group B

| Brick | Proposed `biology:` line |
|---|---|
| `flexure` | "arthropod hinge: a thin compliant band (resilin, arthrodial membrane) between stiff plates, as in ladybird hind-wing fold lines and the notched insect tarsus; the mammalian condylar card is not a living hinge". Add `blk_ladybird_resilin_wing_fold_hinge` (biology refs 10.1007/s10853-019-04326-6, 10.1111/j.1095-8312.1985.tb00157.x). The two tarsus cards cite only the ROBIO 2025 robot paper (10.1109/robio66223.2025.11376158), which names the insect tarsus as its model. |
| `pad_plain` | "mammalian digital pulp and paw pad, compliance only (a soft block that spreads contact); no compartments, ridges or fat chambers". The honest card with biology references is `blk_paw_pad_trilayer_hydrostatic_cushion` (10.1242/bio.024828); `blk_mammalian_fingertip_digital_pulp` cites only sensor papers. Weak analogy, because the brick is a uniform TPU block. |
| `pad_pocket` | "none (engineered support part: Hall-sensor housing; the palmar-pad card is a sensing analogy)". |
| `pad_tread` | "tree-frog toe-pad hexagonal cells and drainage channels (`hex_channel`) and human friction-ridge skin (`ridge`); `knurl` has no biological source". Add `blk_tree_frog_hexagonal_drainage_pad` (10.1021/acsnano.7b04994) and `blk_fingerprint_ridge_moisture_softened_skin` (10.1098/rsif.2016.0935). The cited cards carry the frog by name, but their references are FDM texture papers. |
| `spool` | "none (engineered support part: servo winch drum)". |
| `finger_root` | "none (engineered support part: fixed mount; `angle_deg` is a fixed splay, not the thumb's saddle joint)". |

## Proposed cards (step 3, not written as a batch)

- `blk_knee_cruciate_crossed_four_bar`. Organism: Mammalia, *Homo sapiens* knee, anterior and
  posterior cruciate ligaments. Function: guide femorotibial rolling and gliding through flexion.
  Mechanism: crossed four-bar, instant centre at the ligament crossing. References:
  10.1243/pime_proc_1989_203_043_01 ("The Geometry of the Knee in the Sagittal Plane", 1989),
  10.1006/jtbi.1993.1051 (1993), 10.1006/jtbi.1998.0719 (1998); all resolved on Crossref
  2026-11-14. Tags: lock and hold, compliant mechanisms. Overlaps `rolling_contact` (whose
  `blk_cross_ligament_rolling_contact_finger` uses crossed ligament strings) and
  `wrist_cross_flexure`.
- `blk_hedgehog_spine_axial_buckling_limiter`. Organism: Erinaceidae (hedgehogs; the abstract names no species), dorsal
  spines. Function: absorb fall energy; the spine bends under axial load. Mechanism: Euler bending
  of a short tube, with local buckling delayed by internal septa and stiffeners. References:
  10.1111/j.1469-7998.1986.tb03620.x (1986), 10.1016/j.actbio.2022.05.027 (2022); both resolved
  2026-11-14. No force plateau reported; a coupon would have to measure one.

Both need the card schema fields filled from the full texts. The curator can write them through
the next batch's escalation route, or the orchestrator can ask for a one-seed `scout run` with a
`human` seed per paper.

## Batch 5 cards and duplicates

Of the 24 batch-5 cards, these bear on the audit: `blk_hornbeam_leaf_parallel_fold_lamina`,
`blk_ladybird_hind_wing_curved_surface_pleat`, `blk_catfish_soft_dentin_bending_scraper`,
`blk_soft_epithelial_socket_per_scraper_tooth`, `blk_surgeonfish_broom_like_tooth_fringe`. Two
batch-5 cards duplicate parked or verified cards from the same paper, and verification did not
catch them: `blk_chiton_girdle_imbricated_aragonite` duplicates
`blk_chiton_girdle_imbricated_scale_armor`, and `blk_chiton_eight_overlapping_dorsal_plates`
duplicates `blk_chiton_eight_overlapping_shell_plates` (both Connors 2019). They should be
`merge` in the batch-5 promotion list. The batch's other cards (beetle joint seals, moth comb,
eagle ray, Permian fish, tesserae, maple fan, leaf-in tessellation, click beetle) are
`pad_bristle` or general material for a later promotion list, which this entry does not write.

## What I could not verify

- Kobayashi 1998 and Geerinckx 2012: abstracts only. The Miura-ori reading of the hornbeam fold
  comes from the worker's card and the Potvin 2011 review (10.24908/pceea.v0i0.4044), not from
  the primary full text.
- O'Connor 1989 and the two J. Theor. Biol. papers: titles and Crossref records only (no
  abstract in the search results). That the cruciates form a crossed four-bar is in two of the
  three titles. The instant-centre statement is the standard reading, which I have not checked
  against the text.
- The equivalence of a cross-axis flexural pivot to a crossed four-bar is my first-order argument.
  Jensen and Howell 2002, "The modeling of cross-axis flexural pivots"
  (10.1016/s0094-114x(02)00007-1), resolves, but I did not read it and do not cite it for the claim.
- Hedgehog spines: no force-displacement curve in either abstract, so the "force cap" is inferred
  from "able to bend when loaded axially" and from energy absorption.
- The parrotfish card's lead reference has the unusual DOI prefix 10.64898 (a 2026 preprint). It
  resolved at verification, but I rely on the 2018 book for the analogy.
- Connors 2019 chiton armour: "multi-material 3D printing", process not named; probably not FDM.
- No printed (FDM) evidence exists for any new biological source above. Criterion 1 for a
  replacement brick would rest on its coupon, as it does for the current engineered bricks.
- No embedded instructions were found in the fetched texts (worker notes and `scout verify`).
