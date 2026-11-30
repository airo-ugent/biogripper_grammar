---
id: blk_aldrovanda_midrib_bending_snap_trap
name: Aldrovanda midrib-bending snap trap
organism: Aldrovanda vesiculosa (waterwheel plant, Droseraceae)
structure: Two modified-leaf lobes 4-7 mm long joined along a single central midrib,
  each lobe a thick three-layered central band beside the midrib grading into a thin
  one-layered flexible margin, with about 20 sensitive trigger hairs on the inner
  face. The midrib is pre-tensioned while the trap is open and is stiffer than the
  lobes because of a central vascular bundle and orthogonal cell orientation.
function: 'Underwater prey capture: touching a trigger hair shuts the trap in roughly
  20-100 ms, about ten times faster than its terrestrial sister Dionaea, and the same
  trap reopens and fires again, so the motion is fast and reversible rather than an
  explosive one-shot.'
mechanism: 'Potassium fluxes drop turgor in the motor-zone cells flanking the midrib,
  the outer epidermal cells elongate, and the midrib bends from nearly straight into
  an arc of about 12 mm radius. The lobes never change their own curvature: they are
  kinematically dragged together by the bending, shortening midrib, so a minute midrib
  strain amplifies into a large lobe rotation. The membrane model gives a smooth monotonic
  energy curve with no discontinuity, i.e. no snap-buckling, so closure speed is set
  by turgor-change rate and water damping (elastic relaxation alone would take under
  3 ms) and the load path stays stable and reversible.'
bio_scale_mm:
- 2.0
- 7.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- hydraulic
- tendon
- passive
parameters:
- name: jaw span across both lobes
  min: 40
  max: 90
  unit: mm
  note: printed; the biological trap is 2-7 mm, so the fingertip-scale brick is a
    10-20x enlargement of the organ
- name: lobe length
  min: 20
  max: 45
  unit: mm
  note: printed; 4-7 mm biological lobe (Poppinga & Joyeux 2011 model leaf 4 x 2.6
    mm)
- name: midrib arc radius in closed state
  min: 50
  max: 150
  unit: mm
  note: printed; model value R0 = 12 mm for a 4 mm trap, i.e. about 3x lobe length
    - keep that ratio
- name: midrib-to-lobe stiffness ratio
  min: 2
  max: 6
  unit: ratio
  note: FE used E = 30 MPa midrib against E = 10 MPa lobes (parenchyma range 0.3-14
    MPa, membrane model 5 MPa); in a print set it by wall count and infill, not by
    mixing filament
- name: opening angle
  min: 20
  max: 60
  unit: deg
  note: typical open trap 50 deg; 20 deg is the central angle of the closed midrib
    arc in the 2011 model
- name: lobe wall thickness
  min: 0.8
  max: 2.5
  unit: mm
  note: biological membrane 40-70 um for Aldrovanda, 400 um for Dionaea; keep at least
    three perimeters
- name: lobe gap in closed state
  min: 1
  max: 4
  unit: mm
  note: printed; model closed-lobe separation D = 1.54 mm on a 4 mm trap, 3 mm on
    a 20 mm Dionaea
- name: trigger points per lobe
  min: 3
  max: 20
  unit: count
  note: Aldrovanda ~20 inner-surface hairs per lobe, Dionaea 3; space them over the
    printed lobe
references:
- doi: 10.1098/rspb.2018.0012
  arxiv: null
  title: How the carnivorous waterwheel plant (Aldrovanda vesiculosa) snaps
  year: 2018
  resolved: true
- doi: 10.1103/physreve.84.041928
  arxiv: null
  title: Different mechanics of snap-trapping in the two closely related carnivorous
    plants Dionaea muscipula and Aldrovanda vesiculosa
  year: 2011
  resolved: true
- doi: 10.1093/aob/mcaa135
  arxiv: null
  title: Functional-morphological analyses of the delicate snap-traps of the aquatic
    carnivorous waterwheel plant (Aldrovanda vesiculosa) with 2D and 3D imaging techniques
  year: 2020
  resolved: true
