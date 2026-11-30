---
id: blk_helically_grooved_tendon_guiding_mandrel
name: Helically grooved tendon-guiding mandrel
organism: No organism in the source; nearest analogue the annular pulley that holds
  a flexor tendon against the phalanx (Homo sapiens digital sheath)
structure: A printed cylindrical core carrying a single-start helical groove of constant
  angle, sized to seat an electrode or tendon strip with the insulation film overhanging
  the conductor by about 1 mm per side, and pitched so successive wraps never overlap
  axially. It is simultaneously the insulating substrate, the second electrode's backing
  and the form that fixes the wrap angle.
function: Sets and repeats the contact angle of a wound strip, which is the variable
  that controls the exponential friction gain in any capstan-type jamming element,
  and stops the strip migrating or riding over itself under load. For a gripper it
  turns a hand-wrapped experiment into a drop-in printed segment.
mechanism: 'The groove is form closure: the strip can only follow the designed helix,
  so wrap angle, the path of the normal load and the sliding direction are geometry
  rather than the operator''s winding technique. The film overhang protects the conductor
  edge where the strip crosses the groove lip, which is where the source puts the
  insulation. Printed in TPU the same helix can be an internal channel in a finger
  wall (or in PETG a rigid sleeve the strip is wound onto), so the jamming element
  becomes a finger brick instead of an add-on cylinder.'
bio_scale_mm:
- 8.0
- 10.0
print_scale_mm:
- 10.0
- 30.0
fdm_evidence: []
other_print_evidence:
- Cylinder with constant-angle helical grooves, 3D printed, process (filament or resin)
  not stated, Bai, Du and Bai 2025
actuation:
- passive
- tendon
- other
parameters:
- name: helix (contact) angle programmed into the groove
  min: 450
  max: 450
  unit: deg
  note: the source designs the groove so the electrode keeps exactly 450 deg of contact
- name: groove width to seat the strip
  min: 8
  max: 10
  unit: mm
  note: 8 mm copper in a 10 mm polyimide envelope on the fixed side; 7 mm in 9 mm
    on the winding side
- name: insulation overhang beyond the conductor each side
  min: 1
  max: 1
  unit: mm
  note: edge protection and insulation where the film crosses the groove lip
- name: helical pitch
  min: null
  max: null
  unit: mm
  note: constant and set so no interlayer overlap occurs; no numeric value in the
    available text
- name: core diameter
  min: null
  max: null
  unit: mm
  note: radius R appears in the model only as a symbol; the source never states it,
    so print diameter is the scout's 10-30 mm guess for finger and wrist sleeves
- name: number of helix starts
  min: 1
  max: 1
  unit: count
  note: single-start winding in the tested specimens
- name: wall material
  min: null
  max: null
  unit: '-'
  note: unstated insulating substrate; TPU for a monolithic printed finger channel,
    PETG or PLA for a rigid sleeve
references:
- doi: null
  arxiv: '2512.21534'
  title: A Novel Robotic Variable Stiffness Mechanism Based on Helically Wound Structured
    Electrostatic Layer Jamming
  year: 2025
  resolved: true
tags:
- stiffen
- lock
- wrap
confidence: 0.6
status: verified
restricted: false
notes: 'This is the one artifact in the paper that is genuinely a printed brick, and
  the highest-confidence card here, because a constant-angle helical channel is ordinary
  FDM geometry and the printed wrap angle is what the whole mechanism is sensitive
  to. Overlaps blk_cable_duct_inside_printed_finger_link, blk_enclosed_daisy_chain_cable_conduit_link,
  blk_guide_hole_monofilament_finger_tendon and blk_annular_ligament_tendon_guides
  on tendon guidance, and blk_helical_electrostatic_layer_jamming on the wrap-angle
  physics; its distinct claim is the groove as a calibrated capstan form (constant
  angle, non-overlapping pitch, insulation overhang). Overlap with blk_counter_handed_helical_torsion_layer
  (1322) is geometry only, not function. Still no FDM proof: the source writes only
  ''3D printed'' with no machine or material, so the fdm list stays empty and confidence
  is bounded by the printing of the geometry, not by a demonstrated filament build.'
provenance:
  query: layer jamming finger
  seed: j001
  source: arxiv
  worker: j001
  batch: 3
---

# Helically grooved tendon-guiding mandrel

Organism: No organism in the source; nearest analogue the annular pulley that holds a flexor tendon against the phalanx (Homo sapiens digital sheath).

Structure. A printed cylindrical core carrying a single-start helical groove of constant angle, sized to seat an electrode or tendon strip with the insulation film overhanging the conductor by about 1 mm per side, and pitched so successive wraps never overlap axially. It is simultaneously the insulating substrate, the second electrode's backing and the form that fixes the wrap angle.

Function. Sets and repeats the contact angle of a wound strip, which is the variable that controls the exponential friction gain in any capstan-type jamming element, and stops the strip migrating or riding over itself under load. For a gripper it turns a hand-wrapped experiment into a drop-in printed segment.

Mechanism. The groove is form closure: the strip can only follow the designed helix, so wrap angle, the path of the normal load and the sliding direction are geometry rather than the operator's winding technique. The film overhang protects the conductor edge where the strip crosses the groove lip, which is where the source puts the insulation. Printed in TPU the same helix can be an internal channel in a finger wall (or in PETG a rigid sleeve the strip is wound onto), so the jamming element becomes a finger brick instead of an add-on cylinder.

Scale: organism 8 to 10 mm; proposed brick 10 to 30 mm.

Other print evidence (not FDM):
- Cylinder with constant-angle helical grooves, 3D printed, process (filament or resin) not stated, Bai, Du and Bai 2025

References:
- A Novel Robotic Variable Stiffness Mechanism Based on Helically Wound Structured Electrostatic Layer Jamming (2025), arXiv:2512.21534

Notes. This is the one artifact in the paper that is genuinely a printed brick, and the highest-confidence card here, because a constant-angle helical channel is ordinary FDM geometry and the printed wrap angle is what the whole mechanism is sensitive to. Overlaps blk_cable_duct_inside_printed_finger_link, blk_enclosed_daisy_chain_cable_conduit_link, blk_guide_hole_monofilament_finger_tendon and blk_annular_ligament_tendon_guides on tendon guidance, and blk_helical_electrostatic_layer_jamming on the wrap-angle physics; its distinct claim is the groove as a calibrated capstan form (constant angle, non-overlapping pitch, insulation overhang). Overlap with blk_counter_handed_helical_torsion_layer (1322) is geometry only, not function. Still no FDM proof: the source writes only '3D printed' with no machine or material, so the fdm list stays empty and confidence is bounded by the printing of the geometry, not by a demonstrated filament build.
