---
id: blk_concave_curvature_matched_drainage_pad
name: Concave curvature-matched drainage pad
organism: Tree frogs (Hylidae/Rhacophoridae; the SEM sample in the source is a green
  rainbow frog)
structure: The toe pad is a dense array of polygonal, mostly hexagonal keratinised
  pillars separated by open channels, carried on a joint that lets the whole pad bend
  onto a rounded branch. The built version is a 15 x 10 x 4 mm tear-resistant silicone
  60A pad whose contact face is pre-dished concave and carries 15 um high hexagonal
  pillars.
function: Lets the frog hold and climb on wet curved surfaces with no suction, and
  lets a robot arm grip, carry and twist wet objects such as reagent bottles without
  slipping. Against a flat smooth pad the dished micropillar pad gave about 40 per
  cent more transverse friction and kept over 90 per cent of it after 10,000 contact
  cycles.
mechanism: 'Dishing the face to the object curvature turns edge contact into matched-area
  contact, so the Hertzian contact area grows and stress spreads evenly instead of
  concentrating at the rim. Squeezing liquid out into the open pillar channels restores
  solid-to-solid contact inside a wet film, which is where the friction comes from.
  Bending the array closes neighbouring pillars together, so the source derives a
  critical-curvature bound (its Eq. 3): the pad must be dished enough to conform and
  shallow enough to keep draining.'
bio_scale_mm:
- 0.005
- 0.03
print_scale_mm:
- 15.0
- 45.0
fdm_evidence: []
other_print_evidence:
- Hot-pressed tear-resistant silicone 60A pad with a hexagonal micropillar face, moulded
  in an electroplated nickel shim that was cold-bent on a cylindrical mandrel to set
  the concave curvature (silicone, Ji et al. 2026)
- Tree-frog micropatterned pads fitted to a soft robotic gripper for picking wet food;
  the abstract does not state how the pads were made (Nguyen 2023)
actuation:
- passive
- host_jaw
parameters:
- name: pad face curvature
  min: 0
  max: 40
  unit: 1/m
  note: built pad face 20 1/m, glass substrate tested at 40 1/m; Eq. 3 of the source
    caps the curvature at which the pillar channels stay open
- name: pad length
  min: 15
  max: 15
  unit: mm
  note: value used on the robot arm end-effector
- name: pad width
  min: 10
  max: 10
  unit: mm
  note: value used on the robot arm end-effector
- name: pad thickness
  min: 4
  max: 4
  unit: mm
  note: as built; thin enough to bend onto a curved object
- name: micropillar height
  min: 0.015
  max: 0.015
  unit: mm
  note: 15 um pillars on the replica
- name: micropillar width
  min: 0.03
  max: 0.03
  unit: mm
  note: 30 um hexagonal pillars at 2.5 um spacing
- name: liquid film dose
  min: 10
  max: 30
  unit: mg/cm^2
  note: the advantage appears at 10 mg/cm2 and above (3 spray passes of water or ISO
    VG 22 oil); the 30 ceiling is my extrapolation
- name: normal preload
  min: 3
  max: 3
  unit: N
  note: shear force saturates beyond 3 N in their preload sweep
references:
- doi: 10.26599/frict.2026.9441256
  arxiv: null
  title: Tree-frog inspired friction pads provide positive curved contact performance
    in wet environment
  year: 2026
  resolved: true
- doi: 10.1088/2631-8695/ad17e4
  arxiv: null
  title: Picking food by robot hand with tree-frog like pad in various wet conditions
  year: 2023
  resolved: true
- doi: 10.1093/icb/icaa037
  arxiv: null
  title: Design of Tree-Frog-Inspired Adhesives
  year: 2020
  resolved: true
