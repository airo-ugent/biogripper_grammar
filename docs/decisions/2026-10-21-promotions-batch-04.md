# Promotions, scouting batch 4 (2026-10-21)

Dispatch 2 of `/scout-bricks` for batch 4. Decided by the brick-curator (Claude Opus 5.5) for
the Fable orchestrator, 2026-10-21 00:45 to 01:30 CEST. Inputs: `experiments/scout/batch-04/ranked.csv`
(433 verified cards), `experiments/scout/batch-04/summary.md`, `experiments/scout/brief-04.md`
(criteria section), the card files under `experiments/scout/batch-04/cards/`, the 37 bricks in
`grammar/bricks/`, `docs/decisions/2026-10-20-promotions-batch-03.md` (format, j023 row, gaps for
brief 04), `docs/decisions/2026-10-20-batch-03-merge-variants.md` and the four j023 cards in
`experiments/scout/batch-03/cards/`.

Cards decided: 63. They are the top 30 of `ranked.csv`; 17 class (s) snap cards below rank 30,
the ones with FDM evidence or a printed build and those closest to a snap tip (ranks 40, 41, 51
to 61, 65, 98, 163, 169); 12 cards I judged promotion, merge or park candidates after a pass over
the full list (ranks 31, 32, 34, 36, 37, 43, 48, 69, 70, 167, 195, 218); and the four j023
escalation cards of batch 3. The other 374 verified cards of batch 4
stay `verified` without a decision.

Criteria (brief-04, criteria section, unchanged since batch 1): 1 printable at 5 to 150 mm in TPU
95A, PETG or PLA with a resolved printed reference or a plain mechanical argument; 2 tendon,
Dynamixel servo from `hardware/servos.yaml`, passive or host-jaw actuation, no pneumatics, SMA or
EAP; 3 at most eight parameters for one build123d template; 4 a resolved reference for the
mechanism; 5 not a duplicate (a variant is a merge); 6 relevance to the task set. Carried from
batch 3: classes (s), (k), (h), (w) and (g) need FDM evidence for `promote`. Two constraints of
this dispatch: an engineered inside-corner scraper tip waits for Francis (question 19 of
2026-10-20) and is not decided here; a card whose source never says FDM, FFF, fused filament
or a filament printer does not count as FDM evidence, even when the worker filed it under
`fdm_evidence` (ranks 15 and 16 say only "3D printed in PLA/TPU"; rank 3 says Markforged and
Onyx). Every reference named below was resolved by `scout verify` (checked card by card before
writing).

Task set for criterion 6 (`assets/tasks/README.md`, 12 pairs): wiping a flat tile, a concave
bowl, a convex 63 mm pipe and an inside corner with a folded 20 x 20 cm microfibre cloth held by
the gripper (picked up loose first, decision 2026-10-16, option (c): no pad-holder brick);
carrying a 50 mL tube, a 90 mm petri dish, a 250 mL bottle and a spatula through a brush station;
picking a flat and a crumpled cloth, a kitchen sponge and a dish brush.

Francis delegated card-level decisions on 2026-10-18; nobody reviews this list before
`scout promote`, so each reason below names the evidence and the criterion that decides it.

## Counts

| Action | Batch 4 | j023 (batch 3) | Total |
|---|---|---|---|
| promote | 1 (1 new brick) | 0 | 1 |
| merge | 23 (into 9 bricks, one of them the new one) | 0 | 23 |
| park | 20 | 4 | 24 |
| reject | 15 | 0 | 15 |
| decided | 59 | 4 | 63 |
| left verified without a decision | 374 | | |

No card in the batch is restricted.

The j023 decisions sit in their own machine-readable block in
`docs/decisions/2026-10-21-promotions-batch-03-j023.md`, because `scout promote` decides only
cards of the batch it is run on; the reasons are below with the others.

## Promoted (1 new brick)

### blk_rough_face_miura_pinch_panels (rank 4, h009): promote as `pad_miura`

Family `tip`. A fingertip face of rigid PLA or PETG parallelogram panels joined along the
Miura-ori crease lines by TPU 95A living hinges, on the standard `pin2` tip mount. Miura
kinematics fold the whole face in one degree of freedom, so a host-jaw squeeze spreads over many
facets instead of loading one ridge, and the face follows a curved counter-surface while each
panel stays flat; grip comes from friction on the panel faces, which the authors raise with a
built-in relief. Criterion 6 twice over: it was built to pick limp fabric, and it was tested on
microfibre (95 g/m2, 0.11 mm), polyester, cotton and carbon fabric on a UR5e with a Hand-E jaw,
which is our arm and our pick-the-cloth pair; and the fold that conforms is what holds the folded
cloth on the 63 mm pipe and in the bowl.

Evidence: Alebooyeh 2026 (10.1007/978-3-032-16889-4_80) prints PLA panels 18 x 32 x 2.4 mm with
grooved TPU hinges 1.2 mm wide on a Prusa i3 MK3S+ (material extrusion named), acute angle 35 to
45 deg, closing distance 52 mm, contact area 3800 mm2, cycle 38 to 41 s per fabric. No grip force
or friction coefficient is reported; the coupon supplies it, as for `pad_tread`. The same face was
the batch-3 park `blk_miura_fold_curve_adaptive_textile_press` (SAE 2024, abstract only, no
filament or dimension); this card closes its criteria 1 and 3, and its batch-4 twin (rank 70,
same SAE paper) merges below. `blk_petg_miura_thin_fold_panel_chain` (verified, earlier batch)
adds the PETG print on a Bambu A1 Mini and the fatigue lesson that the crease, not the panel,
fails first. The card's actuation list names `pneumatic`: that is the paper's separate
de-wrinkling bladder, not the face, which is host-jaw driven.

