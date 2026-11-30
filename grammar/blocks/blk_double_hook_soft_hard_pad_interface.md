---
id: blk_double_hook_soft_hard_pad_interface
name: Double-hook soft-hard pad interface
organism: None named (a design-envelope study of 2.5D geometric interlock cells; no
  organism in the source)
structure: The bonding plane between a very soft layer and a hard body is replaced
  by an array of protruding cells moulded into the interface. Two shapes were compared,
  an anti-trapezoidal cell (overhanging taper, one shoulder) and a double-hook cell
  (a second shoulder in series along the pull-out path); the soft side is hydrogel
  deposited into the negative of the cell field, the hard side polylactide.
function: It keeps a soft padding or wiping layer attached to a hard shell under tension
  and fracture without adhesive, stitching or primer, so a worn face comes off and
  a new one goes on. In the source the target is clinical soft-hard interfaces where
  the two materials cannot be chemically bonded.
mechanism: 'Load transfers from the soft layer into the shoulders of the cells, which
  the hard body holds in geometric interference, so pull-out has to deflect and tear
  the soft material around each shoulder in turn. Adding the second shoulder lengthened
  that path and raised both strength and work to failure: 190% more maximum force
  and 340% more fracture toughness than the anti-trapezoid, and 500-990% and 350-1200%
  over the flat, inset and 90-degree controls. Finite-element analysis plus digital
  image correlation were used to find which geometric parameters actually carry the
  load.'
bio_scale_mm:
- 20.0
- 60.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence:
- Anti-trapezoidal and double-hook interlock cells in polylactide (PLA) printed by
  fused deposition modelling in a hybrid machine that simultaneously pneumatically
  extrudes the mating hydrogel face, Kunkels 2025
other_print_evidence:
- Hydrogel counter-face deposited by pneumatic extrusion in the same hybrid build
  (not a filament process), Kunkels 2025
actuation:
- passive
- host_jaw
parameters:
- name: cell geometry
  min: null
  max: null
  unit: null
  note: 'categorical: anti-trapezoidal vs double-hook; the double hook was the better
    performer on both force and toughness'
- name: maximum force gain, double-hook over anti-trapezoidal
  min: 190.0
  max: 190.0
  unit: '%'
  note: source-reported Fmax increase
- name: fracture toughness gain, double-hook over anti-trapezoidal
  min: 340.0
  max: 340.0
  unit: '%'
  note: source-reported W increase
- name: maximum force gain over flat, inset and 90-degree interfaces
  min: 500.0
  max: 990.0
  unit: '%'
  note: control groups were plain flat, inset and 90-degree interfaces
- name: fracture toughness gain over the same controls
  min: 350.0
  max: 1200.0
  unit: '%'
  note: source-reported range
- name: cell height and pitch
  min: null
  max: null
  unit: mm
  note: no dimension in the abstract, which is all that was available for this hit;
    must be read off the paper's figures before templating
- name: hook shoulder count
  min: 1
  max: 2
  unit: count
  note: one shoulder (anti-trapezoid) vs two in series (double hook) - the design
    knob the result turns on
- name: soft-side material
  min: null
  max: null
  unit: null
  note: source uses hydrogel; for a gripper pad the analogue is cast or printed TPU,
    which is stiffer and will change the failure mode
references:
- doi: 10.1002/admt.202401081
  arxiv: null
  title: High-Performance 3D Printed Mechanically Interlocked Soft-Hard Interfaces
    of Hydrogels and Polylactide
  year: 2025
  resolved: true
- doi: 10.1177/14644207251389133
  arxiv: null
  title: 'Mechanical interlocking in materials joining by additive manufacturing:
    A short review'
  year: 2025
  resolved: true
- doi: 10.1016/j.matdes.2026.116872
  arxiv: null
  title: A systematic review on interlocking structures to enhance dissimilar materials
    joining by additive manufacturing
  year: 2026
  resolved: true
