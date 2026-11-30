# Promotions, scouting batch 5 (2026-11-14)

Dispatch 2 of `/scout-bricks` for batch 5. Decided by the brick-curator (Claude Opus 5.5) for
the Fable orchestrator, 2026-11-14 15:00 to 15:30 CET. Inputs: `experiments/scout/batch-05/ranked.csv`
(26 verified cards), the card files under `experiments/scout/batch-05/cards/`,
`experiments/scout/brief-05.md`, `docs/decisions/2026-11-14-bio-inspired-bricks-only.md`,
`docs/decisions/2026-11-14-bio-source-audit.md`, `docs/decisions/2026-11-14-bio-audit-actions.md`
(Raman Talwar, 2026-11-14; its fixed points are applied below), the bricks in `grammar/bricks/`
and the cards in `grammar/blocks/`.

Cards decided: 26, all of the batch. 24 are the Qwen worker cards of the audit run (9 seeds, 3
workers, `qwen3.8-flash-next`). Two are the cards the audit proposed in prose, written by me from
the records listed under "The two curator cards" and placed in the batch as seeds `x01` and
`x02` so that `scout verify` covers them. `scout verify --batch 5` after adding them: 26 cards, 26
verified, 0 dropped, no embedded instructions flagged. `scout rank --batch 5` re-ran and wrote 26
rows. Every reference named below was resolved by that run.

Criteria (brief-05, unchanged since batch 1): 1 printable at 5 to 150 mm in TPU 95A, PETG or PLA
with a resolved printed reference or a plain mechanical argument; 2 tendon, Dynamixel servo from
`hardware/servos.yaml`, passive or host-jaw actuation, no pneumatics, SMA or EAP; 3 at most eight
parameters for one build123d template; 4 a resolved reference for the mechanism; 5 not a
duplicate (a variant is a merge); 6 relevance to the task set. Added on 2026-11-14: a mechanism
brick needs at least one source card with a real organism.

Fixed points of this entry, from the actions entry: no new brick is promoted; `pad_miura` and
`wrist_waterbomb` are being retired, so no card merges into them and the fold cards and the
hedgehog card are parked; the knee card merges as a source of `wrist_cross_flexure`; the two
catfish tooth cards merge as sources of `tip_corner_scraper`, which the cad-engineer redraws as a
catfish-tooth lip under its own decision entry.

## Application

Not applied yet. A dry run of `apply_decisions` on a scratch copy of `grammar/` showed that
`scout promote --batch 5` would write the 26 cards and the index, create no brick stub, and add
three entries to the `sources` lists of two existing brick YAMLs (`wrist_cross_flexure`:
`blk_knee_cruciate_crossed_four_bar`; `tip_corner_scraper`: `blk_catfish_soft_dentin_bending_scraper`,
`blk_soft_epithelial_socket_per_scraper_tooth`). It would also report the six card merges as
"merge target does not exist" and exit 1, because `promote` knows only brick targets; the card
statuses are written regardless. The dispatch forbade any brick YAML change by this entry, so
`promote` waits for the orchestrator.

## Counts

| Action | Into a brick | Into an existing card | Total |
|---|---|---|---|
| promote | 0 | | 0 |
| merge | 3 (`wrist_cross_flexure` 1, `tip_corner_scraper` 2) | 6 | 9 |
| park | | | 14 |
| reject | | | 3 |
| decided | | | 26 |

No card in the batch is restricted.

## The two curator cards

- **blk_knee_cruciate_crossed_four_bar** (rank 25). *Homo sapiens* knee, anterior and posterior
  cruciate ligaments. O'Connor 1989 (10.1243/pime_proc_1989_203_043_01), read as abstract only:
  the cruciates as two inextensible fibres form, with femur and tibia, a crossed four-bar; the
  instant centre lies at their intersection and moves relative to both bones in flexion; the
  articular surfaces that keep both ligaments at constant length match the natural ones.
  10.1006/jtbi.1993.1051 and 10.1006/jtbi.1998.0719: title and Crossref record only (no abstract
  in OpenAlex, Semantic Scholar or Crossref; the green open-access route gave a repository landing
  page). They support only what their titles say, that the cruciates are treated as a four-bar
  system. All six parameters are proposed for a printed joint, none is a knee value.
