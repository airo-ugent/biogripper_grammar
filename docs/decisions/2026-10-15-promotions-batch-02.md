# Promotions, scouting batch 2 (2026-10-15)

Dispatch 2 of `/scout-bricks` for batch 2. Decided by the brick-curator (Claude Opus 5.5) for
the Fable orchestrator. Inputs: `experiments/scout/batch-02/ranked.csv` (659 verified cards),
`experiments/scout/batch-02/summary.md`, `experiments/scout/brief-02.md`, the 32 bricks in
`grammar/bricks/`, `docs/decisions/2026-10-14-promotions-batch-01.md` with its addendum,
`hardware/servos.yaml`, the project brief and the task set in `assets/tasks/README.md`
(`assets/tasks/tasks.yaml` does not exist yet; it arrives with plan Task 19).

Cards decided: 206. They are the top 40 of `ranked.csv`; every verified card that names a
servo model in a field other than its notes (74 by a pattern match over Dynamixel and hobby
model names, 68 of them below rank 40); all cards from the full-text seeds f01 to f05 and h01
to h03 (37, of which 3 are in the top 40); seven more cards read for the linkage question and
the pad and tendon clusters (ranks 43, 46, 56, 58, 78, 106, 140); and the 57
zoology-grounding cards (seeds z001 to z016), decided by class. The other 453 verified cards
stay `verified` without a decision and can be decided in a later pass.

Criteria (`experiments/scout/brief-02.md`, criteria section, as in batch 1): 1 printable at 5 to
150 mm in TPU 95A, PETG or PLA with a resolved printed reference or a plain mechanical
argument; 2 tendon, Dynamixel servo from `hardware/servos.yaml`, passive or host-jaw actuation,
no pneumatics, SMA or EAP; 3 at most eight parameters for one build123d template; 4 a resolved
reference for the mechanism; 5 not a duplicate (a variant is a merge); 6 relevance to the task
set. All references named below were resolved by `scout verify`.

Task set used for criterion 6 (12 pairs, `assets/tasks/README.md`): surfaces (flat tile,
concave bowl, convex 63 mm pipe, inside corner) wiped with a folded microfibre cloth held by the
gripper; instruments (50 mL tube, 90 mm petri dish, 250 mL bottle, spatula) carried through a
fixed brush station; media (flat cloth, crumpled cloth, sponge, dish brush) picked and placed.

## Counts

| Action | Cards |
|---|---|
| promote | 1 (1 new brick) |
| merge | 80 (into 17 existing bricks) |
| park | 90 (47 of them zoology-grounding cards) |
| reject | 35 |
| decided | 206 |
| left verified without a decision | 453 |

## Notes for the orchestrator before `scout promote`

1. Merges carry the target in `brick`, not `into`: `parse_decisions` in
   `biogripper/scout/promote.py` raises a `ValueError` for a merge without `brick`. The block
   below follows batch 1's field names.
2. Parameter ranges are `{min, max, default}` or `{enum, default}` with the unit in the key.
   `ParamSpec` forbids extra keys, so there is no `unit` field.
3. The batch-1 code follow-up is in: `apply_decisions` now processes promotions first and
   `_add_source` reads block-style `sources:` lists, so no hand edits should be needed. No card
   merges into the brick this file creates.
4. Merges record the variant or parameter in `variant`; `apply_decisions` only adds the card to
   the target's `sources`. Every parameter change named here is a template change and goes
   through the cad-engineer with its own decision entry (CLAUDE.md hard rule). `pad_plain`
   collects six new variants (lamella, auxetic rib, infill-graded face, tape skin, slip cap,
   plus the batch-1 lattice core); the cad-engineer must fit them into at most eight
   parameters or split the template, and should say which in that entry.
5. The new wrist brick `wrist_buckle_ring` is passive by the `wrist_kind` rule (no `servo`
   parameter, no `cable_in` or `tendon_in` port) and is drawn by the sampler once its status is
   `available`; no code change is needed.
6. 290 cards name no organism and 162 name Homo sapiens (summary). Engineered cards are judged
   on the mechanism; where a card's biology is the scout's framing, the reason says so.

## Promoted (1 new brick)

### blk_buckling_honeycomb_bimodal_stiffness (rank 40): promote as `wrist_buckle_ring`

Family `wrist`. A ring of V-shaped honeycomb beam modules around a crossed-hinge core, between
two plates (BiFlex, Jeong 2025). Below a designed load it carries the gripper stiffly; once one
diagonal beam buckles the ring snaps into a much lower stiffness and springs back when the
contact ends. For us it places the cloth accurately in free space and then lets the pad comply
to the bowl, the pipe or the corner on contact, without a sensor. The source printed the
honeycomb in TPU 95A with PLA plates on a Raise3D Pro3 (4 h for the honeycomb) in three
tunings, one of them for a Robotiq 2F-85; it absorbs about 20 mm of positional error and a
500 g payload at the limiting deflection. The Homo sapiens wrist framing is the scout's; the
brick is the beam mechanics.

Parameters (6): `modules` 8 to 12 (default 12); `tilt_deg` 5 to 50 (diagonal beam tilt,
default 25); `beam_w_mm` 0.8 to 1.6 (default 1.2; the source's 0.9 to 1.2 mm, held to whole
0.4 mm lines); `height_mm` 20 to 40 (core height, default 23); `outer_d_mm` 52 to 63 (kit hub
pattern to iso50 footprint, default 60); `material` tpu95a (honeycomb; plates PLA or PETG).
Ports `mech_in: m3insert`, `mech_out: m3insert`. Tilt and width set the buckling threshold
with a cubic dependence (source), so the template needs no separate threshold parameter.

Printability contract: honeycomb TPU 95A printed axis vertical so the beams are built from
perimeters; plates PLA or PETG, bolted to the honeycomb with M3 or printed as a second material
on the H2D; minimum feature 0.8 mm. Coupon before the archive: torque against angle on the H2D
print must show the stiffness switch near the designed torque (0.96 to 1.38 N m in the source)
and a return to the stiff branch after unloading.

Criteria: 1 (TPU 95A honeycomb with PLA plates on a Raise3D Pro3, three tunings), 2 (passive),
3 (6), 4 (doi:10.1109/lra.2025.3605095; arXiv 2509.17666), 5 (`wrist_cross_flexure` is always
compliant, `wrist_waterbomb` limits axial force; no wrist is stiff until contact; batch 1
parked the remote-centre shear-pad card for want of a printed compliant mount), 6 (wiping
bowl, pipe and corner with placement accuracy before contact).

## Merged (80 cards into 17 existing bricks)

Grouped by target brick. Every variant is a template change for the cad-engineer.

### dxl_joint (8): the servo-integration gap

- **blk_cable_duct_inside_printed_finger_link (41)** and
  **blk_enclosed_daisy_chain_cable_conduit_link (107)**. Variant `cable_duct`: the link prints
  as two layers, a base layer carrying the three-wire servo cable (proximal motor under the
  link, distal motor over it, channel 4 to 8 mm) and a snap-on cover; a joint is serviced in
  202 to 446 s (ISyHand, CPE HG100, also stated for PLA, PCTG and TPU). This is the cable exit
  the template lacks. Criteria 1, 2, 4, 5, 6.
- **blk_symmetric_load_servo_joint_link (143)** and
  **blk_per_joint_direct_drive_printed_phalanx (121)**. Rule: the printed link is a symmetric
  yoke that loads the horn and the case back equally, with printed segment-to-segment contact
  lands as the flexion stop (ISyHand, XC330 and XL330 at every joint, 18 joints, 620 g hand,
  3 to 9 kg payload). Confirms the template's housing-and-fork layout. Criteria 1, 2, 4, 5.
- **blk_xm430_jaw_servo_with_tpu_95a_fin_ray (137, escalated to Opus)**,
  **blk_servo_current_stiffness_probe_finger (149)**. Variant `control`
  position|current_limited_position: the servo closes under a current limit, so the grip force
  is set in the control table and the current reads back as force (XM430-W350 jaw, 3.92 N
  limit, TPU 95A fin-ray tips, 50 field picks; XM540 jaws separating a sponge at 1.33 N/mm from
  an apple at 53.68 N/mm). Pairs with `series_spring` from batch 1. Criteria 1, 2, 4, 5, 6.
- **blk_abducting_finger_root_hinge (82)**. Source for `axis` abduct (ISyHand, XC330 at each
  root). Criteria 2, 4, 5.
- **blk_joint_level_servo_finger_module_d_claw (224)**. Second card on ROBEL D'Claw (batch 1
  merged the first); adds the case widths 20 to 28.5 mm and bus rates. No new parameter.
  Criteria 2, 4, 5.

### dxl_wrist (4)

- **blk_tendon_passthrough_at_the_wrist_rotation (21)**,
  **blk_carpal_tunnel_sheath_across_a_moving (60)** and
  **blk_tendon_passing_hollow_axis_servo_wrist (81)**. Variant `tendon_bore`: a bore on the
  wrist axis carrying a PTFE liner fixed at both ends, so wrist rotation neither takes up nor
  pays out the finger tendons (Ruka, PLA on a Bambu X1C; SoftHand Model-W, PLA; Desai 2022,
  PLA). Rule from 81: drive the output by a direct horn fit; the printed 2.5:1 gear pair gave
  only 36 deg and warped. Needed only when spools sit upstream of the wrist. Criteria 1, 2, 4,
  5.
- **blk_concentric_rigid_transmission_two_axis (444)**. Variant: two `dxl_wrist` axes nested
  concentrically, flexion -18 to 80 deg and deviation +/-20 deg, each through a short rigid
  coupler, so no tendon lies in the orientation loop (H-PAC wrist extension). No print
  evidence named. Criteria 2, 4, 5, 6.

### spool (9): horn pulleys, belts and pretension

- **blk_servo_horn_pulley_tendon_finger_drive (19)**. Sizing rule: tendon pull = tip force x
  finger lever / pulley radius (12 mm horn pulley, 60 mm lever, 10 N tip); stall release by
  current threshold. PLA on an Ender 3, 35 % infill, three walls. Hobby servo (MG996R) in the
  source; the brick stays Dynamixel. Criteria 1, 4, 5.
- **blk_printed_servo_horn_closed_loop_tendon (125)**. Variant `drive` single|loop: one tendon
  wrapped round a printed horn in a closed loop closes and opens the finger, no return spring
  (Desai 2022, PLA horn). Criteria 1, 2, 4, 5.
- **blk_two_motor_pretensioned_tpu_finger (12)** and
  **blk_two_servo_tendon_gripper_with_pulley (113)**. Parameter `pretension_mm` 0 to 12: a
  printed take-up pulley sets tendon pretension before any servo motion; a second servo on the
  opening line (Cianciotto 2021, TPU monolith, PLA arm). Criteria 1, 2, 4, 5.
- **blk_shared_servo_adjacent_finger_pair (116)**. Variant: two finger tendons on one horn;
  Llop-Harillo 2020 gives the pairing rule from measured tendon excursions in four FDM hands.
  Criteria 1, 4, 5.
