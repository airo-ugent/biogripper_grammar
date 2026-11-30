# Promotions, scouting batch 1 (2026-10-14)

Dispatch 2 of `/scout-bricks` for batch 1. Decided by the brick-curator (Claude Opus 5.5) for
the Fable orchestrator. Inputs: `experiments/scout/batch-01/ranked.csv` (700 verified cards),
`experiments/scout/batch-01/summary.md`, the 27 bricks in `grammar/bricks/`, the ten batch-0
cards in `grammar/blocks/`, `hardware/servos.yaml`, `docs/decisions/2026-10-14-servo-choice.md`
and the task set in `assets/tasks/README.md` (`tasks.yaml` arrives with plan Task 19).

Cards read in full: the top 30 of `ranked.csv` and 13 lower-ranked cards chosen as the better
representatives of a cluster or of a class the top 30 misses (servo integration, wrists,
scraping, bristles, reach, media holding). 43 cards are decided; the other 657 stay `verified`
and can be decided in a later pass.

Criteria (`.claude/agents/brick-curator.md`): 1 printable at 5 to 150 mm in TPU 95A, PETG or
PLA with a resolved printed reference or a plain mechanical argument; 2 tendon, Dynamixel servo,
passive or host-jaw actuation; 3 at most eight parameters for one build123d template; 4 a
resolved reference for the mechanism; 5 not a duplicate (a variant is a merge); 6 relevance to
the task set. All references named below were resolved by `scout verify`.

Task set used for criterion 6 (12 pairs): surfaces (flat tile, concave bowl, convex 63 mm pipe,
inside corner) wiped with a folded microfibre cloth held by the gripper; instruments (50 mL
tube, 90 mm petri dish, 250 mL bottle, spatula) carried through a fixed brush station; media
(flat cloth, crumpled cloth, sponge, dish brush) picked and placed.

## Notes for the orchestrator before `scout promote`

1. Parameter ranges are written as `{min, max, default}` (or `{enum, default}`), not as
   `[min, max]` lists: `BrickSpec.params` validates each entry as a `ParamSpec`, a list fails
   that validation, and `apply_decisions` then reverts the promotion to `verified`.
2. Five cards are merged into bricks that this file creates (four into `tip_nail_scoop`, one
   into `pad_microspine`). `apply_decisions` cannot add them in one run: the stub it writes has
   a block-style `sources:` list that `_add_source` does not parse, and for a card that sorts
   before its promoter the target does not exist yet. The card statuses come out right
   (`merged`), but `scout promote` will report these five as problems. Add them by hand to the
   stubs' `sources`:
   - `tip_nail_scoop`: `blk_human_fingertip_scoop_under_wedge`,
     `blk_one_way_compliant_fingertip_edge`, `blk_primate_fingernail_leading_edge`,
     `blk_primate_fingernail_scooping_edge`
   - `pad_microspine`: `blk_squirrel_claw_asperity_hook_lock`
   Code follow-up for the Task 16 owner: write the stub's `sources` in flow style and process
   promotions before merges.
3. Merges record the variant or parameter in `variant`; `apply_decisions` only adds the card
   to the target's `sources`. The parameter changes are template changes and go through the
   cad-engineer with their own decision entry (CLAUDE.md hard rule).
4. New wrist-family bricks (`wrist_cross_flexure`, `wrist_waterbomb`) need a code change before
   the sampler uses them: `biogripper/grammar/rules.py` hard-codes
   `WRISTS = ("wrist", "dxl_wrist")` and `schema.py` describes the wrist slot as one of those
   two. Segment and tip bricks join from the registry without code changes.

Orchestrator addendum (2026-10-14, after `scout promote`): the five source ids of note 2 were
added to the two stubs by hand.

## Promoted (5 new bricks)

### blk_nail_backed_slanted_peeling_lip (rank 3): promote as `tip_nail_scoop`

Family `tip`. A stiff thin nail edge projecting past a TPU pad, so the fingertip slides under a
cloth or sponge lying on the table and lifts it, instead of pushing it away; the same edge
leads into an inside corner. The card is the lab's own printed fingertip (Proesmans and
wyffels 2023, arXiv 2306.05902): a slanted-tip backing printed in PETG and in TPU 98A on a
Prusa MK3, used on a Robotiq 2F-85 to get under laid-down cloth (arXiv 2212.05108).

Parameters (8): `length_mm` 12 to 30 (pad length, default 18); `nail_width_mm` 6 to 25
(default 16); `protrusion_mm` 0.5 to 6 (nail past the pad, default 2); `edge_mm` 0.8 to 2.0
(nail thickness 1 mm behind the edge, default 0.8); `wedge_deg` 10 to 45 (included angle,
default 25); `pad_mm` 1.5 to 4.5 (TPU pad depth behind the edge, default 3); `yield_deg` 0 to
30 (one-way hinge travel of the nail when dragged along a surface, 0 = rigid, default 0);
`material` petg or pla (nail; the pad is TPU 95A). Port `mech_in: pin2`.

Printability contract: two-material print on the H2D, nail PETG or PLA, pad TPU 95A; the wedge
lies flat on the bed so the edge is built from perimeters, not stair-stepped layers; minimum
feature 0.8 mm (two 0.4 mm lines); the one-way hinge is a TPU 95A flexure against a hard stop
in the nail body. Fallback if the bond fails: a press-fit replaceable nail tab, the route of
Zhou 2024 (PLA tab). Coupon test before the archive: pick a flat microfibre cloth and the
sponge off the tile from the table plane.

Criteria: 1 (PETG and TPU 98A FDM of the slanted tip; PLA nail tab in Zhou 2024; PLA
Hockens-A fingers on a Bambu P1S), 2 (host jaw or any finger closure, passive), 3 (8), 4
(2306.05902, 2408.00610, 2505.09771, 2510.13535, 2504.20506), 5 (no existing brick has a rigid
leading edge; `pad_plain`, `pad_scales`, `pad_pocket`, `pad_bristle` are friction or conform
surfaces), 6 (flat and crumpled cloth and sponge pick from a table, inside corner).

