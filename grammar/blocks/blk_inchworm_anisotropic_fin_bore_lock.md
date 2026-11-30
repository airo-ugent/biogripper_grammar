---
id: blk_inchworm_anisotropic_fin_bore_lock
name: Inchworm anisotropic fin bore lock
organism: Geometridae larvae (inchworm / geometer moth caterpillars), abdominal prolegs
  and anal clamps gripping a stem; the source names only the inchworm gait analogy,
  not the proleg anatomy
structure: A corrugated bellows body carrying a few reconfigurable fins standing out
  at an angle from the surface, proportioned so their tips reach into the ridges of
  a corrugated pipe.
function: Anchors the crawler inside a drainage pipe so the body can push or pull
  itself past the locked point, in curved and vertical bores as well as straight ones,
  with no separate brake.
mechanism: Each fin bends easily one way and resists strongly the other, so it rides
  over a ridge when the body advances and digs under that ridge when the load tries
  to pull back, self-locking purely through stiffness anisotropy. The bellows stroke
  is sized so one actuation cycle always moves an exact integer number of ridge pitches,
  which lets the robot locate itself by counting cycles. Fin and bellows compliance
  were designed by finite-element analysis against the measured stress-strain curve
  of the printed TPU, and a four-inch drainage pipe prototype confirmed the anisotropic
  fin stiffness.
bio_scale_mm:
- 40.0
- 102.0
print_scale_mm:
- 40.0
- 110.0
fdm_evidence: []
other_print_evidence:
- bellows body and reconfigurable anisotropic fins, 3D printed in TPU with the stress-strain
  relationship of the printed material measured and used for the FEA design; the abstract
  does not say FDM or fused filament so the process is recorded as unstated, Luedtke
  2025
actuation:
- passive
- tendon
- servo
parameters:
- name: bore_inner_diameter_mm
  min: 101.6
  max: 101.6
  unit: mm
  note: four-inch subsurface agricultural drainage pipe, the bore the robot was tested
    in
- name: fin_count
  min: 2
  max: 6
  unit: count
  note: not stated per body in the abstract; my proposal for a printed band that self-locks
    without jamming
- name: fin_rake_deg
  min: 20
  max: 60
  unit: deg
  note: the abstract says the fins are angled and reconfigurable but gives no angle,
    so this is the swept print parameter
- name: ridge_pitch_mm
  min: null
  max: null
  unit: mm
  note: advance per cycle is defined as the ridge-to-ridge distance; the value itself
    is not in the abstract
- name: advance_per_cycle
  min: 1
  max: null
  unit: ridge pitches
  note: integer-multiple advance per actuation cycle, set by the contraction/expansion
    stroke; this is the self-localisation feature
- name: fin_stiffness_anisotropy_ratio
  min: null
  max: null
  unit: '-'
  note: forward-bend versus backward-bend stiffness, the FEA design target; no number
    in the abstract
- name: bellows_stroke_pct
  min: null
  max: null
  unit: '%'
  note: axial stroke must exceed one ridge pitch to advance; report as a fraction
    of bellows free length
references:
- doi: 10.1109/tmech.2025.3569475
  arxiv: null
  title: A 3D-Printed Worm-Like Robot for Corrugated Pipes Using Anisotropic Fins
  year: 2025
  resolved: true
- doi: 10.1177/0278364911432486
  arxiv: null
  title: Continuous wave peristaltic motion in a robot
  year: 2012
  resolved: true