- **blk_single_tendon_two_joint_underactuated (191)** and
  **blk_underactuated_tendon_finger_with_spring (208)**. Source: MX-28T in the palm base, one
  braided tendon per two-joint finger, springs open it (OpenHand Model O, ABS, process not
  named). Criteria 2, 4, 5.
- **blk_spooled_cable_cinch_drive_mount (273)**. Variant: two serial-bus servos inside the
  gripper body winding cables through a printed guide block with one beam per run; grip set
  point 100 mA (ANGEL, XL330, PLA). Criteria 2, 4, 5, 6.
- **blk_constant_ratio_servo_winch_cable_drum (610)**. Rule: a single-layer helical groove so
  the drum radius, hence the angle-to-cable ratio, stays constant over the stroke. Design
  constraint, no print. Criteria 4, 5.

### route (13)

- **blk_printed_tpu_flat_belt_finger_tendon (34)** and **blk_flat_printed_tpu_strap_tendon
  (46)**. Source for the existing `tpu_strip` tendon: 6 x 1.5 mm printed TPU (90A to 95A)
  strap on a 15 mm pulley and joint moment arm, running directly on PLA without routing pins,
  anchored by integral push-fit pins with 3 mm proud; 86,575 full-curl cycles with only the
  servo gears failing (InstaGrasp, Prusa MK3S, XL430 or XM430). The `spool` brick needs a
  flat-belt pulley for it, recorded with the spool template change. Criteria 1, 2, 4, 5, 6.
- **blk_guide_hole_monofilament_finger_tendon (47)** and
  **blk_monofilament_tendon_in_printed_canals (269)**. Source for `nylon_0_7`: 0.52 to 0.8 mm
  nylon monofilament in printed guide holes and canals, knotted at the tip (four FDM hands at
  25 to 40 % infill; Kohli 2026). Criteria 1, 4, 5.
- **blk_balanced_two_tendon_stiffness_control (39)** and
  **blk_antagonist_tendon_termination_picks (194)**. Variant `antagonist`: a second tendon on
  the opposite face; co-tension raises bending stiffness at a fixed pose (graded FDM finger,
  10,000 cycles), and where the antagonist terminates (DIP or PIP) picks the joint it controls
  (SoftHand-A). Uses the batch-1 `terminate_at`. Criteria 1, 2, 4, 5, 6.
- **blk_coupling_cable_ties_two_distal_joints (76)**. Variant: a short non-stretch tie between
  PIP and DIP (span 18 to 30 mm, bore 1.5 to 3 mm; Aero Hand Open, PLA). Criteria 1, 4, 5.
- **blk_cable_wraps_over_phalangeal_pulley (145)**. Variant `guide` hole|boss: printed
  wrapping bosses that fix the moment arm at each joint (Aero Hand Open, PLA with steel pins).
  Criteria 1, 4, 5.
- Zoology grounding from h02 (Lemelin 1995) and h01 (German 1982), prehensile tails:
  **blk_annular_ligament_tendon_guides (432)** (a ring guide per joint, a non-human source for
  the guide holes), **blk_vertebra_crossing_span_of_caudal_tendons (435)** (a tendon crossing
  3 to 7 joints against 12 to 14 in non-prehensile tails; curvature at a point inversely
  proportional to span, the biology behind `terminate_at`),
  **blk_ventral_biased_caudal_muscle_gradient (456)** (ventral to dorsal muscle mass 4 to 5
  distally, about 1 proximally: more flexor routes toward the tip),
  **blk_intertransversarii_oblique_flexion_roll (485)** (routes offset 20 to 70 deg out of the
  bending plane bend and roll together) and **blk_chevron_ventral_flexor_anchor_rail (590)**
  (ventral anchors below the joint axis, the biology of `offset_mm`; evidence thin, one
  sentence). Source only; no new parameter except the oblique offset, which waits. Criteria 4,
  5.

### flexure (7)

- **blk_printed_tpu_monolithic_flexure_finger (54)** and **blk_tpu_pin_push_fit_finger_mount
  (101)**. Variant `web` printed_in|insert: a separate TPU web (1.5 to 2.0 mm thick, 12 to
  20 mm long, 20 to 30 mm wide) with integral pins that push-fit into PLA link slots, printed
  without supports on a single-nozzle Prusa MK3S (InstaGrasp). Raises `hinge_mm` past the
  template's 1.2 mm for this variant. Criteria 1, 2, 4, 5.
- **blk_monolithic_tpu_tendon_finger_one_servo (10)**, **blk_monolithic_three_joint_tpu_finger
  (17)**, **blk_monolithic_tpu_tendon_finger (51)** and
  **blk_servo_drawn_wire_monolithic_tpu_gripper (55)**. Variant `monolithic`: a flexure chain
  printed as one TPU part with the tendon path inside, no pin2 joints between its segments;
  four independent TPU FDM builds (Lee 2026, Ramirez 2022, Cianciotto 2021, Gutierrez 2020),
  sizing load cases 1 N and 0.1 N, 200 g lift. Compiler change (one part for a run of
  segments). Criteria 1, 2, 4, 5.
- **blk_tendon_fingers_that_encircle_a_limb (20)**. Same `monolithic` variant at hinge length
  equal to pitch: a flat TPU tendon finger curls at constant curvature sized to the target
  radius (50 to 120 mm), with a foam layer and a washcloth on the inner face (SkinGrip, TPU
  and PLA on a Raise3D E2, two XM430; 88.8 % cleaning effectiveness on arms in 96 trials). The
  most task-relevant card of the batch for the convex pipe. Criteria 1, 2, 4, 5, 6.

### return_strip (3)

- **blk_graded_return_stiffness_closes_knuckle (85)**. Full text for the batch-1
  `grade_ratio`: softer knuckle return, printed strip 1.2 to 4.0 mm (Aero Hand Open, PLA on a
  Bambu X1C). Criteria 1, 4, 5.
- **blk_printed_tpu_hinge_finger_return (69)**. NinjaFlex joints as the only extensor in four
  FDM hands. Criteria 1, 4, 5.
- **blk_single_servo_spring_return_tendon_finger (190)**. Joint springs as the only antagonist
  of a one-tendon finger (Model O). Criteria 2, 4, 5.

### pad_plain (15)

- **blk_spring_array_tpu_fingertip_pad (11)** and **blk_spring_lamella_tpu_fingertip_pad
  (58)**. Variant `core` lamella: arrays of 0.4 mm TPU sheets make a compliant pad from 90A to
  95A TPU (InstaGrasp, Prusa MK3S); cast urethane stays grippier. Criteria 1, 4, 5, 6.
- **blk_auxetic_rib_conforming_contact_liner (38)**. Variant `core` auxetic_rib: re-entrant
  cells plus ribs printed monolithically in NinjaFlex, peak contact pressure down by up to 8.5
  times. The finger it sat on was pneumatic; the liner is passive. Criteria 1, 4, 5, 6.
- **blk_infill_graded_tpu_friction_face (27)**. Parameter `face_infill_pct` 10 to 100: gyroid
  infill under the face sets friction (98A TPU against steel, 1.17 at 10 % to 0.37 at 100 %),
  so one pad can have a holding patch and a gliding patch. 98A, not 95A: the coupon must
  repeat it. Criteria 1, 4, 5, 6.
- **blk_printed_foam_tpu_pad_with_taped_friction (5)**. Variant `skin` none|tape: a
  replaceable friction-tape skin over the pad (Ruka, Bambu X1C). The foamed TPU itself is
  outside the material set; the tape skin is not. Criteria 4, 5, 6.
- **blk_tpu_fingertip_cap_over_rigid_link (6)**. Variant `mount` slip_cap: the pad as a
  slip-on cap over the link end, field-replaceable (LEAP Hand, NinjaFlex). Criteria 1, 4, 5.
- Zoology grounding for the batch-1 lattice core (heel-pad septa class, seeds z001, z002, z004,
  z005): **blk_septal_strain_stiffening_heel_fat_pad (386)** (32 N/mm initial, 212 to
  296 N/mm final stiffness over 10.5 mm travel), **blk_microchamber_macrochamber_layered_pad
  (394)** and **blk_heel_fat_pad_microchamber_macrochamber (483)** (fine-cell skin over a
  coarse core, the through-thickness gradient), **blk_dermis_to_bone_tethered_piston_columns
  (375)** (walls anchored on both faces), **blk_lateral_confinement_ring_for_soft_pad (376)**
  and **blk_fascia_bounded_plantar_fat_compartment (508)** (a rim that blocks lateral flow
  stiffens the pad), **blk_body_mass_scaled_plantar_pad_depth (515)** (depth, not material,
  scales with load), **blk_elephant_digital_cushion_compartment (471)** (septal walls 0.8 to
  2.5 mm, compartments 8 to 25 mm) and **blk_paw_pad_trilayer_hydrostatic_cushion (490)**
  (structured top layer over a confined core). No print evidence, as expected; they supply the
  organism the batch-1 lattice card lacked. Criteria 4, 5.

### pad_bristle (2)

- **blk_thin_wall_pla_bristle_beats_soft_resin (30)**. PLA bristles made compliant by wall
  thickness (0.4 to 1.6 mm) out-performed a soft resin (Swarmodroid, FDM). Supports the PLA
  routes of batch 1; TPU bristles remain unproven. Criteria 1, 4, 5, 6.
- **blk_bristle_layout_switches_translation_to (25)**. Variant `layout` rows|rim with a tilt
  sign: tilted bristles in rows push along the tilt, a rim loop turns. The source vibrates the
  body; under a wiping drag the same anisotropy is passive. Criteria 1, 4, 5, 6.

### tip_nail_scoop (6)

- **blk_replaceable_nail_lip_for_thin_card_scoop (158, f01 full text)**. Numbers for the
  template: lip 1.5 to 5 mm ahead of the pad, leading edge 0.3 to 1.2 mm, rake 0 to 45 deg,
  contact height 0.5 to 6 mm, objects 0.3 to 3 mm (Zhou 2024, clamped PLA nail). The
  template's 0.8 mm edge minimum stays (two lines). Criteria 1, 4, 5, 6.
- **blk_fingernail_backed_soft_fingertip_pad (4)** and
  **blk_soft_tpu_fingertip_with_embedded_nail (57)**. A printed 60A TPU cap with the nail
  embedded, 3.5 to 5.6 N pinch (ISyHand). Our pad is 95A; the source shows the nail-in-cap
  route prints. Criteria 1, 4, 5.
- **blk_tilted_finger_asymmetric_scoop (417, f02)**. Pair rule: one finger mounted tilted with
  a tip spacer scoops, its mate stays upright as the flat stop (SPARK). Composition rule plus
  `finger_root.angle_deg`; no print evidence named. Criteria 4, 5, 6.
- **blk_sheet_insert_edge_with_flattening (462)**. Variant note: a 0.5 mm stiff edge driven
  between cloth layers while a compliant counter-tip rolls the top layer flat separates one
  cloth from a 50-piece stack (1991 cloth hand). Criteria 4, 5, 6.