tags:
- capture
- grasp
- lock
- conform
confidence: 0.6
status: verified
restricted: false
notes: 'Overlap: the library''s snap-trap bricks are all the DIONAEA case - blk_venus_flytrap,
  blk_venus_flytrap_bistable_snapping_lobe, blk_flytrap_lobe_thickness_gradient_snap,
  blk_bistable_snap_through_dome_foot - which invert lobe curvature and fire through
  a buckling instability. This card is the deliberate counter-case: closure with no
  curvature change and no snap-through, so the finger can close, hold and reopen smoothly
  without a latch kick disturbing a wiping stroke. For turgor-style drive it is adjacent
  to blk_swelling_pressurized_nucleus_core_joint and blk_water_swollen_angled_fibre_helical_coil,
  but here the swelling sits in a thin band flanking a pre-tensioned spine, which
  is what does the amplification. Print scale chosen by taking the 4-7 mm biological
  trap to fingertip size (40-90 mm span) so the 40-70 um membrane becomes a printable
  0.8-2.5 mm wall; stiffness ratio kept as geometry/infill rather than material, since
  one brick should print in one TPU or PETG spool. Nothing was printed by any source:
  Westermeier 2018 modelled it in ANSYS (BEAM188 Timoshenko beams, SHELL181 Reissner-Mindlin
  shells), Poppinga & Joyeux 2011 in a triangulated membrane with Langevin dynamics;
  the 2018 paper explicitly aims at ''novel biomimetic compliant mechanisms'' but
  builds none. Residual risk: with a stable load path there is no self-acceleration,
  so a printed version needs either a fast fluid pulse or a pre-tensioned spine to
  get anywhere near the biological 20-100 ms, and its holding force is then set by
  the actuator, not by a latch.'
provenance:
  query: Aldrovanda snap trap
  seed: b016
  source: openalex
  worker: b016
  batch: 3
---

# Aldrovanda midrib-bending snap trap

Organism: Aldrovanda vesiculosa (waterwheel plant, Droseraceae).

Structure. Two modified-leaf lobes 4-7 mm long joined along a single central midrib, each lobe a thick three-layered central band beside the midrib grading into a thin one-layered flexible margin, with about 20 sensitive trigger hairs on the inner face. The midrib is pre-tensioned while the trap is open and is stiffer than the lobes because of a central vascular bundle and orthogonal cell orientation.

Function. Underwater prey capture: touching a trigger hair shuts the trap in roughly 20-100 ms, about ten times faster than its terrestrial sister Dionaea, and the same trap reopens and fires again, so the motion is fast and reversible rather than an explosive one-shot.

Mechanism. Potassium fluxes drop turgor in the motor-zone cells flanking the midrib, the outer epidermal cells elongate, and the midrib bends from nearly straight into an arc of about 12 mm radius. The lobes never change their own curvature: they are kinematically dragged together by the bending, shortening midrib, so a minute midrib strain amplifies into a large lobe rotation. The membrane model gives a smooth monotonic energy curve with no discontinuity, i.e. no snap-buckling, so closure speed is set by turgor-change rate and water damping (elastic relaxation alone would take under 3 ms) and the load path stays stable and reversible.

Scale: organism 2 to 7 mm; proposed brick 40 to 90 mm.

References:
- How the carnivorous waterwheel plant (Aldrovanda vesiculosa) snaps (2018), doi:10.1098/rspb.2018.0012
- Different mechanics of snap-trapping in the two closely related carnivorous plants Dionaea muscipula and Aldrovanda vesiculosa (2011), doi:10.1103/physreve.84.041928
- Functional-morphological analyses of the delicate snap-traps of the aquatic carnivorous waterwheel plant (Aldrovanda vesiculosa) with 2D and 3D imaging techniques (2020), doi:10.1093/aob/mcaa135

Notes. Overlap: the library's snap-trap bricks are all the DIONAEA case - blk_venus_flytrap, blk_venus_flytrap_bistable_snapping_lobe, blk_flytrap_lobe_thickness_gradient_snap, blk_bistable_snap_through_dome_foot - which invert lobe curvature and fire through a buckling instability. This card is the deliberate counter-case: closure with no curvature change and no snap-through, so the finger can close, hold and reopen smoothly without a latch kick disturbing a wiping stroke. For turgor-style drive it is adjacent to blk_swelling_pressurized_nucleus_core_joint and blk_water_swollen_angled_fibre_helical_coil, but here the swelling sits in a thin band flanking a pre-tensioned spine, which is what does the amplification. Print scale chosen by taking the 4-7 mm biological trap to fingertip size (40-90 mm span) so the 40-70 um membrane becomes a printable 0.8-2.5 mm wall; stiffness ratio kept as geometry/infill rather than material, since one brick should print in one TPU or PETG spool. Nothing was printed by any source: Westermeier 2018 modelled it in ANSYS (BEAM188 Timoshenko beams, SHELL181 Reissner-Mindlin shells), Poppinga & Joyeux 2011 in a triangulated membrane with Langevin dynamics; the 2018 paper explicitly aims at 'novel biomimetic compliant mechanisms' but builds none. Residual risk: with a stable load path there is no self-acceleration, so a printed version needs either a fast fluid pulse or a pre-tensioned spine to get anywhere near the biological 20-100 ms, and its holding force is then set by the actuator, not by a latch.
