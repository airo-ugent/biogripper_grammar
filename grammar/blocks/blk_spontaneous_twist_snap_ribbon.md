---
id: blk_spontaneous_twist_snap_ribbon
name: Spontaneous-twist snap ribbon
organism: none (anisotropic twisted snap strip, model object)
structure: A flat orthotropic strip - printed so its stiffness along the length and
  across the width differ deliberately - that carries a spontaneous twist along its
  axis instead of a spontaneous double curvature. Tensile stiffness, shear stiffness
  and the twist all enter the energy landscape separately.
function: 'It flips between two stable states that are mirror images in twist while
  staying essentially flat, giving a printed ribbon two stable orientations with no
  hinge. On a gripper this is a torsional snap: the ribbon holds a flat approach posture
  and jumps to the opposite twist to hook or lock, and it is the trick that would
  let one printed strip set two discrete wrist angles.'
mechanism: With zero spontaneous principal curvatures but non-zero spontaneous twist,
  the strip has a second equilibrium in which the principal curvatures remain zero
  and the sign of the twisting curvature is reversed. That secondary minimum is stable
  only when the shear stiffness is low enough relative to the tension stiffness (and
  it depends on the Poisson ratio), so in a filament print the transverse direction
  must be made soft structurally - open cross-lines, sparse infill, off-axis raster
  - rather than by changing the polymer. Strips of spontaneous negative Gaussian curvature
  need exactly this twist plus the stiffness condition in order to be bistable at
  all.
bio_scale_mm:
- 40.0
- 120.0
print_scale_mm:
- 40.0
- 100.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- other
parameters:
- name: strip length
  min: 40
  max: 100
  unit: mm
  note: chosen for a finger or wrist brick; the model is an infinite strip so ends
    are free edges
- name: strip width
  min: 8
  max: 25
  unit: mm
  note: chosen for FDM; wider makes the twist state harder to hold
- name: strip thickness
  min: 0.8
  max: 2
  unit: mm
  note: bending rigidity must stay small for the second minimum and for tristability
- name: spontaneous twist
  min: 10
  max: 90
  unit: deg per 100 mm
  note: the built-in twist of the toolpath; zero twist with negative Gaussian curvature
    gives monostability, so this parameter is the switch
- name: raster angle of the stiff direction
  min: 0
  max: 45
  unit: deg
  note: sets the orthotropy the theory needs; print-derived, not source-reported
- name: cross-line gap
  min: 0
  max: 3
  unit: mm
  note: opens the transverse direction to lower shear stiffness relative to tensile
    stiffness, the stated stability condition
- name: number of stable states
  min: 2
  max: 3
  unit: count
  note: tristable when bending rigidity is small (Giomi & Mahadevan 2011)
references:
- doi: 10.1098/rspa.2011.0247
  arxiv: null
  title: Multi-stability of free spontaneously curved anisotropic strips
  year: 2011
  resolved: true
- doi: 10.1103/physrevlett.109.114302
  arxiv: '1206.4739'
  title: Nonlinear Geometric Effects in Mechanical Bistable Morphing Structures
  year: 2012
  resolved: true
tags:
- lock
- conform
- stiffen
- reach
confidence: 0.5
status: verified
restricted: false
notes: 'Second mechanism from the same paper as the slap-strip card: bistability from
  spontaneous twist with zero principal curvatures, which the sources treat as a separate
  case from rolled-unrolled curvature bistability, and it is the only one of the two
  that an FDM raster can tune on its own. Chen 2012 supports it from the other side:
  when the principal bending axes are misoriented from the geometric axes, a second
  mechanical parameter decides whether both states are equally stable or one is unstable,
  so a printed twist ribbon can be made deliberately one-way by stacking unequal layers.
  MEASURED VALUES: no snap force (N), no snap time (ms), no numeric stiffness ratio
  survives the extraction - all conditions are dimensionless and their symbols are
  stripped in the text file. Both sources are theory or latex-and-adhesive tabletop
  work, hence empty print-evidence lists. Overlap: closest library bricks are pad_microspine''s
  hinged elements and wrist_buckle_ring''s buckling bimodal stiffness; the torsional
  snap ribbon is a different mechanism (a whole strip changes state, not a local hinge
  or a collapse) and no existing brick is a twist-bistable strip. Low confidence because
  I have no printed precedent at all in these hits and because isotropic PETG/PLA
  has a fixed shear-to-tension stiffness - the structure has to buy the anisotropy.
  bio_scale_mm is the nominal size of the everyday snapped objects the paper names
  (snapping hair clips, tape measures), not a source-reported number.'
provenance:
  query: slap bracelet bistable
  seed: s019
  source: openalex
  worker: s019
  batch: 4
---

# Spontaneous-twist snap ribbon

Organism: none (anisotropic twisted snap strip, model object).

Structure. A flat orthotropic strip - printed so its stiffness along the length and across the width differ deliberately - that carries a spontaneous twist along its axis instead of a spontaneous double curvature. Tensile stiffness, shear stiffness and the twist all enter the energy landscape separately.

Function. It flips between two stable states that are mirror images in twist while staying essentially flat, giving a printed ribbon two stable orientations with no hinge. On a gripper this is a torsional snap: the ribbon holds a flat approach posture and jumps to the opposite twist to hook or lock, and it is the trick that would let one printed strip set two discrete wrist angles.

Mechanism. With zero spontaneous principal curvatures but non-zero spontaneous twist, the strip has a second equilibrium in which the principal curvatures remain zero and the sign of the twisting curvature is reversed. That secondary minimum is stable only when the shear stiffness is low enough relative to the tension stiffness (and it depends on the Poisson ratio), so in a filament print the transverse direction must be made soft structurally - open cross-lines, sparse infill, off-axis raster - rather than by changing the polymer. Strips of spontaneous negative Gaussian curvature need exactly this twist plus the stiffness condition in order to be bistable at all.

Scale: organism 40 to 120 mm; proposed brick 40 to 100 mm.

References:
- Multi-stability of free spontaneously curved anisotropic strips (2011), doi:10.1098/rspa.2011.0247
- Nonlinear Geometric Effects in Mechanical Bistable Morphing Structures (2012), doi:10.1103/physrevlett.109.114302

Notes. Second mechanism from the same paper as the slap-strip card: bistability from spontaneous twist with zero principal curvatures, which the sources treat as a separate case from rolled-unrolled curvature bistability, and it is the only one of the two that an FDM raster can tune on its own. Chen 2012 supports it from the other side: when the principal bending axes are misoriented from the geometric axes, a second mechanical parameter decides whether both states are equally stable or one is unstable, so a printed twist ribbon can be made deliberately one-way by stacking unequal layers. MEASURED VALUES: no snap force (N), no snap time (ms), no numeric stiffness ratio survives the extraction - all conditions are dimensionless and their symbols are stripped in the text file. Both sources are theory or latex-and-adhesive tabletop work, hence empty print-evidence lists. Overlap: closest library bricks are pad_microspine's hinged elements and wrist_buckle_ring's buckling bimodal stiffness; the torsional snap ribbon is a different mechanism (a whole strip changes state, not a local hinge or a collapse) and no existing brick is a twist-bistable strip. Low confidence because I have no printed precedent at all in these hits and because isotropic PETG/PLA has a fixed shear-to-tension stiffness - the structure has to buy the anisotropy. bio_scale_mm is the nominal size of the everyday snapped objects the paper names (snapping hair clips, tape measures), not a source-reported number.