- **blk_duck_lingual_nail_hard_backed_soft_tip (477)**. Zoology grounding (bill lamellae
  class): a keratin plate 10 to 13 x 8 to 10 mm over a fat cushion in the duck tongue, a
  non-primate source for the nail-over-pad tip. Criteria 4, 5.

### fin_ray (2)

- **blk_angled_fin_ray_strut_friction_lock (31)**. Parameter `rib_angle_deg` 0 to 60: 45 deg
  struts most compliant (22.26 mm under 3 N) and rubbing under load, which self-stiffens (TPU
  95A on an Ender 3 V2, 0.2 mm layers). Criteria 1, 4, 5, 6.
- **blk_curved_rib_fin_ray_tpu_finger (32)**. Variant `rib_profile`
  straight|inclined|chevron|curved, ribs 1.06 to 1.6 mm at 5.44 to 8.57 mm spacing (TPU 95A
  fingers on a PLA body, FDM). Criteria 1, 4, 5, 6.

### log_spiral (3)

- **blk_log_ratio_tapered_disc_stack_backbone (1)**,
  **blk_graded_taper_probe_curling_to_log_spiral (8)** and
  **blk_constant_lumen_instrument_bore_through (23)**. All three re-mine Hansen 2026 (arXiv
  2603.19124), merged in batch 1 for `instrument_bore_mm`: friction-fit discs on a tapered TPU
  backbone, TPU modulus 67 MPa, 0 to 12 N per tendon, a constant-radius tool bore. Source only;
  taper angle and disc count values were not in the excerpts. Criteria 1, 2, 4, 5, 6.

### palm (2)

- **blk_modular_palm_with_adjustable_digit_bases (16)** and
  **blk_staggered_finger_roots_on_palmar_arc (426, f05)**. Variant: per-root placement and
  mounting angle on the hub (LEAP, PACT: opposability volume per digit rises from 0.20 to
  0.41 x 10^6 mm3 to 0.80 to 1.13 x 10^6 mm3 from base placement alone; H-PAC roots on an arc).
  Our palm has `spacing_mm` and `angle_deg` for all roots; this makes them per root. Criteria
  1, 4, 5.

### finger_root (2)

- **blk_swappable_printed_thumb_angle_insert (37)** and **blk_rotatable_thumb_with_swap_in_base
  (90)**. Source for `yaw_deg` and `angle_deg` as a print-time insert in a palm socket
  (ISyHand, XC330 and XL330); a powered roll is `dxl_joint` with `axis` abduct. Thumb roll
  bought posture, not force (5.5 against 5.6 N). Criteria 1, 4, 5.

### pad_microspine, rolling_contact, vertebra, taper (1 each)

- **blk_independently_sprung_hook_cassette (287) into `pad_microspine`**. Stacked hook blades
  sprung individually (1.5 to 3 mm blades, 0.6 mm hook wire, 1 to 3 mm independent tip travel)
  and PLA toes with hooks laid in at a print pause (T-RHex). Supports `hinge_mm` and the
  pause-and-insert route; still rock, not cloth. Criteria 1, 4, 5.
- **blk_cross_ligament_rolling_contact_finger (221) into `rolling_contact`**. Variant `band`
  strip|string: crossed ligament strings instead of bands, rolling radius 8 to 25 mm (Faive
  Hand). Process and material not stated. Criteria 2, 4, 5.
- **blk_transition_vertebra_process_pair_switch (369, h01) into `vertebra`**. Zoology
  grounding: in prehensile tails the second process pair (a roll lever) appears 0.3 to 0.6 of
  the way along the chain. Source only. Criteria 4, 5.
- **blk_constant_absolute_width_distal_chain (445, h01) into `taper`**. Zoology grounding:
  prehensile tails keep distal waist width up (tip over base waist 0.5 to 1.0) while length
  shrinks; supports `ratio` near 1 for load-bearing tips. The card corrects the batch-1 h01
  card on midshaft shape. Criteria 4, 5.

## Parked (90 cards)

### Single-servo linkage fingers (14): park as a class

Cards: blk_hoeckens_straight_line_pinch_to_scoop (9), blk_offset_hoeckens_straight_line_finger
(18), blk_hoecken_straight_line_pinch_finger (22), blk_double_parallelogram_vertical_fingertip
(7), blk_double_rocker_finger_phalanx_chain (43), blk_six_bar_coupled_human_finger_joints (56),
blk_spring_stopper_differential_wrap_switch (78), blk_idle_stroke_stopper_four_bar_scoop (87),
blk_dependent_joint_four_bar_finger_chain (106), blk_coaxial_single_shaft_linkage_finger_root
(118), blk_hoecken_straight_line_finger_linkage (140), blk_preloaded_six_bar_ulnar_cupping_coupling
(238), blk_two_stage_stopper_and_spring_scoop (501) and blk_kempe_straight_line_scooping_finger
(511).

The question from the brief was whether a printable single-servo finger brick is justified for
wiping. It is not, for now:

- Wiping. The straight-line, orientation-holding approach these fingers give is supplied on our
  platform by the UR5e, and the pad's normal on a curved surface by the passive wrists. A
  linkage finger adds nothing the arm and a wrist do not already do on the four surface pairs.
- Media. The function that does matter, getting under a flat cloth or sponge on the table, is
  the scoop, and `tip_nail_scoop` already carries it from the same paper (arXiv 2510.13535,
  merged in batch 1), with the host jaw or a `dxl_joint` closing it.
- Criterion 2. The Hockens-A, Hoecken-D and SPARK hands are driven by linear actuators; the
  servo-driven prints (GelLink six-bar with a Dynamixel, ranks 43 and 106 with hobby servos)
  are anthropomorphic coupled fingers, not straight-line pinchers. A Dynamixel crank drive
  would be our adaptation, untested.
- Cost before G1. A linkage finger is a new family with closed kinematic loops (MuJoCo equality
  constraints), a new root interface and a new bench, for at most three media pairs.

Criterion 3 is not the blocker: the classic Hoeckens proportions (crank 1, coupler and rocker
2.5, ground 2) let one template span the cell by a unit length, the phalanx length, the idle
stroke and the servo. Evidence that would promote: (a) a simulation result in which
`tip_nail_scoop` on host-jaw or `dxl_joint` fingers fails the flat-cloth or sponge pick and a
straight-line finger passes; (b) the link lengths of Table I of 2510.13535 and of SPARK
(2504.20506) from the PDF route, which the HTML extraction dropped; (c) one printed
straight-line finger driven by a Dynamixel crank. The parked batch-1 cards
`blk_single_servo_linkage_coupled_finger` and `blk_single_dof_four_bar_finger_linkage` belong to
the same class.

### Sensing (5, plus 2 zoology cards): park until the G1 sensing decision

blk_cast_skin_threshold_fingertip_pad (14; FSR under cast silicone reads contact, not force),
blk_capacitive_electrodes_behind_a_tpu_wall (36; copper electrodes in a TPU wiping finger,
SkinGrip), blk_fully_printed_tactile_fingertip_sensor (242; multi-material optical tip, process
unstated), blk_curved_beam_instrumented_compliant (438; phosphor-bronze arc that reads force
and cloth thickness), blk_sensor_sandwich_pocket_in_printed (495; FSR in a tip, abstract only),
and from the heel-pad class blk_cushion_embedded_mechanoreceptor_pad (537) and
blk_lamellated_corpuscle_inside_pad_papilla (532) (counted with zoology below). Sensing is a G1
decision; these are its candidates. Criteria 1 and 3 open (non-printed elements).

### Articulated or reconfigurable palms (5)

blk_two_dof_articulated_palm_joints (24), blk_servo_driven_articulated_metacarpal_palm (181),
blk_servo_articulated_two_segment_palm (184), blk_coupled_90_degree_finger_reorientation (211),
blk_reconfigurable_finger_base_palm_spacing (578). A jointed or sliding palm needs a hub variant
with servos in the hub, which the grammar has no slot for; the measured gain (pinch 3.5 to
5.6 N) is in a five-finger hand, and our grippers have two or three fingers. Promote if the
composition search wants run-time finger spacing for the bottle and the dish, with a printed
two-segment palm on a named Dynamixel. Criteria 5 and 6.

### Other parks (14)

- **blk_seahorse_plated_overlap_joint (425, h03).** Parked for a later promotion pass.
- **blk_mesh_textured_elastomer_enveloping (2).** The textured skin is a cut silicone sheet.
  Promote as a `pad_plain` skin variant with a TPU 95A mesh-skin coupon that envelops 60 to
  100 mm. Criterion 1.
- **blk_foamed_tpu_stable_friction_wiping_skin (29).** Foamed 70A TPU keeps friction at 0.59
  to 0.73 across infill; outside the material set. Promote if a foamed TPU enters the print
  profiles. Criterion 1.
- **blk_thumb_abduction_pays_out_two_cables (96, f04).** Now has a PLA print (Aero Hand Open),
  but the pulley cluster runs on steel pins and no task needs an opposing thumb;
  `finger_root.yaw_deg` covers static opposition. Same class as the batch-1 parked crossing-cable
  thumb. Criterion 6.
- **blk_coaxial_worm_gear_single_servo_hub (119)** and
  **blk_worm_gear_single_servo_three_finger_hand (283).** One servo on a worm closes three
  fingers and holds without power (ABS on an UP Plus, 2.5 N m servo). Our servos hold under
  power through the brush station, and printed gears warped in Desai 2022. Promote if a
  powered-hold budget shows servo heating on the instrument pairs, with a PETG worm-hub print.
  Criteria 1 and 6.
- **blk_twisted_tower_bending_and_twisting (182).** Printed in TangoPlus and Agilus30
  (PolyJet). Promote with an FDM TPU twisted tower. Criterion 1.
- **blk_magnetic_dock_with_electrical_continuity (225).** A magnetic tip coupler that carries
  power would make brush, scraper and pinch tips swappable, but only the abstract exists and
  the coupler print is not described. Promote as a `mount` brick with a printed coupler and its
  pull force. Criteria 1 and 4.
- **blk_rotating_blade_iris_aperture_gripper (229).** Sixteen PLA blades on one XM430-W210
  centre cylinders (tube, bottle); no dimensions in the source and no grammar slot for a
  ring-driven gripper. Criteria 3 and 5.
- **blk_magnet_detent_one_motor_motion_switch (295).** A finger that rotates to present another
  face (pad, edge) past an end stop; process not stated, chain and rail drive. Criteria 1 and 3.
- **blk_hornet_tarsal_chain_with_sawtooth_pads (409)** and
  **blk_compliant_active_roller_fingertip (505).** Abstract only; the roller drive is unknown.
  Promote with the full text. Criteria 1 and 2 open.
- **blk_stepped_metacarpal_head_cable_wrap (599, f05).** A stepped knuckle wrap face; no
  numbers. Criteria 1 and 3.
- **blk_two_rods_per_actuator_parallel_wrist (613).** Three servos, six elastic rods; no print,
  no rod dimensions. Criteria 1 and 3.

### Full-text zoology without a brick (5)