tags:
- lock
- grasp
- wrap
- reach
- conform
confidence: 0.8
status: verified
restricted: false
notes: 'The strongest printed-material evidence in the seed: Luedtke 2025 characterises
  the stress-strain of the 3D-printed compliant material, named as TPU, and uses it
  in FEA to design both bellows compliance and fin stiffness anisotropy; the word
  FDM never appears in the abstract, so under the brief''s no-inference rule the entry
  sits in other_print_evidence with a flag to read the full text before citing it
  as fused filament (TPU strongly suggests a filament machine). The only hard size
  is the four-inch bore, 101.6 mm; no anatomy dimensions are reported, so bio_scale_mm
  is the printed robot''s functional fin-plus-bellows unit sized to that bore, and
  print_scale_mm 40-110 mm repeats it so one printed band can serve as a self-locking
  collar on a pipe, thread or rib. No snap force, snap time, peel or shear force on
  fabric or foam, adhesion pressure in kPa, or cleaning/removal fraction is reported
  by this source or any other in the seed. Overlap: pad_scales (snake ventral scales,
  anisotropic friction at 1-4 mm pitch) is the same one-way-friction principle, and
  this card is the coarse-bore version at 10-40 mm feature scale where the fin acts
  as a structural lock rather than a surface tread; it also overlaps pad_microspine
  (hinged hook lock) and ratchet (positive lock). Counterweight from the same seed:
  Boxerbaum 2012''s model shows smooth constant-velocity peristalsis does not need
  strong anisotropic ground friction because the internal acceleration forces sum
  to zero, and that slip is governed by transition timing between lifted and grounded
  phases - so directional fins earn their keep mainly where ridges exist, which for
  a cleaning gripper means corrugations, threads and ribs.'
provenance:
  query: peristaltic worm robot 3D printed
  seed: c017
  source: openalex
  worker: c017
  batch: 4
---

# Inchworm anisotropic fin bore lock

Organism: Geometridae larvae (inchworm / geometer moth caterpillars), abdominal prolegs and anal clamps gripping a stem; the source names only the inchworm gait analogy, not the proleg anatomy.

Structure. A corrugated bellows body carrying a few reconfigurable fins standing out at an angle from the surface, proportioned so their tips reach into the ridges of a corrugated pipe.

Function. Anchors the crawler inside a drainage pipe so the body can push or pull itself past the locked point, in curved and vertical bores as well as straight ones, with no separate brake.

Mechanism. Each fin bends easily one way and resists strongly the other, so it rides over a ridge when the body advances and digs under that ridge when the load tries to pull back, self-locking purely through stiffness anisotropy. The bellows stroke is sized so one actuation cycle always moves an exact integer number of ridge pitches, which lets the robot locate itself by counting cycles. Fin and bellows compliance were designed by finite-element analysis against the measured stress-strain curve of the printed TPU, and a four-inch drainage pipe prototype confirmed the anisotropic fin stiffness.

Scale: organism 40 to 102 mm; proposed brick 40 to 110 mm.

Other print evidence (not FDM):
- bellows body and reconfigurable anisotropic fins, 3D printed in TPU with the stress-strain relationship of the printed material measured and used for the FEA design; the abstract does not say FDM or fused filament so the process is recorded as unstated, Luedtke 2025

References:
- A 3D-Printed Worm-Like Robot for Corrugated Pipes Using Anisotropic Fins (2025), doi:10.1109/tmech.2025.3569475
- Continuous wave peristaltic motion in a robot (2012), doi:10.1177/0278364911432486

Notes. The strongest printed-material evidence in the seed: Luedtke 2025 characterises the stress-strain of the 3D-printed compliant material, named as TPU, and uses it in FEA to design both bellows compliance and fin stiffness anisotropy; the word FDM never appears in the abstract, so under the brief's no-inference rule the entry sits in other_print_evidence with a flag to read the full text before citing it as fused filament (TPU strongly suggests a filament machine). The only hard size is the four-inch bore, 101.6 mm; no anatomy dimensions are reported, so bio_scale_mm is the printed robot's functional fin-plus-bellows unit sized to that bore, and print_scale_mm 40-110 mm repeats it so one printed band can serve as a self-locking collar on a pipe, thread or rib. No snap force, snap time, peel or shear force on fabric or foam, adhesion pressure in kPa, or cleaning/removal fraction is reported by this source or any other in the seed. Overlap: pad_scales (snake ventral scales, anisotropic friction at 1-4 mm pitch) is the same one-way-friction principle, and this card is the coarse-bore version at 10-40 mm feature scale where the fin acts as a structural lock rather than a surface tread; it also overlaps pad_microspine (hinged hook lock) and ratchet (positive lock). Counterweight from the same seed: Boxerbaum 2012's model shows smooth constant-velocity peristalsis does not need strong anisotropic ground friction because the internal acceleration forces sum to zero, and that slip is governed by transition timing between lifted and grounded phases - so directional fins earn their keep mainly where ridges exist, which for a cleaning gripper means corrugations, threads and ribs.