tags:
- lock
- adhere
- wipe
confidence: 0.65
status: verified
restricted: false
notes: 'This is the one card in the set whose printed evidence is genuinely fused
  filament, so it carries the mechanism-class requirement for the seed. OVERLAP: blk_thermally_re_settable_printed_hook
  reaches a double-hook shape from the opposite problem (recovering a snag hook deformed
  in use) - a curator may want the shoulder-count knob merged there; also overlaps
  blk_printed_foam_tpu_pad_with_taped_friction, blk_bristle_anchor_rings_in_a_bore
  and blk_auxetic_rib_conforming_contact_liner on ''mechanically anchor a compliant
  face to a printed rigid body'', and it is a better answer than tape for the cloth-and-sponge-holding
  class: hook the wipe pad on, peel it off when loaded with grit. The two reviews
  are cited only as classification context (geometric, frictional, hybrid and material-based
  interlocking; micro-features vs macro-pins vs macro-lattices) - neither was read
  beyond its abstract and neither is printed evidence for this geometry. DISCLOSURE:
  abstract only for the Kunkels hit (no text_file supplied, so no cell dimension,
  no absolute newtons, no layer height); bio_scale_mm repeats print_scale_mm because
  there is no organism. print_scale_mm [20, 60] is my proposal: the interface patch
  on a fingertip shell, with the individual hook at 3-8 mm so it clears a 0.4 mm bead
  in both materials. Residual risk to close by a printed coupon: hydrogel-to-PLA numbers
  may not transfer to TPU-to-PETG, where the soft side is far tougher and the failure
  may move into the TPU webbing between hooks.'
provenance:
  query: printed mechanical interlocking hooks
  seed: p021
  source: openalex
  worker: p021
  batch: 3
---

# Double-hook soft-hard pad interface

Organism: None named (a design-envelope study of 2.5D geometric interlock cells; no organism in the source).

Structure. The bonding plane between a very soft layer and a hard body is replaced by an array of protruding cells moulded into the interface. Two shapes were compared, an anti-trapezoidal cell (overhanging taper, one shoulder) and a double-hook cell (a second shoulder in series along the pull-out path); the soft side is hydrogel deposited into the negative of the cell field, the hard side polylactide.

Function. It keeps a soft padding or wiping layer attached to a hard shell under tension and fracture without adhesive, stitching or primer, so a worn face comes off and a new one goes on. In the source the target is clinical soft-hard interfaces where the two materials cannot be chemically bonded.

Mechanism. Load transfers from the soft layer into the shoulders of the cells, which the hard body holds in geometric interference, so pull-out has to deflect and tear the soft material around each shoulder in turn. Adding the second shoulder lengthened that path and raised both strength and work to failure: 190% more maximum force and 340% more fracture toughness than the anti-trapezoid, and 500-990% and 350-1200% over the flat, inset and 90-degree controls. Finite-element analysis plus digital image correlation were used to find which geometric parameters actually carry the load.

Scale: organism 20 to 60 mm; proposed brick 20 to 60 mm.

FDM evidence:
- Anti-trapezoidal and double-hook interlock cells in polylactide (PLA) printed by fused deposition modelling in a hybrid machine that simultaneously pneumatically extrudes the mating hydrogel face, Kunkels 2025

Other print evidence (not FDM):
- Hydrogel counter-face deposited by pneumatic extrusion in the same hybrid build (not a filament process), Kunkels 2025

References:
- High-Performance 3D Printed Mechanically Interlocked Soft-Hard Interfaces of Hydrogels and Polylactide (2025), doi:10.1002/admt.202401081
- Mechanical interlocking in materials joining by additive manufacturing: A short review (2025), doi:10.1177/14644207251389133
- A systematic review on interlocking structures to enhance dissimilar materials joining by additive manufacturing (2026), doi:10.1016/j.matdes.2026.116872

Notes. This is the one card in the set whose printed evidence is genuinely fused filament, so it carries the mechanism-class requirement for the seed. OVERLAP: blk_thermally_re_settable_printed_hook reaches a double-hook shape from the opposite problem (recovering a snag hook deformed in use) - a curator may want the shoulder-count knob merged there; also overlaps blk_printed_foam_tpu_pad_with_taped_friction, blk_bristle_anchor_rings_in_a_bore and blk_auxetic_rib_conforming_contact_liner on 'mechanically anchor a compliant face to a printed rigid body', and it is a better answer than tape for the cloth-and-sponge-holding class: hook the wipe pad on, peel it off when loaded with grit. The two reviews are cited only as classification context (geometric, frictional, hybrid and material-based interlocking; micro-features vs macro-pins vs macro-lattices) - neither was read beyond its abstract and neither is printed evidence for this geometry. DISCLOSURE: abstract only for the Kunkels hit (no text_file supplied, so no cell dimension, no absolute newtons, no layer height); bio_scale_mm repeats print_scale_mm because there is no organism. print_scale_mm [20, 60] is my proposal: the interface patch on a fingertip shell, with the individual hook at 3-8 mm so it clears a 0.4 mm bead in both materials. Residual risk to close by a printed coupon: hydrogel-to-PLA numbers may not transfer to TPU-to-PETG, where the soft side is far tougher and the failure may move into the TPU webbing between hooks.