blk_single_rotator_riding_the_lateral_flange (404) and blk_twist_lever_flare_profile_along_the
(472): tail roll levers; no brick has a roll axis per segment and the batch-1 flared-wing card
they ground is undecided. blk_interhemal_ventral_tension_chain (575): the strap role is the
scout's reading, no dimension. blk_chiton_eight_valve_curl_lock_chain (437): overlapping valves
that lock under curl. blk_leatherback_suture_limited_osteoderm (562): rotation-limited suture
seam, no printed build. blk_sea_urchin_spine_crush_plateau is rejected below. Criterion 1 for
all; promote with a printed coupon of the mechanism.

### Zoology grounding classes without a brick (47 parked; 10 more were merged above)

- **Heel-pad class, not lattice (5):** blk_five_toes_bound_in_flexible_pad (481),
  blk_elephant_predigit_cartilaginous_pad (558), blk_pillar_foot_with_load_graded_tethers (633)
  (rods and pillars, not a pad core), blk_cushion_embedded_mechanoreceptor_pad (537) and
  blk_lamellated_corpuscle_inside_pad_papilla (532) (sensing, G1).
- **Bill lamellae (7):** blk_cored_versus_coreless_papilla_stiffness (374),
  blk_tongue_piston_behind_the_lamellar_screen (418), blk_graded_lamellar_pitch_with_clogging
  (433), blk_proximally_graded_bill_lamellae_comb (493), blk_lingual_gland_pores_on_fat_cushion
  (533), blk_goose_lamellae_and_cone_shearing_pair (603), blk_bill_tongue_organ_gate_load_ridges
  (608). They ground the parked batch-1 comb card; no comb brick exists. Promote with an FDM comb.
- **Radula (21):** blk_graded_tooth_row_scraper_to_broom (345),
  blk_unattached_lamella_comb_with_tip_capture (358), blk_chitin_fibre_tooth_socket_in_radular
  (372), blk_graded_mineral_shell_on_tooth_cusp (380), blk_mixed_stiffness_scratch_and_gather_tooth
  (385), blk_sensory_pores_through_an_armour_plate (387), blk_whole_surface_coated_soft_rake_teeth
  (398), blk_87_row_hardness_ladder_replacement (405), blk_softening_secretion_ahead_of_the_rasp
  (416), blk_radular_band_renewed_by_trailing_end (419), blk_recut_segmented_sleeve_steering_past
  (429), blk_wear_facet_contact_area_readout (457), blk_substrate_matched_radular_tooth_rows
  (469), blk_subradular_membrane_peel_off_of_the_used (498), blk_tanning_graded_tooth_stiffness
  (499), blk_field_aligned_mineral_rods_in_cusp (539), blk_fiber_ribbon_carrying_a_bonded (555),
  blk_homogeneous_soft_gathering_tooth (589), blk_basally_anchored_multicuspid_scraping (601),
  blk_mineral_coated_tooth_over_a_tough_core (629), blk_functionally_graded_radular_tooth_cusp
  (639). They ground the parked batch-1 radular-ribbon card; no scraping task is in the set.
  Promote if a scraping task enters at `prereg-v1`.
- **Muscular hydrostats (14):** blk_elongate_versus_broaden_hydrostatic (344),
  blk_zone_firing_inside_a_single_muscle (354), blk_hydrostatic_broadening_into_a_spatulate
  (356), blk_hyobranchial_carriage_of_a_soft_tongue (364),
  blk_root_anchor_position_programs_hydrostat (367), blk_zoned_tongue_press_against_curved_teeth
  (399), blk_shape_changing_grasper_retunes_wrap (403), blk_constricting_ring_indexes_grasper
  (406), blk_cavity_free_muscular_hydrostat_body (464), blk_hydrostatic_elongation_for_repeated
  (484), blk_frenulum_tether_limits_full_face_contact (521), blk_counter_handed_oblique_helix_twist
  (623), blk_radial_squeeze_stiffens_hydrostat (646), blk_accelerator_muscle_elastic_pre_charge
  (656). A hydrostat needs distributed active muscle, which criterion 2 excludes; the tendon
  continuum it maps to is `log_spiral`, already sourced. No brick to ground.

## Rejected (35 cards)

- **blk_water_swollen_angled_fibre_helical_coil (3).** Criterion 2: the coil is driven by water
  swelling of a bonded polyurethane matrix (hydraulic).
- **blk_undercut_keyed_passive_capture_shell (13).** Criteria 1 and 3: object-specific
  freeform bodies from a design pipeline, digital only, not a parametric template.
- Print and process rules, not geometry a template spans (criterion 3; forwarded as notes to
  the print profiles and the Task 18 calibration): **blk_dermal_papilla_pad_to_frame_interlock
  (15)** (interface geometry ranking for two-material bonds; useful for the tip_nail_scoop and
  pad_microspine joins), **blk_smoothed_elastomer_wipe_face_in_water (26)** (THF solvent
  smoothing, also outside the print workflow), **blk_infill_topology_sets_creep_hold (33)**,
  **blk_structure_tuned_shore_hardness_of (35)** (95A TPU prints at 60.9 to 74.6 Shore A by
  layer height and speed; the calibration must measure our printed hardness),
  **blk_layer_aligned_printed_phalange_shell (150)**, **blk_crab_cuticle_stiffness_step (459)**,
  **blk_calibrated_workspace_stop_below_module (552)**, **blk_digit_postures_confined_to_coupling
  (560)** and **blk_beach_shell_fingertip_rubbing_grain (175)** (a control strategy).
