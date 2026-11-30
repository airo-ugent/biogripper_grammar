---
id: blk_beetle_claw_open_close_cycle_hook
name: Beetle claw open-close cycle hook
organism: Mecynorhina torquata (flower beetle, Cetoniidae), paired pretarsal claws
  at the foreleg tarsus tip
structure: Two stiff, sharply curved needle-like claws hinged at the end of the tarsus,
  spread apart by an elastic chordal organ and pulled closed by a single claw-retractor
  tendon that runs down the tibia (unguitractor apparatus). The claw unit can also
  rotate vertically at its hinge.
function: 'Gives grip on rough, mesh, vertical and inverted substrates with no suction
  or glue pad: the beetle opens the claws as it lowers a leg so the hooks catch asperities,
  and keeps them closed while swinging the leg forward so the foot does not snag.
  It is the reason a beetle crosses a net without slipping or sticking.'
mechanism: An open, down-rotated hook engages a protrusion and resists pull-out by
  frictional self-lock at the tip, so attachment is set by claw phase rather than
  by how hard the foot is pressed. Forced-closed claws made beetles slip and forced-open,
  rotation-inhibited claws stuck fast in the substrate, which is why the open-on-touchdown
  / close-on-swing cycle is the load-bearing control rule. Artificial claws reproduce
  it with one cable that both bends the tarsus and spreads the hooks and a return
  spring that closes them on release; a vertically rotating claw mount walked further
  than a fixed one.
bio_scale_mm:
- 2.0
- 5.0
print_scale_mm:
- 15.0
- 45.0
fdm_evidence: []
other_print_evidence:
- Artificial five-tarsomere tendon-driven tarsus with paired claws, ABS printed on
  an ANYCUBIC Photon Mono (resin MSLA), Tran-Ngoc 2022
- Expandable and unexpandable claw tarsi, process given only as '3D printing'; soft
  claws thermoplastic polyurethane, rigid immobile claws photosensitive resin, Wang
  2023
actuation:
- tendon
- passive
parameters:
- name: claw_length_mm
  min: 4.5
  max: 12
  unit: mm
  note: 4.5 mm printed claw on a 20 mm tarsus (Wang 2023); upper bound is the fingertip-brick
    proposal
- name: engaged_aperture_mm
  min: 2
  max: 25
  unit: mm
  note: 'meshes the hook must catch on load and clear on swing: 2 mm hex polyester
    mesh (Tran-Ngoc 2022), 2.56 mm square mesh (Wang 2023), 25 mm nylon square mesh
    in the robot trial (Tran-Ngoc 2022)'
- name: tarsus_bend_angle_deg
  min: 27.7
  max: 55.7
  unit: deg
  note: 'claw-to-tibia angle: 27.7 +/- 5.4 deg on solid foam vs 55.7 +/- 4.4 deg on
    mesh (Tran-Ngoc 2022)'
- name: step_cycle_ms
  min: 406.6
  max: 446.1
  unit: ms
  note: 'beetle release-swing-touchdown cycle: 406.6 +/- 67.8 ms foam vs 446.1 +/-
    50.5 ms mesh, ~10% longer on mesh (Tran-Ngoc 2022)'
- name: return_spring_rate_N_per_mm
  min: 0.54
  max: 0.54
  unit: N/mm
  note: steel compression spring standing in for the elastic membrane, 0.54 N/mm,
    4.5 mm outer diameter (Tran-Ngoc 2022)
- name: hinge_wall_mm
  min: 0.8
  max: 2.5
  unit: mm
  note: proposed print-in-place claw pivot; no value in the sources
- name: tip_diameter_mm
  min: 0.4
  max: 1.2
  unit: mm
  note: proposed blunt-tip range; the natural claw tip radius r_tip is only given
    as a symbol (Song 2016), never numerically
references:
- doi: 10.1088/1748-3190/abb0ca
  arxiv: null
  title: Smooth and slipless walking mechanism inspired by the open–close cycle of
    a beetle claw
  year: 2020
  resolved: true
- doi: 10.1299/jsmeiip.2021.iip1b1-1
  arxiv: null
  title: Effect of the vertical rotation inspired by a beetle claw on walking distance
    of a robot
  year: 2021
  resolved: true
- doi: 10.1088/1748-3190/ac78b5
  arxiv: null
  title: A robotic leg inspired from an insect leg
  year: 2022
  resolved: true
- doi: 10.1109/tmrb.2023.3336966
  arxiv: null
  title: Toward the Smooth Mesh Climbing of a Miniature Robot Using Bioinspired Soft
    and Expandable Claws
  year: 2023
  resolved: true
