# Promotions, scouting batch 3 (2026-10-20)

Dispatch 2 of `/scout-bricks` for batch 3. Decided by the brick-curator (Claude Opus 5.5) for
the Fable orchestrator, 2026-10-20 06:05 to 06:15. Inputs: `experiments/scout/batch-03/ranked.csv`
(665 verified cards), `experiments/scout/batch-03/summary.md`, `experiments/scout/brief-03.md`,
the card files under `experiments/scout/batch-03/cards/`, the 34 bricks in `grammar/bricks/`,
`docs/decisions/2026-10-14-promotions-batch-01.md` (with the addendum of 2026-10-17: card-level
decisions are the curator's), `docs/decisions/2026-10-15-promotions-batch-02.md`,
`docs/decisions/2026-10-16-wiping-loose-pad.md`,
`hardware/servos.yaml` and `scratchpad/circular/README.md` (main checkout).

Cards decided: 89. They are the top 40 of `ranked.csv`; the 15 best-ranked cards below rank 40
of each of class (a) stiffness switching (seeds j), class (b) adhesion and friction without
vacuum (seeds g) and class (c) insect, plant, reptile and mollusc mechanisms (seeds b), because
the ranking rewards FDM evidence and leaves the biology classes below the cut; and four more
class (a) cards read for the stiffness-switching question (ranks 101, 114, 177, 235). The other
576 verified cards stay `verified` without a decision.

Criteria (brief-03, criteria section, as in batches 1 and 2): 1 printable at 5 to 150 mm in TPU
95A, PETG or PLA with a resolved printed reference or a plain mechanical argument; 2 tendon,
Dynamixel servo from `hardware/servos.yaml`, passive or host-jaw actuation, no pneumatics, SMA or
EAP; 3 at most eight parameters for one build123d template; 4 a resolved reference for the
mechanism; 5 not a duplicate (a variant is a merge); 6 relevance to the task set. Added for batch
3: classes (b) and (d) need FDM evidence for `promote`, and every card names organism and body
part (or "none" and the device part). All references named below were resolved by `scout verify`.

Task set for criterion 6 (`assets/tasks/README.md`, 12 pairs): wiping a flat tile, a concave
bowl, a convex 63 mm pipe and an inside corner with a microfibre cloth folded in eight (50 x 100 x
5.6 mm, `tasks.PAD_FOLD = "eight"`) that the gripper first picks up loose (decision 2026-10-16,
option (c): no pad-holder brick); carrying a 50 mL tube, a 90 mm petri dish, a 250 mL bottle and a
spatula through a fixed brush station; picking a flat and a crumpled cloth, a sponge and a dish
brush.

## Counts

| Action | Cards |
|---|---|
| promote | 1 (1 new brick) |
| merge | 39 (into 12 bricks, one of them the new one) |
| park | 30 |
| reject | 19 |
| decided | 89 |
| left verified without a decision | 576 |

No card in the batch is restricted.

## The two empty classes

### Stiffness switching: no new brick; the mechanism already has one

The coverage count of 2026-10-17 (0 of 69 stiffness-switching cards source a brick) is a fact
about the batch-2 cards, not about the library. The library has had a tendon-triggered stiffness
switch since batch 0: `jamming_string` (beaded-string jamming joint, arXiv 2502.04190, status
`available`, CAD template `JammingStringCAD`). The batch-2 stiffness cards were vacuum, pneumatic
or unprinted and could not merge into it.

Batch 3 found the printed evidence. Four FDM cards in this batch are tendon-tension jamming of
printed beads, which is the `jamming_string` mechanism, so criterion 5 makes them merges, not a
new brick: Walker and Giorgio-Serchi 2024 (PLA beads at 15 % infill with TPU 95A spring-centred
hinges, 30 N per tendon holds 1 kg at the tip, beads offset 90 deg for spatial bending; ranks 50
and 82) and Westermann 2025, the paper the brick was built from (PLA phalanges with TPU 83A
collars, stiffness 0.48 to 1.95 N m/rad over 1 to 80 N, residual slip gone above about 20 N;
ranks 58 and 114). The brick gains three parameters for the cad-engineer (`spacer`, `offset_deg`,
`collar`) and stays within eight.

The other stiffness routes do not support a brick yet:
- Bistable snaps: the bistable tip exists (`tip_bistable`). The printed PETG or PLA snap ribbon
  the brief asked for is still missing: the Xiong 2023 ribbons (ranks 16, 38) are laser-cut PETG
  sheet with only the clamping panel printed; Zolfagharian 2025 (rank 101) is FFF but abstract
  only, filament and snap force unknown. The Xiong cards and the FDM flytrap lobe (rank 85) merge
  into `tip_bistable`.
- Tooth-ring locking cells (PLC, Zhou 2025, ranks 177 and 235): the strongest new mechanism in
  the class (tendon pull engages teeth, 9.5 times stiffness per unit, overload releases instead
  of breaking), but printed in SLA resin with hand-finished faces and a 0.2 mm radial clearance.
  Parked; a PETG or PLA print holding that clearance would promote it as a `lock` brick.
- Joule-heated PLA joints (rank 55) and the PCL tendril core (rank 87) switch by heating, which
  criterion 2 excludes. Every layer-jamming and fibre-jamming card in the class still needs
  vacuum (criterion 2).

### Adhesion and friction without vacuum: one brick, for friction, not for adhesion

Promoted: `pad_tread`, a printed TPU 95A pad whose face carries a knurl, a hexagonal
cell-and-channel relief or directional ridges. The decisive card is
`blk_knurled_tpu_friction_insert_face` (rank 41, Suder 2021): FDM-printed knurled TPU inserts in
a printed PLA jaw raised the friction coefficient from 0.15 to 0.21 (plain PLA) to 0.69 to 0.79,
with no slip in 500 cobot cycles. Six more class (b) cards merge into it (honeycomb and tyre-rib
friction ladder 0.30, 0.46, 0.55; tree-frog hex channels printed in FDM; layer-ridge anisotropy;
shark riblet ranking; replaceable soft jaw inserts). This brings frogs (Ranidae, Hylidae) and
sharks into a brick for the first time.

What does not get a brick is adhesion in the strict sense. In three batches no gecko wedge,
mushroom cap or seta array has been FDM-printed; the class (b) cards with such geometry are
moulded, cast or SLA, and their features (0.1 mm and below) are under the 0.4 mm nozzle floor.
The tree-frog wet-adhesion effect survives only as drainage channels, which `pad_tread` carries.
Promote an adhesive brick only with an FDM-printed microstructure and a pull-off or shear
measurement on the task media.

## Promoted (1 new brick)

### blk_knurled_tpu_friction_insert_face (rank 41, g016): promote as `pad_tread`

Family `tip`. A TPU pad on the standard `pin2` tip mount whose contact face carries a printed
relief. The relief concentrates normal load on lands that plough the counterface, adding a
deformation term to friction (Suder 2021); open channels between the lands drain liquid and
debris so the lands keep touching on wet tubes and dishes after the brush station (tree-frog
toe pads; Naat 2022, 2025, FDM-printed hex relief); ridges laid across the stroke grip and ridges
laid along it glide (Ficzere 2024: Ra 11.9 um across against 0.8 um along a printed face).
Criterion 6: holding the folded cloth under the wipe's shear and peel, and carrying the tube,
dish and bottle through the brush station without slip. The organism field is honest ("none",
device part; primate friction ridges as the analogue); the biology comes from the merged frog,
bear and shark cards.

Parameters (7): `length_mm` 10 to 40 (default 20, the pad_plain range extended to the 40 mm
inserts); `pattern` knurl | hex_channel | ridge (default knurl); `pitch_mm` 1.2 to 8.0 (lands
plus channel, default 2.4, multiples of 0.4 mm lines; knurls and ridges near 1.2 to 3, hex cells
up to 7.5 as in the honeycomb pads); `relief_mm` 0.4 to 1.6 (land height above the channel floor,
default 0.8, at least two 0.2 mm layers); `contact_frac` 0.3 to 0.9 (land area over nominal face
area, default 0.6; friction rose with this fraction from 25 to 100 % in fingertip tribometry);
`direction_deg` 0 to 90 (ridge or knurl axis to the finger's long axis, default 90, across the
stroke); `material` tpu95a.

Printability contract: TPU 95A, printed flat with the contact face up so the relief is top
layers and perimeters; lands at least 0.8 mm wide (two lines); relief at least 0.4 mm; at least
four solid layers under the relief, because a sparse infill directly under a friction face made
friction fluctuate in printed PETG inserts (rank 14) while the dense-skin TPU discs of rank 53
gave a stable reading. Coupon before the archive (Task 18): sliding friction of each pattern,
across and along `direction_deg`, against the microfibre cloth, the 50 mL PP tube and a wet
polystyrene petri dish at the pad's working normal load, against `pad_plain` at the same load.
The brick goes `unavailable` if no pattern beats `pad_plain` on any medium. The 0.69 to 0.79
coefficient is TPU 30D on steel; 95A on cloth is unmeasured.

What the cad-engineer needs: the `pin2` mount and outline of `PadPlainCAD`; three relief
generators over the face (crossed V-ridges for knurl, a hexagonal land grid with channels for
hex_channel, parallel ridges for ridge), each set by `pitch_mm`, `relief_mm` and `contact_frac`
and rotated by `direction_deg`; a test and a coupon entry; MJCF as a box with the friction
coefficient from the coupon. The sim-engineer adds it to the tip bench.

Criteria: 1 (TPU 30D inserts on a Prusa i3 MK3S with a Flexion extruder, PLA jaw carriers;
tree-frog hex relief in FDM polycarbonate at 0.2 mm nozzle), 2 (passive, on the host jaw or a
finger), 3 (7), 4 (10.17973/mmsj.2021_12_2021127), 5 (`pad_plain` is smooth with core variants;
`pad_scales` is overlapping scales; no brick carries a relief with drainage), 6 (cloth hold under
wipe shear; instrument carry through the brush station).

## Merged (39 cards into 12 bricks)

Grouped by target brick. Every variant or rule is a template change for the cad-engineer with
its own decision entry (CLAUDE.md hard rule); `apply_decisions` only adds the card to `sources`.

### pad_tread (6): the new brick's other sources

- **blk_honeycomb_pad_face_true_contact_friction (21)**. Pattern `hex_channel`: a friction ladder
  from one process (SLM steel, 2 mm elements): plain 0.30, extended honeycomb 0.46, tyre-like ribs
  0.55; friction rising with contact-area fraction from 25 to 100 % (fingertip tribometry);
  biology Ranidae footpads and Ursidae paw papillae. FDM evidence is the TPU lattice pads, not a
  printed footpad. Criteria 1, 4, 5, 6.
- **blk_tree_frog_hexagon_channel_fdm_tread (74)**. Pattern `hex_channel`: the hex cell and
  channel relief printed in FDM (Raise3D Pro2, 0.2 mm nozzle, 0.1 mm layers); sets the print floor.
  The 283 % gain is bonded-joint shear, not dry grip (the card says so). Criteria 1, 4, 5.
- **blk_layer_ridge_directional_friction_face (56)** and
  **blk_print_ridge_directional_friction_tread (57)**. Pattern `ridge` and `direction_deg`: the
  as-printed groove field is 15 times rougher across than along; build angle and layer height
  rank first. Roughness, not friction, was measured. Criteria 1, 4, 5.
- **blk_shark_riblet_directional_friction_facing (30)**. Pattern `ridge`: riblet texture gave the
  highest friction of five printed bio-textures in pin-on-disc (SLA; Selachimorpha denticles).
  Source only. Criteria 4, 5, 6.
- **blk_printed_soft_friction_jaw_insert (49)**. The insert format and the grip-against-wear
  trade: TPU 60A gripped most and wore most, 95A gripped less and resisted wear. Criteria 1, 4, 5.

### pad_plain (8)

- **blk_tpu_auxetic_rib_conformal_liner (10)**. Second card on Tawk 2022 for the batch-2 `core`
  auxetic_rib variant; adds the one-step print recipe (NinjaFlex, 0.1 mm layers, 4 shells, no
  supports). Criteria 1, 4, 5, 6.
- **blk_spring_array_thin_sheet_tpu_pad (17)** and **blk_printed_tpu_pad_over_pla_jaw (13)**.
  Third and fourth InstaGrasp cards: lamella core 0.4 mm sheets, push-fit 3 mm pins, 86,575 curls
  with only the servo gears failing. Source only. Criteria 1, 4, 5.
- **blk_microfoamed_fdm_lattice_pad_body (12)** and
  **blk_rebounding_graded_tpu_lattice_backing (34)**. Lattice core: five FDM cell families span
  0.06 to 5.23 MPa at one outer shape (TPU at 10 % infill); TPU90 auxetic lattices at porosity 55
  to 70 % and wall 1.0 to 1.6 mm with rebound metrics. The foamed filaments stay outside the
  material set. Criteria 1, 4, 5.
- **blk_buckling_gated_printed_tpu_post_array (25)**. Variant `core` buckling_post: a pillar
  inside a folded wall carries load until it buckles, then the wall takes over; stiffness 1.75 to
  100 N/mm by pillar diameter (1 to 2 mm), wall thickness and fold angle, printed in NinjaTek
  Cheetah 95A on a dual-nozzle FDM machine. For wiping it caps contact pressure when the arm
  overshoots, the pad-scale version of `wrist_buckle_ring`. Criteria 1, 2, 4, 5, 6.
- **blk_foamed_tpu_infill_independent_friction (53)**. Second source for the batch-2
  `face_infill_pct` (98A TPU 1.174 at 10 % gyroid to 0.371 at 100 %), with print settings. The
  foamed 70A half stays parked with blk_foamed_tpu_stable_friction_wiping_skin. Criteria 1, 4, 5.
- **blk_solid_skin_over_sparse_infill_grip_face (14)**. Rule for `face_infill_pct`: a minimum
  solid skin over sparse infill; 30 % hexagonal PETG under the face gave tearing and fluctuating
  friction. Criteria 1, 4, 5.

`pad_plain` now carries seven core or skin variants from three batches. The cad-engineer should
split it (for example a core brick and a skin brick) rather than exceed eight parameters, and say
which in the template entry.

### pad_bristle (6)

- **blk_string_drawn_fdm_bristle_field (1)** and **blk_drag_strung_single_root_bristle_field (7)**.
  FDM print evidence for bristles (Laput 2015; Takahashi 2017, 2019): strands 0.08 to 0.4 mm drawn
  by metered extrusion, 32 deg nozzle clearance. The strung route is a toolpath, not build123d
  geometry, so it cannot be a template parameter; it is recorded as a source and as a print-route
  question for the cad-engineer and the slicer wrapper. All evidence is PLA or ABS; TPU stringing
  is the least controllable. Criteria 1, 4, 5, 6.
- **blk_bridged_bristle_tuft_freed_by_cutting (31)**. Second card for the existing
  blk_long_span_bridged_brush_tuft: print bridged, cut one end, heat-curl. Source only. Criteria 1,
  4, 5.
- **blk_raster_steered_printed_tpu_bristle (29)**. Print rule: in TPU 95A cantilevers (Ender 3 V2)
  raster angle sets stiffness and transverse rasters fail early. With `orientation: bristles_up`
  the layer planes lie across the bending direction, so the coupon must check bristle root
  fatigue. Criteria 1, 4, 5.
- **blk_gap_sized_conical_bristle_interference (2)**. Rule: for gap cleaning the bristle envelope
  is 1.25 to 1.71 times the gap; cleaning plateaus after 5 to 9 strokes (interdental brushes,
  Kim 2022). For the inside-corner pair. The Homo sapiens organism is the cleaned site, not the
  mechanism's owner. Criteria 4, 5, 6.
- **blk_softer_bristles_clean_better_while (6)**. Rule: bristles stiffer than the counter-surface
  abrade it; softer bristles load the whole concave profile. Bounds `bristle_d_mm` against the
  printed parts and tiles they brush. Criteria 4, 5, 6.

### jamming_string (4): the stiffness switch

- **blk_tendon_jammed_vertebral_bead_column (50)** and **blk_sprung_bead_chain_that_tendon_jams
  (82)**. Variant `spacer` none|sprung_hinge and parameter `offset_deg` 0|90: two TPU 95A
  spring-centred hinges per bead pair hold the faces apart while the tendons are slack (free state
  without friction), all-tendon tension compresses them until the PLA beads jam; consecutive beads
  at 90 deg bend in two planes (Walker and Giorgio-Serchi 2024: beads 26 x 38 mm, 15 % infill, 30 N
  per tendon, 1 kg at the tip). The vertebral framing is the scout's abstraction. Criteria 1, 2, 4,
  5, 6.
- **blk_tension_jammed_compliant_tpu_knuckle (58)** and **blk_tendon_jammed_compliant_bead_hinge
  (114)**. Variant `collar` none|tpu: compliant TPU collars on the bead faces keep elastic give in
  the jammed state, 0.48 to 1.95 N m/rad over 1 to 80 N; at least 20 N pretension to avoid slip;
  60A printed badly, 95A needed large forces, 83A was the compromise (Westermann 2025, the brick's
  own source paper). With TPU 95A the coupon must measure the stiffness gain per newton; an XL330
  on a 6 mm horn pulley stalls near 87 N (0.52 N m), enough for the 20 N floor. Criteria 1, 2, 4,
  5.

### route (4)

- **blk_bolted_cable_guide_nodes_on_tendon (8)**. Variant `guide` hole|boss|screwed_node: guide
  pieces screwed on the outside of each segment so a worn guide is replaced without reprinting the
  finger (Al-Hadithi 2026, PLA guides, nylon cord). The Homo sapiens organism is the scout's
  framing of a printed gripper. Criteria 1, 2, 4, 5.
- **blk_neutral_line_tendon_precompression (100)**. Rule: route distal tendons down the axis of
  the proximal segments and break out only at the segment they bend; proximal drift fell from
  6.55 to 15.86 mm to 0.53 to 5.52 mm, and to 0.09 to 0.23 mm with the chain jammed (Walker 2024,
  PLA and TPU 95A). Pairs with the `jamming_string` merges. Criteria 1, 2, 4, 5, 6.
- **blk_functionally_graded_hard_soft_tendon (20)** and **blk_agonist_antagonist_tendon_graded_finger
  (46)**. Sources for the batch-2 `antagonist` variant (co-tension raises stiffness; 10,000 cycles
  without interface failure). The in-nozzle intermixer is not available on the H2D, so the graded
  body itself is not carried. Criteria 2, 4, 5.

### tip_bistable (3)

- **blk_prestressed_ribbon_snap_pinch_cloth_cusp (16)** and **blk_bistable_snap_pinch_gathers_fabric_cusp
  (38)**. Variant `form` leaf|ribbon_pair: two prestressed ribbons pin-locked a prestress distance
  apart (20 to 40 mm), t 0.38 to 1.52 mm, 15 mm wide; closes 86 mm of span in 46 ms and holds cloth
  at 0.5 to 1.3 N unpowered; a cloth cusp lifts once pinch force and lining friction exceed the
  fabric's Euler load. Ribbons were laser-cut PETG, so the coupon must print a PETG ribbon with
  radiused corners (cracking starts there). Second and third sources after the merged batch-1
  twin. Criteria 2, 4, 5, 6 (1 only for the PLA panel).
- **blk_flytrap_lobe_fdm_printed_in_tpe (85)**. FDM evidence for the leaf: tapered 0.90 to 1.30 mm
  and constant 0.93 mm lobes in Fiberflex 40D on a Prusa MK4; bio-proportional thicknesses were
  not bistable. Input to the `snap_n` thickness law (0.6 to 1.5 mm) the Task 18 coupon calibrates.
  Dionaea muscipula, the batch's one plant card that reaches a brick. Criteria 1, 4, 5.

### flexure (2)

- **blk_print_in_place_notched_tarsal_chain (42)** and **blk_insect_tarsus_pad_finger_chain (60)**.
  Source for the batch-2 `monolithic` variant: a five-segment notch-jointed TPU chain printed in
  place, tendon-closed, self-returning, in three sizes (Paderon 2025, insect tarsus). Abstract
  only; no species, and the pads are bought adhesive. First insect card in `flexure`. Criteria 1,
  2, 4, 5.

### pad_microspine (2)

- **blk_print_pause_hinged_microspine_array (81)**. Source for the pause-and-insert route: spines
  trapped at a mid-print pause in a TPU 95A hinge carrier, two stacked rows (Ervin 2025; Lepidoptera
  larvae and Blattodea). Criteria 1, 2, 4, 5.
- **blk_independently_sprung_hook_array_foot (62)**. Source for `steel_insert` and the
  independent-hook rule: seven sprung steel hooks in barrier-separated runners on an arc PLA sole
  held 2.4 kg on rough walls; tying the hooks together lost grip (Jodah 2025; Felis catus claws,
  a mammal filed under class (c) by its seed). Still rock, not cloth. Criteria 1, 4, 5.

### log_spiral, wrist, ratchet, pad_scales (1 each)

- **blk_tapered_tpu_disc_spine_tendon_backbone (9) into `log_spiral`**. Fourth card on Hansen 2026
  (arXiv 2603.19124); adds nothing beyond the TPU FDM backbone already sourced. Criteria 1, 2, 4, 5.
- **blk_clock_spring_as_the_tendon_antagonist (61) into `wrist`**. Variant `return` clock_spring:
  a bought steel clock spring as the antagonist of a single tendon, rest torque set by pretension
  turns, one stiffness step above and below shipped (WristExo, PLA on a Flashforge Creator 4,
  10.66 to 13.2 N mm/deg). Second card after blk_spring_return_single_tendon_wrist. Criteria 1, 2,
  4, 5.
- **blk_resettable_perching_tendon_lock_ratchet (89) into `ratchet`**. Variant `release`
  none|cable_pawl: a spring pawl pulled off by a cable makes the lock releasable on command (Broers
  and Armanini 2024; 29 teeth, flank 18.3 deg, trigger 1.6 to 2.6 N). The wheel was aluminium and
  the housing DLP; a PETG wheel is the coupon risk. Aves digital tendon lock. Criteria 2, 4, 5.
- **blk_fish_scale_shingle_micro_papillae_tread (94) into `pad_scales`**. Source: an imbricated
  fish-scale relief printed in FDM polycarbonate (Naat 2022, 2025; Actinopterygii); bonded shear,
  not friction, was measured. Criteria 1, 4, 5.

## Parked (30 cards)

### Stiffness switching without an FDM build (5)

- **blk_tendon_driven_interlocking_tooth_ring (177)** and **blk_tendon_clamped_interlocking_tooth_ring
  (235)**. Tooth-ring locking cells (PLC, Zhou 2025, TRO): SLA resin, hand-finished faces, 0.2 mm
  clearance. Promote as a `lock` brick with a PETG or PLA print of one cell that holds the
  clearance and shows the stiffness ratio. Criterion 1.
- **blk_load_carrying_fff_printed_bistable_snap (101)**. FFF bistable strip, abstract only,
  filament and snap force unknown. Promote into `tip_bistable` as a ribbon source with the full
  text. Criteria 1 and 3 open.
- **blk_bistable_arch_engage_disengage_link_lock (98)**. An in-line bistable coupler that makes a
  compliant link rigid or free; printed in Onyx (chopped-fibre nylon), no dimensions. Promote
  with a PETG print and the arch geometry. Criteria 1 and 3.
- **blk_non_snapping_i_beam_trigger_latch (96)**. A notch latch over stored beam strain (PLA on a
  Bambu P1S, full parameters); a hand tool. Our servos hold under power, as for the parked worm
  hub of batch 2; promote if a powered-hold budget shows servo heating on the instrument pairs.
  Criterion 6.

### Kerf structures (2)

**blk_kerf_cut_pattern_graded_bending_skin (72)** and **blk_kerf_shell_with_tpu_friction_skin
(64)**. Both rest on one abstract (Okundaye-Santos 2025): kerf-cut PLA walls with TPU over the
contact points. No brick holds this and it would be a template of its own, but the cell geometry
and any stiffness or friction number are missing. Promote with the full text (cell shape,
density, ligament width) and a printed coupon's bending stiffness. Criteria 1 and 3 open.

### Sensing, until the G1 sensing decision (4)

blk_conductive_tpu_lattice_self_sensing (19; TPU/MWCNT filament, outside the material set,
unrefereed SSRN paper), blk_printed_ferromagnetic_hair_with_touch (23) and
blk_iron_filament_printed_hair_bristle_array (39) (Kamata 2023: conductive and iron-filled hair,
roots cast in resin; magnetic steering is not a criterion-2 actuation),
blk_hinged_motor_tendon_spool_with_load_cell (97; hinged motor as tendon-tension sensor).

### Material outside the set (2)

- **blk_low_hardness_60a_tpu_finger_shell (28)**. 60A and 70A TPU. With the Westermann 83A result
  (rank 58) and the batch-2 foamed 70A card, three batches point to softer TPU; see the question
  for Francis under the gaps. Criterion 1.
- **blk_printed_shaft_rooted_in_soft_resin (24)**. The compliant root is cast resin. Promote as a
  `pad_bristle` root variant with a printed TPU socket holding PLA shafts. Criterion 1.

### Friction and skin cards without the evidence class (b) requires (7)

- **blk_salvinia_hair_array_wet_grip_skin (45)**. Wet grip by plastron; the FDM entry is filled
  traction composites, and grip pressure would wet a millimetre hair array. Drainage is carried by
  `pad_tread` hex_channel. Criterion 1.
- **blk_shark_denticle_backward_raked_friction (109)** and
  **blk_aspect_ratio_tuned_directional_wet (110)**. No FDM evidence (class (b) rule). 110 gives a
  pillar aspect-ratio window (0.25 to 0.64, anisotropy peak at 0.375) that would merge into
  `pad_tread` with a printed relief at that ratio. Criterion 1.
- **blk_fff_fuzzy_skin_hair_carpet (40)**. Fuzzy skin is a slicer feature, not geometry, and the
  paper has no abstract. Bambu Studio prints fuzzy skin, so an H2D TPU coupon with friction on
  cloth would decide it, as a `pad_tread` pattern or a print-profile option. Criteria 1 and 3.
- **blk_rough_printed_shell_gripping_foam_facing (68)**. Liner-on-socket friction (SLS nylon
  against foam and fabric); no printed TPU pairing. The Task 18 friction coupon on sponge would
  supply it. Criterion 1.
- **blk_self_supporting_printed_tpu_fabric (36)**. Second source for the verified
  blk_fdm_printed_tpu_woven_fabric_skin; tensile data only. Promote both as a `pad_plain` skin
  with abrasion or friction data on a printed TPU fabric. Criterion 6 open.
- **blk_continuous_skin_sleeve_over_link_chain (106)**. A sleeve over link gaps so cloth does not
  catch; silicone in the source. Promote with a printed TPU sleeve over a `vertebra` chain.
  Criterion 1.

### Cloth handling (3)

- **blk_miura_fold_curve_adaptive_textile_press (3)**. A Miura-fold shell with living hinges that
  presses textile onto curved moulds, built by material extrusion (SAE 2024). Highly relevant to
  holding the cloth on the bowl and pipe, but abstract only, no filament, no dimension, no force.
  Promote as a tip brick with the full text and, with the verified
  blk_petg_miura_thin_fold_panel_chain as second source, a PETG or TPU coupon that conforms to
  the 63 mm pipe. Criteria 1 and 3 open.
- **blk_human_fingertip_press_bend_back_sheet (15)**. Press, let the distal joint bend back, pinch
  (Tran 2024, PETG links). The compliant DIP is a sealed pneumatic collar (criterion 2); the same
  gesture with a `flexure` DIP belongs to the media pick and is a policy question. Promote if a
  simulated flat-cloth pick fails with `tip_nail_scoop` and passes with a flexure DIP.
- **blk_hook_and_loop_passive_bend_lock (88)**. Hook-and-loop as a strain-limit lock on a growing
  inflated beam; only the applicator is PLA, the fastener is bought. Hooks-on-fabric class:
  promote with printed TPU hooks engaging loop or microfibre. Criteria 1 and 2.

### Linkage class (1)

**blk_parrotfish_jaw_four_bar_grip_linkage (48)**. Joins the batch-2 parked single-servo
linkage class (same unpark evidence). The force-decoupled close and open bars are new; the
parrotfish attribution is one clause in the source.

### Biology without a printed build (5)

- **blk_dragonfly_nodus_one_way_vein_hinge (116)**. One-face soft layer makes a one-way hinge; two
  knobs (sidedness, soft fraction). Promote as a `flexure` variant with a two-material H2D hinge
  coupon showing the stiffness asymmetry. Criterion 1.
- **blk_nodus_jointed_spar_and_membrane_face (140)**. Softest card of the set; the cleaning use is
  the scout's inference. Criteria 1 and 4.
- **blk_insect_tarsus_like_flexible_tip (117)**. A single tapered, angled TPU tip that feels and
  pushes between items (Sorour and Webb 2026, process unstated). Belongs to the corner-tip gap;
  promote with the tip dimensions from the full text. Criteria 1 and 5 open.
- **blk_single_tendon_claw_splay_and_hook (124)**. One tendon splays and rotates two claws
  (resin print, Mecynorhina torquata). Hooks-on-fabric class. Criterion 1.
- **blk_chiton_girdle_imbricated_scale_armor (137)**. Hook-cup tiles on a soft mat (Connors 2019,
  multi-material print, process unconfirmed); a protective skin, not friction. Promote as a
  `pad_scales` variant with an FDM tile coupon. Criterion 1.

### Comb (1)

**blk_guard_comb_tooth_array_for_media (26)**. PLA comb teeth broke in a drop test, ABS survived;
no comb function measured. Joins the parked comb class (bill lamellae, batch 2). Criteria 1
and 6.

## Rejected (19 cards)

- Actuation outside criterion 2: **blk_octopus_whole_body_envelope_morphing (4)** (pneumatic links),
  **blk_fabric_chamber_finger_on_elastic_spine (32)** (pneumatic and vacuum),
  **blk_low_vacuum_granular_pocket_pressed_into (33)** (vacuum jamming),
  **blk_joule_stiffened_c_pla_joint_tpu_return (55)** (Joule heating of c-PLA joints),
  **blk_fusible_core_locks_coiled_tendril (87)** (heated PCL core, cast silicone bilayer),
  **blk_chiton_girdle_conformal_wet_suction_seal (129)** (a live chiton as the end effector;
  a printed analogue needs vacuum), **blk_tri_symmetric_muscle_bands_on_offset (134)** (McKibben
  muscles).
- No printed route in the material set (criterion 1): **blk_filled_filament_differential_wear_file
  (5)** (Cu and Si3N4-filled PLA wear specimens; no friction measured),
  **blk_pla_tpu_programmable_filament_bristle (22)** (custom two-phase filament, dogbones only),
  **blk_resin_infused_printed_lattice_stiffness (35)** (cast PU resin infusion),
  **blk_agent_loaded_bristles_meter_cleaning (37)** (commercial fluoride-loaded nylon bristles),
  **blk_drawn_interlocking_multi_lumen_tendon (79)** (thermal fibre drawing),
  **blk_layer_bond_hinged_microspine_array (95)** (no spines printed; the layer bond as an
  intended failure plane conflicts with a cycling brick), **blk_multilattice_pad_spreading_contact
  (119)** (SLS; the source calls FDM nearly impossible for it).
- Reference does not support the mechanism (criterion 4): **blk_hair_cuticle_scale_directional_ratchet
  (11)** (the ratchet aligns a polymer film during brush printing; no friction or debris transport),
  **blk_launderable_printed_tpu_mesh_pad (27)** (colour fastness after washing, no mechanics).
- Outside the task set (criterion 6): **blk_tensioned_cloth_sleeve_clamped_on (18)** (a cloth
  sleeve fixed to the finger contradicts the loose-pad rule of 2026-10-16, option (c), no
  pad-holder brick; SkinGrip itself is already in `flexure`), **blk_elytra_hollow_column_sandwich_core
  (113)** (a light sandwich panel in ABS; no task needs it).
- Not a brick (criterion 3): **blk_sliding_actuator_carriage_on_rack_rails (141)** (a snake-robot
  body with racks and motor carriages).

## Escalated seeds (schema failed twice)

| Seed | Query | Hits | What to do |
|---|---|---|---|
| j023 | bistable gripper 3D printed snap-through (OpenAlex) | Push-On Push-Off compliant bistable gripper (10.1109/robosoft51838.2021.9479209), sea-anemone bistable gripper (10.1089/soro.2020.0176, full text cached), snap-through enveloping gripper 2026 (10.1186/s40648-026-00339-4), mechanically controlled bistable gripper (10.1088/1748-3190/acaa7d), printed bistable mechanisms for wearables (10.1016/j.jmbbm.2025.107006, full text) | Opus writes the cards from the cached hits before brief 04. Highest value of the three: it is the seed most likely to close the snap-ribbon gap. The flytrap hit is already carded (rank 85). |
| b018 | Utricularia trap door (Crossref) | 1929 to 1936 botany without abstracts and off-topic "trap door" titles; one 1932 abstract | Close without cards. The trap is a suction trap (criterion 2) and the hits carry no mechanism text. |
| g031 | thermoplastic polyurethane surface texture friction (Crossref) | review letters and supplements; 10.3390/polym17192716 (already carded as rank 53); a graphene-filled TPU wear paper | Close without cards; the one useful paper is decided above (merge into `pad_plain`). |

## Notes for the orchestrator before `scout promote`

1. The block below follows batch 2's field names: merges carry `brick` and `variant`; ranges are
   `{min, max, default}` or `{enum, default}` (no `unit` key, `ParamSpec` forbids extras). It was
   parsed with `biogripper.scout.promote.parse_decisions` and the `pad_tread` stub validated
   against `BrickSpec` before commit.
2. `apply_decisions` processes the promotion first, so the six merges into `pad_tread` find its
   stub; the stub writes `sources` block-style, which `_add_source` reads.
3. Template work for the cad-engineer, each with its own decision entry: the `pad_tread` template
   and coupon; `jamming_string` `spacer`, `offset_deg`, `collar` (to 8 parameters); `tip_bistable`
   `form` ribbon_pair; `route` `guide` screwed_node and the axial routing rule; `wrist` `return`
   clock_spring; `ratchet` `release` cable_pawl; `pad_plain` `core` buckling_post and the split of
   `pad_plain`; `pad_bristle` rules (gap interference, stiffness below the counter-surface, root
   fatigue under bristles_up).
4. Organism rule check: 9 decided cards name Homo sapiens. Four are human-body sources used as the
   dimensional template or the cleaned site (2, 6, 58, 114); three are the scout's framing of a
   robot (8, 46, 15); two are the source's own subject (61, a wrist exoskeleton; 68, a limb
   socket). The reasons above say which. No decided card lacks a body part.