- Not printed or no print evidence for the mechanism (criterion 1):
  **blk_low_infill_core_under_a_thermal_shell (28)** (silicone, PTFE sheet, aerogel; also
  criterion 6, space thermal), **blk_cast_silicone_pad_in_printed_mould (84)**,
  **blk_soft_printed_skin_over_rigid_backbone (159)**, **blk_coupled_two_axis_thumb_one_servo
  (314)** (SLS nylon), **blk_printed_servo_carriage_for_smart_servo (343)** (no mount geometry
  published; the dimensions are the scout's), **blk_servo_horn_bracket_joint_interface (348)**
  (plywood prototype), **blk_servo_torque_limited_soft_insert_jaw (496)** (cut WPVC sheet),
  **blk_torque_sized_two_finger_adaptive_end (604)** (simulation only),
  **blk_dual_slider_crank_servo_aperture (93)** (also criterion 5: the host jaw gives the
  parallel pinch).
- Whole hands or robots with no brick-level geometry (criterion 3):
  **blk_tpu_printed_hand_with_ax_12a_joint (94)** and **blk_tpu_skinned_serial_bus_servo_hand
  (325)** (the same Choi 2026 abstract; servo placement not stated),
  **blk_printed_skeleton_for_stock_rotary_servos (126)**,
  **blk_printed_ten_dof_underactuated_servo (274)** (abstract only).
- Hobby-servo joint with nothing beyond `dxl_joint` (criteria 2 and 5):
  **blk_direct_drive_servo_at_every_printed (263)**.
- Actuation outside criterion 2: **blk_layer_jammed_printed_lamina_finger (278)** (vacuum),
  **blk_porcupinefish_inflation_erected_spine (586)** (inflation),
  **blk_length_adjusted_asymmetric_finger_pair (164)** (linear actuators per finger; a static
  length offset is already expressible in a composition).
- Outside the task set (criterion 6): **blk_converging_axle_printed_spherical_wrist (131)** (a
  four-servo arm stage; the UR5e orients the tool), **blk_backdriven_low_friction_rail_leader_jaw
  (338)** (teleoperation input device), **blk_six_bar_remote_centre_joint_for (524)**
  (exoskeleton), **blk_preload_stinger_for_hook_pads (615)** (climbing-robot tail),
  **blk_thrust_to_grip_center_leg_wrist_gripper (619)** (surgical forceps, also criterion 1),
  **blk_vibration_fluidized_granular_penetration (545)** (also criterion 4: second-hand claim),
  **blk_sea_urchin_spine_crush_plateau (430)** (a one-shot crush; a brick must cycle).

## Decisions

```yaml
decisions:
  # ---- promotion ----
  - card: blk_buckling_honeycomb_bimodal_stiffness
    action: promote
    brick: wrist_buckle_ring
    family: wrist
    name: "Buckling honeycomb ring wrist (bimodal stiffness)"
    params:
      modules:    {min: 8,    max: 12,   default: 12}
      tilt_deg:   {min: 5,    max: 50,   default: 25}
      beam_w_mm:  {min: 0.8,  max: 1.6,  default: 1.2}
      height_mm:  {min: 20.0, max: 40.0, default: 23.0}
      outer_d_mm: {min: 52.0, max: 63.0, default: 60.0}
      material:   {enum: [tpu95a], default: tpu95a}
    ports: {mech_in: m3insert, mech_out: m3insert}
    printability:
      material: "honeycomb tpu95a; plates pla or petg"
      orientation: wrist_axis_vertical
      min_feature_mm: 0.8
      min_wall_mm: {tpu95a: 0.8, pla: 0.8, petg: 0.8}
      max_overhang_deg: 50
      notes: "honeycomb axis vertical so the beams are perimeters; beam width whole 0.4 mm lines; plates bolted with M3 or second material on the H2D; coupon: torque-angle curve must show the stiffness switch near the designed torque (0.96 to 1.38 N m in the source) and the return to the stiff branch"
    reason: "criteria 1 (TPU 95A honeycomb with PLA plates on a Raise3D Pro3, three tunings incl. Robotiq 2F-85), 2 (passive), 3 (6 params), 4 (10.1109/lra.2025.3605095, 2509.17666), 5 (no wrist is stiff until contact; cross_flexure is always compliant, waterbomb limits axial force), 6 (accurate placement then compliance on bowl, pipe, corner; absorbs 20 mm error)"

  # ---- merges: dxl_joint ----
  - card: blk_cable_duct_inside_printed_finger_link
    action: merge
    brick: dxl_joint
    variant: "cable_duct: two-layer link, base layer routes the dxl3 cable (channel 4 to 8 mm), snap-on cover"
    reason: "criteria 1, 2, 4, 5, 6: ISyHand links in CPE HG100 (2509.03690 also); servo cable exit the template lacks"
  - card: blk_enclosed_daisy_chain_cable_conduit_link
    action: merge
    brick: dxl_joint
    variant: "cable_duct (second source); joint service 202 to 446 s"
    reason: "criteria 1, 2, 4, 5 (2509.26236)"
  - card: blk_symmetric_load_servo_joint_link
    action: merge
    brick: dxl_joint
    variant: "rule: symmetric yoke loading horn and case back equally; printed contact lands as flexion stop"
    reason: "criteria 1, 2, 4, 5 (10.1109/humanoids65713.2025.11203015)"
  - card: blk_per_joint_direct_drive_printed_phalanx
    action: merge
    brick: dxl_joint
    variant: "source: XC330/XL330 at every joint with symmetric printed yokes, 18 joints, 620 g hand"
    reason: "criteria 1, 2, 4, 5 (2509.26236)"
  - card: blk_xm430_jaw_servo_with_tpu_95a_fin_ray
    action: merge
    brick: dxl_joint
    variant: "control position|current_limited_position: grip force set by current limit (XM430-W350, 3.92 N), current read back as force; TPU 95A fin-ray tips"
    reason: "criteria 1, 2, 4, 5, 6: PLA frame and TPU 95A tips, 50 field picks (2610.18160); escalated card written by Opus"
  - card: blk_servo_current_stiffness_probe_finger
    action: merge
    brick: dxl_joint
    variant: "current_limited_position (second source): current-to-force through friction compensation and the jaw Jacobian"
    reason: "criteria 1, 2, 4, 5 (10.1109/icca69928.2026.11617996)"
  - card: blk_abducting_finger_root_hinge
    action: merge
    brick: dxl_joint
    variant: "source for axis abduct (XC330 at each root)"
    reason: "criteria 2, 4, 5 (2509.26236)"
  - card: blk_joint_level_servo_finger_module_d_claw
    action: merge
    brick: dxl_joint
    variant: "source only; case widths 20 to 28.5 mm, bus rates"
    reason: "criteria 2, 4, 5 (1909.11639)"

  # ---- merges: dxl_wrist ----
  - card: blk_tendon_passthrough_at_the_wrist_rotation
    action: merge
    brick: dxl_wrist
    variant: "tendon_bore: bore on the wrist axis with a PTFE liner fixed at both ends"
    reason: "criteria 1, 2, 4, 5 (2504.13165, 2603.26660)"
  - card: blk_carpal_tunnel_sheath_across_a_moving
    action: merge
    brick: dxl_wrist
    variant: "tendon_bore (second source); liner clamped at both ends of the rotating segment"
    reason: "criteria 1, 2, 4, 5 (10.1109/icra57385.2026.11697200)"
  - card: blk_tendon_passing_hollow_axis_servo_wrist
    action: merge
    brick: dxl_wrist
    variant: "tendon_bore (third source); rule: direct horn fit, no printed gear pair (2.5:1 gave 36 deg and warped)"
    reason: "criteria 1, 2, 4, 5 (10.22214/ijraset.2022.40870)"
  - card: blk_concentric_rigid_transmission_two_axis
    action: merge
    brick: dxl_wrist
    variant: "two axes nested concentrically (flexion -18 to 80 deg, deviation +/-20 deg), rigid couplers"
    reason: "criteria 2, 4, 5, 6 (2609.22681)"

  # ---- merges: spool ----
  - card: blk_servo_horn_pulley_tendon_finger_drive
    action: merge
    brick: spool
    variant: "sizing rule: pull = tip force x lever / pulley radius (12 mm pulley, 60 mm lever); current-threshold stall release"
    reason: "criteria 1, 4, 5: PLA on an Ender 3 (10.64388/irev10i3-1723260); hobby servo in the source"
  - card: blk_printed_servo_horn_closed_loop_tendon
    action: merge
    brick: spool
    variant: "drive single|loop: closed tendon loop on a printed horn closes and opens, no return spring"
    reason: "criteria 1, 2, 4, 5 (10.22214/ijraset.2022.40870)"
  - card: blk_two_motor_pretensioned_tpu_finger
    action: merge
    brick: spool
    variant: "parameter pretension_mm 0 to 12 (printed take-up pulley); optional opening servo"
    reason: "criteria 1, 2, 4, 5 (10.1115/imece2021-69880)"
  - card: blk_two_servo_tendon_gripper_with_pulley
    action: merge
    brick: spool
    variant: "pretension_mm (second source)"
    reason: "criteria 1, 2, 4, 5 (10.1115/imece2021-69880)"
  - card: blk_shared_servo_adjacent_finger_pair
    action: merge
    brick: spool
    variant: "two finger tendons on one horn; pairing rule from measured tendon excursions"
    reason: "criteria 1, 4, 5 (10.3389/fnbot.2020.00057)"
  - card: blk_single_tendon_two_joint_underactuated
    action: merge
    brick: spool
    variant: "source: MX-28T in the palm base, one tendon per two-joint finger"
    reason: "criteria 2, 4, 5 (1907.07535)"
  - card: blk_underactuated_tendon_finger_with_spring
    action: merge
    brick: spool
    variant: "source (second record of Model O)"
    reason: "criteria 2, 4, 5 (10.1089/soro.2020.0019)"
  - card: blk_spooled_cable_cinch_drive_mount
    action: merge
    brick: spool
    variant: "two serial-bus servos in the gripper body with a printed guide block, one beam per run; 100 mA set point"
    reason: "criteria 2, 4, 5, 6 (2510.18127)"
  - card: blk_constant_ratio_servo_winch_cable_drum
    action: merge
    brick: spool
    variant: "rule: single-layer helical groove keeps the angle-to-cable ratio constant"
    reason: "criteria 4, 5 (10.3390/act11100290)"

  # ---- merges: route ----
  - card: blk_printed_tpu_flat_belt_finger_tendon
    action: merge
    brick: route
    variant: "source for tendon tpu_strip: 6 x 1.5 mm printed TPU strap, 15 mm moment arm, no routing pins, push-fit pin anchors, 86,575 cycles; spool needs a flat-belt pulley"
    reason: "criteria 1, 2, 4, 5, 6 (10.1109/iros55552.2023.10341385)"
  - card: blk_flat_printed_tpu_strap_tendon
    action: merge
    brick: route
    variant: "tpu_strip (second source)"
    reason: "criteria 1, 2, 4, 5 (10.1109/iros55552.2023.10341385)"
  - card: blk_guide_hole_monofilament_finger_tendon
    action: merge
    brick: route
    variant: "source for nylon_0_7: 0.8 mm monofilament in printed guide holes, knotted at the tip"
    reason: "criteria 1, 4, 5 (10.3389/fnbot.2020.00057)"
  - card: blk_monofilament_tendon_in_printed_canals
    action: merge
    brick: route
    variant: "nylon monofilament 0.52 mm in printed canals (second source)"
    reason: "criteria 4, 5 (2608.25222)"
  - card: blk_balanced_two_tendon_stiffness_control
    action: merge
    brick: route
    variant: "antagonist: second tendon on the opposite face; co-tension raises stiffness at fixed pose"
    reason: "criteria 1, 2, 4, 5, 6 (10.1089/3dp.2018.0102)"
  - card: blk_antagonist_tendon_termination_picks
    action: merge
    brick: route
    variant: "antagonist terminate_at picks the controllable joint (DIP or PIP)"
    reason: "criteria 2, 4, 5 (10.1177/02783649251379516)"
  - card: blk_coupling_cable_ties_two_distal_joints
    action: merge
    brick: route
    variant: "non-stretch PIP-DIP tie, span 18 to 30 mm, bore 1.5 to 3 mm"
    reason: "criteria 1, 4, 5 (2608.28578)"
  - card: blk_cable_wraps_over_phalangeal_pulley
    action: merge
    brick: route
    variant: "guide hole|boss: printed wrapping bosses fix the moment arm"
    reason: "criteria 1, 4, 5 (2608.28578)"
  - card: blk_annular_ligament_tendon_guides
    action: merge
    brick: route
    variant: "zoology source: ring guide per joint in prehensile tails"
    reason: "criteria 4, 5 (10.1002/jmor.1052240308)"
  - card: blk_vertebra_crossing_span_of_caudal_tendons
    action: merge
    brick: route
    variant: "zoology source for terminate_at: tendons cross 3 to 7 joints in prehensile tails"
    reason: "criteria 4, 5 (10.1002/jmor.1052240308)"
  - card: blk_ventral_biased_caudal_muscle_gradient
    action: merge
    brick: route
    variant: "zoology source: flexor routes outnumber extensor routes 4 to 5 times distally"
    reason: "criteria 4, 5 (10.1002/jmor.1052240308)"
  - card: blk_intertransversarii_oblique_flexion_roll
    action: merge
    brick: route
    variant: "zoology source: routes offset 20 to 70 deg out of the bending plane (oblique offset, later)"
    reason: "criteria 4, 5 (10.1002/jmor.1052240308)"
  - card: blk_chevron_ventral_flexor_anchor_rail
    action: merge
    brick: route
    variant: "zoology source for offset_mm (ventral anchors below the joint axis); evidence thin"
    reason: "criteria 4, 5 (10.1002/ajpa.1330580414)"

  # ---- merges: flexure ----
  - card: blk_printed_tpu_monolithic_flexure_finger
    action: merge
    brick: flexure
    variant: "web printed_in|insert: TPU web 1.5 to 2.0 x 12 to 20 x 20 to 30 mm with integral push-fit pins into PLA slots"
    reason: "criteria 1, 2, 4, 5 (2305.17029)"
  - card: blk_tpu_pin_push_fit_finger_mount
    action: merge
    brick: flexure
    variant: "web insert (second source): TPU pin interference fit, 3 mm proud"
    reason: "criteria 1, 4, 5 (10.1109/iros55552.2023.10341385)"
  - card: blk_monolithic_tpu_tendon_finger_one_servo
    action: merge
    brick: flexure
    variant: "monolithic: a flexure chain printed as one TPU part with an internal tendon path"
    reason: "criteria 1, 2, 4, 5 (10.1109/icmre69538.2026.11533947)"
  - card: blk_monolithic_three_joint_tpu_finger
    action: merge
    brick: flexure
    variant: "monolithic (second source; four TPU FDM builds, 200 g lift)"
    reason: "criteria 1, 2, 4, 5 (10.1115/imece2022-95204, 10.1115/dscc2020-3198)"
  - card: blk_monolithic_tpu_tendon_finger
    action: merge
    brick: flexure
    variant: "monolithic (third source); sizing load cases 1 N and 0.1 N"
    reason: "criteria 1, 2, 4, 5 (10.1109/aset60340.2024.10708741)"
  - card: blk_servo_drawn_wire_monolithic_tpu_gripper
    action: merge
    brick: flexure
    variant: "monolithic (fourth source)"
    reason: "criteria 1, 2, 4, 5 (10.1115/dscc2020-3198)"
  - card: blk_tendon_fingers_that_encircle_a_limb
    action: merge
    brick: flexure
    variant: "monolithic at hinge length = pitch: constant-curvature TPU tendon strip sized to the target radius (50 to 120 mm), foam and cloth on the inner face"
    reason: "criteria 1, 2, 4, 5, 6: TPU and PLA on a Raise3D E2, two XM430, 88.8 % cleaning effectiveness (2405.02772)"

  # ---- merges: return_strip ----
  - card: blk_graded_return_stiffness_closes_knuckle
    action: merge
    brick: return_strip
    variant: "grade_ratio full text: softer knuckle return, printed strip 1.2 to 4.0 mm"
    reason: "criteria 1, 4, 5 (2608.28578)"
  - card: blk_printed_tpu_hinge_finger_return
    action: merge
    brick: return_strip
    variant: "source: printed TPU joints as the only extensor"
    reason: "criteria 1, 4, 5 (10.3389/fnbot.2020.00057)"
  - card: blk_single_servo_spring_return_tendon_finger
    action: merge
    brick: return_strip
    variant: "source: joint springs as the only antagonist of a one-tendon finger"
    reason: "criteria 2, 4, 5 (1907.07535)"

  # ---- merges: pad_plain ----
  - card: blk_spring_array_tpu_fingertip_pad
    action: merge
    brick: pad_plain
    variant: "core lamella: arrays of 0.4 mm TPU sheets"
    reason: "criteria 1, 4, 5, 6 (2305.17029)"
  - card: blk_spring_lamella_tpu_fingertip_pad
    action: merge
    brick: pad_plain
    variant: "core lamella (second source); push-fit pad adapter"
    reason: "criteria 1, 4, 5 (10.1109/iros55552.2023.10341385)"
  - card: blk_auxetic_rib_conforming_contact_liner
    action: merge
    brick: pad_plain
    variant: "core auxetic_rib: re-entrant cells plus ribs, contact pressure down up to 8.5x"
    reason: "criteria 1, 4, 5, 6: NinjaFlex FDM (10.3389/frobt.2021.799230); liner passive"
  - card: blk_infill_graded_tpu_friction_face
    action: merge
    brick: pad_plain
    variant: "parameter face_infill_pct 10 to 100 sets friction (98A: 1.17 to 0.37 vs steel); repeat on 95A"
    reason: "criteria 1, 4, 5, 6 (10.3390/polym17192716)"
  - card: blk_printed_foam_tpu_pad_with_taped_friction
    action: merge
    brick: pad_plain
    variant: "skin none|tape: replaceable friction-tape skin"
    reason: "criteria 4, 5, 6 (2504.13165); foamed TPU itself outside the material set"
  - card: blk_tpu_fingertip_cap_over_rigid_link
    action: merge
    brick: pad_plain
    variant: "mount slip_cap: pad as a slip-on cap over the link end"
    reason: "criteria 1, 4, 5 (2309.06440)"
  - card: blk_septal_strain_stiffening_heel_fat_pad
    action: merge
    brick: pad_plain
    variant: "zoology source for the lattice core: 32 to 212-296 N/mm strain stiffening"
    reason: "criteria 4, 5 (10.1186/1757-1146-4-s1-i14)"
  - card: blk_microchamber_macrochamber_layered_pad
    action: merge
    brick: pad_plain
    variant: "zoology source for the through-thickness gradient (fine skin over coarse core)"
    reason: "criteria 4, 5 (10.1016/j.clinbiomech.2024.106294)"
  - card: blk_heel_fat_pad_microchamber_macrochamber
    action: merge
    brick: pad_plain
    variant: "zoology source (second, gradient)"
    reason: "criteria 4, 5 (10.1177/1938640017735891)"
  - card: blk_dermis_to_bone_tethered_piston_columns
    action: merge
    brick: pad_plain
    variant: "zoology source: cell walls anchored on both faces"
    reason: "criteria 4, 5 (10.1186/1757-1146-4-s1-i14)"
  - card: blk_lateral_confinement_ring_for_soft_pad
    action: merge
    brick: pad_plain
    variant: "zoology source: rim blocking lateral flow stiffens the pad"
    reason: "criteria 4, 5 (10.1186/s13047-022-00568-x)"
  - card: blk_fascia_bounded_plantar_fat_compartment
    action: merge
    brick: pad_plain
    variant: "zoology source: confined compartment over a stiff base"
    reason: "criteria 4, 5 (10.1177/1938640017735891)"
  - card: blk_body_mass_scaled_plantar_pad_depth
    action: merge
    brick: pad_plain
    variant: "zoology source: depth, not material, scales with load"
    reason: "criteria 4, 5 (10.17343/sdutfd.1121418)"
  - card: blk_elephant_digital_cushion_compartment
    action: merge
    brick: pad_plain
    variant: "zoology source: septal walls 0.8 to 2.5 mm, compartments 8 to 25 mm"
    reason: "criteria 4, 5 (10.1111/j.1469-7580.2006.00648.x)"
  - card: blk_paw_pad_trilayer_hydrostatic_cushion
    action: merge
    brick: pad_plain
    variant: "zoology source: structured top layer over a confined core"
    reason: "criteria 4, 5 (10.1242/bio.024828)"

  # ---- merges: pad_bristle ----
  - card: blk_thin_wall_pla_bristle_beats_soft_resin
    action: merge
    brick: pad_bristle
    variant: "PLA bristle compliant by wall 0.4 to 1.6 mm; supports material pla"
    reason: "criteria 1, 4, 5, 6 (10.1109/access.2025.3640538)"
  - card: blk_bristle_layout_switches_translation_to
    action: merge
    brick: pad_bristle
    variant: "layout rows|rim with tilt sign (anisotropic drag)"
    reason: "criteria 1, 4, 5, 6 (10.1109/access.2025.3640538)"

  # ---- merges: tip_nail_scoop ----
  - card: blk_replaceable_nail_lip_for_thin_card_scoop
    action: merge
    brick: tip_nail_scoop
    variant: "full-text numbers: lip 1.5 to 5 mm, edge 0.3 to 1.2 mm (template keeps 0.8 min), rake 0 to 45 deg, contact height 0.5 to 6 mm"
    reason: "criteria 1, 4, 5, 6 (2408.00610)"
  - card: blk_fingernail_backed_soft_fingertip_pad
    action: merge
    brick: tip_nail_scoop
    variant: "printed 60A TPU cap with embedded nail, 3.5 to 5.6 N pinch"
    reason: "criteria 1, 4, 5 (2509.26236)"
  - card: blk_soft_tpu_fingertip_with_embedded_nail
    action: merge
    brick: tip_nail_scoop
    variant: "nail-in-cap (second source)"
    reason: "criteria 1, 4, 5 (10.1109/humanoids65713.2025.11203015)"
  - card: blk_tilted_finger_asymmetric_scoop
    action: merge
    brick: tip_nail_scoop
    variant: "pair rule: one tilted scooping finger with a tip spacer, upright flat mate"
    reason: "criteria 4, 5, 6 (2504.20506)"
  - card: blk_sheet_insert_edge_with_flattening
    action: merge
    brick: tip_nail_scoop
    variant: "0.5 mm edge inserted while a compliant counter-tip rolls the top cloth flat (single cloth from a stack)"
    reason: "criteria 4, 5, 6 (10.4188/jte1955.37.14)"
  - card: blk_duck_lingual_nail_hard_backed_soft_tip
    action: merge
    brick: tip_nail_scoop
    variant: "zoology source: keratin plate over a fat cushion (duck tongue)"
    reason: "criteria 4, 5 (10.1007/s00435-016-0302-2)"

  # ---- merges: fin_ray ----
  - card: blk_angled_fin_ray_strut_friction_lock
    action: merge
    brick: fin_ray
    variant: "parameter rib_angle_deg 0 to 60 (45 most compliant, self-stiffening by rubbing)"
    reason: "criteria 1, 4, 5, 6: TPU 95A on an Ender 3 V2 (10.1016/j.ohx.2026.e00806)"
  - card: blk_curved_rib_fin_ray_tpu_finger
    action: merge
    brick: fin_ray
    variant: "rib_profile straight|inclined|chevron|curved"
    reason: "criteria 1, 4, 5, 6: TPU 95A and PLA FDM (10.37636/recit.v9n3e502)"

  # ---- merges: log_spiral ----
  - card: blk_log_ratio_tapered_disc_stack_backbone
    action: merge
    brick: log_spiral
    variant: "source: friction-fit discs on a tapered TPU backbone (Hansen 2026, as batch 1)"
    reason: "criteria 1, 2, 4, 5, 6 (2603.19124)"
  - card: blk_graded_taper_probe_curling_to_log_spiral
    action: merge
    brick: log_spiral
    variant: "source: TPU modulus 67 MPa, 0 to 12 N per tendon"
    reason: "criteria 1, 2, 4, 5, 6 (2603.19124)"
  - card: blk_constant_lumen_instrument_bore_through
    action: merge
    brick: log_spiral
    variant: "source for instrument_bore_mm (constant bore through the taper)"
    reason: "criteria 1, 2, 4, 5, 6 (2603.19124)"

  # ---- merges: palm, finger_root ----
  - card: blk_modular_palm_with_adjustable_digit_bases
    action: merge
    brick: palm
    variant: "per-root placement and mounting angle (opposability volume)"
    reason: "criteria 1, 4, 5 (2309.06440, 2610.18443)"
  - card: blk_staggered_finger_roots_on_palmar_arc
    action: merge
    brick: palm
    variant: "per-root height and angle along an arc (second source)"
    reason: "criteria 4, 5 (2608.16712)"
  - card: blk_swappable_printed_thumb_angle_insert
    action: merge
    brick: finger_root
    variant: "source for yaw_deg/angle_deg as a print-time insert in a palm socket"
    reason: "criteria 1, 4, 5 (2509.26236)"
  - card: blk_rotatable_thumb_with_swap_in_base
    action: merge
    brick: finger_root
    variant: "swap-in insert (second source); powered roll is dxl_joint axis abduct"
    reason: "criteria 1, 4, 5 (2509.26236)"

  # ---- merges: pad_microspine, rolling_contact, vertebra, taper ----
  - card: blk_independently_sprung_hook_cassette
    action: merge
    brick: pad_microspine
    variant: "individually sprung hook blades; PLA toes with hooks laid in at a print pause"
    reason: "criteria 1, 4, 5 (1906.04811)"
  - card: blk_cross_ligament_rolling_contact_finger
    action: merge
    brick: rolling_contact
    variant: "band strip|string: crossed ligament strings, rolling radius 8 to 25 mm"
    reason: "criteria 2, 4, 5 (10.1109/humanoids57100.2023.10375231)"
  - card: blk_transition_vertebra_process_pair_switch
    action: merge
    brick: vertebra
    variant: "zoology source: roll lever appears 0.3 to 0.6 along a prehensile chain"
    reason: "criteria 4, 5 (10.1002/ajpa.1330580414)"
  - card: blk_constant_absolute_width_distal_chain
    action: merge
    brick: taper
    variant: "zoology source: load-bearing tips keep waist width (ratio near 1)"
    reason: "criteria 4, 5 (10.1002/ajpa.1330580414)"

  # ---- parks: single-servo linkage fingers ----
  - {card: blk_hoeckens_straight_line_pinch_to_scoop, action: park, reason: "linkage class: UR5e and passive wrists give the straight approach for wiping; scoop covered by tip_nail_scoop (same paper); criterion 2 (linear actuator); promote on a sim result where tip_nail_scoop fails the cloth or sponge pick, Table I link lengths, and a Dynamixel-crank print"}
  - {card: blk_offset_hoeckens_straight_line_finger, action: park, reason: "linkage class (see blk_hoeckens_straight_line_pinch_to_scoop)"}
  - {card: blk_hoecken_straight_line_pinch_finger, action: park, reason: "linkage class; linear actuators in the source (criterion 2)"}
  - {card: blk_double_parallelogram_vertical_fingertip, action: park, reason: "linkage class; the arm holds tip orientation on our platform"}
  - {card: blk_double_rocker_finger_phalanx_chain, action: park, reason: "linkage class; coupled four-bar finger, coupling already in route coupling_ratio"}
  - {card: blk_six_bar_coupled_human_finger_joints, action: park, reason: "linkage class; Dynamixel six-bar (GelLink, PLA) is an anthropomorphic coupling, not needed by the task set"}
  - {card: blk_spring_stopper_differential_wrap_switch, action: park, reason: "linkage class (Hoecken-D)"}
  - {card: blk_idle_stroke_stopper_four_bar_scoop, action: park, reason: "linkage class; scoop trigger, tip_nail_scoop covers the scoop"}
  - {card: blk_dependent_joint_four_bar_finger_chain, action: park, reason: "linkage class; hobby-servo coupled four-bar"}
  - {card: blk_coaxial_single_shaft_linkage_finger_root, action: park, reason: "linkage class; root interface for a linkage family that is not promoted"}
  - {card: blk_hoecken_straight_line_finger_linkage, action: park, reason: "linkage class (Hoecken-D)"}
  - {card: blk_preloaded_six_bar_ulnar_cupping_coupling, action: park, reason: "linkage class; fabrication not stated (criterion 1)"}
  - {card: blk_two_stage_stopper_and_spring_scoop, action: park, reason: "linkage class (SPARK); no print evidence named"}
  - {card: blk_kempe_straight_line_scooping_finger, action: park, reason: "linkage class (SPARK); link lengths 14.6 to 40 mm only partly recovered"}

  # ---- parks: sensing (G1 sensing decision) ----
  - {card: blk_cast_skin_threshold_fingertip_pad, action: park, reason: "sensing, G1 decision; cast silicone skin (criterion 1)"}
  - {card: blk_capacitive_electrodes_behind_a_tpu_wall, action: park, reason: "sensing, G1 decision; copper electrodes in a TPU wiping finger"}
  - {card: blk_fully_printed_tactile_fingertip_sensor, action: park, reason: "sensing, G1 decision; multi-material process unstated (criterion 1)"}
  - {card: blk_curved_beam_instrumented_compliant, action: park, reason: "sensing, G1 decision; phosphor-bronze arc (criterion 1)"}
  - {card: blk_sensor_sandwich_pocket_in_printed, action: park, reason: "sensing, G1 decision; abstract only"}

  # ---- parks: articulated or reconfigurable palms ----
  - {card: blk_two_dof_articulated_palm_joints, action: park, reason: "criteria 5 and 6: no hub slot for servos in the palm; gain measured in a five-finger hand; promote if the composition search needs run-time finger spacing"}
  - {card: blk_servo_driven_articulated_metacarpal_palm, action: park, reason: "articulated palm class (see blk_two_dof_articulated_palm_joints)"}
  - {card: blk_servo_articulated_two_segment_palm, action: park, reason: "articulated palm class"}
  - {card: blk_coupled_90_degree_finger_reorientation, action: park, reason: "articulated palm class; ABS, process not stated"}
  - {card: blk_reconfigurable_finger_base_palm_spacing, action: park, reason: "articulated palm class; solenoid joint locks (criterion 2) and no print evidence"}

  # ---- other parks ----
  - {card: blk_seahorse_plated_overlap_joint, action: park, reason: "parked for a later promotion pass"}
  - {card: blk_mesh_textured_elastomer_enveloping, action: park, reason: "criterion 1: cut silicone skin; promote as a pad_plain skin variant with a TPU 95A mesh coupon"}
  - {card: blk_foamed_tpu_stable_friction_wiping_skin, action: park, reason: "criterion 1: foamed 70A TPU outside the material set; promote if a foamed TPU enters the print profiles"}
  - {card: blk_thumb_abduction_pays_out_two_cables, action: park, reason: "criterion 6: no task needs an opposing thumb; pulley cluster on steel pins; finger_root yaw_deg covers static opposition"}
  - {card: blk_coaxial_worm_gear_single_servo_hub, action: park, reason: "criteria 1 and 6: worm hub print not evidenced; servos hold under power; promote with a PETG worm hub if a powered-hold budget shows a need"}
  - {card: blk_worm_gear_single_servo_three_finger_hand, action: park, reason: "worm hub class (ABS on an UP Plus); see blk_coaxial_worm_gear_single_servo_hub"}
  - {card: blk_twisted_tower_bending_and_twisting, action: park, reason: "criterion 1: PolyJet TangoPlus and Agilus30; promote with an FDM TPU tower"}
  - {card: blk_magnetic_dock_with_electrical_continuity, action: park, reason: "criteria 1 and 4: abstract only, coupler print not described; promote as a mount brick with a printed coupler and pull force"}
  - {card: blk_rotating_blade_iris_aperture_gripper, action: park, reason: "criteria 3 and 5: no dimensions, no grammar slot for a ring-driven gripper"}
  - {card: blk_magnet_detent_one_motor_motion_switch, action: park, reason: "criteria 1 and 3: process not stated, chain and rail drive"}
  - {card: blk_hornet_tarsal_chain_with_sawtooth_pads, action: park, reason: "criterion 1: abstract only; promote with the full text"}
  - {card: blk_compliant_active_roller_fingertip, action: park, reason: "criteria 1 and 2 open: abstract only, roller drive unknown"}
  - {card: blk_stepped_metacarpal_head_cable_wrap, action: park, reason: "criteria 1 and 3: no numbers"}
  - {card: blk_two_rods_per_actuator_parallel_wrist, action: park, reason: "criteria 1 and 3: no print, no rod dimensions"}

  # ---- parks: full-text zoology without a brick ----
  - {card: blk_single_rotator_riding_the_lateral_flange, action: park, reason: "criterion 1; no brick has a per-segment roll axis; anatomy to re-check"}
  - {card: blk_twist_lever_flare_profile_along_the, action: park, reason: "criterion 1; grounds the undecided batch-1 flared-wing card; no roll brick"}
  - {card: blk_interhemal_ventral_tension_chain, action: park, reason: "criterion 1; strap role is the scout's reading, no dimension"}
  - {card: blk_chiton_eight_valve_curl_lock_chain, action: park, reason: "criterion 1"}
  - {card: blk_leatherback_suture_limited_osteoderm, action: park, reason: "criterion 1; rotation-limited suture seam without a printed build"}

  # ---- parks: zoology grounding, heel-pad class not lattice ----
  - {card: blk_five_toes_bound_in_flexible_pad, action: park, reason: "heel-pad class: rods through a pad, not a lattice core; no brick"}
  - {card: blk_elephant_predigit_cartilaginous_pad, action: park, reason: "heel-pad class: cartilage rod, not a lattice core"}
  - {card: blk_pillar_foot_with_load_graded_tethers, action: park, reason: "heel-pad class: pillar foot, not a pad"}
  - {card: blk_cushion_embedded_mechanoreceptor_pad, action: park, reason: "heel-pad class: sensing, G1 decision"}
  - {card: blk_lamellated_corpuscle_inside_pad_papilla, action: park, reason: "heel-pad class: sensing, G1 decision"}

  # ---- parks: zoology grounding, bill lamellae (grounds the parked comb card; no comb brick) ----
  - {card: blk_cored_versus_coreless_papilla_stiffness, action: park, reason: "bill lamellae: no comb brick; promote with an FDM comb"}
  - {card: blk_tongue_piston_behind_the_lamellar_screen, action: park, reason: "bill lamellae: no comb brick"}
  - {card: blk_graded_lamellar_pitch_with_clogging, action: park, reason: "bill lamellae: no comb brick"}
  - {card: blk_proximally_graded_bill_lamellae_comb, action: park, reason: "bill lamellae: no comb brick"}
  - {card: blk_lingual_gland_pores_on_fat_cushion, action: park, reason: "bill lamellae: no comb brick"}
  - {card: blk_goose_lamellae_and_cone_shearing_pair, action: park, reason: "bill lamellae: no comb brick"}
  - {card: blk_bill_tongue_organ_gate_load_ridges, action: park, reason: "bill lamellae: no comb brick"}

  # ---- parks: zoology grounding, radula (no scraping task, no brick) ----
  - {card: blk_graded_tooth_row_scraper_to_broom, action: park, reason: "radula: no scraping task in the set; promote if one enters at prereg-v1"}
  - {card: blk_unattached_lamella_comb_with_tip_capture, action: park, reason: "radula: no scraping task, no brick"}
  - {card: blk_chitin_fibre_tooth_socket_in_radular, action: park, reason: "radula: no scraping task, no brick"}
  - {card: blk_graded_mineral_shell_on_tooth_cusp, action: park, reason: "radula: no scraping task, no brick"}
  - {card: blk_mixed_stiffness_scratch_and_gather_tooth, action: park, reason: "radula: no scraping task, no brick"}
  - {card: blk_sensory_pores_through_an_armour_plate, action: park, reason: "radula class seed (chiton valve): no brick"}
  - {card: blk_whole_surface_coated_soft_rake_teeth, action: park, reason: "radula: no scraping task, no brick"}
  - {card: blk_87_row_hardness_ladder_replacement, action: park, reason: "radula: no scraping task, no brick"}
  - {card: blk_softening_secretion_ahead_of_the_rasp, action: park, reason: "radula: no scraping task, no brick"}
  - {card: blk_radular_band_renewed_by_trailing_end, action: park, reason: "radula: no scraping task, no brick"}
  - {card: blk_recut_segmented_sleeve_steering_past, action: park, reason: "radula class seed: no brick"}
  - {card: blk_wear_facet_contact_area_readout, action: park, reason: "radula: no scraping task, no brick"}
  - {card: blk_substrate_matched_radular_tooth_rows, action: park, reason: "radula: no scraping task, no brick"}
  - {card: blk_subradular_membrane_peel_off_of_the_used, action: park, reason: "radula: no scraping task, no brick"}
  - {card: blk_tanning_graded_tooth_stiffness, action: park, reason: "radula: no scraping task, no brick"}
  - {card: blk_field_aligned_mineral_rods_in_cusp, action: park, reason: "radula: no scraping task, no brick"}
  - {card: blk_fiber_ribbon_carrying_a_bonded, action: park, reason: "radula class seed (dental ribbon): no brick"}
  - {card: blk_homogeneous_soft_gathering_tooth, action: park, reason: "radula: no scraping task, no brick"}
  - {card: blk_basally_anchored_multicuspid_scraping, action: park, reason: "radula: no scraping task, no brick"}
  - {card: blk_mineral_coated_tooth_over_a_tough_core, action: park, reason: "radula: no scraping task, no brick"}
  - {card: blk_functionally_graded_radular_tooth_cusp, action: park, reason: "radula: no scraping task, no brick"}

  # ---- parks: zoology grounding, muscular hydrostats (criterion 2 excludes distributed muscle; no brick) ----
  - {card: blk_elongate_versus_broaden_hydrostatic, action: park, reason: "hydrostat: distributed active muscle (criterion 2); no brick to ground"}
  - {card: blk_zone_firing_inside_a_single_muscle, action: park, reason: "hydrostat: no brick to ground"}
  - {card: blk_hydrostatic_broadening_into_a_spatulate, action: park, reason: "hydrostat: no brick to ground"}
  - {card: blk_hyobranchial_carriage_of_a_soft_tongue, action: park, reason: "hydrostat: no brick to ground"}
  - {card: blk_root_anchor_position_programs_hydrostat, action: park, reason: "hydrostat: no brick to ground"}
  - {card: blk_zoned_tongue_press_against_curved_teeth, action: park, reason: "hydrostat: no brick to ground"}
  - {card: blk_shape_changing_grasper_retunes_wrap, action: park, reason: "hydrostat: no brick to ground"}
  - {card: blk_constricting_ring_indexes_grasper, action: park, reason: "hydrostat: no brick to ground"}
  - {card: blk_cavity_free_muscular_hydrostat_body, action: park, reason: "hydrostat: tendon continuum already in log_spiral"}
  - {card: blk_hydrostatic_elongation_for_repeated, action: park, reason: "hydrostat: no brick to ground"}
  - {card: blk_frenulum_tether_limits_full_face_contact, action: park, reason: "hydrostat: no brick to ground"}
  - {card: blk_counter_handed_oblique_helix_twist, action: park, reason: "hydrostat: no brick to ground"}
  - {card: blk_radial_squeeze_stiffens_hydrostat, action: park, reason: "hydrostat: no brick to ground"}
  - {card: blk_accelerator_muscle_elastic_pre_charge, action: park, reason: "hydrostat: no brick to ground"}

  # ---- rejects ----
  - {card: blk_water_swollen_angled_fibre_helical_coil, action: reject, reason: "criterion 2: water-swelling (hydraulic) actuation"}
  - {card: blk_undercut_keyed_passive_capture_shell, action: reject, reason: "criteria 1 and 3: object-specific freeform bodies, digital only"}
  - {card: blk_dermal_papilla_pad_to_frame_interlock, action: reject, reason: "criterion 3: interface print rule; forwarded to the two-material joins"}
  - {card: blk_smoothed_elastomer_wipe_face_in_water, action: reject, reason: "criterion 3: solvent post-process, outside the print workflow"}
  - {card: blk_infill_topology_sets_creep_hold, action: reject, reason: "criterion 3: slicer rule; forwarded to print profiles"}
  - {card: blk_structure_tuned_shore_hardness_of, action: reject, reason: "criterion 3: process rule; calibration must measure printed hardness (60.9 to 74.6 Shore A for 95A)"}
  - {card: blk_layer_aligned_printed_phalange_shell, action: reject, reason: "criterion 3: orientation rule"}
  - {card: blk_crab_cuticle_stiffness_step, action: reject, reason: "criterion 3: laminate print rule"}
  - {card: blk_calibrated_workspace_stop_below_module, action: reject, reason: "criterion 3: calibration procedure"}
  - {card: blk_digit_postures_confined_to_coupling, action: reject, reason: "criterion 3: control model"}
  - {card: blk_beach_shell_fingertip_rubbing_grain, action: reject, reason: "criterion 3: control strategy"}
  - {card: blk_low_infill_core_under_a_thermal_shell, action: reject, reason: "criteria 1 and 6: silicone, PTFE and aerogel layers for space thermal loads"}
  - {card: blk_cast_silicone_pad_in_printed_mould, action: reject, reason: "criterion 1: cast silicone pad"}
  - {card: blk_soft_printed_skin_over_rigid_backbone, action: reject, reason: "criterion 1: no FDM evidence, process not named"}
  - {card: blk_coupled_two_axis_thumb_one_servo, action: reject, reason: "criterion 1: SLS nylon"}
  - {card: blk_printed_servo_carriage_for_smart_servo, action: reject, reason: "criteria 1 and 3: no mount geometry published"}
  - {card: blk_servo_horn_bracket_joint_interface, action: reject, reason: "criterion 1: plywood prototype"}
  - {card: blk_servo_torque_limited_soft_insert_jaw, action: reject, reason: "criterion 1: cut WPVC sheet"}
  - {card: blk_torque_sized_two_finger_adaptive_end, action: reject, reason: "criterion 1: simulation only"}
  - {card: blk_dual_slider_crank_servo_aperture, action: reject, reason: "criteria 1 and 5: no print evidence; host jaw gives the parallel pinch"}
  - {card: blk_tpu_printed_hand_with_ax_12a_joint, action: reject, reason: "criterion 3: whole hand, servo placement not stated"}
  - {card: blk_tpu_skinned_serial_bus_servo_hand, action: reject, reason: "criterion 3: whole hand (same source as rank 94)"}
  - {card: blk_printed_skeleton_for_stock_rotary_servos, action: reject, reason: "criterion 3: whole robots, no brick geometry"}
  - {card: blk_printed_ten_dof_underactuated_servo, action: reject, reason: "criterion 3: whole hand, abstract only"}
  - {card: blk_direct_drive_servo_at_every_printed, action: reject, reason: "criteria 2 and 5: hobby servos, nothing beyond dxl_joint"}
  - {card: blk_layer_jammed_printed_lamina_finger, action: reject, reason: "criterion 2: vacuum"}
  - {card: blk_porcupinefish_inflation_erected_spine, action: reject, reason: "criterion 2: inflation"}
  - {card: blk_length_adjusted_asymmetric_finger_pair, action: reject, reason: "criterion 2: linear actuators per finger; static offset already expressible"}
  - {card: blk_converging_axle_printed_spherical_wrist, action: reject, reason: "criterion 6: four-servo arm stage; the UR5e orients the tool"}
  - {card: blk_backdriven_low_friction_rail_leader_jaw, action: reject, reason: "criterion 6: teleoperation input device"}
  - {card: blk_six_bar_remote_centre_joint_for, action: reject, reason: "criterion 6: finger exoskeleton"}
  - {card: blk_preload_stinger_for_hook_pads, action: reject, reason: "criterion 6: climbing-robot tail"}
  - {card: blk_thrust_to_grip_center_leg_wrist_gripper, action: reject, reason: "criteria 1 and 6: surgical forceps, no print"}
  - {card: blk_vibration_fluidized_granular_penetration, action: reject, reason: "criteria 4 and 6: second-hand claim, no granular task"}
  - {card: blk_sea_urchin_spine_crush_plateau, action: reject, reason: "criterion 6: one-shot crush; a brick must cycle"}
```

## Implementation order (cad-engineer template plus sim-engineer bench)

Ordered by what the task set needs and what the library lacks. Surfaces and media are eight of
the twelve pairs.

Before G1 (2026-11-30):

1. `wrist_buckle_ring` (wrist, new). Surface pairs. One TPU ring between two plates on the
   existing wrist hub pattern; the bench needs a torque-angle curve with the switch, and the
   MJCF a hinge with a two-branch stiffness. It joins the two passive wrists already
   implemented.
2. `dxl_joint` `cable_duct` and the symmetric-yoke rule (41, 107, 121, 143), with the
   current-limited control mode (137, 149). This is the servo-integration content the template
   lacked and it lands with the `dxl_joint` drawing (Task 26).
3. `route` `tpu_strip` dimensions (34, 46) with a flat-belt pulley and the `loop` and
   `pretension_mm` options on `spool` (12, 113, 125); then `route` `antagonist` (39, 194).
4. `pad_plain` core variants (lamella, auxetic rib, face infill) and the tape skin, with the
   lattice core from batch 1, resolved into at most eight parameters; coupons on microfibre for
   friction and on the bowl for conformity.
5. `flexure` `web` insert and `monolithic` chain (54, 101, 10, 17, 51, 55, 20): the
   `monolithic` variant needs a compiler change (one part for a run of segments). SkinGrip (20)
   makes it the first candidate for the convex pipe.
6. `tip_nail_scoop` numbers from the f01 full text (158) and the asymmetric pair rule (417).
7. `fin_ray` `rib_angle_deg` and `rib_profile` (31, 32).

Can wait for G2 or a later pass: `dxl_wrist` `tendon_bore` and nested two-axis (only when spools
sit upstream of the wrist); `palm` per-root placement; `finger_root` insert; `rolling_contact`
string band; `pad_bristle` layout; `pad_microspine` sprung blades; `return_strip` sources;
`log_spiral`, `vertebra` and `taper` (source only, no template change).

## Batch summary

Batch 2: 659 cards verified (target 40 in the gap classes; 592 delivered). This pass decided
206 cards: the top 40 of the ranking, 68 more servo cards that name a model, the 34 full-text
cards below rank 40 (f01 to f05, h01 to h03), 7 more cards for the linkage, pad and tendon
clusters and the 57 zoology-grounding cards. 453 cards stay verified for a later pass.

Cards read: 148 field by field (structure, function, mechanism, evidence, parameters,
references, notes; long fields cut at 260 to 600 characters by the reading script); 15 pad and
duck-tongue zoology cards by mechanism, parameters and references; 42 zoology cards (bill
lamellae, radula, hydrostats, the rest of the heel-pad class) decided by class from name,
organism, seed and reference count without reading the card body.

| Action | Cards |
|---|---|
| promoted | 1 (1 new brick) |
| merged | 80 (into 17 existing bricks) |
| parked | 90 (47 of them zoology-grounding cards) |
| rejected | 35 |

New brick: `wrist_buckle_ring` (wrist), a passive TPU 95A honeycomb ring that is stiff in free
space and buckles to compliance on contact. Existing bricks that gain source cards and variants:
`pad_plain` (15), `route` (13), `spool` (9), `dxl_joint` (8), `flexure` (7), `tip_nail_scoop`
(6), `dxl_wrist` (4), `log_spiral` (3), `return_strip` (3), `fin_ray`, `palm`, `finger_root`
and `pad_bristle` (2 each), `pad_microspine`, `rolling_contact`, `vertebra` and `taper` (1
each). The servo gap closed as merges: cable ducts, symmetric yokes and current-limited control
for `dxl_joint`; printed flat-belt tendons, horn loops and pretension pulleys for `route` and
`spool`. The Hoeckens and Kempe linkage fingers were parked as a class: on this platform the arm
and the wrists supply the straight approach and the scoop is already `tip_nail_scoop`.

Gaps brief 03 must target:

1. Corner-reaching tips and inside-corner wiping tools with a printed build (still none
   promotable after two batches).
2. TPU 95A bristles; printed hooks that engage microfibre and sponge; a printed PETG snap
   ribbon (carried from batch 2's summary).
3. Full text by the PDF route for the parked linkage class (2510.13535 Table I, 2504.20506) and
   for BiFlex (2509.17666 and the LRA paper: tilt and width per tuning).
4. A Dynamixel-driven straight-line or linkage finger with a printed build, if one exists; and
   XL330 horn-pulley and flat-belt dimensions from a printed build.
5. A printed magnetic or quick-change tip coupler that carries the servo bus.
6. Foamed or soft TPU within the material set (85A to 95A) with friction on microfibre, to
   decide the `pad_plain` skin variants.
7. The zero-card seeds rephrased (o006, o007, o011, o020, t008, t023, z003, z007) and a
   worker-prompt rule against naming Homo sapiens for engineered hands.

Addendum 2026-10-17 (Francis, `#request` 12:40): no objections; card-level promotion decisions stay with the curator against the written criteria, humans review at system level and at prints.