Cited cards: this card and the four merged below (ranks 1, 2, 4 and 80).

### blk_constant_force_tapered_waterbomb_panel (rank 9): promote as `wrist_waterbomb`

Family `wrist`. A ring of tapered waterbomb panels between two disks that, once folded into its
post-buckled mode, presses with a nearly constant force over strain 0.1 to 0.6 (15 N and 20 N
plateaus within 5 %, Ni 2025, arXiv 2503.01481). Mounted between the flange and the gripper it
holds the wiping cloth against the bowl, the pipe or the corner at a set normal force without
force control. No organism; the card is a compliant-mechanism card from the origami class.

Parameters (8): `panels` 3 to 6 (default 4); `height_mm` 30 to 45 (default 32.5);
`base_mm` 37.5 to 50 (panel lower base, default 40); `taper_deg` 0 to 16 (default 4);
`protrusion_mm` 2.0 to 4.5 (below 2 mm the plateau collapses, default 3); `crease_mm` 0.4 to
1.1 (default 0.54); `facet_mm` 1.2 to 2.0 (default 1.5); `material` tpu95a. Ports
`mech_in: m3insert`, `mech_out: m3insert`.

Printability contract: panels in TPU 95A, end disks in PLA or PETG; module axis vertical;
minimum feature 0.8 mm except the creases, which the source printed at 0.43 to 1.08 mm in
TPU 95A HF on a Bambu X1 (the slice step must keep one line there); disk diameter 62 to 65 mm,
inside the `iso50` footprint. Coupon: force against compression on the H2D print must show the
plateau before the brick enters the archive.

Criteria: 1 (TPU 95A HF panels and PLA disks on a Bambu X1), 2 (passive), 3 (8), 4
(2503.01481; 2511.00516 for the finger built from it), 5 (no brick limits force; `flexure`
and `return_strip` store energy, `tip_bistable` latches in two states), 6 (constant normal force
on the four surface tasks).

### blk_cross_axis_flexural_pivot_wrist_joint (rank 37): promote as `wrist_cross_flexure`

Family `wrist`. Two crossed blades printed as one part with their frame give a bearing-free
hinge; two pivots at right angles give a passive two-axis wrist (plus or minus 45 deg in the
source) that lets the pad or the cloth tilt to stay flat on a curved or cornered surface. The
library's wrists are the tendon `wrist` and the servo `dxl_wrist`; neither is a
passive compliant wrist.

Parameters (8): `axes` 1 or 2 (default 2); `blade_len_mm` 10 to 40 (default 20); `blade_t_mm`
0.8 to 2.5 (default 1.2); `blade_w_mm` 4 to 15 (default 8); `taper` 0.4 to 1.0 (blade thickness
at the crossing over the root, 1 = plain, default 1.0); `outer_d_mm` 30 to 80 (default 50);
`range_deg` 10 to 45 (hard stop, default 30); `material` petg, pla or tpu95a (default petg).
Ports `mech_in: m3insert`, `mech_out: m3insert`.

Printability contract: each pivot printed with its rotation axis vertical, so the blades are
built from perimeters and bend along the extrusion lines; a two-axis wrist is two pivots bolted
with M3; blade thickness an integer multiple of the 0.4 mm line; minimum feature 0.8 mm. The
source printed PEKK; stiffness in PETG must be fitted on a coupon (the source found print
orientation and voids dominate the FE prediction).

Criteria: 1 (FFF printed pivots, Domerg 2024; PETG blades print in the same orientation), 2
(passive), 3 (8), 4 (doi:10.3390/aerospace11040294, 10.1115/detc2024-146407), 5 (new kind of
wrist), 6 (keeps the cloth face normal on bowl, pipe and corner).

### blk_hinged_microspine_array_in_soft_pad (rank 38): promote as `pad_microspine`

Family `tip`. A TPU 95A pad carrying rows of individually hinged carriers, each holding a hard
hook; only the hooks that meet a feature load up. The source (Ervin 2025, arXiv 2502.12347)
printed the carriers in TPU 95A and inserted rigid spines at a print pause. For us the hooks
face the grip side and hold the cloth or the sponge against the shear of a wipe, which pure
friction pads lose. Engagement on microfibre and sponge is my argument, not a source result;
the coupon must show it.

Parameters (8): `length_mm` 15 to 40 (default 25); `rows` 1 to 3 (default 2);
`spines_per_row` 3 to 8 (default 5); `pitch_mm` 4 to 10 (default 5); `rake_deg` 30 to 60
(default 45); `protrusion_mm` 1.5 to 6 (default 3); `hinge_mm` 0.8 to 2.5 (default 1.2);
`hook` printed_petg or steel_insert (default printed_petg). Port `mech_in: pin2`.

Printability contract: carriers and pad TPU 95A; hooks PETG as the second material on the H2D,
or steel pins inserted at a print pause (the source's recipe; a pause needs the print log
entry); spines up; minimum feature 0.8 mm. Hooks stay on the grip face and never touch the
tile or the stainless bowl.

Criteria: 1 (TPU 95A FDM carriers), 2 (passive, host jaw or finger closure), 3 (8), 4
(2502.12347), 5 (`pad_scales` is anisotropic friction, `pad_bristle` is a brush; neither
interlocks), 6 (holding media under contact disturbance). Cited cards: this card and
`blk_squirrel_claw_asperity_hook_lock` (merged below).

### blk_rolling_contact_flexure_knee_hinge (rank 16): promote as `rolling_contact`

Family `segment`. Two cams held in rolling contact by crossed flexure bands (the CORE joint):
no pin, no backlash, a self-return to the rest angle, and a flexion stop set by cam offset and
diameter ratio. A printed sweep exists (Kowalik 2025: PETG cams, PA12+GF15 bands, 1.0 to
1.5 mm bands survived about 300 cycles).