## Decisions

```yaml
decisions:
  # ---- promotion ----
  - card: blk_knurled_tpu_friction_insert_face
    action: promote
    brick: pad_tread
    family: tip
    name: "Printed friction tread pad (knurl, hex channel, ridge)"
    params:
      length_mm:     {min: 10.0, max: 40.0, default: 20.0}
      pattern:       {enum: [knurl, hex_channel, ridge], default: knurl}
      pitch_mm:      {min: 1.2,  max: 8.0,  default: 2.4}
      relief_mm:     {min: 0.4,  max: 1.6,  default: 0.8}
      contact_frac:  {min: 0.3,  max: 0.9,  default: 0.6}
      direction_deg: {min: 0,    max: 90,   default: 90}
      material:      {enum: [tpu95a], default: tpu95a}
    ports: {mech_in: pin2}
    printability:
      material: "tpu95a"
      orientation: flat
      min_feature_mm: 0.8
      min_wall_mm: {tpu95a: 0.8}
      max_overhang_deg: 45
      notes: "contact face up so the relief is top layers and perimeters; lands at least 0.8 mm (two lines); relief at least 0.4 mm (two 0.2 mm layers); at least four solid layers under the relief (sparse infill under a friction face made friction fluctuate, rank 14); coupon: sliding friction per pattern, across and along direction_deg, on microfibre, the 50 mL PP tube and a wet PS petri dish, against pad_plain at the same load; unavailable if no pattern beats pad_plain on any medium"
    reason: "criteria 1 (knurled TPU 30D inserts on a Prusa i3 MK3S in a printed PLA jaw, mu 0.15-0.21 to 0.69-0.79, 500 cobot cycles without slip; FDM tree-frog hex relief, rank 74), 2 (passive, host jaw or finger), 3 (7 params), 4 (10.17973/mmsj.2021_12_2021127), 5 (pad_plain smooth, pad_scales overlapping scales; no relief-with-drainage brick), 6 (cloth hold under wipe shear; wet instrument carry through the brush station)"

  # ---- merges: pad_tread ----
  - card: blk_honeycomb_pad_face_true_contact_friction
    action: merge
    brick: pad_tread
    variant: "pattern hex_channel: friction ladder plain 0.30, extended honeycomb 0.46, tyre ribs 0.55 (SLM); friction rises with contact fraction 25 to 100 %"
    reason: "criteria 1, 4, 5, 6 (10.3390/ma17112765, 10.1098/rsif.2022.0466); Ranidae and Ursidae biology"
  - card: blk_tree_frog_hexagon_channel_fdm_tread
    action: merge
    brick: pad_tread
    variant: "pattern hex_channel: FDM print floor (0.2 mm nozzle, 0.1 mm layers); bonded shear, not dry grip"
    reason: "criteria 1, 4, 5 (10.1007/s00170-025-15969-y, 10.1177/14644207221136239)"
  - card: blk_layer_ridge_directional_friction_face
    action: merge
    brick: pad_tread
    variant: "pattern ridge, direction_deg: Ra 11.9 um across vs 0.8 um along the printed grooves"
    reason: "criteria 1, 4, 5 (10.3311/ppme.37770, 10.3390/polym14101978)"
  - card: blk_print_ridge_directional_friction_tread
    action: merge
    brick: pad_tread
    variant: "pattern ridge (second source): build angle then layer height rank first for face roughness"
    reason: "criteria 1, 4, 5 (10.1007/s40964-024-00704-y)"
  - card: blk_shark_riblet_directional_friction_facing
    action: merge
    brick: pad_tread
    variant: "pattern ridge: riblet texture highest friction of five printed bio-textures (SLA pin-on-disc)"
    reason: "criteria 4, 5, 6 (10.32497/jrm.v21i2.7660); Selachimorpha denticles; source only"
  - card: blk_printed_soft_friction_jaw_insert
    action: merge
    brick: pad_tread
    variant: "replaceable insert format; TPU 60A grips more and wears more than 95A"
    reason: "criteria 1, 4, 5 (10.3390/coatings15010084, 10.17973/mmsj.2021_12_2021127)"

  # ---- merges: pad_plain ----
  - card: blk_tpu_auxetic_rib_conformal_liner
    action: merge
    brick: pad_plain
    variant: "core auxetic_rib (second source): one-step NinjaFlex print, 0.1 mm layers, 4 shells, no supports"
    reason: "criteria 1, 4, 5, 6 (10.3389/frobt.2021.799230)"
  - card: blk_spring_array_thin_sheet_tpu_pad
    action: merge
    brick: pad_plain
    variant: "core lamella (third source): 0.4 mm sheets, 3 mm push-fit pins, 86,575 curls"
    reason: "criteria 1, 4, 5 (10.1109/iros55552.2023.10341385)"
  - card: blk_printed_tpu_pad_over_pla_jaw
    action: merge
    brick: pad_plain
    variant: "source only: printed TPU pad push-fit on a PLA finger (InstaGrasp, fourth card)"
    reason: "criteria 1, 4, 5 (10.1109/iros55552.2023.10341385)"
  - card: blk_microfoamed_fdm_lattice_pad_body
    action: merge
    brick: pad_plain
    variant: "lattice core: five FDM cell families span 0.06 to 5.23 MPa at one outer shape (TPU, 10 % infill)"
    reason: "criteria 1, 4, 5 (10.1038/s41598-026-36008-0)"
  - card: blk_rebounding_graded_tpu_lattice_backing
    action: merge
    brick: pad_plain
    variant: "lattice core: TPU90 auxetic lattices, porosity 55 to 70 %, wall 1.0 to 1.6 mm, rebound metrics"
    reason: "criteria 1, 4, 5 (10.3390/mi17091092, 10.1038/s41598-026-36271-1)"
  - card: blk_buckling_gated_printed_tpu_post_array
    action: merge
    brick: pad_plain
    variant: "core buckling_post: pillar in a folded wall, stiff until it buckles, 1.75 to 100 N/mm by pillar diameter, wall and fold angle (TPU 95A, dual-nozzle FDM)"
    reason: "criteria 1, 2, 4, 5, 6 (10.1038/s41528-024-00309-z)"
  - card: blk_foamed_tpu_infill_independent_friction
    action: merge
    brick: pad_plain
    variant: "face_infill_pct (second source): 98A TPU 1.174 at 10 % gyroid to 0.371 at 100 %; foamed 70A stays parked"
    reason: "criteria 1, 4, 5 (10.3390/polym17192716, 10.1002/mame.70297)"
  - card: blk_solid_skin_over_sparse_infill_grip_face
    action: merge
    brick: pad_plain
    variant: "rule for face_infill_pct: minimum solid skin over sparse infill (30 % hex PETG gave tearing and fluctuating friction)"
    reason: "criteria 1, 4, 5 (10.3390/polym18070891)"

  # ---- merges: pad_bristle ----
  - card: blk_string_drawn_fdm_bristle_field
    action: merge
    brick: pad_bristle
    variant: "source: FDM-strung bristles (Laput 2015); strung route is a toolpath, not build123d geometry, so not a template parameter"
    reason: "criteria 1, 4, 5, 6 (10.1145/2807442.2807484, 10.1145/3586182.3615823)"
  - card: blk_drag_strung_single_root_bristle_field
    action: merge
    brick: pad_bristle
    variant: "source: drawn strands 0.08 to 0.4 mm by extrusion fraction 0.1 to 1.2, 32 deg nozzle clearance (PLA, ABS)"
    reason: "criteria 1, 4, 5 (10.3756/artsci.18.87, 10.1145/3025453.3025933)"
  - card: blk_bridged_bristle_tuft_freed_by_cutting
    action: merge
    brick: pad_bristle
    variant: "source for the bridged tuft: print bridged, cut one end, heat-curl"
    reason: "criteria 1, 4, 5 (10.3756/artsci.18.87)"
  - card: blk_raster_steered_printed_tpu_bristle
    action: merge
    brick: pad_bristle
    variant: "print rule: raster angle sets TPU 95A cantilever stiffness, transverse rasters fail early; coupon checks root fatigue under bristles_up"
    reason: "criteria 1, 4, 5 (10.1371/journal.pone.0336401)"
  - card: blk_gap_sized_conical_bristle_interference
    action: merge
    brick: pad_bristle
    variant: "rule: bristle envelope 1.25 to 1.71 x the gap for gap cleaning; plateau after 5 to 9 strokes"
    reason: "criteria 4, 5, 6 (10.1186/s12903-022-02451-4); organism is the cleaned site"
  - card: blk_softer_bristles_clean_better_while
    action: merge
    brick: pad_bristle
    variant: "rule: bristle stiffness below the counter-surface's; softer bristles load the whole concave profile"
    reason: "criteria 4, 5, 6 (10.3290/j.ohpd.c_2638, 10.1038/s41598-025-21212-1)"

  # ---- merges: jamming_string ----
  - card: blk_tendon_jammed_vertebral_bead_column
    action: merge
    brick: jamming_string
    variant: "spacer none|sprung_hinge and offset_deg 0|90: TPU 95A spring-centred hinges hold PLA beads apart until all-tendon tension jams them; 30 N per tendon, 1 kg at the tip"
    reason: "criteria 1, 2, 4, 5, 6 (10.1109/icra57147.2024.10611527)"
  - card: blk_sprung_bead_chain_that_tendon_jams
    action: merge
    brick: jamming_string
    variant: "spacer sprung_hinge (second card on Walker 2024): beads 26 x 38 mm, 15 % infill, hinge 19 mm"
    reason: "criteria 1, 2, 4, 5 (10.1109/icra57147.2024.10611527)"
  - card: blk_tension_jammed_compliant_tpu_knuckle
    action: merge
    brick: jamming_string
    variant: "collar none|tpu: compliant TPU collars keep elastic give when jammed, 0.48 to 1.95 N m/rad over 1 to 80 N; pretension at least 20 N"
    reason: "criteria 1, 2, 4, 5 (2502.04190, the brick's source paper)"
  - card: blk_tendon_jammed_compliant_bead_hinge
    action: merge
    brick: jamming_string
    variant: "collar tpu (second source): 83A compromise, 60A prints badly, 95A needs large tension; beads upright at 100 % infill"
    reason: "criteria 1, 2, 4, 5 (10.1109/robosoft63089.2025.11020832)"

  # ---- merges: route ----
  - card: blk_bolted_cable_guide_nodes_on_tendon
    action: merge
    brick: route
    variant: "guide hole|boss|screwed_node: guide pieces screwed on the outside of each segment, replaceable"
    reason: "criteria 1, 2, 4, 5 (10.3390/electronics15040848); Homo sapiens is the scout's framing"
  - card: blk_neutral_line_tendon_precompression
    action: merge
    brick: route
    variant: "rule: distal tendons on the axis of proximal segments, break out at the bending segment; drift 6.55-15.86 to 0.53-5.52 mm, 0.09-0.23 mm when jammed"
    reason: "criteria 1, 2, 4, 5, 6 (10.1109/icra57147.2024.10611527, 10.1109/tro.2013.2287975)"
  - card: blk_functionally_graded_hard_soft_tendon
    action: merge
    brick: route
    variant: "antagonist (source): co-tension stiffening, 10,000 cycles; the intermixed graded body is not carried (no intermixer on the H2D)"
    reason: "criteria 2, 4, 5 (10.1089/3dp.2018.0102)"
  - card: blk_agonist_antagonist_tendon_graded_finger
    action: merge
    brick: route
    variant: "antagonist (source, same paper)"
    reason: "criteria 2, 4, 5 (10.1089/3dp.2018.0102)"

  # ---- merges: tip_bistable ----
  - card: blk_prestressed_ribbon_snap_pinch_cloth_cusp
    action: merge
    brick: tip_bistable
    variant: "form leaf|ribbon_pair: two prestressed ribbons pin-locked 20 to 40 mm, t 0.38 to 1.52 mm, 86 mm span in 46 ms, cloth held 0.5 to 1.3 N; ribbons laser-cut PETG, coupon must print one with radiused corners"
    reason: "criteria 2, 4, 5, 6 (2301.09688); criterion 1 only for the PLA panel"
  - card: blk_bistable_snap_pinch_gathers_fabric_cusp
    action: merge
    brick: tip_bistable
    variant: "ribbon_pair (second card, same paper): Euler lift criterion for a cloth cusp"
    reason: "criteria 2, 4, 5, 6 (2301.09688)"
  - card: blk_flytrap_lobe_fdm_printed_in_tpe
    action: merge
    brick: tip_bistable
    variant: "leaf: FDM lobes 0.90-1.30 mm tapered and 0.93 mm constant in Fiberflex 40D (Prusa MK4); input to the snap_n thickness law"
    reason: "criteria 1, 4, 5 (10.1007/978-3-032-07448-5_16); Dionaea muscipula"

  # ---- merges: flexure ----
  - card: blk_print_in_place_notched_tarsal_chain
    action: merge
    brick: flexure
    variant: "monolithic (source): five-segment notch-jointed TPU chain printed in place, three sizes"
    reason: "criteria 1, 2, 4, 5 (10.1109/robio66223.2025.11376158); insect tarsus"
  - card: blk_insect_tarsus_pad_finger_chain
    action: merge
    brick: flexure
    variant: "monolithic (second card, same paper); pads are bought adhesive"
    reason: "criteria 1, 2, 4, 5 (10.1109/robio66223.2025.11376158)"

  # ---- merges: pad_microspine ----
  - card: blk_print_pause_hinged_microspine_array
    action: merge
    brick: pad_microspine
    variant: "pause-and-insert route: spines trapped at a mid-print pause in a TPU 95A hinge carrier; two stacked rows"
    reason: "criteria 1, 2, 4, 5 (2502.12347)"
  - card: blk_independently_sprung_hook_array_foot
    action: merge
    brick: pad_microspine
    variant: "steel_insert: independently sprung hooks in barrier-separated runners on an arc PLA sole, 2.4 kg on rough walls"
    reason: "criteria 1, 4, 5 (10.37917/ijeee.21.2.19); Felis catus"

  # ---- merges: log_spiral, wrist, ratchet, pad_scales ----
  - card: blk_tapered_tpu_disc_spine_tendon_backbone
    action: merge
    brick: log_spiral
    variant: "source only (fourth card on Hansen 2026)"
    reason: "criteria 1, 2, 4, 5 (2603.19124)"
  - card: blk_clock_spring_as_the_tendon_antagonist
    action: merge
    brick: wrist
    variant: "return clock_spring: bought steel clock spring as the single tendon's antagonist, rest torque by pretension turns, 10.66 to 13.2 N mm/deg"
    reason: "criteria 1, 2, 4, 5 (2604.20893)"
  - card: blk_resettable_perching_tendon_lock_ratchet
    action: merge
    brick: ratchet
    variant: "release none|cable_pawl: spring pawl pulled off by a cable; 29 teeth, flank 18.3 deg, trigger 1.6 to 2.6 N; wheel was aluminium"
    reason: "criteria 2, 4, 5 (2409.11921); Aves digital tendon lock"
  - card: blk_fish_scale_shingle_micro_papillae_tread
    action: merge
    brick: pad_scales
    variant: "source: imbricated fish-scale relief printed in FDM polycarbonate; bonded shear, not friction"
    reason: "criteria 1, 4, 5 (10.1007/s00170-025-15969-y); Actinopterygii"

  # ---- parks ----
  - {card: blk_tendon_driven_interlocking_tooth_ring, action: park, reason: "criterion 1: PLC tooth-ring lock printed in SLA with hand-finished faces and 0.2 mm clearance; promote as a lock brick with a PETG or PLA cell that holds the clearance and shows the stiffness ratio"}
  - {card: blk_tendon_clamped_interlocking_tooth_ring, action: park, reason: "criterion 1 (same PLC cell, TRO version); see blk_tendon_driven_interlocking_tooth_ring"}
  - {card: blk_load_carrying_fff_printed_bistable_snap, action: park, reason: "criteria 1 and 3 open: FFF bistable strip, abstract only, filament and snap force unknown; merge into tip_bistable with the full text"}
  - {card: blk_bistable_arch_engage_disengage_link_lock, action: park, reason: "criteria 1 and 3: printed in Onyx, no arch dimensions; promote with a PETG print and the geometry"}
  - {card: blk_non_snapping_i_beam_trigger_latch, action: park, reason: "criterion 6: unpowered hold not needed while servos hold under power; promote if a powered-hold budget shows servo heating on the instrument pairs"}
  - {card: blk_kerf_cut_pattern_graded_bending_skin, action: park, reason: "criteria 1 and 3 open: kerf structures, abstract only, no cell geometry or stiffness; promote with the full text and a printed coupon's bending stiffness"}
  - {card: blk_kerf_shell_with_tpu_friction_skin, action: park, reason: "criteria 1 and 3 open (same paper as blk_kerf_cut_pattern_graded_bending_skin); no friction measured"}
  - {card: blk_conductive_tpu_lattice_self_sensing, action: park, reason: "sensing, until the G1 sensing decision; TPU/MWCNT filament outside the material set, unrefereed source"}
  - {card: blk_printed_ferromagnetic_hair_with_touch, action: park, reason: "sensing, until the G1 sensing decision; magnetic steering is not a criterion-2 actuation; roots cast in resin"}
  - {card: blk_iron_filament_printed_hair_bristle_array, action: park, reason: "sensing (same paper as blk_printed_ferromagnetic_hair_with_touch)"}
  - {card: blk_hinged_motor_tendon_spool_with_load_cell, action: park, reason: "sensing, until the G1 sensing decision (hinged motor as tendon-tension sensor)"}
  - {card: blk_low_hardness_60a_tpu_finger_shell, action: park, reason: "criterion 1: 60A and 70A TPU outside the material set; promote if a softer TPU enters the print profiles (question for Francis)"}
  - {card: blk_printed_shaft_rooted_in_soft_resin, action: park, reason: "criterion 1: compliant root is cast resin; promote as a pad_bristle root variant with a printed TPU socket holding PLA shafts"}
  - {card: blk_salvinia_hair_array_wet_grip_skin, action: park, reason: "criterion 1 (class b): FDM entry is filled traction composites; plastron would wet at grip pressure; drainage carried by pad_tread hex_channel"}
  - {card: blk_shark_denticle_backward_raked_friction, action: park, reason: "criterion 1 (class b): no FDM evidence"}
  - {card: blk_aspect_ratio_tuned_directional_wet, action: park, reason: "criterion 1 (class b): no FDM evidence; the 0.25 to 0.64 aspect window would merge into pad_tread with a printed relief at that ratio"}
  - {card: blk_fff_fuzzy_skin_hair_carpet, action: park, reason: "criteria 1 and 3: slicer feature, no abstract; an H2D TPU fuzzy-skin coupon with friction on cloth decides it as a pad_tread pattern or a print-profile option"}
  - {card: blk_rough_printed_shell_gripping_foam_facing, action: park, reason: "criterion 1: SLS nylon against foam and fabric, no printed TPU pairing; the Task 18 friction coupon on sponge would supply it"}
  - {card: blk_self_supporting_printed_tpu_fabric, action: park, reason: "criterion 6 open: tensile data only; promote with blk_fdm_printed_tpu_woven_fabric_skin as a pad_plain skin given abrasion or friction data"}
  - {card: blk_continuous_skin_sleeve_over_link_chain, action: park, reason: "criterion 1: silicone sleeve; promote with a printed TPU sleeve over a vertebra chain"}
  - {card: blk_miura_fold_curve_adaptive_textile_press, action: park, reason: "criteria 1 and 3 open: material extrusion but no filament, dimension or force (abstract only); promote as a tip brick with the full text and a PETG or TPU coupon conforming to the 63 mm pipe, with blk_petg_miura_thin_fold_panel_chain"}
  - {card: blk_human_fingertip_press_bend_back_sheet, action: park, reason: "criterion 2: compliant DIP is a pneumatic collar; promote if a simulated flat-cloth pick fails with tip_nail_scoop and passes with a flexure DIP"}
  - {card: blk_hook_and_loop_passive_bend_lock, action: park, reason: "criteria 1 and 2: bought fastener on an inflated beam, PLA applicator only; hooks-on-fabric class, promote with printed TPU hooks on loop or microfibre"}
  - {card: blk_parrotfish_jaw_four_bar_grip_linkage, action: park, reason: "single-servo linkage class (batch 2), same unpark evidence"}
  - {card: blk_dragonfly_nodus_one_way_vein_hinge, action: park, reason: "criterion 1: no printed build; promote as a flexure soft-side variant with a two-material H2D hinge coupon showing the stiffness asymmetry"}
  - {card: blk_nodus_jointed_spar_and_membrane_face, action: park, reason: "criteria 1 and 4: no printed build, cleaning use is the scout's inference"}
  - {card: blk_insect_tarsus_like_flexible_tip, action: park, reason: "criteria 1 and 5 open: TPU tip, process and dimensions unstated; corner-tip gap, promote with the full-text tip geometry"}
  - {card: blk_single_tendon_claw_splay_and_hook, action: park, reason: "criterion 1: resin print; hooks-on-fabric class"}
  - {card: blk_chiton_girdle_imbricated_scale_armor, action: park, reason: "criterion 1: multi-material print, process unconfirmed; promote as a pad_scales variant with an FDM tile coupon"}
  - {card: blk_guard_comb_tooth_array_for_media, action: park, reason: "criteria 1 and 6: PLA teeth failed a drop test, no comb function measured; parked comb class"}

  # ---- rejections ----
  - {card: blk_octopus_whole_body_envelope_morphing, action: reject, reason: "criterion 2: pneumatic morphing links"}
  - {card: blk_fabric_chamber_finger_on_elastic_spine, action: reject, reason: "criterion 2: pneumatic and vacuum chambers"}
  - {card: blk_low_vacuum_granular_pocket_pressed_into, action: reject, reason: "criterion 2: vacuum jamming"}
  - {card: blk_joule_stiffened_c_pla_joint_tpu_return, action: reject, reason: "criterion 2: Joule heating of conductive PLA joints"}
  - {card: blk_fusible_core_locks_coiled_tendril, action: reject, reason: "criterion 2: heated PCL core; silicone bilayer not printed"}
  - {card: blk_chiton_girdle_conformal_wet_suction_seal, action: reject, reason: "criterion 2: a live chiton as the end effector; a printed analogue needs vacuum"}
  - {card: blk_tri_symmetric_muscle_bands_on_offset, action: reject, reason: "criterion 2: McKibben pneumatic muscles"}
  - {card: blk_filled_filament_differential_wear_file, action: reject, reason: "criterion 1: Cu and Si3N4-filled PLA specimens outside the material set; no friction measured"}
  - {card: blk_pla_tpu_programmable_filament_bristle, action: reject, reason: "criterion 1: custom two-phase filament, dogbones only"}
  - {card: blk_resin_infused_printed_lattice_stiffness, action: reject, reason: "criterion 1: cast PU resin infusion"}
  - {card: blk_agent_loaded_bristles_meter_cleaning, action: reject, reason: "criterion 1: commercial fluoride-loaded nylon bristles, no printed route"}
  - {card: blk_drawn_interlocking_multi_lumen_tendon, action: reject, reason: "criterion 1: thermal fibre drawing outside the print workflow"}
  - {card: blk_layer_bond_hinged_microspine_array, action: reject, reason: "criterion 1: no spines printed; the layer bond as intended failure plane conflicts with a cycling brick"}
  - {card: blk_multilattice_pad_spreading_contact, action: reject, reason: "criterion 1: SLS; the source calls FDM nearly impossible for this lattice"}
  - {card: blk_hair_cuticle_scale_directional_ratchet, action: reject, reason: "criterion 4: the reference shows film alignment in brush printing, not friction or debris transport"}
  - {card: blk_launderable_printed_tpu_mesh_pad, action: reject, reason: "criterion 4: the reference measures colour fastness, no mechanics"}
  - {card: blk_tensioned_cloth_sleeve_clamped_on, action: reject, reason: "criterion 6: a cloth sleeve fixed to the finger contradicts the loose-pad rule (decision 2026-10-16, option (c), no pad-holder brick); SkinGrip already in flexure"}
  - {card: blk_elytra_hollow_column_sandwich_core, action: reject, reason: "criterion 6: lightweight ABS sandwich panel; no task needs it"}
  - {card: blk_sliding_actuator_carriage_on_rack_rails, action: reject, reason: "criterion 3: a snake-robot body with racks and motor carriages, not a brick"}
```