tags:
- grasp
- conform
- adhere
- wipe
confidence: 0.55
status: verified
restricted: false
notes: 'Overlap: the drainage half repeats blk_tree_frog_hexagonal_drainage_pad, blk_tree_frog_hexagonal_toe_pad_cells
  and blk_tree_frog_wet_capillary_toe_pad; the pre-curved shell is new and sits next
  to pad_plain conforming liners such as blk_auxetic_rib_conforming_contact_liner.
  What it adds is the trade-off rule itself, that conformance closes the drainage
  channels past a critical curvature so curvature and channel pitch must be set together,
  plus robot-scale pad dimensions. print_scale_mm: 15 mm is the length of the pad
  they actually mounted on the arm, 45 mm is my upper bound for a cobot fingertip
  pad; bio_scale_mm is the reported epithelial pillar scale because no source in this
  batch gives a whole toe pad diameter. Risk for FDM: the pad is 2.4 MPa silicone
  at Shore 60A (Poisson 0.48), softer than TPU, so a printed pad needs thinner walls
  or lower infill to reach the same conforming strain, and the 15-30 um pillars are
  far below FDM resolution, so a print would carry a coarse 0.4-1 mm channel lattice
  instead. No FDM or filament build is reported by any source read for this seed.'
provenance:
  query: tree frog inspired soft pad friction printed
  seed: g013
  source: s2
  worker: g013
  batch: 3
---

# Concave curvature-matched drainage pad

Organism: Tree frogs (Hylidae/Rhacophoridae; the SEM sample in the source is a green rainbow frog).

Structure. The toe pad is a dense array of polygonal, mostly hexagonal keratinised pillars separated by open channels, carried on a joint that lets the whole pad bend onto a rounded branch. The built version is a 15 x 10 x 4 mm tear-resistant silicone 60A pad whose contact face is pre-dished concave and carries 15 um high hexagonal pillars.

Function. Lets the frog hold and climb on wet curved surfaces with no suction, and lets a robot arm grip, carry and twist wet objects such as reagent bottles without slipping. Against a flat smooth pad the dished micropillar pad gave about 40 per cent more transverse friction and kept over 90 per cent of it after 10,000 contact cycles.

Mechanism. Dishing the face to the object curvature turns edge contact into matched-area contact, so the Hertzian contact area grows and stress spreads evenly instead of concentrating at the rim. Squeezing liquid out into the open pillar channels restores solid-to-solid contact inside a wet film, which is where the friction comes from. Bending the array closes neighbouring pillars together, so the source derives a critical-curvature bound (its Eq. 3): the pad must be dished enough to conform and shallow enough to keep draining.

Scale: organism 0.005 to 0.03 mm; proposed brick 15 to 45 mm.

Other print evidence (not FDM):
- Hot-pressed tear-resistant silicone 60A pad with a hexagonal micropillar face, moulded in an electroplated nickel shim that was cold-bent on a cylindrical mandrel to set the concave curvature (silicone, Ji et al. 2026)
- Tree-frog micropatterned pads fitted to a soft robotic gripper for picking wet food; the abstract does not state how the pads were made (Nguyen 2023)

References:
- Tree-frog inspired friction pads provide positive curved contact performance in wet environment (2026), doi:10.26599/frict.2026.9441256
- Picking food by robot hand with tree-frog like pad in various wet conditions (2023), doi:10.1088/2631-8695/ad17e4
- Design of Tree-Frog-Inspired Adhesives (2020), doi:10.1093/icb/icaa037

Notes. Overlap: the drainage half repeats blk_tree_frog_hexagonal_drainage_pad, blk_tree_frog_hexagonal_toe_pad_cells and blk_tree_frog_wet_capillary_toe_pad; the pre-curved shell is new and sits next to pad_plain conforming liners such as blk_auxetic_rib_conforming_contact_liner. What it adds is the trade-off rule itself, that conformance closes the drainage channels past a critical curvature so curvature and channel pitch must be set together, plus robot-scale pad dimensions. print_scale_mm: 15 mm is the length of the pad they actually mounted on the arm, 45 mm is my upper bound for a cobot fingertip pad; bio_scale_mm is the reported epithelial pillar scale because no source in this batch gives a whole toe pad diameter. Risk for FDM: the pad is 2.4 MPa silicone at Shore 60A (Poisson 0.48), softer than TPU, so a printed pad needs thinner walls or lower infill to reach the same conforming strain, and the 15-30 um pillars are far below FDM resolution, so a print would carry a coarse 0.4-1 mm channel lattice instead. No FDM or filament build is reported by any source read for this seed.