Parameters (8): `pitch_mm` 10 to 30 (default 16); `cam_d_mm` 8 to 30 (default 16);
`cam_ratio` 0.75 to 1.0 (default 1.0); `cam_offset_mm` 0 to 6 (default 0); `band_t_mm` 0.8 to
2.0 (default 1.2); `band_w_mm` 6 to 15 (default 10); `width_mm` 8 to 25 (default 18);
`band_material` tpu95a or petg (default tpu95a). Ports `mech_in: pin2`, `mech_out: pin2`,
`tendon: passthrough`.

Printability contract: cams PETG or PLA, bands TPU 95A or PETG printed flat with toolpaths
along the band; minimum feature 0.8 mm; a cam gap left between the cams (the source lost
rotation without it). The source's bands are glass-filled nylon, outside our set, so the band
thickness sweep must be redone in TPU 95A and PETG on coupons, with a cycle count.

Criteria: 1 (multi-material FDM print of the joint), 2 (tendon or passive), 3 (8), 4
(doi:10.14313/jamris-2025-028, 10.3390/machines13110997), 5 (no rolling-contact segment;
`vertebra` is pinned, `flexure` is a single blade), 6 (finger joint for wrap and conform; no
task needs it specifically, see the implementation order).

## Merged (24 cards)

Into bricks created above (add to `sources` by hand, see note 2):

- **blk_primate_fingernail_leading_edge (rank 1) into `tip_nail_scoop`.** Same mechanism as
  rank 3 (GET gripper, nail printed into an Onyx finger backing). Adds the rule that the nail
  blends into the pad with no step (`edge_to_pad_step` 0), recorded in the template notes.
  Criteria 4, 5.
- **blk_human_fingertip_scoop_under_wedge (rank 2) into `tip_nail_scoop`.** Adds the lip
  thickness evidence (a PLA hand on a Bambu P1S scoops a 0.5 mm sheet at over 88 %); sets
  `edge_mm` and `wedge_deg`. The Hoeckens/Kempe linkage that triggers the scoop on table
  contact is not part of the brick; it would need its own card with the lost table values.
  Criteria 1, 4, 5.
- **blk_primate_fingernail_scooping_edge (rank 4) into `tip_nail_scoop`.** Replaceable PLA nail
  tab (Zhou 2024): the fallback build route in the contract. Criteria 1, 4, 5.
- **blk_one_way_compliant_fingertip_edge (rank 80) into `tip_nail_scoop`.** The one-way
  compliant tip of the Donaire 2020 cloth gripper, which absorbs placement error against the
  table: parameter `yield_deg` 0 to 30. Criteria 4, 5, 6.
- **blk_squirrel_claw_asperity_hook_lock (rank 28) into `pad_microspine`.** Load-proportional
  hook engagement; supports `rake_deg` and the `steel_insert` hook option (the source's hooks
  were metal, on a PLA/PETG arm). Criteria 4, 5.

Into existing bricks:

- **blk_muscle_tendon_series_elastic_joint (rank 8) into `dxl_joint`.** Variant: a printed TPU
  spiral torsion spring between horn and link (series elastic joint; Hidalgo Pisco 2026, TPU on
  an Ender 3, MX-28). Parameter `series_spring` none or spiral, with spire count 6 to 10 and coil
  thickness 2 to 4 mm scaled down from the 70 mm source spring to the XL330 horn. Gives the
  joint contact compliance and a torque reading during wiping. Criteria 1, 2, 4, 5, 6.