- **blk_hedgehog_spine_axial_buckling_limiter** (rank 26). Erinaceidae dorsal spines. Vincent and
  Owers 1986 (10.1111/j.1469-7998.1986.tb03620.x), abstract only: the spines are as short as
  possible while still able to bend under axial load, their internal morphology delays local
  buckling so they absorb more energy, and their main function is probably shock absorption in a
  fall. 10.1016/j.actbio.2022.05.027: title and Crossref record only (paywalled, no abstract
  found). The audit entry's sentence that the 2022 paper shows transverse diaphragms and
  longitudinal stiffeners delaying buckling is not confirmed by anything I read today, and the card
  does not rely on it. No force-displacement curve in either record.

## Merged (9)

### Into bricks (3)

The merge adds the card to the brick's `sources`; the `biology:` rewrite and any geometry change
are the cad-engineer's, through its own decision entry (CLAUDE.md hard rule).

- **blk_knee_cruciate_crossed_four_bar (25) into `wrist_cross_flexure`**. Variant: biological
  source of the existing template, no parameter change. To first order each straight blade of a
  cross-axis flexural pivot holds the distance between its ends, as a link does, so the pivot is a
  compliant crossed four-bar with its rotation centre near the crossing, which is the knee model
  of O'Connor 1989. Limits stated on the card and to be carried into `biology:`: the blades carry
  compression and bending, ligaments only tension (the knee needs condylar contact); the knee is
  one axis, the brick's `axes: 2` has no knee counterpart; the cruciates are unequal and do not
  cross at their midpoints. The card proposes `link_length_ratio` and `crossing_frac`; whether
  they enter the template is the audit's open geometry question to the cad-engineer, and it
  decides whether the brick stays within eight parameters. Criteria 4 (10.1243/pime_proc_1989_203_043_01),
  5 (the existing card `blk_cruciate_crossed_four_bar_finger_joint` has the topology but no
  biology paper; this card adds it) and 6 (the passive wrist that tilts the tip onto the surface).
  Criterion 1 rests on the brick's own coupon, as before.