tags:
- grasp
- lock
- capture
- reach
confidence: 0.7
status: verified
restricted: false
notes: 'Measured values: beetle claw-to-tibia bending 55.7 +/- 4.4 deg on mesh vs
  27.7 +/- 5.4 deg on solid; cycle time 446.1 +/- 50.5 ms vs 406.6 +/- 67.8 ms; return
  spring 0.54 N/mm at 4.5 mm OD; hooking/vertical forces were measured on a 5 mm steel
  rod with a SAUTER FH100 gauge (100 N range, 0.05 N resolution) but the numbers fall
  beyond the 20k-character window of the stored text, so they are not quoted. Bio
  scale derived, not reported: Tran-Ngoc 2022 scaled the recorded beetle tibia-tarsus
  trajectory up 8x for the robot leg and Wang 2023 builds a 20 mm tarsus with 4.5
  mm claws, putting the natural claw-bearing tarsus near 2.5 mm (beetle body 5-7 cm
  in Tran-Ngoc, snout-vent 55.3 +/- 2.6 mm and 5.7 +/- 1.0 g in Wang 2023). Print
  scale 15-45 mm chosen as a cobot fingertip brick at roughly the same 8x exaggeration
  of the natural unit. NO FDM EVIDENCE: nothing in this seed says fused filament -
  the only named printer is a resin machine (Anycubic Photon Mono, ABS) and Wang 2023
  says only ''3D printing''. Overlaps: pad_microspine restates the sprung-hook idea
  (blk_independently_sprung_hook_cassette, blk_hinged_microspine_array_in_soft_pad)
  but adds the phased open/close gating and the 2-25 mm aperture matching; flexure
  already holds blk_insect_tarsus_pad_finger_chain and blk_print_in_place_notched_tarsal_chain,
  so the new content here is the pretarsal hook and its direction-dependence, not
  the chain. Doubt: every quantitative result is for locomotion of a leg, not for
  a gripper jaw; the brick must be proven as a fingertip hook that catches a ridge
  or hem on a wiping pass.'
provenance:
  query: beetle claw inspired robot
  seed: c030
  source: openalex
  worker: c030
  batch: 4
---

# Beetle claw open-close cycle hook

Organism: Mecynorhina torquata (flower beetle, Cetoniidae), paired pretarsal claws at the foreleg tarsus tip.

Structure. Two stiff, sharply curved needle-like claws hinged at the end of the tarsus, spread apart by an elastic chordal organ and pulled closed by a single claw-retractor tendon that runs down the tibia (unguitractor apparatus). The claw unit can also rotate vertically at its hinge.

Function. Gives grip on rough, mesh, vertical and inverted substrates with no suction or glue pad: the beetle opens the claws as it lowers a leg so the hooks catch asperities, and keeps them closed while swinging the leg forward so the foot does not snag. It is the reason a beetle crosses a net without slipping or sticking.

Mechanism. An open, down-rotated hook engages a protrusion and resists pull-out by frictional self-lock at the tip, so attachment is set by claw phase rather than by how hard the foot is pressed. Forced-closed claws made beetles slip and forced-open, rotation-inhibited claws stuck fast in the substrate, which is why the open-on-touchdown / close-on-swing cycle is the load-bearing control rule. Artificial claws reproduce it with one cable that both bends the tarsus and spreads the hooks and a return spring that closes them on release; a vertically rotating claw mount walked further than a fixed one.

Scale: organism 2 to 5 mm; proposed brick 15 to 45 mm.

Other print evidence (not FDM):
- Artificial five-tarsomere tendon-driven tarsus with paired claws, ABS printed on an ANYCUBIC Photon Mono (resin MSLA), Tran-Ngoc 2022
- Expandable and unexpandable claw tarsi, process given only as '3D printing'; soft claws thermoplastic polyurethane, rigid immobile claws photosensitive resin, Wang 2023

References:
- Smooth and slipless walking mechanism inspired by the open–close cycle of a beetle claw (2020), doi:10.1088/1748-3190/abb0ca
- Effect of the vertical rotation inspired by a beetle claw on walking distance of a robot (2021), doi:10.1299/jsmeiip.2021.iip1b1-1
- A robotic leg inspired from an insect leg (2022), doi:10.1088/1748-3190/ac78b5
- Toward the Smooth Mesh Climbing of a Miniature Robot Using Bioinspired Soft and Expandable Claws (2023), doi:10.1109/tmrb.2023.3336966

Notes. Measured values: beetle claw-to-tibia bending 55.7 +/- 4.4 deg on mesh vs 27.7 +/- 5.4 deg on solid; cycle time 446.1 +/- 50.5 ms vs 406.6 +/- 67.8 ms; return spring 0.54 N/mm at 4.5 mm OD; hooking/vertical forces were measured on a 5 mm steel rod with a SAUTER FH100 gauge (100 N range, 0.05 N resolution) but the numbers fall beyond the 20k-character window of the stored text, so they are not quoted. Bio scale derived, not reported: Tran-Ngoc 2022 scaled the recorded beetle tibia-tarsus trajectory up 8x for the robot leg and Wang 2023 builds a 20 mm tarsus with 4.5 mm claws, putting the natural claw-bearing tarsus near 2.5 mm (beetle body 5-7 cm in Tran-Ngoc, snout-vent 55.3 +/- 2.6 mm and 5.7 +/- 1.0 g in Wang 2023). Print scale 15-45 mm chosen as a cobot fingertip brick at roughly the same 8x exaggeration of the natural unit. NO FDM EVIDENCE: nothing in this seed says fused filament - the only named printer is a resin machine (Anycubic Photon Mono, ABS) and Wang 2023 says only '3D printing'. Overlaps: pad_microspine restates the sprung-hook idea (blk_independently_sprung_hook_cassette, blk_hinged_microspine_array_in_soft_pad) but adds the phased open/close gating and the 2-25 mm aperture matching; flexure already holds blk_insect_tarsus_pad_finger_chain and blk_print_in_place_notched_tarsal_chain, so the new content here is the pretarsal hook and its direction-dependence, not the chain. Doubt: every quantitative result is for locomotion of a leg, not for a gripper jaw; the brick must be proven as a fingertip hook that catches a ridge or hem on a wiping pass.