Parameters (8, at the cap): `length_mm` 20 to 50 (default 36; two to four panel rows; above the
40 mm of the other tips because a Miura face needs at least two rows to fold); `panel_mm` 8 to 18
(short side of a panel, default 12; the source's 18 mm is the top); `acute_deg` 35 to 55 (panel
acute angle, default 40; source 35 to 45); `panel_t_mm` 1.6 to 3.0 (default 2.4, the source value;
at least eight 0.2 mm layers so a panel does not bend); `hinge_mm` 0.8 to 1.6 (gap between panels
bridged by TPU, default 1.2, the source value; at least two 0.4 mm lines); `hinge_t_mm` 0.4 to 1.0
(TPU hinge sheet thickness, default 0.6; two to five layers); `relief_mm` 0 to 1.2 (ridges on the
panel faces, default 0.4; the source's "built-in roughness", 0 is a plain face); `material` pla |
petg (panels; hinges are always tpu95a).

Printability contract: two materials in one print on the H2D (panels on the hard nozzle, hinges
on the TPU nozzle), printed flat with the contact face up so the relief is top layers. The hinge
is a continuous TPU sheet `hinge_t_mm` thick under the panels, exposed only in the `hinge_mm` gaps
along the crease lines, so every PLA-TPU interface is a flat stacked bond (the bond-line rule of
rank 48: interface flat and rasters aligned at 0 deg, not crossing at 45 deg; lower layer height
bonds better) and the panels key into the sheet (double-hook cells, rank 30). The rest fold is
the cad-engineer's choice, recorded in the template entry: printed flat and folded by the jaw
load, or a TPU backing web that holds a set dihedral. Coupon before the archive (Task 18): (a)
picks of the flat and the crumpled microfibre cloth and the kitchen sponge off the table with the
host jaw at a fixed grip force, 10 per medium, against `pad_plain` and `pad_tread` at the same
force; (b) slip of the folded cloth under the wipe's shear on the 63 mm pipe and in the bowl at
the working normal load; (c) fold cycles to the first hinge delamination or crack (more than
1000 deployments for a PLA-in-TPU Miura sheet, secondhand in the PETG card). The brick goes
`unavailable` if it beats `pad_plain` on no pick and no hold.

What the cad-engineer needs: the `pin2` mount of `PadPlainCAD`; a Miura crease generator over the
face (rows along the finger, columns across the section width the compiler passes, as for
`tip_nail_scoop`), set by `panel_mm` and `acute_deg`; panels as separate PLA or PETG solids on a
TPU sheet with `hinge_mm` gaps; the relief as parallel ridges across the stroke; a test, a coupon
entry and the combination limits (`length_mm` against `panel_mm` and `acute_deg` gives the row
count; fewer than two rows is invalid). MJCF: a grid of panel boxes joined by hinge joints on the
crease lines, hinge stiffness from coupon (c); a single box is acceptable for the first bench
pass. The sim-engineer adds it to the tip bench with the cloth-pick and wipe-hold tasks.

Criteria: 1 (PLA panels and TPU hinges on a Prusa i3 MK3S+, tested on microfibre; PETG Miura
panels on a Bambu A1 Mini), 2 (host jaw, passive conformity), 3 (8), 4 (10.1007/978-3-032-16889-4_80;
10.4271/2024-01-2575 via rank 70), 5 (`pad_tread` is a relief on one TPU block, `wrist_waterbomb`
a waterbomb wrist, `fin_ray` a rib finger; no brick is a hinged-panel tip face), 6 (cloth and
sponge picks; cloth hold on the pipe and in the bowl).

## Merged (23 cards into 9 bricks)

Grouped by target brick, in the batch-3 merge-variants format: a `variant` names a new
parameter, an enum value, a range change or a rule; every one is a template change for the
cad-engineer with its own decision entry (CLAUDE.md hard rule); `scout promote` only adds the
card to `sources`.

### pad_miura (3): the new brick's other sources

- **blk_miura_origami_curve_adaptive_textile (70)**. Source: the SAE 2024 curve-adaptive Miura
  pincer (material extrusion, living hinges, pressed onto non-planar moulds), the paper behind the
  batch-3 park. Criteria 4, 5, 6.
- **blk_pla_tpu_printed_bimaterial_bond_line (48)**. Rule for the hinge sheet: PLA-TPU lap joints
  on a dual-extruder Ultimaker 3 bond best with a flat interface, rasters aligned at 0 deg and a
  lower layer height; TPU deforms before the bond is stressed, so a lap-shear coupon of a soft
  sheet says little and the fold-cycle coupon is the test. No MPa value was readable. Criteria 1,
  4, 5.
- **blk_double_hook_soft_hard_printed_interface (30)**. Rule for the panel roots: FDM PLA
  double-hook interlock cells beat anti-trapezoidal cells by 190 % in maximum force and 340 % in
  fracture toughness, and flat interfaces by 500 to 990 %. The soft phase was hydrogel, so the
  multiplier for TPU is a coupon question. Criteria 1, 4, 5.

### pad_bristle (6)

- **blk_backward_raked_bristle_friction_diode (1)**. Variant `rake_deg` 0 to 40 (default 0):
  bristles tilted back from the normal so the field glides one way and digs in the other, a
  one-way drag strip that rakes debris out of a corner on the return stroke (earthworm ventral
  setae, Lumbricidae; 45 deg in Zhou 2017, TPU A70 setae-like clamp feet in Das 2025 on a Prusa i3
  Mk3s). The range stops at 40 because `orientation: bristles_up` makes the rake an overhang and
  the brick's limit is 50 deg from vertical. No friction value was measured. Criteria 1 (weak: the
  setae's own print process is not stated separately), 4, 5, 6.
- **blk_raked_fdm_bristle_legs_vibration_drive (17)**. Second source for `rake_deg` and a mounting
  note: raked PLA bristle legs printed as separate parts and clipped into angled grooves of an FDM
  base (Swarmodroid, Flying Bear Ghost 5), a replaceable strip. No brushing force. Criteria 1, 4, 5.
- **blk_length_tuned_flat_bristle_field (7)**. Rule for `bristle_h_mm`: tuft force goes as about
  1/L^3, and 10 against 11.5 mm of free length turned a field from soft to hard on one filament;
  cleaned area 28.13 to 79.41 % at 2.5 N. Same paper as the batch-3 merge
  blk_softer_bristles_clean_better_while (nylon brushes, PLA fixture only). Criteria 4, 5, 6.
- **blk_anchor_drop_printed_hairline_pile (9)**. Print-route source: underextruded "drops and
  hairline" fibres 0.09 to 0.75 mm on a 0.45 mm skin; below 0.2 mm fibres detach unless printed
  vertical. A toolpath route like the batch-3 strung bristles, not a template parameter. Criteria
  1, 4, 5.
- **blk_z_lift_drawn_upright_printed_hair (11)**. Source only: second card on Takahashi 2017,
  already a `pad_bristle` source through blk_drag_strung_single_root_bristle_field. Criteria 1, 4, 5.
- **blk_layer_height_tuned_tpu_95a_bristle (13)**. Print rule: as-printed TPU 95A (eSun, Ender-3
  Pro, 100 % concentric) read 60.9 to 74.6 Shore A over two layer heights and three speeds, a
  13.7 HA spread from settings alone; the bristle coupon fixes and records layer height and speed.
  This bears on the 85A question (gaps, item 7). Criteria 1, 4, 5.

### tip_bistable (4): the snap class

- **blk_print_biased_tpu_sinusoidal_bistable (52)**. Variant `frame` none | pla | petg (default
  none): a TPU leaf held by rigid PLA or PETG end blocks printed in the same job. Weaver and Mailen
  2025 (FFF, TPU beams in PLA frames) measured a snap force of 6 N that fell to about 3 N when
  snapping back toward the printed-in state, so the brick also gets a print rule: print the leaf in
  the state it should return to. 3 to 6 N sits inside `snap_n` 1 to 10. The batch's only FDM snap
  build with a measured force. Criteria 1, 2, 4, 5, 6.
- **blk_filament_choice_for_printed_bistable (60)**. Range change for `material`: drop `pla`.
  Printed bistable switches (0.2 mm layers, 30 % infill) lasted 210 to 321 cycles in PETG, 48 to
  73 in ABS, 12 to 41 in PLA+ and 5 to 21 in PLA, and a TPU switch did not snap at all. A tip
  snaps at least once per trial and a gripper runs 120 trials (720 over six), so PLA would fail
  inside one gripper's trials and PETG only just survives; the coupon counts cycles to failure.
  The TPU result and rank 52 together give the rule behind `frame`: a TPU leaf snaps only against
  a rigid restraint, so `material: tpu95a` with `frame: none` needs the coupon to show a snap.
  Criteria 1, 2, 4, 5.
- **blk_preshaped_curved_beam_with_stop_blocks (65)**. Source and open variant `stop`: stop blocks
  placed in the linear part of a curved beam's force curve fix both positions and the holding
  force; the FDM builds departed from the analytic snap-force model (Ben Salem 2019), so `snap_n`
  stays a target the coupon calibrates. Criteria 1, 4, 5.
- **blk_venus_flytrap_bistable_snap_lobe (61)**. Source only: second card on Wermelink 2025,
  already merged as blk_flytrap_lobe_fdm_printed_in_tpe (lobes bistable only at 0.90 to 1.30 mm in
  Fiberflex 40D). Its 100 to 500 ms closure is the living plant's, not the print's, so the library
  still has no printed snap time. Criteria 1, 4, 5.

### pad_core (3)

- **blk_fff_tpu_cellular_lamella_fatigue_array (18)**. Rule for the coupon: FFF TPU hexagonal,
  re-entrant and square lattices lost 30 % of their stiffness and 50 % of their absorbed energy
  after 100,000 compression cycles at 2 Hz (R = 0.1); the pad_core coupon adds a cyclic run and
  reports stiffness after it. Compression only, abstract only. Criteria 1, 4, 5.
- **blk_tpu_re_entrant_auxetic_lattice_backing (37)**. Source for `core` auxetic_rib: re-entrant,
  hexagonal and square TPU lattices ranked at one volume fraction by FFF, with a blend that removes
  the softening dip. No number in the abstract. Criteria 1, 4, 5.
- **blk_bonded_tpu_skin_on_rigid_brick (36)**. Joining source: a PLA shell around a TPU core prints
  in one job on a Prusa MK3 multi-extruder (Zur 2022); glued FDM TPU reached 2.6 N/mm peel and
  3.0 MPa lap shear with Loctite 401 and primer (against PA12). For a pad on a hard tip the
  printed bond is the route; glue is the fallback. Criteria 1, 4, 5.

### pad_plain (2)

- **blk_infill_density_tuned_tpu_friction_face (20)**. Rule for `infill_pct`: in TPU 82A under a
  solid skin the friction coefficient peaked at mid density (0.465 at 100 %, 1.002 at 50 %, 0.504
  at 10 % gyroid, ball-on-disc at 5 N), so the template must not default a friction face to solid.
  The batch-3 source (98A, 1.174 at 10 % to 0.371 at 100 %) was monotonic; the 82A peak says the
  optimum moves with hardness, which the coupon on cloth settles. Criteria 1, 4, 5, 6.
- **blk_infill_tuned_compliance_tpu_friction (34)**. Second card on the same 82A data, plus the
  wear trade: TPU 60A grips most and wears most, 95A grips less and resists wear (Stoica 2025,
  FDM). Criteria 1, 4, 5.

### pad_scales (2)

- **blk_ball_python_ventral_scale_fibril_tread (5)**. Source: deterministic snake-scale textures
  printed on a filament printer in nylon and slid on steel gave lower friction than stochastic
  surfaces (Ballesteros 2021); the feature slenderness and aspect ratios are the tuning knobs. Python
  regius, the first reptile card with an FDM print to reach a brick. Nylon is outside the set; the
  coupon reprints in TPU 95A. Criteria 1, 4, 5.
- **blk_overlapping_scale_shingle_fdm_skin (21)**. Print-route source: whole flexible
  overlapping-scale sheets in TPU, ABS and PLA by FDM, tiled to the bed with tuned Z-offset and
  seams (Lee 2026). A design study with no friction value; the directional-traction claim is the
  scout's. Criteria 1, 4, 5.

### tip_nail_scoop (1)

- **blk_printed_rigid_tip_nail_prying_flat (3)**. Source only: a rigid nail printed in one piece
  with the finger backing (GET gripper, Onyx on a Markforged; the source never says FDM, so it is
  not FDM evidence), nail protrusion 1 to 5 mm inside the brick's 0.5 to 6, at least 1000 usage
  cycles. The brick keeps its press-fit nail; the integral route is recorded, not adopted.
  Criteria 4, 5, 6.

### palm (1)

- **blk_anisodactyl_and_zygodactyl_claw_digits (2)**. Open variant `layout` radial | anisodactyl |
  zygodactyl with `finger_count` 4: three digits forward at 45 deg spacing and one rear at 135 deg,
  or two and two at 90 deg, around a small central palm (Senthil 2024, ABS on a Fortus 250mc,
  tendon-flexed digits with torsion-spring return, proof loads 64.3 N per digit, 86.1 N
  anisodactyl and 74.1 N zygodactyl). For the bottle and the sponge, digits from all sides with
  fewer actuators. Today `palm` allows 2 or 3 fingers on a 50 to 90 mm disc; four root pockets on
  that disc are the cad-engineer's check. Birds (Falconiformes, Psittaciformes) are outside the
  class (c) list, as the worker said. Criteria 1 (ABS geometry reprints in PETG), 2, 4, 5, 6.

### pad_tread (1)

- **blk_knurled_tpu_friction_insert (29)**. Source: second card on Suder 2021, the paper that
  promoted `pad_tread`; adds the full tables: the softer TPE 88 was the worst elastomer (only +65
  to +140 %), and knurled TPU kept 0.69 to 0.79 as grip force rose while plain PLA fell from 0.21 to
  0.15. So softer is not better on a friction face (gaps, item 7). Criteria 1, 4, 5.

## Parked (24 cards)

### Snap cards without an FDM build or a force (10)

- **blk_tpu_leaf_spring_impact_snap_through (16)**. PLA panels and TPU leaf springs, but the source
  says only "3D printed using PLA/TPU" and reports no snap or trigger force; and the unit is a
  six-panel enveloping gripper, not a brick. Promote the trigger bar (two TPU leaf springs) as a
  `tip_bistable` trigger variant with the full text naming the process and a measured trigger
  force. Criteria 1 and 3.
- **blk_fff_pla_bilayer_bistable_shell (59)**. FFF PLA bilayers made bistable by print speed alone,
  but the bistability decays with cycling and no snap force or time is given. Promote into
  `tip_bistable` with a cycle count at which a PETG or PLA shell still snaps, from the full text
  (PDF route) or a coupon. Criteria 1 and 6.
- **blk_notch_latched_pre_bent_pla_beam_pack (53)** and **blk_rod_pulled_monolithic_compliant_grasper
  (25)**. TiBCLaG (PLA on a Bambu P1S, the batch-3 park blk_non_snapping_i_beam_trigger_latch is the
  same paper). The 21.6 N is a design target, not a measured snap; the jaw dimensions and forces lie
  beyond the fetched text. Unpark the latch on the batch-3 condition (a powered-hold budget that
  shows servo heating on the instrument pairs); unpark the jaw as a tendon-opened, spring-closed
  pinch tip with the full text's jaw force and a PETG coupon. Criteria 1, 3 and 6.
- **blk_coupled_double_curved_beam_snap_cell (54)**. FFF in an unnamed composite filament; the
  fetched text has no body, so no h', l', g' ranges or forces. Its finding that end restraint
  decides whether a cell snaps supports `frame` above; merge as a second `frame` source with the
  full text. Criteria 1 and 3.
- **blk_pseudo_mechanism_quad_multistable_cell (58)**. Filaflex TPU quads, but no printer named and
  no snap force, and no task needs a multistable quad cell yet. Promote with a measured force and a
  tip or wrist use. Criteria 1 and 6.
- **blk_two_way_snap_through_compliant_finger (98)**. Press to close, press to release: the
  release stays passive, the pattern the cloth pick would want. "3D printed", process unstated,
  abstract only; this is the Push-On Push-Off hit of j023 (10.1109/robosoft51838.2021.9479209).
  Merge into `tip_bistable` as a two-way variant with the full text's force curves and a stated
  FDM build. Criterion 1.
- **blk_serial_von_mises_truss_snap_through (163)** and **blk_serial_von_mises_snap_through_truss
  (169)**. Two cards on one paper (Santos 2026): two to four von Mises truss units in series as a
  staged force limiter, "3D-printed" with no process, no force. Promote as an in-line force cap
  with the full text and a PETG unit whose transition forces are measured. Criteria 1 and 6.
- **blk_4d_printed_wave_spring_return (56)**. Flat-printed FFF bilayers deployed by heat into wave
  springs that survived 10^4 cycles; filament and stiffness unknown (the cached text is a PDF byte
  dump). Heat is a one-off forming step, not the actuation, so criterion 2 is not the issue;
  criteria 1 and 6 are (no stiffness, no use beside `return_strip`). Promote with a PETG or TPU
  load-deflection curve and a preload use in a wrist or tip.

### Bristles and combs (3)

- **blk_impact_loaded_printed_clipper_guard_comb (8)**. Same paper as the batch-3 park
  blk_guard_comb_tooth_array_for_media (PLA teeth broke in a drop test, ABS survived); joins the
  parked comb class. Criteria 1 and 6.
- **blk_ferromagnetic_fdm_hair_brush_array (12)**. Same paper as the batch-3 sensing parks
  (Kamata 2023): iron and conductive filament, roots in resin, magnetic drive. Sensing, until the
  G1 sensing decision; magnetic steering is not a criterion-2 actuation.
- **blk_dual_extrusion_tpu_e_tpu_mesh_face (26)**. Conductive TPU strain sensor by dual extrusion;
  sensing, until the G1 sensing decision; E-TPU is outside the material set.

### Scrapers and corner tips (4), pending question 19

- **blk_reciprocating_residue_gathering_scraper (15)**. PLA and TPU parts, but the source never says
  FDM (the worker flagged it), and the mechanism is a vehicle-scale crank-rocker linkage with a
  gathering rod. A source for a scraper brick if one enters; not its criterion-1 evidence.
  Criteria 1 and 3.
- **blk_compliant_bowl_rim_inside_corner_wedge (195)** and **blk_conformal_inside_corner_wedge_tip
  (218)**. The best corner-tip cards of the batch: a soft wedge seated where a bowl rim meets its
  wall (toilet-cleaning robot, 7 to 8 of 10 soil removals), and the corner-fit ratio t/R = 0.2 to
  0.8 for a lip in a radiused corner. Neither prints a tip. They are the sources for the engineered
  corner tip if Francis answers question 19 yes, with a printed coupon as its criterion-1 evidence;
  that decision is his, not this list's. Criterion 1.
- **blk_rhombic_bulge_texture_for_wet_sliding (27)**. Printed TPU rhombic bulges 0.5 and 1.0 mm that
  lower friction and drain under water (Cui 2020, process unstated). The wrong sign for a grip face;
  a candidate face for a squeegee or scraper tip if question 19 opens one. Criteria 1 and 6.

### Hooks, gecko, other (3)

- **blk_printed_pla_hook_retaining_a_loop (32)**. A printed PLA cord hook (mask band, C52 printer,
  full settings) with no fabric test; thin hooks let the loop slip. Hooks-on-fabric class: promote
  with a printed TPU or PETG hook's pull-out force on microfibre or terry. Criterion 6.
- **blk_recoverable_pla_tpu_printed_hooks (167)**. PLA/TPU laminate hooks whose deformation heat
  undoes; "multi-material additive manufacturing", process unstated, no force. Same unpark evidence
  as 32. Criteria 1 and 6.
- **blk_fff_sub_millimetre_micropillar_contact (43)**. The closest gecko-class FDM card: FFF PMMA
  micropillars 0.8 x 2 mm at 2 to 4 mm pitch. PMMA is outside the set and no adhesion or friction
  was measured. Promote as a `pad_tread` pattern with a TPU 95A pillar field and a friction reading
  on cloth. Criteria 1 and 6.

### The four j023 escalation cards of batch 3 (4)

All four are Opus cards written from abstracts (`experiments/scout/batch-03/cards/`); none has a
printed build. Brief 04 looked past them and found what they lack only once (rank 52).

- **blk_hummingbird_jaw_thin_sheet_snap_clamp** (batch-3 rank 598). A buckled PVC sheet clamped at
  both ends, snapped by rotating its ends through a linkage and reset by pulling a rod: the closest
  of the four to a tendon-driven snap jaw. PVC, abstract only, sheet size and trigger rotation
  unknown. Merge into `tip_bistable` as a `trigger` end_rotation variant of the open ribbon_pair
  form with the full text's sheet dimensions and a PETG sheet coupon with a measured snap force.
  Criteria 1 and 3.
- **blk_sea_anemone_bistable_pin_array_dome** (rank 396). A bistable dome whose snap swings a pin
  array closed; material, size and reset unknown (the cached text is the repository landing page).
  Promote as a tip with the full text and a TPU or PETG dome coupon that snaps and resets; a dome of
  40 to 90 mm may be monostable in TPU. Criteria 1, 2 (reset unknown) and 3.
- **blk_push_triggered_bistable_helical_coiling** (rank 545). A folded origami strip that coils
  around a branch when pushed (8 to 38 mm diameters, 280 g held, 5 g gripper). Folded sheet, not
  printed. Promote as a wrap tip for the spatula and bottle carry with a printed PETG crease
  pattern that keeps both stable states. Criterion 1.
- **blk_snap_through_spherical_rim_gripper** (rank 664). A snap-through spherical shell with
  per-object rim parts; drive and manufacture unknown from the abstract. Promote with the full
  text's drive (criterion 2) and a printed shell. Criteria 1 and 2.

## Rejected (15 cards)

- Actuation outside criterion 2: **blk_printed_polymer_paper_tendril_coil (6)** and
  **blk_tendril_strain_programmed_printed (10)** (Wang 2018: the grip motion is thermal release of
  print-stored strain; paper backing; filament not named), **blk_vacuum_jammed_honeycomb_conforming
  (23)** (20 kPa vacuum jamming), **blk_magnetically_latched_pla_bistable_strip (51)** (heated past
  Tg in a magnetic field), **blk_constrained_elastomer_fdm_bilayer_latch (55)** (shape-memory latch
  switched at the glass transition).
- No printed route in the material set (criterion 1): **blk_layer_groove_keyed_soft_pad_skin (24)**
  (the skin is cast silicone on an adhesive; printed grooves only key it),
  **blk_faceted_arc_curved_strip_elbow (57)** (continuous-fibre nylon laminates on a Markforged, 4.2
  to 6.3 mm thick; no snap), **blk_hard_backed_deformable_scraper_lip (69)** (an 8 um platinum wedge
  by focused-ion-beam deposition on a silicon cantilever).
- Reference does not support the mechanism (criterion 4): **blk_infill_tuned_pla_curved_strip
  (41)** (three-point bending of 500 to 1000 mm radius PLA bars; no snap, no gripper),
  **blk_filament_stroke_anisotropic_wipe_face (28)** (contact angles only, and the headline effect
  needs gas-phase fluorination).
- Outside the task set (criterion 6): **blk_hook_and_loop_strap_mounts_printed_shell (14)** and
  **blk_hook_and_loop_strap_joint_for_modules (19)** (bought hook tape closing printed shells; the
  library mounts by pins and the cloth is loose), **blk_fff_strands_keyed_into_fabric_backing (31)**
  (printing onto the cloth fixes it to the tool, against the loose-pad rule of 2026-10-16, option
  (c)), **blk_rhombus_mesh_worm_skin_with_printed (22)** (a diameter-changing locomotion sleeve; only
  the ABS vertex pieces are printed, tubes and knit are bought; no task needs it),
  **blk_interlocking_bistable_beam_snap_cascade (40)** (an energy-absorbing column; force capping on
  contact is covered by `wrist_buckle_ring` and `pad_core` buckling_post, criterion 5 as well).

## Verdict per class against brief 04

| Class | Brief target | Decided here | Verdict |
|---|---|---|---|
| (s) snap ribbons | 30 verified, 3 with FDM and a measured snap force or time | 19: 4 merged, 10 parked, 5 rejected (plus the 4 j023 parks) | Not met: one FDM build with a force (rank 52, 3 to 6 N). No new brick: the mechanism is `tip_bistable`'s clamped leaf, which gains `frame` (TPU leaf in a PLA or PETG frame), loses `pla` (5 to 21 cycles) and the print-in-state rule. No printed snap time exists in four batches. |
| (k) scrapers, corner tips | 25 verified, 3 FDM, 1 printed tool | 5 on scraping, from (k) and (r) seeds: 4 parked (15, 27, 195, 218), 1 rejected (69) | Not met; no printed scraper, squeegee or corner tip in four batches. The question is with Francis (question 19); 195 and 218 are ready as sources. |
| (h) hooks on fabric | 20 verified, 3 FDM, 1 on fabric or foam | 7: the promotion (4), 1 merged (30), 2 parked, 3 rejected | Hooks: not met (no printed hook tested on fabric). The aim, holding and picking microfibre, gets a brick by friction instead: `pad_miura` (rank 4, PLA and TPU, tested on microfibre on a UR5e). |
| (w) bristles | 20 verified, 3 FDM, 1 TPU array with a brushing measurement | 9: 6 merged (5 into `pad_bristle`, 1 into `pad_core`), 3 parked | Partly: FDM bristle routes and the raked variant `rake_deg`; still no TPU array with a brushing or wiping measurement. |
| (g) gecko FDM | 15 verified, 2 FDM | 4: 2 merged (37, 48), 1 parked (43), 1 rejected (24) | Not met for adhesion: the closest is FFF PMMA pillars without a measurement. Four batches, no FDM wedge; stop scouting it (gaps). |
| (c) biology | 50 verified, 10 FDM, 2 per group | 8: 5 merged (1, 2, 5, 21, 61), 3 rejected (6, 10, 22) | Reptiles (Python regius into `pad_scales`) and annelids (Lumbricidae setae into `pad_bristle`) reach a brick with an FDM build; birds reach `palm`. Plants (tendrils, heat-actuated) and molluscs (radula in SLA) reach none. |
| (r) rewritten seeds | 5 of 6 pairs yield | 8: 5 merged (3, 20, 29, 34, 36), 2 parked (15, 27), 1 rejected (28) | Met (6 of 6 pairs, per the summary); rp028b and rg031 produced merges, rp026b's scraper fails the FDM rule. |

## Merge variants

| Brick | Change for the cad-engineer | Cards | Parameters after |
|---|---|---|---|
| `pad_miura` | new template (above): Miura panels on a TPU hinge sheet; hinge rules from 48 and 30 | 4, 70, 48, 30 | 8 |
| `tip_bistable` | `frame` none \| pla \| petg (TPU leaf in rigid end blocks); `material` enum drops `pla`; rule: print the leaf in its return state; open variants `stop` (stop blocks) and, parked, `trigger` end_rotation and a two-way snap | 52, 60, 65, 61 | 3 |
| `pad_bristle` | `rake_deg` 0 to 40 (default 0; overhang limit of `bristles_up`); rules: bristle force about 1/L^3 in `bristle_h_mm`; coupon records layer height and speed (60.9 to 74.6 Shore A spread); strung and drawn routes are toolpaths, not parameters | 1, 17, 7, 9, 11, 13 | 6 |
| `palm` | open variant `layout` radial \| anisodactyl \| zygodactyl with `finger_count` 4 (four root pockets on the 90 mm disc to be checked) | 2 | 6 |
| `pad_core` | coupon rule: cyclic run, stiffness after 100,000 cycles (30 % loss in the source); sources for auxetic_rib and the printed PLA-TPU bond | 18, 37, 36 | 6 (unchanged) |
| `pad_plain` | rule for `infill_pct`: friction peaks at mid density in 82A TPU, do not default a friction face to solid | 20, 34 | 4 (unchanged) |
| `pad_scales` | sources: FDM nylon scale texture, FDM TPU scale sheets | 5, 21 | 3 (unchanged) |
| `pad_tread` | source: Suder 2021 tables (TPE 88 worst; knurl keeps mu as load rises) | 29 | 7 (unchanged) |
| `tip_nail_scoop` | source: integral printed nail (not adopted; press-fit stays) | 3 | 8 (unchanged) |

## Follow-ups per promoted brick

### pad_miura

- cad-engineer (plan Task 12 follow-up): `PadMiuraCAD` in `biogripper/compiler/cad/tips.py` with
  the template entry in `docs/decisions/`, a test (parameter corners valid and watertight, panel
  and hinge parts per material, row count rule), and the coupon entry in
  `hardware/calibration/coupons.yaml` for (a) to (c) above. Inputs: this entry, cards 4, 70, 48,
  30 and `blk_petg_miura_thin_fold_panel_chain`, the `PadPlainCAD` mount, the two-material
  routing of `tip_nail_scoop` on the H2D. Decide and record the rest-fold route.
- sim-engineer (Task 14b): add `pad_miura` to the tip bench with the cloth picks and the wipe
  hold on the pipe and the bowl; MJCF first as a box with friction, then as hinged panel boxes with
  the coupon's hinge stiffness.
- Coupon (Task 18): picks and holds against `pad_plain` and `pad_tread`; fold cycles to hinge
  failure.

### Merge variants (one decision entry each, as on 2026-10-20)

- cad-engineer: `tip_bistable` `frame` and the `material` range change (with the `frame: none`
  TPU snap check); `pad_bristle` `rake_deg`; `palm` four-finger `layout`. Sim-engineer: the
  `tip_bistable` coupon (snap force per `frame` and material, cycles to failure in PETG against
  120 trials per gripper) and the `rake_deg` drag test belong to the Task 18 coupon set, and the
  tip bench re-runs once the variants exist.

## Gaps for brief 05

1. Snap ribbons: four briefs, one FDM build with a force, no printed snap time. Stop scouting for
   it and measure instead: a Task 18 coupon of `tip_bistable` with `frame` pla and petg (snap force,
   snap time from video, cycles to failure). Scout only the full texts below.
2. Scrapers and corner tips: none printed in four batches. No (k) seeds until Francis answers
   question 19; if yes, the cad-engineer brick cites 195 and 218 and takes its criterion 1 from a
   printed coupon.
3. Hooks on microfibre, terry and foam: no printed hook tested on fabric in four batches. Coupon
   work (pull-out of a printed TPU and PETG hook field on the task cloth and sponge), not seeds.
4. Gecko FDM: close the class. No FDM wedge in four batches, and the features sit under the
   0.4 mm nozzle floor; `pad_tread` carries friction.
5. Miura and other folded faces on cloth: the full texts of Alebooyeh 2026 and SAE 2024
   (10.4271/2024-01-2575) for grip force; Ye 2023 (PLA panels wrapped in TPU, the secondhand fatigue
   figure); seeds for printed origami and kirigami faces handling fabric.
6. Full texts by the PDF route (still not implemented): TiBCLaG (10.1115/1.4072356), the FFF PLA
   bilayer (10.1080/17452759.2026.2618395), Fan 2020 (10.1080/15376494.2020.1834653), the wave spring
   (10.1016/j.matdes.2023.112163), Weaver and Mailen 2025 (10.1088/1361-665x/ae2554, beam geometry),
   Santos 2026 (10.1002/adem.202502854), the two-way snap (10.1109/robosoft51838.2021.9479209), and the
   batch-3 list.
7. For Francis rather than a scouting gap, adding to the 85A question of batch 3: as-printed TPU
   95A measured 60.9 to 74.6 Shore A by settings alone (rank 13), and in two friction studies the
   softer elastomer gripped less (TPE 88, rank 29) or wore more (60A, rank 34). A durometer reading
   of H2D TPU 95A coupons at our profile should come before any 85A spool is bought.
8. Plants and molluscs with FDM builds: zero promotable in four batches (tendrils are heat-driven,
   radula replicas are SLA). Seed printed radula or chiton-tooth scrapers only if question 19 opens
   a scraper brick.
9. For the orchestrator (ranking, not scouting): three of the top 16 cards (3, 15, 16) were scored
   with FDM evidence whose source never says FDM; `scout rank` could down-weight an `fdm_evidence`
   entry whose own text says the process is not named.

## Decisions

```yaml
decisions:
  # ---- promotion ----
  - card: blk_rough_face_miura_pinch_panels
    action: promote
    brick: pad_miura
    family: tip
    name: "Miura-fold panel face (PLA or PETG panels on TPU 95A hinges)"
    params:
      length_mm:  {min: 20.0, max: 50.0, default: 36.0}
      panel_mm:   {min: 8.0,  max: 18.0, default: 12.0}
      acute_deg:  {min: 35,   max: 55,   default: 40}
      panel_t_mm: {min: 1.6,  max: 3.0,  default: 2.4}
      hinge_mm:   {min: 0.8,  max: 1.6,  default: 1.2}
      hinge_t_mm: {min: 0.4,  max: 1.0,  default: 0.6}
      relief_mm:  {min: 0.0,  max: 1.2,  default: 0.4}
      material:   {enum: [pla, petg], default: pla}
    ports: {mech_in: pin2}
    printability:
      material: "panels pla or petg on the hard nozzle, hinge sheet tpu95a on the TPU nozzle, one print on the H2D"
      orientation: flat
      min_feature_mm: 0.8
      min_wall_mm: {pla: 0.8, petg: 0.8, tpu95a: 0.4}
      max_overhang_deg: 45
      notes: "contact face up, relief as top layers; hinge is a continuous TPU sheet under the panels exposed in hinge_mm gaps along the crease lines, so every PLA-TPU interface is flat and stacked with rasters at 0 deg (rank 48); panel roots keyed into the sheet (double-hook cells, rank 30); hinge at least two lines wide and two layers thick; rest fold (flat print folded by the jaw, or a TPU backing web) recorded in the template entry; coupon: 10 picks each of flat cloth, crumpled cloth and sponge with the host jaw at fixed force against pad_plain and pad_tread, folded-cloth slip under wipe shear on the 63 mm pipe and in the bowl, fold cycles to the first hinge failure; unavailable if it beats pad_plain on no pick and no hold"
    reason: "criteria 1 (PLA panels 18 x 32 x 2.4 mm with 1.2 mm TPU hinges on a Prusa i3 MK3S+, tested on microfibre, polyester, cotton and carbon fabric on a UR5e with a Hand-E; PETG Miura panels on a Bambu A1 Mini), 2 (host jaw; the paper's pneumatic bladder is a separate tool), 3 (8 params), 4 (10.1007/978-3-032-16889-4_80), 5 (no hinged-panel tip face; pad_tread is a relief, wrist_waterbomb a wrist), 6 (cloth and sponge picks; cloth hold on the pipe and in the bowl)"

  # ---- merges: pad_miura ----
  - card: blk_miura_origami_curve_adaptive_textile
    action: merge
    brick: pad_miura
    variant: "source: SAE 2024 curve-adaptive Miura pincer with living hinges pressing textile onto non-planar moulds (the batch-3 park's paper)"
    reason: "criteria 4, 5, 6 (10.4271/2024-01-2575)"
  - card: blk_pla_tpu_printed_bimaterial_bond_line
    action: merge
    brick: pad_miura
    variant: "rule for the hinge sheet: flat PLA-TPU interface, rasters aligned at 0 deg, lower layer height; fold-cycle coupon rather than lap shear"
    reason: "criteria 1, 4, 5 (10.1007/s00170-025-17099-x)"
  - card: blk_double_hook_soft_hard_printed_interface
    action: merge
    brick: pad_miura
    variant: "rule for panel roots: double-hook interlock cells, +190 % force over anti-trapezoidal and +500 to 990 % over flat (PLA FDM, hydrogel soft phase)"
    reason: "criteria 1, 4, 5 (10.1002/admt.202401081)"

  # ---- merges: pad_bristle ----
  - card: blk_backward_raked_bristle_friction_diode
    action: merge
    brick: pad_bristle
    variant: "rake_deg 0 to 40 (default 0): bristles tilted back, glide one way and dig in the other; 40 is the bristles_up overhang limit; Lumbricidae setae, TPU A70 setae-like feet"
    reason: "criteria 1 (weak), 4, 5, 6 (2303.11846, 10.1007/978-3-032-07448-5_15, 1707.04084)"
  - card: blk_raked_fdm_bristle_legs_vibration_drive
    action: merge
    brick: pad_bristle
    variant: "rake_deg (second source): raked PLA bristle legs printed separately and clipped into angled grooves of an FDM base"
    reason: "criteria 1, 4, 5 (10.1109/access.2025.3640538)"
  - card: blk_length_tuned_flat_bristle_field
    action: merge
    brick: pad_bristle
    variant: "rule for bristle_h_mm: tuft force about 1/L^3, 10 vs 11.5 mm free length switches soft to hard; 28.13 to 79.41 % cleaned at 2.5 N (nylon, PLA fixture)"
    reason: "criteria 4, 5, 6 (10.3290/j.ohpd.c_2638)"
  - card: blk_anchor_drop_printed_hairline_pile
    action: merge
    brick: pad_bristle
    variant: "print-route source: underextruded drop-and-hairline fibres 0.09 to 0.75 mm on a 0.45 mm skin; fibres under 0.2 mm detach; a toolpath, not a parameter"
    reason: "criteria 1, 4, 5 (10.14502/tekstilec.67.2024106)"
  - card: blk_z_lift_drawn_upright_printed_hair
    action: merge
    brick: pad_bristle
    variant: "source only (second card on Takahashi 2017, already a source)"
    reason: "criteria 1, 4, 5 (10.1145/3025453.3025933)"
  - card: blk_layer_height_tuned_tpu_95a_bristle
    action: merge
    brick: pad_bristle
    variant: "print rule: as-printed TPU 95A reads 60.9 to 74.6 Shore A by layer height and speed; the coupon fixes and records both"
    reason: "criteria 1, 4, 5 (10.21009/jkem.10.1.2)"

  # ---- merges: tip_bistable ----
  - card: blk_print_biased_tpu_sinusoidal_bistable
    action: merge
    brick: tip_bistable
    variant: "frame none|pla|petg: TPU leaf in rigid end blocks; snap force 6 N falling to about 3 N toward the printed-in state; rule: print the leaf in its return state"
    reason: "criteria 1, 2, 4, 5, 6 (10.1088/1361-665x/ae2554)"
  - card: blk_filament_choice_for_printed_bistable
    action: merge
    brick: tip_bistable
    variant: "material range change: drop pla (5 to 21 cycles to failure; PETG 210 to 321; TPU switch did not snap without a rigid frame)"
    reason: "criteria 1, 2, 4, 5 (10.30574/ijsra.2024.13.2.2230)"
  - card: blk_preshaped_curved_beam_with_stop_blocks
    action: merge
    brick: tip_bistable
    variant: "source and open variant stop: stop blocks fix positions and holding force; FDM builds depart from the analytic snap force"
    reason: "criteria 1, 4, 5 (10.1007/s12213-019-00113-3)"
  - card: blk_venus_flytrap_bistable_snap_lobe
    action: merge
    brick: tip_bistable
    variant: "source only (second card on Wermelink 2025); the 100 to 500 ms closure is the plant's, not the print's"
    reason: "criteria 1, 4, 5 (10.1007/978-3-032-07448-5_16)"

  # ---- merges: pad_core ----
  - card: blk_fff_tpu_cellular_lamella_fatigue_array
    action: merge
    brick: pad_core
    variant: "coupon rule: cyclic run; FFF TPU lattices lost 30 % stiffness and 50 % absorbed energy after 100,000 cycles at 2 Hz"
    reason: "criteria 1, 4, 5 (10.1088/2053-1591/add4ce)"
  - card: blk_tpu_re_entrant_auxetic_lattice_backing
    action: merge
    brick: pad_core
    variant: "source for core auxetic_rib: re-entrant, hexagonal and square TPU lattices ranked at one volume fraction (FFF)"
    reason: "criteria 1, 4, 5 (10.1177/14644207251345055)"
  - card: blk_bonded_tpu_skin_on_rigid_brick
    action: merge
    brick: pad_core
    variant: "joining source: PLA shell around TPU core in one multi-extruder print; glued FDM TPU 2.6 N/mm peel as the fallback"
    reason: "criteria 1, 4, 5 (10.3390/ma15072364, 10.1038/s41598-025-32559-w)"

  # ---- merges: pad_plain ----
  - card: blk_infill_density_tuned_tpu_friction_face
    action: merge
    brick: pad_plain
    variant: "rule for infill_pct: 82A TPU friction peaks at mid density (0.465 at 100 %, 1.002 at 50 %, 0.504 at 10 % gyroid); do not default a friction face to solid"
    reason: "criteria 1, 4, 5, 6 (10.3390/futuretransp5040184)"
  - card: blk_infill_tuned_compliance_tpu_friction
    action: merge
    brick: pad_plain
    variant: "infill_pct (second card, same 82A data): 60A grips most and wears most, 95A grips less and resists wear"
    reason: "criteria 1, 4, 5 (10.3390/futuretransp5040184, 10.3390/coatings15010084)"

  # ---- merges: pad_scales ----
  - card: blk_ball_python_ventral_scale_fibril_tread
    action: merge
    brick: pad_scales
    variant: "source: deterministic snake-scale texture printed in nylon on a filament printer, lower friction than stochastic surfaces; Python regius"
    reason: "criteria 1, 4, 5 (10.1088/2051-672x/abe211, 10.1016/j.promfg.2019.06.116)"
  - card: blk_overlapping_scale_shingle_fdm_skin
    action: merge
    brick: pad_scales
    variant: "print-route source: overlapping-scale sheets in TPU, ABS and PLA by FDM, tiled with tuned Z-offset and seams; no friction measured"
    reason: "criteria 1, 4, 5 (10.1186/s40691-026-00460-3)"

  # ---- merges: tip_nail_scoop, palm, pad_tread ----
  - card: blk_printed_rigid_tip_nail_prying_flat
    action: merge
    brick: tip_nail_scoop
    variant: "source only: nail printed integral with the backing (Onyx, Markforged; not FDM evidence), protrusion 1 to 5 mm, at least 1000 cycles; press-fit nail stays"
    reason: "criteria 4, 5, 6 (10.1109/iros60139.2025.11247777, 10.1109/icra57385.2026.11696803)"
  - card: blk_anisodactyl_and_zygodactyl_claw_digits
    action: merge
    brick: palm
    variant: "open variant layout radial|anisodactyl|zygodactyl with finger_count 4 (3 forward at 45 deg plus 1 rear at 135 deg, or 2 and 2 at 90 deg)"
    reason: "criteria 1 (ABS on a Fortus 250mc), 2, 4, 5, 6 (10.3390/biomimetics9040195); Falconiformes, Psittaciformes"
  - card: blk_knurled_tpu_friction_insert
    action: merge
    brick: pad_tread
    variant: "source: Suder 2021 tables; TPE 88 the worst elastomer, knurled TPU keeps 0.69 to 0.79 as grip force rises"
    reason: "criteria 1, 4, 5 (10.17973/mmsj.2021_12_2021127)"

  # ---- parks ----
  - {card: blk_tpu_leaf_spring_impact_snap_through, action: park, reason: "criteria 1 and 3: source says only 3D printed in PLA and TPU, no snap or trigger force, a six-panel gripper; promote the TPU leaf-spring trigger as a tip_bistable variant with the process named and a measured trigger force"}
  - {card: blk_fff_pla_bilayer_bistable_shell, action: park, reason: "criteria 1 and 6: bistability decays with cycling, no snap force or time; merge into tip_bistable with a cycle count at which a PETG or PLA shell still snaps"}
  - {card: blk_notch_latched_pre_bent_pla_beam_pack, action: park, reason: "criterion 6: TiBCLaG latch, same paper as the batch-3 park blk_non_snapping_i_beam_trigger_latch; 21.6 N is a design target; promote if a powered-hold budget shows servo heating on the instrument pairs"}
  - {card: blk_rod_pulled_monolithic_compliant_grasper, action: park, reason: "criteria 1 and 3: jaw dimensions and forces beyond the fetched text, PLA at 15 % infill; promote as a tendon-opened spring-closed pinch tip with the full text's jaw force and a PETG coupon"}
  - {card: blk_coupled_double_curved_beam_snap_cell, action: park, reason: "criteria 1 and 3: unnamed composite filament, no body text; merge as a second tip_bistable frame source with the full text's h', l', g' ranges"}
  - {card: blk_pseudo_mechanism_quad_multistable_cell, action: park, reason: "criteria 1 and 6: Filaflex quads, printer not named, no snap force, no task use; promote with a measured force and a tip or wrist use"}
  - {card: blk_two_way_snap_through_compliant_finger, action: park, reason: "criterion 1: process unstated, abstract only (j023 Push-On Push-Off hit); merge into tip_bistable as a two-way variant with force curves and a stated FDM build"}
  - {card: blk_serial_von_mises_truss_snap_through, action: park, reason: "criteria 1 and 6: process unstated, no force; promote as an in-line force cap with a PETG unit whose transition forces are measured"}
  - {card: blk_serial_von_mises_snap_through_truss, action: park, reason: "criteria 1 and 6 (same paper as blk_serial_von_mises_truss_snap_through)"}
  - {card: blk_4d_printed_wave_spring_return, action: park, reason: "criteria 1 and 6: filament and stiffness unknown (cached text unreadable); promote with a PETG or TPU load-deflection curve and a preload use beside return_strip"}
  - {card: blk_impact_loaded_printed_clipper_guard_comb, action: park, reason: "criteria 1 and 6: same paper as the batch-3 comb park (PLA teeth broke, ABS survived); parked comb class"}
  - {card: blk_ferromagnetic_fdm_hair_brush_array, action: park, reason: "sensing, until the G1 sensing decision (same paper as the batch-3 sensing parks); magnetic drive is not a criterion-2 actuation"}
  - {card: blk_dual_extrusion_tpu_e_tpu_mesh_face, action: park, reason: "sensing, until the G1 sensing decision; conductive TPU outside the material set"}
  - {card: blk_reciprocating_residue_gathering_scraper, action: park, reason: "criteria 1 and 3: source never says FDM (worker flagged), vehicle-scale linkage; a source for a scraper brick if question 19 opens one, not its evidence"}
  - {card: blk_compliant_bowl_rim_inside_corner_wedge, action: park, reason: "criterion 1: no printed tip; source for the engineered corner tip if Francis answers question 19 of 2026-10-20 yes"}
  - {card: blk_conformal_inside_corner_wedge_tip, action: park, reason: "criterion 1: no printed tip (t/R 0.2 to 0.8 corner-fit rule); source for the engineered corner tip if Francis answers question 19 yes"}
  - {card: blk_rhombic_bulge_texture_for_wet_sliding, action: park, reason: "criteria 1 and 6: process unstated, lowers wet friction (wrong sign for grip); a face candidate for a squeegee or scraper tip if question 19 opens one"}
  - {card: blk_printed_pla_hook_retaining_a_loop, action: park, reason: "criterion 6: printed PLA cord hook, no fabric test; promote with a printed TPU or PETG hook's pull-out force on microfibre or terry"}
  - {card: blk_recoverable_pla_tpu_printed_hooks, action: park, reason: "criteria 1 and 6: process unstated, no force; same unpark evidence as blk_printed_pla_hook_retaining_a_loop"}
  - {card: blk_fff_sub_millimetre_micropillar_contact, action: park, reason: "criteria 1 and 6: FFF PMMA pillars, no adhesion or friction; promote as a pad_tread pattern with a TPU 95A pillar field and a friction reading on cloth"}

  # ---- rejections ----
  - {card: blk_printed_polymer_paper_tendril_coil, action: reject, reason: "criterion 2: grip motion is thermal release of print-stored strain; paper backing, filament not named"}
  - {card: blk_tendril_strain_programmed_printed, action: reject, reason: "criterion 2 (same paper as blk_printed_polymer_paper_tendril_coil)"}
  - {card: blk_vacuum_jammed_honeycomb_conforming, action: reject, reason: "criterion 2: vacuum jamming at 20 kPa"}
  - {card: blk_magnetically_latched_pla_bistable_strip, action: reject, reason: "criterion 2: snaps when heated past Tg in a magnetic field"}
  - {card: blk_constrained_elastomer_fdm_bilayer_latch, action: reject, reason: "criterion 2: shape-memory latch switched at the glass transition"}
  - {card: blk_layer_groove_keyed_soft_pad_skin, action: reject, reason: "criterion 1: the skin is cast silicone on an adhesive; the printed grooves only key it"}
  - {card: blk_faceted_arc_curved_strip_elbow, action: reject, reason: "criterion 1: continuous-fibre nylon laminates on a Markforged, 4.2 to 6.3 mm; no snap"}
  - {card: blk_hard_backed_deformable_scraper_lip, action: reject, reason: "criterion 1: 8 um Pt wedge by focused-ion-beam deposition on a Si cantilever"}
  - {card: blk_infill_tuned_pla_curved_strip, action: reject, reason: "criterion 4: three-point bending of 500 to 1000 mm radius PLA bars; no snap, no gripper"}
  - {card: blk_filament_stroke_anisotropic_wipe_face, action: reject, reason: "criterion 4: contact angles only; the effect needs gas-phase fluorination"}
  - {card: blk_hook_and_loop_strap_mounts_printed_shell, action: reject, reason: "criterion 6 (and 1): bought hook tape on a printed prosthetic shell; bricks mount by pins and the cloth is loose"}
  - {card: blk_hook_and_loop_strap_joint_for_modules, action: reject, reason: "criterion 6 (and 1): bought hook tape closing printed shells; no task needs a strap joint"}
  - {card: blk_fff_strands_keyed_into_fabric_backing, action: reject, reason: "criterion 6: printing onto the cloth fixes it to the tool, against the loose-pad rule (decision 2026-10-16, option (c))"}
  - {card: blk_rhombus_mesh_worm_skin_with_printed, action: reject, reason: "criterion 6 (and 1): diameter-changing locomotion sleeve, only ABS vertices printed; no task needs it"}
  - {card: blk_interlocking_bistable_beam_snap_cascade, action: reject, reason: "criteria 6 and 5: energy-absorbing column; contact force capping is covered by wrist_buckle_ring and pad_core buckling_post"}
```

## Batch summary (for `#show-and-tell`; no restricted card)

Batch 4 (gap brief, 117 seeds): 433 verified cards, 59 decided plus the 4 open j023 cards of
batch 3: 1 promoted, 23 merged into 9 bricks, 24 parked, 15 rejected; 374 left verified without
a decision.

New brick: `pad_miura` (tip), a fingertip face of PLA or PETG Miura-ori panels on a TPU 95A hinge
sheet that folds to the surface under the jaw's squeeze. Source: a printed PLA/TPU Miura face that
picked microfibre, cotton, polyester and carbon fabric on a UR5e (Alebooyeh 2026), the same arm and
the same cloth-pick task as ours; its grip force is unmeasured, so the coupon decides.

The snap class gets no new brick but a better `tip_bistable`: a TPU leaf held in a PLA or PETG
frame (the one FDM snap build with a force, 3 to 6 N), PLA dropped (5 to 21 cycles to failure
against 210 to 321 for PETG) and the rule to print the leaf in the state it returns to. Raked
bristles from earthworm setae join `pad_bristle`; snake-scale FDM prints join `pad_scales`; a
four-digit bird-foot palm layout joins `palm`.

Still empty after four briefs: a printed scraper or corner tip (with Francis, question 19), a
printed hook tested on cloth, a TPU bristle array with a brushing measurement, an FDM gecko wedge,
and a printed snap time. Those are coupon work now, not scouting.