## Batch summary (for `#show-and-tell`; no restricted card)

Batch 3 (gap brief): 665 verified cards, 89 decided: 1 promoted, 39 merged into 12 bricks, 30
parked, 19 rejected, 576 left verified without a decision.

New brick: `pad_tread` (tip), a printed TPU 95A pad with a knurl, hex-channel or ridge face for
holding the cloth under wipe shear and carrying wet instruments without slip. Source: knurled
TPU inserts in a printed PLA jaw raised the friction coefficient from about 0.2 to 0.69 to 0.79
(Suder 2021), with tree-frog channel relief, a honeycomb and rib friction ladder and printed
ridge anisotropy merged in.

The two classes that sourced no brick: adhesion without vacuum now has one, for friction; dry
adhesion (gecko wedges, setae) still has no FDM-printed build after three batches and stays
without a brick. Stiffness switching gets no new brick because it already had one:
`jamming_string`, the tendon-tension jamming joint, gains its first printed evidence (PLA beads
with TPU 95A spring hinges, 30 N per tendon holding 1 kg; TPU collars giving 0.48 to 1.95 N m/rad).
The printed tooth-ring lock (9.5 times stiffness per cell) is parked until someone prints it in
PETG or PLA.

Existing bricks that gain sources and variants: `pad_plain` (8), `pad_tread` (6), `pad_bristle`
(6), `jamming_string` (4), `route` (4), `tip_bistable` (3), `flexure` (2), `pad_microspine` (2),
`log_spiral`, `wrist`, `ratchet` and `pad_scales` (1 each). Organism groups reaching a brick for
the first time or again: frogs and sharks (`pad_tread`), insects (`flexure`, `pad_microspine`),
the Venus flytrap (`tip_bistable`), perching birds (`ratchet`), teleost fish (`pad_scales`).
Reptiles and molluscs still reach no brick: their best cards (chiton girdle, snake sleeve) have no
printed build.