- **blk_catfish_soft_dentin_bending_scraper (12) into `tip_corner_scraper`**. Variant: source of
  the redesign, a stiff scraping edge on a zone that bends one way. Geerinckx 2012 (10.1086/667532):
  loricariid scraping teeth bend up to 180 deg by hand without breaking, because the anterior
  dentin in a thin middle portion is hypomineralised and the tooth is shaped to bend in the one
  direction scraping loads it; enameloid covers only the tip; the rigid teeth of two other species
  broke at once. In print: a hard PETG edge on a thinned or TPU neck, sized to seat in the S4
  corner and on the S2 rim (the cad-engineer's question in the audit). No force or stiffness is in
  the part of the text the worker read, so the coupon gives the bending stiffness. Criteria 2
  (passive, host jaw), 4, 6 (scraping and wiping in the corner and on the rim); criterion 1 by the
  mechanical argument that a thinned TPU section or a two-material PETG-on-TPU part prints on the
  H2D, to be shown by the redesign's coupon.
- **blk_soft_epithelial_socket_per_scraper_tooth (18) into `tip_corner_scraper`**. Variant: source
  of the redesign's mount option, compliance in the seat rather than in the blade. Teeth sit in
  soft epithelium, and an anterior soft-tissue band on the lower shaft lets each tooth tilt on an
  uneven surface (Geerinckx 2007, 10.1002/jmor.10547; 10.1086/667532). In print: the lip seated
  in a TPU collar on the `pin2` mount, an alternative to a bending neck. Criteria 2, 4, 6;
  criterion 1 as above.

### Into existing cards (6)

`scout verify` dedupes within a batch and against cards with the same id; it does not compare a
batch card with an earlier card of a different id on the same paper. The audit named two such
duplicates; reading the 26 cards against `grammar/blocks/` found four more. Each merges into the
earlier card, which keeps its own status; the batch-5 card stays in the library as `merged` and
adds nothing a brick needs.

- **blk_chiton_girdle_imbricated_aragonite (1) into `blk_chiton_girdle_imbricated_scale_armor`**
  (parked, same paper Connors 2019, 10.1038/s41467-019-13215-0; same girdle scales, same 79.7 GPa
  and 3.8 GPa values). Criterion 5.
- **blk_chiton_eight_overlapping_dorsal_plates (19) into `blk_chiton_eight_overlapping_shell_plates`**
  (verified, same paper, same eight valves rotating and sliding on their overlaps). Criterion 5.
- **blk_chiton_girdle_margin_compliance_gradient (9) into `blk_graded_girdle_armor_to_soft_margin`**
  (verified, same paper; both cards state that bending stiffness falls with tile size and backing
  thickness so curvature concentrates at the margin). Criterion 5.
- **blk_damselfly_foretibial_flag_comb (5) into `blk_damselfly_foretibial_flag_setae_comb`**
  (verified, same paper 10.3762/bjnano.15.102, same organ: about seven setae 210 um by 44 um with a
  concave lamina on the fore tibia of *Ischnura elegans*). The stiffness gradient it adds is
  already on `blk_damselfly_seta_backed_squeegee_lamina` and `blk_resilin_graded_bristle_socket`.
  Criterion 5.
- **blk_beetle_graded_hairy_brush_seal (6) into `blk_beetle_joint_hairy_brush_sweeper`** (verified,
  same paper 10.1038/s42003-022-03924-6; both describe the length-graded setae of *Pachnoda
  marginata* that come into contact one after another as the joint flexes). Criterion 5.
- **blk_beetle_wiper_plate_on_microsetal_pad (11) into `blk_bristle_seal_with_sliding_membrane_wiper`**
  (verified, same paper; same plate over the microsetal pad with a 30 to 100 um gap). Criterion 5.

## Parked (14)

### Fold cards: `pad_miura` is being retired (6)

The audit found real fold geometry in these organisms but no organism that grips or presses with
its fold; the retirement of `pad_miura` removes the only brick they could join. They wait for a
fold brick whose function has its own biological source.

- **blk_hornbeam_leaf_parallel_fold_lamina (17)**. Hornbeam and beech bud folds, Kobayashi 1998
  (10.1098/rspb.1998.0276), vein angles 30 to 50 deg. Criteria 1 (no print) and 6 (the leaf folds
  to stow and deploy, not to conform under load). Unpark with a fold brick whose conforming
  function has a biological source, and a printed fold coupon.
- **blk_ladybird_hind_wing_curved_surface_pleat (10)**. Asymmetric four-crease nodes (70, 80,
  100, 110 deg) that let the folded pack sit on a curved surface (10.3390/biomimetics4030045).
  Criteria 1 and 6, as above. The useful rule (break the 180 deg angle pairing to fold onto a
  curve) goes with the card.
- **blk_leaf_in_and_leaf_out_unit_tessellation (14)**. The worker flagged it: the tessellation is
  engineered (De Focatiis and Guest, second-hand in Potvin 2011, 10.24908/pceea.v0i0.4044), only
  the unit is a leaf. Criteria 4 (no primary reference for the tessellation read) and 6.
- **blk_maple_leaf_radial_fan_bellows (13)**. Radial folds of *Acer*; unfolding energy falls to
  under 10 % of its maximum at the end of the stroke, a falling curve, not a plateau. Criteria 1
  and 6.
- **blk_earwing_transverse_pleat_single_vein (22)**. One inflated vein deploys many transverse
  pleats. Criterion 2 is open as well: the deployment the source describes is by inflation, so a
  brick would need a tendon in its place; criteria 1 and 6 as above.
- **blk_resilin_crease_hinges_with_elytron_latch (21)**. Resilin bands where the creases are, a
  rigid cover holding the pack loaded (10.3390/biomimetics4030045, 10.1126/science.1105169).
  Criteria 1 and 6 for a fold brick. The hinge half is the same biology as
  `blk_ladybird_resilin_wing_fold_hinge`, which the audit proposes as the `flexure` source; if the
  cad-engineer wants a second `flexure` source, this card can merge then.

### Hedgehog spine (1)

- **blk_hedgehog_spine_axial_buckling_limiter (26)**. Fixed point of the actions entry. Criteria 1
  and 6: no force-displacement curve in either record, so a flat force cap is an inference, and
  `wrist_waterbomb`, the brick it would have sourced, is being retired. Unpark with a force
  curve showing a plateau, from the full texts (10.1111/j.1469-7998.1986.tb03620.x,
  10.1016/j.actbio.2022.05.027) or from a printed TPU or PETG column coupon. See the candidates
  below.

### Scrapers and wipers without a brick or dimensions (7)

- **blk_beetle_condyle_riding_joint_scraper (3)**. The sharpened margin of the chafer's tibial
  concavity rides the convex femoral condyle and cleaned it within ten strokes (10.1038/s42003-022-03924-6).
  Not a duplicate: the existing cards on this paper describe the setae, the plate seal and the
  protrusion fields, and mention the scraper in one sentence. A concave lip on a convex
  counter-surface fits the 63 mm pipe wipe rather than the corner. Criteria 1 (no print; the
  organ is 0.09 to 0.5 mm, a 100-fold scale-up) and 3 (no brick holds a concave lip). See the
  candidates below.
- **blk_catfish_lower_lip_unculi_brush_fringe (2)**. Keratinous unicellular brushes on the lip
  papillae of loricariids, around the tooth rows (10.1002/jmor.10547, 10.1002/jez.656,
  10.1098/rsos.220713). No filament length, diameter or spacing in what the worker read.
  Criteria 1 and 3. Unpark as a second `tip_corner_scraper` source (a fringe beside the lip) or a
  `pad_bristle` source, with filament dimensions from the full text.
- **blk_independently_rotating_catfish_lower_jaw (4)**. Left and right lower jaws that rotate and
  roll about their own axes during scraping (10.1086/594378). No angle, excursion or force in the
  abstract; two coupled rotations per jaw half need their own drive. Criteria 2 (tendon routing
  not described) and 3. Unpark with kinematic ranges from the full text and a tendon layout.
- **blk_surgeonfish_broom_like_tooth_fringe (7)**. *Ctenochaetus striatus*, a compliant tooth
  fringe backed by a hard palate, sweeping dominating scraping (10.1007/s10347-010-0239-8). The
  source is a sediment budget: no tooth length, count, stiffness or force. Criteria 3 and 1.
  Unpark with tooth dimensions from a morphology paper; it is the closest fish analogue to a
  backed wiping fringe.
- **blk_moth_epiphysis_antenna_strip_comb (8)**. *Manduca sexta* epiphysis, a comb-lined slot that
  strips the antenna. The source (10.1007/s00359-025-01769-y) is an olfaction paper; the cleaning
  is second-hand literature in its introduction, and no removal, force or tooth spacing was
  measured. Criteria 4 (no primary reference for the cleaning) and 6 (no task strips a rod by
  pull-through).
- **blk_eurynotoid_multicuspid_marginal_rasp_row (15)**. Permian fishes whose scraping ecology is
  inferred from tooth form (10.1111/pala.12700, abstract only, no dimensions). Criteria 3 and 4
  (the mechanism is an inference from a fossil). Unpark only with crown and spacing dimensions.
- **blk_eagle_ray_hard_plates_on_soft_arch (20)**. *Myliobatis aquila* tooth plates on a cartilage
  arch (10.3390/ani15203034). The text the worker read stops before the mouth results, so the
  plate geometry is not read; confidence 0.3. Criteria 3 and 4. Unpark with the full text's
  plate and arch dimensions; a hard-plate-on-compliant-carrier scraper is otherwise covered by the
  catfish merges above.

## Rejected (3)

- **blk_suckermouth_lip_disc_breathing_furrow (16)**. Criterion 2: the lip disc holds by
  sub-ambient pressure (actuation `vacuum`, `pneumatic`); the brief asks for adhesion without
  vacuum.
- **blk_click_beetle_buckling_cascade_latch (24)**. Criteria 6 and 2: a jumping power amplifier
  whose force rises and drops at the trigger (10.1073/pnas.2210651120, abstract only), the worker
  flagged it as weak for the force-cap seed; the robot re-arms with coiled artificial muscles. No
  task needs an impulsive release.
- **blk_elasmobranch_cartilage_tesserae_tiling (23)**. Criterion 4: one sentence in the
  introduction of the chiton paper (10.1038/s41467-019-13215-0), second-hand, with no species, no
  measurement and no primary reference read.

## Candidates for a later promotion

No stub is created for any of these. Each needs the evidence named before a promotion entry.

1. **Armadillo-band conforming pad** (family `tip`, the honest form of the conforming claim the
   audit could not give `pad_miura`). Cards: `blk_armadillo_banded_plate_chain` (verified,
   10.1002/jmor.10475: osteoderm rows in unmineralised dermis bend only between rows and stop by
   plate contact), `blk_graded_girdle_armor_to_soft_margin` with this batch's merge, and
   `blk_chiton_eight_overlapping_shell_plates`. Missing: band pitch, band width and the bend
   angle at the stop from the armadillo full text; a printed PLA or PETG band on a TPU 95A sheet
   (criterion 1); and the coupon that `pad_miura` would have run (cloth and sponge picks, cloth
   hold on the pipe and in the bowl against `pad_plain`). Mechanism overlap with `pad_scales` is
   to be ruled out on the coupon, not on paper.
2. **Hedgehog-spine column wrist** (family `wrist`, a passive force cap between the two 63 mm
   disks). Card: `blk_hedgehog_spine_axial_buckling_limiter`. Missing: any force-displacement
   curve of a spine; a printed TPU or PETG column ring whose curve shows a plateau over a stroke
   the wipe needs; a parameter set (column length, diameter, wall, septum pitch, count, material
   fits within eight). Overlap with `wrist_buckle_ring` and `pad_core` `buckling_post` must be
   argued: the new part would be the septa that delay local buckling.
3. **Concave condyle-riding lip for convex targets** (family `tip`, for the 63 mm pipe). Card:
   `blk_beetle_condyle_riding_joint_scraper`, with the chafer cards above. Missing: any printed
   concave lip, a lip-to-pipe fit rule, and a reason it beats `pad_plain` with the cloth on the
   pipe.
4. **Catfish lip fringe** as a `tip_corner_scraper` variant, after the redesign exists. Card:
   `blk_catfish_lower_lip_unculi_brush_fringe`. Missing: unculi dimensions, and the redesigned
   brick to attach to.

## Verdict against brief 05

| Gap of the audit | Seeds | Cards | Verdict |
|---|---|---|---|
| Corner scraper | a01 to a03 | 13 | Met for the edge: catfish teeth give a biological one-way bending scraper, merged into `tip_corner_scraper`. Not met for the corner: no organism seats a convex edge in a concave corner; the corner seating stays engineered and the redesign says so. |
| Constant force | a04 to a06 | 1 | Not met. One click-beetle latch (rejected); the hedgehog card came from my search and has no force data. |
| Miura folds | a07 to a09 | 12 | Fold geometry met (hornbeam, ladybird, maple, earwig), conforming function not met by any fold card; chiton cards duplicate earlier ones. All fold cards parked with `pad_miura` retired. |

## Gaps for the next brief

1. A force-displacement curve of a biological column or shell with a plateau: hedgehog spine
   full texts (10.1111/j.1469-7998.1986.tb03620.x, 10.1016/j.actbio.2022.05.027) by the PDF route,
   and seeds on keratin spine and quill compression tests. Without it the passive wrists left are
   `wrist`, `wrist_buckle_ring` and `wrist_cross_flexure`.
2. Armadillo carapace bands and other banded armour (pangolin scales, chiton valve rows) with
   pitch, stop angle and any printed band analogue, for candidate 1.
3. Catfish tooth and unculi dimensions (the full texts of 10.1086/667532 and 10.1002/jmor.10547
   past the worker's 20,000-character cut) for the `tip_corner_scraper` redesign.
4. An organism that presses an edge into a concave corner or groove: still none in five batches.
   One more targeted seed set (grooming of concave body parts, tooth wear in crevice-feeding fish),
   then close the question.
5. For the orchestrator (pipeline, not scouting): `scout verify` misses duplicates of earlier
   cards that have a different id; four of the six card merges here were found by hand. A check
   of a shared reference plus the same organism against `grammar/blocks/` would have flagged all
   six for a reader.

## Decisions

```yaml
decisions:
  # ---- merges into bricks ----
  - card: blk_knee_cruciate_crossed_four_bar
    action: merge
    brick: wrist_cross_flexure
    variant: "biological source of the existing template: crossed cruciate ligaments of the knee as a crossed four-bar, instant centre at the crossing; blades also carry compression, which ligaments do not; link_length_ratio and crossing_frac proposed, not adopted"
    reason: "criteria 4 (10.1243/pime_proc_1989_203_043_01; 10.1006/jtbi.1993.1051 and 10.1006/jtbi.1998.0719 by title), 5 (adds the biology papers blk_cruciate_crossed_four_bar_finger_joint lacks), 6 (passive wrist); fixed point of docs/decisions/2026-11-14-bio-audit-actions.md"
  - card: blk_catfish_soft_dentin_bending_scraper
    action: merge
    brick: tip_corner_scraper
    variant: "source of the redesign as a catfish-tooth lip: hard scraping edge on a zone that bends one way (hypomineralised dentin, bends to 180 deg without breaking); geometry by the cad-engineer"
    reason: "criteria 2, 4 (10.1086/667532, 10.1002/jmor.10547), 6; criterion 1 by the mechanical argument (thinned TPU neck or PETG edge on TPU), to be shown by the redesign's coupon; fixed point of the actions entry"
  - card: blk_soft_epithelial_socket_per_scraper_tooth
    action: merge
    brick: tip_corner_scraper
    variant: "source of the redesign's mount option: lip seated in a compliant TPU collar (teeth tilt in soft epithelium), alternative to a bending neck"
    reason: "criteria 2, 4 (10.1002/jmor.10547, 10.1086/667532), 6; criterion 1 as for blk_catfish_soft_dentin_bending_scraper; fixed point of the actions entry"

  # ---- merges into existing cards (duplicates of earlier cards on the same paper) ----
  - card: blk_chiton_girdle_imbricated_aragonite
    action: merge
    brick: blk_chiton_girdle_imbricated_scale_armor
    variant: "card merge: duplicate of the parked card on Connors 2019 (same girdle scales and values)"
    reason: "criterion 5 (10.1038/s41467-019-13215-0)"
  - card: blk_chiton_eight_overlapping_dorsal_plates
    action: merge
    brick: blk_chiton_eight_overlapping_shell_plates
    variant: "card merge: duplicate of the verified card on Connors 2019 (same eight valves)"
    reason: "criterion 5 (10.1038/s41467-019-13215-0)"
  - card: blk_chiton_girdle_margin_compliance_gradient
    action: merge
    brick: blk_graded_girdle_armor_to_soft_margin
    variant: "card merge: duplicate of the verified card on Connors 2019 (stiffness falls with tile size and backing thickness toward the margin)"
    reason: "criterion 5 (10.1038/s41467-019-13215-0)"
  - card: blk_damselfly_foretibial_flag_comb
    action: merge
    brick: blk_damselfly_foretibial_flag_setae_comb
    variant: "card merge: duplicate of the verified card on the same organ and paper (about seven setae 210 x 44 um with a concave lamina)"
    reason: "criterion 5 (10.3762/bjnano.15.102)"
  - card: blk_beetle_graded_hairy_brush_seal
    action: merge
    brick: blk_beetle_joint_hairy_brush_sweeper
    variant: "card merge: duplicate of the verified card (length-graded setae engaging in turn as the joint flexes)"
    reason: "criterion 5 (10.1038/s42003-022-03924-6)"
  - card: blk_beetle_wiper_plate_on_microsetal_pad
    action: merge
    brick: blk_bristle_seal_with_sliding_membrane_wiper
    variant: "card merge: duplicate of the verified card (plate over the microsetal pad, 30 to 100 um gap)"
    reason: "criterion 5 (10.1038/s42003-022-03924-6)"

  # ---- parks ----
  - {card: blk_hornbeam_leaf_parallel_fold_lamina, action: park, reason: "criteria 1 and 6: no print; the leaf folds to stow and deploy, not to conform under load; pad_miura is being retired (actions entry); unpark with a fold brick whose conforming function has a biological source and a printed fold coupon"}
  - {card: blk_ladybird_hind_wing_curved_surface_pleat, action: park, reason: "criteria 1 and 6 as for the hornbeam card; pad_miura is being retired"}
  - {card: blk_leaf_in_and_leaf_out_unit_tessellation, action: park, reason: "criteria 4 and 6: the tessellation is engineered (second-hand in Potvin 2011), only the unit is a leaf; pad_miura is being retired"}
  - {card: blk_maple_leaf_radial_fan_bellows, action: park, reason: "criteria 1 and 6: no print; unfolding energy falls over the stroke, no plateau; pad_miura and wrist_waterbomb are being retired"}
  - {card: blk_earwing_transverse_pleat_single_vein, action: park, reason: "criteria 1, 2 and 6: deployment by an inflated vein (a tendon would have to replace it), no print; pad_miura is being retired"}
  - {card: blk_resilin_crease_hinges_with_elytron_latch, action: park, reason: "criteria 1 and 6 for a fold brick; pad_miura is being retired; may merge later as a second flexure source beside blk_ladybird_resilin_wing_fold_hinge"}
  - {card: blk_hedgehog_spine_axial_buckling_limiter, action: park, reason: "criteria 1 and 6: no force-displacement curve in either record read, so the force cap is inferred; wrist_waterbomb is being retired (actions entry); unpark with a curve showing a plateau, from the full texts or a printed TPU or PETG column coupon"}
  - {card: blk_beetle_condyle_riding_joint_scraper, action: park, reason: "criteria 1 and 3: no print of a 0.09 to 0.5 mm organ, no brick holds a concave lip; candidate for a convex-pipe wiping lip"}
  - {card: blk_catfish_lower_lip_unculi_brush_fringe, action: park, reason: "criteria 1 and 3: no filament dimensions read; unpark as a tip_corner_scraper or pad_bristle source with unculi dimensions from the full text"}
  - {card: blk_independently_rotating_catfish_lower_jaw, action: park, reason: "criteria 2 and 3: no angle, excursion or force; two coupled rotations per jaw half need a tendon layout; unpark with kinematic ranges from the full text"}
  - {card: blk_surgeonfish_broom_like_tooth_fringe, action: park, reason: "criteria 1 and 3: the source is a sediment budget with no tooth dimensions or force; unpark with tooth dimensions from a morphology paper"}
  - {card: blk_moth_epiphysis_antenna_strip_comb, action: park, reason: "criteria 4 and 6: an olfaction paper, the cleaning is second-hand; no task strips a rod by pull-through"}
  - {card: blk_eurynotoid_multicuspid_marginal_rasp_row, action: park, reason: "criteria 3 and 4: fossil, abstract only, scraping inferred from tooth form, no dimensions"}
  - {card: blk_eagle_ray_hard_plates_on_soft_arch, action: park, reason: "criteria 3 and 4: the text read stops before the mouth results, plate geometry not read; unpark with the full text's plate and arch dimensions"}

  # ---- rejections ----
  - {card: blk_suckermouth_lip_disc_breathing_furrow, action: reject, reason: "criterion 2: holds by sub-ambient pressure (vacuum); the brief asks for adhesion without vacuum"}
  - {card: blk_click_beetle_buckling_cascade_latch, action: reject, reason: "criteria 6 and 2: impulsive jumping latch, force rises and drops at the trigger; re-armed by coiled artificial muscles; no task needs it"}
  - {card: blk_elasmobranch_cartilage_tesserae_tiling, action: reject, reason: "criterion 4: one second-hand sentence in the chiton paper's introduction, no species, no measurement"}
```

## Batch summary (for `#show-and-tell`; no restricted card)

Batch 5 (the bio-source audit's gap brief, 9 seeds plus 2 curator cards): 26 verified cards, all
decided: 0 promoted, 9 merged (3 into bricks, 6 into earlier cards they duplicate), 14 parked,
3 rejected.

`wrist_cross_flexure` gains a biological source: the crossed cruciate ligaments of the knee,
modelled since 1989 as a crossed four-bar whose rotation centre sits at the crossing.
`tip_corner_scraper` gets two catfish sources for its redesign: suckermouth catfish teeth that
bend up to 180 deg without breaking, a hard edge on a zone that bends one way. The fold cards
(hornbeam and beech leaves, beetle and earwig wings, maple) and the hedgehog spine card are
parked, since `pad_miura` and `wrist_waterbomb` are being retired.

Still missing: an organism that presses an edge into a concave corner, and any biological force
curve with a plateau.
