---
id: blk_birdcage_radial_bulge_lock
name: Birdcage radial bulge lock
organism: None named in the source - tensile-armour instability of unbonded flexible
  risers; offered as a gripper mechanism by analogy with a band of armour lifting
structure: A short sleeve of helical rods or ribs tied inside an inextensible, radially
  flexible skin, i.e. the same stack as the friction sleeve but run the other way,
  so the rods go into axial compression instead of axial tension.
function: In the pipe this is damage to be avoided; as a brick it is a step change
  on demand - the sleeve holds its diameter until the compression passes a threshold,
  then the rods lift and the tube bulges or necks abruptly, pressing an outer face
  hard against a curved wall or locking the segment at a set bend.
mechanism: 'Under high axial compression the wound layer is unstable: it either distorts
  radially (birdcaging) or buckles sideways, the lateral mode being the one that shows
  up when cyclic bending is superimposed. What picks the two modes is the state of
  the sliding annulus between layers - the paper finds a dry annulus and a flooded
  annulus give markedly different lateral-buckling behaviour - so the same geometry
  can be tuned at print or post-fill time towards radial bulge or towards sideways
  kink, and a damped annulus makes the snap slower and repeatable. The gripper version
  is a tendon that shortens the segment past the critical compression, holds it there,
  and releases by letting the skin straighten the rods.'
bio_scale_mm:
- 178.0
- 229.0
print_scale_mm:
- 22.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- servo
- pneumatic
- passive
parameters:
- name: axial_compression_strain_pct
  min: 3
  max: 20
  unit: '%'
  note: proposed; the source gives loads qualitatively, no threshold
- name: radial_bulge_strain_pct
  min: 5
  max: 40
  unit: '%'
  note: proposed output of the snap; sets how far a pad is pushed out
- name: rod_count
  min: 6
  max: 16
  unit: count
  note: fewer rods, lower critical compression
- name: skin_wall_mm
  min: 0.8
  max: 2.5
  unit: mm
  note: inextensible TPU skin that converts compression into radius
- name: annulus_state
  min: null
  max: null
  unit: null
  note: dry versus filled; the source's controlling variable
- name: annulus_fill_durometer_shore00
  min: 30
  max: 90
  unit: Shore 00
  note: printed or injected gel/foam filler, proposed damping lever
- name: external_pressure_MPa
  min: 18
  max: 20
  unit: MPa
  note: 'derived, not printed in the abstract: the 1800 and 2000 m test depths cited
    in the source; a gripper never reaches it, so scale by rod stiffness'
references:
- doi: 10.1115/omae2004-51352
  arxiv: null
  title: Instability of Tensile Armour Layers of Flexible Pipes Under External Pressure
  year: 2004
  resolved: true
tags:
- lock
- stiffen
- conform
- wipe
- reach
confidence: 0.4
status: verified
restricted: false
notes: 'OVERLAP: post-buckling stiffness switching is a crowded area in this library
  - blk_buckling_honeycomb_bimodal_stiffness, blk_sector_angle_tuned_buckling_cascade,
  blk_buckling_planta_adaptive_finger, blk_retractable_anti_buckling_sheath, blk_auxetic_lattice_orientation_tuned_caging,
  plus the waterbomb and bistable-arch cards. The one lever I can add that none of
  them carry is the interstitial annulus: this source says the mode of failure is
  decided by whether the sliding gap is dry or flooded, which in print language is
  an infill, grease, silicone or foam filling of the sliding gap, chosen at print
  time, that damps the snap and steers it to radial or lateral. DOUBT: the source
  treats both modes as damage mechanisms to be designed out, so turning one into a
  lock is my extrapolation and the thresholds are unverified; hence 0.4. bio_scale_mm
  again reports the source''s structure (7 and 9 inch risers) because no organism
  is measured; print_scale_mm 22-45 mm is the bulged outer diameter that a wiping
  pad on a finger would sweep against a concave panel.'
provenance:
  query: armadillo osteoderm flexible armour mechanics
  seed: j034
  source: crossref
  worker: j034
  batch: 3
---

# Birdcage radial bulge lock

Organism: None named in the source - tensile-armour instability of unbonded flexible risers; offered as a gripper mechanism by analogy with a band of armour lifting.

Structure. A short sleeve of helical rods or ribs tied inside an inextensible, radially flexible skin, i.e. the same stack as the friction sleeve but run the other way, so the rods go into axial compression instead of axial tension.

Function. In the pipe this is damage to be avoided; as a brick it is a step change on demand - the sleeve holds its diameter until the compression passes a threshold, then the rods lift and the tube bulges or necks abruptly, pressing an outer face hard against a curved wall or locking the segment at a set bend.

Mechanism. Under high axial compression the wound layer is unstable: it either distorts radially (birdcaging) or buckles sideways, the lateral mode being the one that shows up when cyclic bending is superimposed. What picks the two modes is the state of the sliding annulus between layers - the paper finds a dry annulus and a flooded annulus give markedly different lateral-buckling behaviour - so the same geometry can be tuned at print or post-fill time towards radial bulge or towards sideways kink, and a damped annulus makes the snap slower and repeatable. The gripper version is a tendon that shortens the segment past the critical compression, holds it there, and releases by letting the skin straighten the rods.

Scale: organism 178 to 229 mm; proposed brick 22 to 45 mm.

References:
- Instability of Tensile Armour Layers of Flexible Pipes Under External Pressure (2004), doi:10.1115/omae2004-51352

Notes. OVERLAP: post-buckling stiffness switching is a crowded area in this library - blk_buckling_honeycomb_bimodal_stiffness, blk_sector_angle_tuned_buckling_cascade, blk_buckling_planta_adaptive_finger, blk_retractable_anti_buckling_sheath, blk_auxetic_lattice_orientation_tuned_caging, plus the waterbomb and bistable-arch cards. The one lever I can add that none of them carry is the interstitial annulus: this source says the mode of failure is decided by whether the sliding gap is dry or flooded, which in print language is an infill, grease, silicone or foam filling of the sliding gap, chosen at print time, that damps the snap and steers it to radial or lateral. DOUBT: the source treats both modes as damage mechanisms to be designed out, so turning one into a lock is my extrapolation and the thresholds are unverified; hence 0.4. bio_scale_mm again reports the source's structure (7 and 9 inch risers) because no organism is measured; print_scale_mm 22-45 mm is the bulged outer diameter that a wiping pad on a finger would sweep against a concave panel.
