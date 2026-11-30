---
id: blk_directional_relief_bore_wipe_sleeve
name: Directional relief bore-wipe sleeve
organism: None reported (a synthetic microrelief actuator; the source's biological
  model is the Poaceae wild wheat awn of the card above)
structure: A soft sleeve or curved band that presses radially against the inside of
  a tube, pipe or concave shell, its outer face carrying rows of printed asymmetric
  relief. Several bands can sit at different tilts around the circumference, each
  with its own easy direction.
function: It lets the tool advance along a bore or across a curved surface under an
  alternating axial stroke while resisting backward slip, and carry something with
  it; the source reports controllable motion in remotely stretched cylindrical tubes
  and successful cargo transport. For this gripper it is the brick that walks a wiping
  medium through a pipe, gap or curved housing instead of slipping back.
mechanism: Each relief row is soft in shear one way (elements bend, contact stays
  small) and stiff the other way (elements dig into the wall), so a symmetric push-pull
  stroke rectifies into net stepping. The radial interference of the sleeve sets the
  normal load that the relief has to work against, so grip and slip threshold scale
  together. Since the sign and size of the anisotropy follow from relief geometry,
  the tilt and pitch of the rows on the sleeve act as the steering dial, as the source
  found when it varied geometric parameters.
bio_scale_mm:
- 5.0
- 80.0
print_scale_mm:
- 25.0
- 120.0
fdm_evidence: []
other_print_evidence:
- 3D-printed microrelief on polymer microactuators tested inside cylindrical tubes;
  material and print process not stated in the abstract, Ma 2018
actuation:
- passive
- host_jaw
- other
parameters:
- name: sleeve outer diameter
  min: 20
  max: 80
  unit: mm
  note: to sit inside pipes and bores in the cleaning task; proposed, no source value
- name: sleeve wall thickness
  min: 1.5
  max: 5.0
  unit: mm
  note: radially compliant enough to conform; proposed
- name: relief height on the outer face
  min: 0.3
  max: 1.5
  unit: mm
  note: must survive bore drag; proposed
- name: relief pitch
  min: 1.0
  max: 6.0
  unit: mm
  note: proposed, no source value
- name: row tilt to sleeve axis
  min: 15
  max: 75
  unit: deg
  note: selects whether the sleeve steps axially or twists; my extrapolation from
    the source's claim that varying geometry gives controllable direction
- name: number of opposed bands
  min: 1
  max: 4
  unit: count
  note: same tilt adds advance, opposite tilt acts as a one-way clutch; proposed
- name: radial interference
  min: 3
  max: 20
  unit: percent
  note: press-fit against the bore that supplies the normal load; proposed
- name: band axial width
  min: 8
  max: 30
  unit: mm
  note: proposed
references:
- doi: 10.1002/smll.201802931
  arxiv: null
  title: Bioinspired 3D Printed Locomotion Devices Based on Anisotropic Friction
  year: 2018
  resolved: true
tags:
- adhere
- wipe
- reach
- conform
- clean
confidence: 0.45
status: verified
restricted: false
notes: 'Split from the awn card because the printable form differs (a radially loaded
  sleeve that walks a bore or concave shell, not a fingertip relief pad), and it is
  the part of the source that matches the gripper brief: motion and cargo transport
  inside cylindrical tubes. OVERLAP: blk_friction_plug_anchor_in_a_tube and blk_bristle_anchor_rings_in_a_bore
  hold static anchoring in a bore, blk_crossed_helical_fibre_expansion_sleeve and
  blk_helical_electrostatic_layer_jamming_sleeve hold expansion/jamming sleeves, blk_variable_friction_pinch_and_slide_thumb
  holds controllable slip; none of them carries a directional relief field, which
  is this brick''s content. The source device is micro-scale, its process and materials
  are unstated, and the row-tilt steering is my extrapolation, hence the lower confidence.
  EVIDENCE GAP: no fused-filament evidence in this seed, so fdm_evidence is empty
  and ''FDM evidence required'' is unmet; actuation ''other'' records the source''s
  own drive (the tube is stretched remotely), which on the gripper becomes the host
  arm''s axial stroke plus radial spring force.'
provenance:
  query: bioinspired anisotropic friction 3D printed
  seed: g027
  source: crossref
  worker: g027
  batch: 3
---

# Directional relief bore-wipe sleeve

Organism: None reported (a synthetic microrelief actuator; the source's biological model is the Poaceae wild wheat awn of the card above).

Structure. A soft sleeve or curved band that presses radially against the inside of a tube, pipe or concave shell, its outer face carrying rows of printed asymmetric relief. Several bands can sit at different tilts around the circumference, each with its own easy direction.

Function. It lets the tool advance along a bore or across a curved surface under an alternating axial stroke while resisting backward slip, and carry something with it; the source reports controllable motion in remotely stretched cylindrical tubes and successful cargo transport. For this gripper it is the brick that walks a wiping medium through a pipe, gap or curved housing instead of slipping back.

Mechanism. Each relief row is soft in shear one way (elements bend, contact stays small) and stiff the other way (elements dig into the wall), so a symmetric push-pull stroke rectifies into net stepping. The radial interference of the sleeve sets the normal load that the relief has to work against, so grip and slip threshold scale together. Since the sign and size of the anisotropy follow from relief geometry, the tilt and pitch of the rows on the sleeve act as the steering dial, as the source found when it varied geometric parameters.

Scale: organism 5 to 80 mm; proposed brick 25 to 120 mm.

Other print evidence (not FDM):
- 3D-printed microrelief on polymer microactuators tested inside cylindrical tubes; material and print process not stated in the abstract, Ma 2018

References:
- Bioinspired 3D Printed Locomotion Devices Based on Anisotropic Friction (2018), doi:10.1002/smll.201802931

Notes. Split from the awn card because the printable form differs (a radially loaded sleeve that walks a bore or concave shell, not a fingertip relief pad), and it is the part of the source that matches the gripper brief: motion and cargo transport inside cylindrical tubes. OVERLAP: blk_friction_plug_anchor_in_a_tube and blk_bristle_anchor_rings_in_a_bore hold static anchoring in a bore, blk_crossed_helical_fibre_expansion_sleeve and blk_helical_electrostatic_layer_jamming_sleeve hold expansion/jamming sleeves, blk_variable_friction_pinch_and_slide_thumb holds controllable slip; none of them carries a directional relief field, which is this brick's content. The source device is micro-scale, its process and materials are unstated, and the row-tilt steering is my extrapolation, hence the lower confidence. EVIDENCE GAP: no fused-filament evidence in this seed, so fdm_evidence is empty and 'FDM evidence required' is unmet; actuation 'other' records the source's own drive (the tube is stretched remotely), which on the gripper becomes the host arm's axial stroke plus radial spring force.