Gaps brief 04 must target:

1. A printed PETG or PLA snap ribbon with a measured snap force (still open after two briefs);
   first the escalated seed j023 written by Opus.
2. A tendon-tensioned tooth or interlock lock printed in PETG or PLA (the PLC cell), and any
   FDM layer or scale interlock that stiffens under tendon tension without vacuum.
3. Friction of printed TPU textures on fabric, PP and wet glass or polystyrene; most of this will
   come from the Task 18 coupon rather than the literature.
4. Printed scrapers, squeegees and inside-corner tips: zero promotable cards in three batches
   (seeds p010, p013, p026, p028 empty again). Try application papers on grout, window, kitchen
   and lab-bench cleaning; if brief 04 also finds nothing, ask Francis whether an engineered corner
   tip may enter through the cad-engineer with a printed coupon as its criterion-1 evidence.
5. A TPU 95A bristle array with a brushing or wiping measurement.
6. Full text by the PDF route: the Miura textile pincer (10.4271/2024-01-2575), kerf structures
   (10.1145/3689050.3704941), the print-in-place tarsus gripper (10.1109/robio66223.2025.11376158),
   the FFF bistable strip (10.1002/adem.202402233), FFF fuzzy skin (10.1007/s40964-025-01285-0), and
   the batch-2 carry-overs (linkage Table I, BiFlex tunings).
7. Printed builds for plants, reptiles and molluscs: printed Strelitzia or Aldrovanda hinges, a
   printed radula or chiton-scale scraper (ties to gap 4), printed snake-scale skins on a bending
   body.
8. Question for Francis rather than a scouting gap: three batches point to softer TPU (83A in
   the `jamming_string` source, 60A to 70A fingers, foamed 70A friction). Should an 85A TPU
   enter the print profiles?
