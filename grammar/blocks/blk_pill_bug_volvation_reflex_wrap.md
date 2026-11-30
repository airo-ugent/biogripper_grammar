---
id: blk_pill_bug_volvation_reflex_wrap
name: Pill bug volvation reflex wrap
organism: Armadillidiidae (pill bug / woodlouse, terrestrial isopod - a crustacean,
  so outside the insect/plant/reptile/mollusc groups named for this mechanism class),
  single specimen from Tohoku University's Aobayama campus
structure: A domed, articulated exoskeleton about 6.9 mm wide that the animal rolls
  into a closed ball, giving a lateral cross-sectional diameter of about 7.03 mm when
  closed. In the device it was carried on a 3 mm-diameter arm held only by a harness
  of one or two flexible fixation lines.
function: 'Anti-predator reflex: contact with an object triggers closure into a ball.
  Used as an end effector, that closure picked up and carried a 0.03 g cotton tuft
  and released it by itself after about 115 s, and the animal''s walking was proposed
  as a way to move light objects around.'
mechanism: 'The wrap is a pre-stressed body curl: closing force comes from the animal''s
  own flexors acting on an armour that naturally wants to be a sphere, so the grip
  is set by stored geometry rather than by measured force. Strapping selects the state
  - one fixation line leaves the curl free to close, two lines hold it open and it
  cannot grip - which is a purely kinematic stiffness/state switch. Release is passive
  viscoelastic relaxation of the tissue, so hold time is a material property of the
  closed shell, not a control signal.'
bio_scale_mm:
- 6.9
- 7.03
print_scale_mm:
- 30.0
- 70.0
fdm_evidence: []
other_print_evidence:
- pill-bug gripper harness and arm interface parts printed with AR-M2 ink on an Agilista
  3100 and bolted together, Galipon 2023 (photopolymer jetting, not FDM)
actuation:
- passive
- tendon
parameters:
- name: body_width_mm
  min: 6.9
  max: 6.9
  unit: mm
  note: reported width of the biological component
- name: closed_diameter_mm
  min: 7.03
  max: 7.03
  unit: mm
  note: lateral cross-sectional diameter in the closed configuration
- name: fixation_line_count
  min: 1
  max: 2
  unit: count
  note: 1 line = free to close and grip; 2 lines = locked open. The single printable
    control knob
- name: payload_g
  min: 0.03
  max: 0.03
  unit: g
  note: cotton tuft actually lifted; the authors flag payload as the open limit
- name: hold_time_s
  min: 115
  max: 115
  unit: s
  note: release happened naturally after about 115 s; in a print this becomes the
    stress-relaxation time of the wall
- name: effector_mass_g
  min: 0.76
  max: 0.76
  unit: g
  note: whole end effector including the printed interface
- name: printed_wrap_diameter_mm
  min: 30
  max: 70
  unit: mm
  note: my proposal, about 5-10x the 7 mm closed ball, sized to envelope a cloth or
    sponge ball rather than a cotton tuft
- name: printed_curl_wall_thickness_mm
  min: 1.2
  max: 4.0
  unit: mm
  note: not in the source; the print must store the closing energy the animal's muscle
    supplies, so wall thickness and pre-stress are the design variables
references:
- doi: null
  arxiv: '2306.03906'
  title: Biological Organisms as End Effectors
  year: 2023
  resolved: true
tags:
- wrap
- conform
- grasp
- capture
- lock
confidence: 0.5
status: verified
restricted: false
notes: 'Harvested from the same hit as the chiton card; the organism is a crustacean,
  which is why I flag the class mismatch. No existing card covers isopod volvation.
  Overlaps in idea space: blk_chiton_eight_valve_curl_lock_chain and blk_armadillo_lizard_osteoderm_island_skin
  (armour that curls to lock), blk_pre_stressed_band_flat_to_curl_finger (the printable
  version already exists as a band), blk_tip_bistable (snap-through grip), blk_tapered_backbone_curling_to_log_spiral.
  The genuinely new transferable bit is the strap-count state switch: one tether free-curl,
  two tethers locked open, i.e. routing a printed strap sets open/closed stiffness
  with no sensor or controller - which is why I gave it a card instead of folding
  it into the curl-lock bricks. No forces, torques or curl radii are reported, and
  the animal supplies the closing energy, so the printed brick is a different mechanism
  (pre-stressed TPU shell) wearing the biology''s name; confidence 0.5. Hold time
  is viscoelastic decay in tissue, and in a print it will not repeat cycle to cycle.
  Nothing was printed that reproduces the wrap - only the harness that held the animal
  - so fdm_evidence is empty.'
provenance:
  query: chiton
  seed: b041
  source: arxiv
  worker: b041
  batch: 3
---

# Pill bug volvation reflex wrap

Organism: Armadillidiidae (pill bug / woodlouse, terrestrial isopod - a crustacean, so outside the insect/plant/reptile/mollusc groups named for this mechanism class), single specimen from Tohoku University's Aobayama campus.

Structure. A domed, articulated exoskeleton about 6.9 mm wide that the animal rolls into a closed ball, giving a lateral cross-sectional diameter of about 7.03 mm when closed. In the device it was carried on a 3 mm-diameter arm held only by a harness of one or two flexible fixation lines.

Function. Anti-predator reflex: contact with an object triggers closure into a ball. Used as an end effector, that closure picked up and carried a 0.03 g cotton tuft and released it by itself after about 115 s, and the animal's walking was proposed as a way to move light objects around.

Mechanism. The wrap is a pre-stressed body curl: closing force comes from the animal's own flexors acting on an armour that naturally wants to be a sphere, so the grip is set by stored geometry rather than by measured force. Strapping selects the state - one fixation line leaves the curl free to close, two lines hold it open and it cannot grip - which is a purely kinematic stiffness/state switch. Release is passive viscoelastic relaxation of the tissue, so hold time is a material property of the closed shell, not a control signal.

Scale: organism 6.9 to 7.03 mm; proposed brick 30 to 70 mm.

Other print evidence (not FDM):
- pill-bug gripper harness and arm interface parts printed with AR-M2 ink on an Agilista 3100 and bolted together, Galipon 2023 (photopolymer jetting, not FDM)

References:
- Biological Organisms as End Effectors (2023), arXiv:2306.03906

Notes. Harvested from the same hit as the chiton card; the organism is a crustacean, which is why I flag the class mismatch. No existing card covers isopod volvation. Overlaps in idea space: blk_chiton_eight_valve_curl_lock_chain and blk_armadillo_lizard_osteoderm_island_skin (armour that curls to lock), blk_pre_stressed_band_flat_to_curl_finger (the printable version already exists as a band), blk_tip_bistable (snap-through grip), blk_tapered_backbone_curling_to_log_spiral. The genuinely new transferable bit is the strap-count state switch: one tether free-curl, two tethers locked open, i.e. routing a printed strap sets open/closed stiffness with no sensor or controller - which is why I gave it a card instead of folding it into the curl-lock bricks. No forces, torques or curl radii are reported, and the animal supplies the closing energy, so the printed brick is a different mechanism (pre-stressed TPU shell) wearing the biology's name; confidence 0.5. Hold time is viscoelastic decay in tissue, and in a print it will not repeat cycle to cycle. Nothing was printed that reproduces the wrap - only the harness that held the animal - so fdm_evidence is empty.