- **blk_joint_level_direct_drive_servo_finger (rank 160) into `dxl_joint`.** Source card for the
  direct-drive joint (ROBEL D'Claw, ORCA, VulcanV3): one servo per hinge on one bus. No new
  parameter; no FDM evidence named, so the brick's print evidence stays its own servo collar
  argument. Criteria 2, 4, 5.
- **blk_human_metacarpophalangeal_knuckle_joint (rank 20) into `dxl_joint`.** Parameter `axis`
  flex or abduct, so two `dxl_joint` in series make a two-axis knuckle with the abduction servo
  in the link frame (LEAP Hand). Criteria 2, 4, 5.
- **blk_coaxial_direct_driven_thumb_cmc (rank 469) into `dxl_wrist`.** Rule: servo output axis
  coaxial with the joint, horn bolted to the printed link, no compliance in the regulated path;
  parameter `load_shoulder` none or printed (a printed shoulder takes the pad load off the horn
  bearing). Criteria 2, 4, 5.
- **blk_graded_restoring_stiffness_along_the (rank 11) into `return_strip`.** Parameter
  `grade_ratio` 0.5 to 1.0 (distal over proximal strip thickness), so one tendon closes the
  proximal joint first (Aero Hand Open, PLA on a Bambu X1C). Criteria 1, 4, 5, 6.
- **blk_spider_monkey_prehensile_tail_chain (rank 13) into `route`.** Variant: tendons that
  terminate at different segments (proximal, middle, tip), parameter `terminate_at` as a
  segment index per tendon; a 29-vertebra Tough PLA tail (Doerfler 2023) wraps 49 to 70 mm
  objects with five wires. Criteria 1, 2, 4, 5, 6 (bottle and tube).
- **blk_split_tendon_chiasma_with_shared_sheath (rank 24) into `route`.** Parameter
  `coupling_ratio` (guide radius ratio between adjacent joints) for one tendon closing three
  joints at a fixed ratio (UTRF, H-PAC, Aero). Criteria 2, 4, 5.
- **blk_interphalangeal_rolling_and_gliding (rank 26) into `vertebra`.** New value `condyle` for
  the `joint` enum: a captive round tenon in a concave socket with 0.2 to 0.8 mm print
  clearance and no pin (Agarwal 2024, PLA FDM). Criteria 1, 4, 5.
- **blk_mammalian_digit_condylar_hinge_joint (rank 17) into `flexure`.** First source card for
  the sourceless `flexure`: blocky segments joined by reduced-thickness hinges in printed
  fingers. No new parameter. The ligament self-stiffening claim is the scout's anatomy, not the
  sources', and is not used. Criteria 1, 4, 5.
- **blk_thumb_saddle_cmc_opposition_joint (rank 29) into `finger_root`.** Parameter `yaw_deg`
  -90 to 90: a fixed rotation of the ray about its own axis so a root presents its pad in
  opposition, as a separately printed thumb ray bolted to the palm with four screws (Bauer
  2021, TPU 75A/95A and PETG). Criteria 1, 4, 5, 6 (tube and bottle pinch).
- **blk_thumb_index_snap_pinch_for_limp_sheets (rank 19) into `tip_bistable`.** Variant
  `form` leaf or ribbon: two prestressed snap ribbons whose span must exceed the cloth's
  buckling length (span 40 to 86 mm, prestress 20 to 40 mm, Xiong 2023). The ribbons were
  laser-cut PETG; a printed PETG ribbon is unproven and is the coupon question. Holding force
  was 0.5 to 1.3 N, so this is a light-cloth picker. Criteria 4, 5, 6.
- **blk_tapered_rooted_hair_bristle_array (rank 25) into `pad_bristle`.** Variant
  `bristle_route` extrude_pull: tapered free bristles by extrude-then-pull G-code (Johnston and
  Sharma 2021, PLA, aspect ratio over 100). Needs a G-code post-processor in the slice step,
  not only an STL. Criteria 1, 4, 5, 6.
- **blk_long_span_bridged_brush_tuft (rank 7) into `pad_bristle`.** Variant `bristle_route`
  bridged: bristles bridged between two supports, one broken away (55 mm PLA brush,
  0.5 to 0.8 mm pitch). Both routes are PLA only, so `material` gains pla; TPU bristles stay
  unproven. Criteria 1, 4, 5, 6.
- **blk_cat_tongue_cavo_papillae_comb (rank 66) into `pad_bristle`.** Variant: stiff rear-raked
  spines (2.1 to 2.5 mm, PETG) in a soft TPU backing, parameter `rake_deg`; the TIGR grooming
  brush is a printed version (process unstated). Criteria 4, 5, 6.
- **blk_heel_pad_compartmented_lattice (rank 12) into `pad_plain`.** Variant `core` solid or
  lattice, with `cell_mm` 1.5 to 4 and a through-thickness gradient; four FDM TPU lattice
  studies. A graded pad presses a cloth evenly into the bowl and onto the pipe. The heel-pad
  anatomy is the scout's framing; the brick cites the lattice mechanics. Criteria 1, 4, 5, 6.
- **blk_mammalian_fingertip_digital_pulp (rank 15) into `pad_plain`.** Same lattice-core
  variant: 30 % honeycomb TPU around a rigid core with a 1 mm PETG dorsal plate, printed in one
  multi-material run (Wolterink 2021). The printed strain gauge is left to the G1 sensing
  decision. Criteria 1, 4, 5.
- **blk_human_palmar_pad_with_foam_core (rank 6) into `pad_pocket`.** Variant: a sealed TPU
  skin over a captured compliant insert with a rest gap of 0.2 to 1.0 mm (Zhao 2023, TPU on an
  UltiMaker). Criteria 1, 4, 5.
- **blk_tapered_backbone_curling_to_log_spiral (rank 89) into `log_spiral`.** Parameter
  `instrument_bore_mm` 0 to 6: a free bore through all discs for a camera or a small tool
  (Hansen 2026, TPU FDM backbone, Dynamixel XH430 spools). Serves reach into narrow spaces.
  Criteria 1, 2, 4, 5, 6.
- **blk_spring_return_single_tendon_wrist (rank 191) into `wrist`.** Variant `return`
  antagonist or spring: one cable plus a printed return spring per axis, halving the wrist
  tendons. Criteria 2, 4, 5.

## Parked (10 cards)

- **blk_origami_variable_friction_finger (rank 5).** A tendon-folded skin that switches the
  contact between a low-friction PETG facet and a high-friction face. The high-friction face
  was cast Ecoflex; in an all-FDM brick it would be TPU 95A, whose friction contrast against
  PETG is unmeasured. Promote when a coupon shows TPU 95A against PETG at a friction ratio of
  at least 3 on the microfibre cloth. Criterion 1 open.
- **blk_constrictor_loop_against_high_friction (rank 10).** Wrap loop tensioned by a spool
  against a padded palm (PETG body, PET strip). The loop is not a finger and the grammar has no
  slot for a palm-mounted strap. Promote with a printed TPU strap reference and a decision on
  the strap slot (hub variant). Criteria 1 and 3 open.
- **blk_spiral_spring_monolithic_compliant (rank 18).** Abstract only: no geometry, no
  material grade, actuation named only as a linear actuator. Promote when the full text gives
  the spiral parameters. Criteria 1 and 3 open.
- **blk_saddle_thumb_with_cable_crossed (rank 22).** Two cables crossing a moving abduction axis
  over a pulley cluster on steel bearings; an all-printed cluster is untested and the angles
  were lost in extraction. Promote with a printed pulley-cluster thumb and its numbers;
  `finger_root.yaw_deg` covers the static opposition meanwhile. Criteria 1 and 3 open.
- **blk_seahorse_square_ring_spiral_tail_chain (rank 23).** Parked for a later promotion pass.
- **blk_single_servo_linkage_coupled_finger (rank 484).** One servo driving coupled phalanges
  through bars. Three of five references are supplementary-video records known only by title;
  no printed build is named. Promote with a printed linkage finger that names its servo (rank
  41, blk_single_dof_four_bar_finger_linkage, has FDM evidence and is the first card to read in
  the next pass). Criteria 1 and 4 weak.
- **blk_high_edge_count_branching_comb (rank 91).** A comb design rule from resin-printed
  rheometer vanes; the duck-lamellae biology is the scout's. Promote with an FDM comb print and
  a zoology reference. Criterion 1 open.
- **blk_mollusc_radular_tooth_ribbon (rank 137).** Hard replaceable pins in a compliant body
  for scraping; the radula analogy is unsourced and the pin arrays' print process is not
  named. The task set has no scraping task. Promote with a radula reference and an FDM pin
  scraper, or when a scraping task enters the set. Criteria 1 and 6.
- **blk_bristle_anchor_rings_in_a_bore (rank 101).** Outward-flared bristle rings that anchor
  in a bore; no task cleans inside a bore and the printed modules' process is unstated.
  Promote if a bore or seam task enters the set at `prereg-v1`, with a printed ring
  reference. Criterion 6.
- **blk_shear_loaded_elastomer_pad_rcc_mount (rank 123).** Remote-centre compliance by shear
  pads; relevant to wiping but only "fabricated using 3D printing", no dimensions, no
  material. Promote as a variant of `wrist_cross_flexure` (kind shear_pad) when a TPU 95A
  shear-pad coupon or a printed RCC reference exists. Criterion 1 open.

## Rejected (4 cards)

- **blk_human_fingertip_lateral_press_joint (rank 14).** Criterion 2: the tunable joint is a
  pneumatic silicone ring; the passive version is a fixed distal flexure, which `flexure`
  already is.
- **blk_impact_abducted_squirrel_perch_grasp (rank 21).** Criterion 6: closure driven by impact
  momentum on landing; no task arrives at speed.
- **blk_dermal_collagen_ply_laminae (rank 27).** Criteria 3 and 6: a TPU/E-TPU ply stack is a
  print-profile and sensing rule, not a geometry a template spans; the dermis framing is the
  scout's. Can be raised again at the G1 sensing decision.
- **blk_tongue_hydrostat_imprint_pad (rank 30).** Criterion 2: the imprint is frozen by a
  magnetic field acting on MR fluid in a sealed TPU pocket; the tongue framing is the scout's.

## Decisions

```yaml
decisions:
  # ---- promotions ----
  - card: blk_nail_backed_slanted_peeling_lip
    action: promote
    brick: tip_nail_scoop
    family: tip
    params:
      length_mm:     {min: 12.0, max: 30.0, default: 18.0}
      nail_width_mm: {min: 6.0,  max: 25.0, default: 16.0}
      protrusion_mm: {min: 0.5,  max: 6.0,  default: 2.0}
      edge_mm:       {min: 0.8,  max: 2.0,  default: 0.8}
      wedge_deg:     {min: 10,   max: 45,   default: 25}
      pad_mm:        {min: 1.5,  max: 4.5,  default: 3.0}
      yield_deg:     {min: 0,    max: 30,   default: 0}
      material:      {enum: [petg, pla], default: petg}
    ports: {mech_in: pin2}
    printability:
      material: "nail petg or pla, pad tpu95a; two-material print on the H2D"
      orientation: edge_flat
      min_feature_mm: 0.8
      min_wall_mm: {petg: 0.8, pla: 0.8, tpu95a: 0.8}
      max_overhang_deg: 50
      notes: "wedge flat on the bed so the edge is built from perimeters; one-way hinge is a tpu95a flexure against a hard stop; fallback a press-fit nail tab (Zhou 2024); coupon: pick flat cloth and sponge off the table"
    reason: "criteria 1 (PETG and TPU 98A printed slanted tip, Proesmans and wyffels 2023), 2 (passive or host jaw), 3 (8 params), 4 (2306.05902, 2212.05108), 5 (no rigid leading-edge tip exists), 6 (flat and crumpled cloth, sponge, inside corner); co-sources ranks 1, 2, 4, 80 merged"

  - card: blk_constant_force_tapered_waterbomb_panel
    action: promote
    brick: wrist_waterbomb
    family: wrist
    params:
      panels:        {min: 3,    max: 6,    default: 4}
      height_mm:     {min: 30.0, max: 45.0, default: 32.5}
      base_mm:       {min: 37.5, max: 50.0, default: 40.0}
      taper_deg:     {min: 0,    max: 16,   default: 4}
      protrusion_mm: {min: 2.0,  max: 4.5,  default: 3.0}
      crease_mm:     {min: 0.4,  max: 1.1,  default: 0.54}
      facet_mm:      {min: 1.2,  max: 2.0,  default: 1.5}
      material:      {enum: [tpu95a], default: tpu95a}
    ports: {mech_in: m3insert, mech_out: m3insert}
    printability:
      material: "panels tpu95a, end disks pla or petg"
      orientation: axis_vertical
      min_feature_mm: 0.8
      min_wall_mm: {tpu95a: 0.8, pla: 0.8, petg: 0.8}
      max_overhang_deg: 50
      notes: "creases 0.4 to 1.1 mm are the one exception to 0.8 mm (printed at 0.43 to 1.08 mm in TPU 95A HF on a Bambu X1, Ni 2025); disks 62 to 65 mm fit the iso50 footprint; coupon must show the force plateau; needs rules.py WRISTS change"
    reason: "criteria 1 (TPU 95A HF panels on a Bambu X1), 2 (passive), 3 (8 params), 4 (2503.01481, 2511.00516), 5 (no force-limiting brick), 6 (constant normal force on bowl, pipe, tile, corner)"

  - card: blk_cross_axis_flexural_pivot_wrist_joint
    action: promote
    brick: wrist_cross_flexure
    family: wrist
    params:
      axes:         {enum: [1, 2], default: 2}
      blade_len_mm: {min: 10.0, max: 40.0, default: 20.0}
      blade_t_mm:   {min: 0.8,  max: 2.5,  default: 1.2}
      blade_w_mm:   {min: 4.0,  max: 15.0, default: 8.0}
      taper:        {min: 0.4,  max: 1.0,  default: 1.0}
      outer_d_mm:   {min: 30.0, max: 80.0, default: 50.0}
      range_deg:    {min: 10,   max: 45,   default: 30}
      material:     {enum: [petg, pla, tpu95a], default: petg}
    ports: {mech_in: m3insert, mech_out: m3insert}
    printability:
      material: "petg default; pla or tpu95a"
      orientation: pivot_axis_vertical
      min_feature_mm: 0.8
      min_wall_mm: {petg: 0.8, pla: 0.8, tpu95a: 0.8}
      max_overhang_deg: 50
      notes: "each pivot printed with its axis vertical; two-axis wrist is two pivots bolted with M3; blade thickness a multiple of the 0.4 mm line; spring rate fitted on a coupon; needs rules.py WRISTS change"
    reason: "criteria 1 (FFF printed cross-axis pivots, Domerg 2024; PETG prints in the same orientation), 2 (passive), 3 (8 params), 4 (10.3390/aerospace11040294), 5 (no passive compliant wrist exists), 6 (keeps the cloth normal on bowl, pipe, corner)"

  - card: blk_hinged_microspine_array_in_soft_pad
    action: promote
    brick: pad_microspine
    family: tip
    params:
      length_mm:      {min: 15.0, max: 40.0, default: 25.0}
      rows:           {min: 1,    max: 3,    default: 2}
      spines_per_row: {min: 3,    max: 8,    default: 5}
      pitch_mm:       {min: 4.0,  max: 10.0, default: 5.0}
      rake_deg:       {min: 30,   max: 60,   default: 45}
      protrusion_mm:  {min: 1.5,  max: 6.0,  default: 3.0}
      hinge_mm:       {min: 0.8,  max: 2.5,  default: 1.2}
      hook:           {enum: [printed_petg, steel_insert], default: printed_petg}
    ports: {mech_in: pin2}
    printability:
      material: "carriers and pad tpu95a; hooks petg (second material) or steel pins inserted at a print pause"
      orientation: spines_up
      min_feature_mm: 0.8
      min_wall_mm: {tpu95a: 0.8, petg: 0.8}
      max_overhang_deg: 50
      notes: "hooks on the grip face only, never on the tile or bowl; coupon must show engagement on microfibre cloth and sponge (curator's argument, not a source result)"
    reason: "criteria 1 (TPU 95A FDM carriers with pause-and-insert spines, Ervin 2025), 2 (passive), 3 (8 params), 4 (2502.12347), 5 (interlock, not friction or brush), 6 (holding media under wiping shear); co-source rank 28 merged"

  - card: blk_rolling_contact_flexure_knee_hinge
    action: promote
    brick: rolling_contact
    family: segment
    params:
      pitch_mm:      {min: 10.0, max: 30.0, default: 16.0}
      cam_d_mm:      {min: 8.0,  max: 30.0, default: 16.0}
      cam_ratio:     {min: 0.75, max: 1.0,  default: 1.0}
      cam_offset_mm: {min: 0.0,  max: 6.0,  default: 0.0}
      band_t_mm:     {min: 0.8,  max: 2.0,  default: 1.2}
      band_w_mm:     {min: 6.0,  max: 15.0, default: 10.0}
      width_mm:      {min: 8.0,  max: 25.0, default: 18.0}
      band_material: {enum: [tpu95a, petg], default: tpu95a}
    ports: {mech_in: pin2, mech_out: pin2, tendon: passthrough}
    printability:
      material: "cams petg or pla, bands tpu95a or petg"
      orientation: bands_flat
      min_feature_mm: 0.8
      min_wall_mm: {tpu95a: 0.8, petg: 0.8, pla: 0.8}
      max_overhang_deg: 50
      notes: "toolpaths along the band; leave a cam gap; source bands were PA12+GF15, so redo the band sweep in tpu95a and petg with a cycle count"
    reason: "criteria 1 (multi-material FDM CORE joint, Kowalik 2025), 2 (tendon or passive), 3 (8 params), 4 (10.14313/jamris-2025-028), 5 (no rolling-contact segment), 6 (wrap and conform; low task-specific need, implement after batch 2)"

  # ---- merges into the bricks created above (add to sources by hand) ----
  - card: blk_primate_fingernail_leading_edge
    action: merge
    brick: tip_nail_scoop
    variant: "source; nail blends into the pad with no step (edge_to_pad_step 0)"
    reason: "criteria 4, 5: same mechanism as rank 3 (GET, 2505.09771)"
  - card: blk_human_fingertip_scoop_under_wedge
    action: merge
    brick: tip_nail_scoop
    variant: "source for edge_mm and wedge_deg (PLA lip scoops a 0.5 mm sheet); the Hoeckens trigger linkage is not part of the brick"
    reason: "criteria 1, 4, 5: PLA Hockens-A fingers on a Bambu P1S (2510.13535)"
  - card: blk_primate_fingernail_scooping_edge
    action: merge
    brick: tip_nail_scoop
    variant: "fallback build route: replaceable press-fit PLA nail tab"
    reason: "criteria 1, 4, 5: PLA nail tab (2408.00610)"
  - card: blk_one_way_compliant_fingertip_edge
    action: merge
    brick: tip_nail_scoop
    variant: "parameter yield_deg 0 to 30 (one-way compliant tip)"
    reason: "criteria 4, 5, 6: one-way tip of the Donaire 2020 cloth gripper (10.1109/lra.2020.3015172)"
  - card: blk_squirrel_claw_asperity_hook_lock
    action: merge
    brick: pad_microspine
    variant: "rake_deg and hook steel_insert option"
    reason: "criteria 4, 5: load-proportional hook engagement (2409.09203); hooks not printed in the source"

  # ---- merges into existing bricks ----
  - card: blk_muscle_tendon_series_elastic_joint
    action: merge
    brick: dxl_joint
    variant: "parameter series_spring none|spiral: printed TPU spiral torsion spring between horn and link, spires 6 to 10, coil 2 to 4 mm, scaled to the XL330 horn"
    reason: "criteria 1, 2, 4, 5, 6: TPU spring on an Ender 3 for a Dynamixel joint (2609.19367)"
  - card: blk_joint_level_direct_drive_servo_finger
    action: merge
    brick: dxl_joint
    variant: "source card for direct drive at every hinge; no new parameter"
    reason: "criteria 2, 4, 5 (1909.11639, 2504.04259)"
  - card: blk_human_metacarpophalangeal_knuckle_joint
    action: merge
    brick: dxl_joint
    variant: "parameter axis flex|abduct (two in series make a knuckle with the abduction servo in the link frame)"
    reason: "criteria 2, 4, 5 (2309.06440)"
  - card: blk_coaxial_direct_driven_thumb_cmc
    action: merge
    brick: dxl_wrist
    variant: "rule: output axis coaxial with the joint, no compliance in the regulated path; parameter load_shoulder none|printed"
    reason: "criteria 2, 4, 5 (2608.16712)"
  - card: blk_graded_restoring_stiffness_along_the
    action: merge
    brick: return_strip
    variant: "parameter grade_ratio 0.5 to 1.0 (distal over proximal thickness)"
    reason: "criteria 1, 4, 5, 6: graded return sets closing order (2608.28578)"
  - card: blk_spider_monkey_prehensile_tail_chain
    action: merge
    brick: route
    variant: "parameter terminate_at (segment index per tendon; tendons of several run lengths)"
    reason: "criteria 1, 2, 4, 5, 6: Tough PLA tail wraps 49 to 70 mm objects (2306.11878)"
  - card: blk_split_tendon_chiasma_with_shared_sheath
    action: merge
    brick: route
    variant: "parameter coupling_ratio (guide radius ratio between adjacent joints)"
    reason: "criteria 2, 4, 5 (2512.10349, 2608.16712, 2206.12655)"
  - card: blk_interphalangeal_rolling_and_gliding
    action: merge
    brick: vertebra
    variant: "joint enum value condyle: captive tenon in a socket, clearance 0.2 to 0.8 mm, no pin"
    reason: "criteria 1, 4, 5: PLA FDM joint emulator (10.7759/cureus.69142)"
  - card: blk_mammalian_digit_condylar_hinge_joint
    action: merge
    brick: flexure
    variant: "source card only; no new parameter"
    reason: "criteria 1, 4, 5: reduced-thickness hinges in printed fingers (10.3390/electronics15040848)"
  - card: blk_thumb_saddle_cmc_opposition_joint
    action: merge
    brick: finger_root
    variant: "parameter yaw_deg -90 to 90 (ray rotated for opposition)"
    reason: "criteria 1, 4, 5, 6: separately printed TPU/PETG thumb ray (2111.01869)"
  - card: blk_thumb_index_snap_pinch_for_limp_sheets
    action: merge
    brick: tip_bistable
    variant: "form leaf|ribbon; ribbon span 40 to 86 mm must exceed the cloth buckling length; printed PETG ribbon unproven"
    reason: "criteria 4, 5, 6 (2301.09688)"
  - card: blk_tapered_rooted_hair_bristle_array
    action: merge
    brick: pad_bristle
    variant: "bristle_route extrude_pull (tapered bristles, needs a G-code post-processor)"
    reason: "criteria 1, 4, 5, 6: PLA FDM (2101.05114)"
  - card: blk_long_span_bridged_brush_tuft
    action: merge
    brick: pad_bristle
    variant: "bristle_route bridged (supports broken away); material gains pla"
    reason: "criteria 1, 4, 5, 6: 55 mm PLA printed brush (2101.05114)"
  - card: blk_cat_tongue_cavo_papillae_comb
    action: merge
    brick: pad_bristle
    variant: "stiff rear-raked spines in a soft backing; parameter rake_deg"
    reason: "criteria 4, 5, 6 (10.1073/pnas.1809544115)"
  - card: blk_heel_pad_compartmented_lattice
    action: merge
    brick: pad_plain
    variant: "core solid|lattice, cell_mm 1.5 to 4, through-thickness gradient"
    reason: "criteria 1, 4, 5, 6: four FDM TPU lattice studies (10.1038/s41598-026-36271-1)"
  - card: blk_mammalian_fingertip_digital_pulp
    action: merge
    brick: pad_plain
    variant: "lattice core around a rigid core with a 1 mm PETG dorsal plate"
    reason: "criteria 1, 4, 5: multi-material FDM fingertip (10.3390/s21134271)"
  - card: blk_human_palmar_pad_with_foam_core
    action: merge
    brick: pad_pocket
    variant: "sealed TPU skin over a captured compliant insert, rest gap 0.2 to 1.0 mm"
    reason: "criteria 1, 4, 5: TPU FDM palm skin (2308.05386)"
  - card: blk_tapered_backbone_curling_to_log_spiral
    action: merge
    brick: log_spiral
    variant: "parameter instrument_bore_mm 0 to 6 (free bore for a camera or tool)"
    reason: "criteria 1, 2, 4, 5, 6: TPU FDM tapered backbone (2603.19124)"
  - card: blk_spring_return_single_tendon_wrist
    action: merge
    brick: wrist
    variant: "return antagonist|spring (one cable plus a printed return spring per axis)"
    reason: "criteria 2, 4, 5 (2604.20893, 2603.26660)"

  # ---- parks ----
  - card: blk_origami_variable_friction_finger
    action: park
    reason: "criterion 1 open: high-friction face was cast silicone; promote when a coupon shows TPU 95A vs PETG friction ratio >= 3 on microfibre"
  - card: blk_constrictor_loop_against_high_friction
    action: park
    reason: "criteria 1 and 3 open: PET strip not printed and no grammar slot for a palm-mounted strap; promote with a printed TPU strap reference and a hub-variant decision"
  - card: blk_spiral_spring_monolithic_compliant
    action: park
    reason: "criteria 1 and 3 open: abstract only, no geometry or grade; promote when the full text gives the spiral parameters"
  - card: blk_saddle_thumb_with_cable_crossed
    action: park
    reason: "criteria 1 and 3 open: pulley cluster on steel bearings, numbers lost; promote with a printed crossing-cable thumb and its values"
  - card: blk_seahorse_square_ring_spiral_tail_chain
    action: park
    reason: "parked for a later promotion pass"
  - card: blk_single_servo_linkage_coupled_finger
    action: park
    reason: "criteria 1 and 4 weak: three references are video records known by title, no printed build; read rank 41 (four-bar finger, FDM) next"
  - card: blk_high_edge_count_branching_comb
    action: park
    reason: "criterion 1 open: resin prints only, biology unsourced; promote with an FDM comb and a zoology reference"
  - card: blk_mollusc_radular_tooth_ribbon
    action: park
    reason: "criteria 1 and 6: no named print process, radula analogy unsourced, no scraping task in the set"
  - card: blk_bristle_anchor_rings_in_a_bore
    action: park
    reason: "criterion 6: no bore or seam task in the set; promote if one enters at prereg-v1 with a printed ring reference"
  - card: blk_shear_loaded_elastomer_pad_rcc_mount
    action: park
    reason: "criterion 1 open: no material, process or dimensions; promote as a wrist_cross_flexure variant with a TPU 95A shear-pad coupon"

  # ---- rejects ----
  - card: blk_human_fingertip_lateral_press_joint
    action: reject
    reason: "criterion 2: the tunable joint is pneumatic; the passive version is flexure"
  - card: blk_impact_abducted_squirrel_perch_grasp
    action: reject
    reason: "criterion 6: impact-driven perching closure, no task arrives at speed"
  - card: blk_dermal_collagen_ply_laminae
    action: reject
    reason: "criteria 3 and 6: a ply-stack print rule, not a template geometry; revisit at the G1 sensing decision"
  - card: blk_tongue_hydrostat_imprint_pad
    action: reject
    reason: "criterion 2: magnetic-field stiffening of MR fluid"
```

## Implementation order (cad-engineer template plus sim-engineer bench before 2026-11-30)

Ordered by what the task set needs most. Surfaces and media are eight of the twelve pairs; the
two hardest behaviours for a pinch gripper there are getting a flat cloth or sponge off the
table and keeping the cloth flat on a curved or cornered surface.

1. `tip_nail_scoop` (tip). Media pairs (flat cloth, crumpled cloth, sponge) and the inside
   corner. No code change beyond the template; the lab already printed this tip shape.
2. `wrist_cross_flexure` (wrist). Four surface pairs. Needs the `WRISTS` change in
   `rules.py` and a passive-hinge wrist in the MJCF builder.
3. `wrist_waterbomb` (wrist). Four surface pairs, complementary to 2 (axial force against
   tilt). Its bench needs a force-against-compression curve, not only a stiffness.
4. `pad_microspine` (tip). Holding the cloth and the sponge under wiping shear. Do it before G1
   only if a first coupon shows the hooks holding microfibre; otherwise it waits for batch 2.
5. `rolling_contact` (segment). Can wait for batch 2: the library already has six segment
   families, and no task needs a pinless joint.

Merges that change templates, in the same order of need: `pad_plain` lattice core (surfaces);
`pad_bristle` routes and spines (the brick is still a sourceless template, so the merges give
it the sources it lacked); `log_spiral` instrument bore and `route` `terminate_at` and
`coupling_ratio` (bottle, tube, reach); `return_strip` `grade_ratio`; `finger_root` `yaw_deg`;
`vertebra` `condyle`; `dxl_joint` `axis` and `series_spring` with the `dxl_joint` drawing
(Task 26). Can wait for batch 2: `tip_bistable` ribbon, `pad_pocket` insert (with the G1
sensing decision), `wrist` spring return, `dxl_wrist` load shoulder.

## Batch summary

Batch 1: 700 cards verified (target 40). This pass decided 43 cards that were read in full: the
top 30 of the ranking and 13 lower-ranked cards that represent a cluster better or cover a
class the top 30 misses. 657 cards stay verified for a later pass.

| Action | Cards |
|---|---|
| promoted | 5 (5 new bricks) |
| merged | 24 (5 into the new bricks, 19 into existing bricks) |
| parked | 10 |
| rejected | 4 |

New bricks: `tip_nail_scoop` (tip), `wrist_cross_flexure` (wrist), `wrist_waterbomb` (wrist),
`pad_microspine` (tip), `rolling_contact` (segment). Existing bricks that gain source cards:
`dxl_joint`, `dxl_wrist`, `finger_root`, `flexure`, `pad_bristle`, `pad_plain`, `pad_pocket`,
`return_strip` and `route` (all sourceless before), and `log_spiral`, `tip_bistable` and
`vertebra`. Seventeen of the top 30 are human hand mechanisms; most became merges or one shared
brick (the fingernail tip draws on five cards).

Gaps brief 02 must target:

1. Servo integration: printed hands and grippers that name the Dynamixel model and its mount;
   single-servo linkage fingers with a printed build (start from rank 41).
2. Francis's papers: h03 and full text for h01 and h02 once the launcher has a `human` source.
3. The five escalated seeds (s033, s039, s044, s122, s142) and the zero-card seeds worth
   rephrasing (s094, s121, s141, s144, s145, s152, s159).
4. Full-text numbers that HTML extraction lost on promoted or merged cards: the scooping tip
   (arXiv 2408.00610, 2504.20506, 2510.13535) and the tendon hands (2608.28578, 2608.16712).
5. TPU 95A evidence where only PLA or other materials are proven: printed TPU bristles, TPU
   flexure bands for rolling joints, PETG snap ribbons, TPU shear pads for a remote-centre
   wrist.
6. Hooks and microspines engaging fabric and foam (burr-hook and hook-and-loop biology), to
   ground `pad_microspine` on media rather than on rock.
7. Reach into inside corners and gaps: pointed or wedge tips and slender tapered probes, with
   printed builds; the batch had bore and pipe crawlers but no corner-reaching tip.
8. Zoology references for cards whose biology was the scout's framing (heel-pad septa, duck
   bill lamellae, radula, muscular hydrostat pads), so they can be decided on the mechanism and
   the organism.
9. Scraping with FDM-printable hard elements (radula, limpet teeth) only if a scraping task
   enters the task set at `prereg-v1`.

Addendum 2026-10-17 (Francis, `#request` 12:40): no objections; card-level promotion decisions stay with the curator against the written criteria, humans review at system level and at prints.
