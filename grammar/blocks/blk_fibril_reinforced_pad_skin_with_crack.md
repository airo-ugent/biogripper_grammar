---
id: blk_fibril_reinforced_pad_skin_with_crack
name: Fibril-reinforced pad skin with crack arrest
organism: Tree frogs (Rhacophoridae and Hylidae); keratinised epithelium of the adhesive
  toe pad
structure: Each soft hexagonal epithelial cell is crossed close to its surface by
  densely packed, oriented hard keratin nanofibrils that are bonded to their neighbours
  rather than lying loose, and the cell tops carry 300-400 nm nanopillars with a small
  concave in each tip. Underneath the epidermis the pad has internal fibre reinforcement
  and muscle fibres the animal can contract.
function: Gives the pad a stiff, wear and crack resistant skin while the body of the
  pad stays soft enough to conform, and lets the frog switch attachment by loading
  the pad instead of peeling it. It supports repeated attach-release on rough wet
  surfaces without the pad picking up debris or tearing.
mechanism: The stiff fibrils carry the shear and break the contact into many small
  independently loaded contacts, while low-aspect-ratio pillars arrest a crack arriving
  at a pillar boundary instead of letting it run across the whole interface. Raising
  the surface stiffness by bonding the fibrils adds mostly to friction rather than
  to normal adhesion, so reinforcement buys shear capacity without buying release
  force. The review's central complaint is that existing tree-frog adhesives copy
  only the ventral surface pattern and none of the internal reinforcement or the attachment-control
  muscle fibres, which is the gap a printed brick can occupy.
bio_scale_mm:
- 0.0003
- 0.01
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence:
- PDMS micropillars embedded with vertically aligned polystyrene nanopillars made
  by soft lithography, with adhesion and friction rising at high matrix to fibre interfacial
  strength (PDMS/PS, Xue et al. 2017)
- Polycaprolactone nanorod arrays replicated from anodic aluminium oxide templates
  and embossed with a nickel hexagon shim, then bonded with polydopamine (PCL, Shi
  et al. 2021)
actuation:
- passive
- tendon
parameters:
- name: pillar aspect ratio
  min: 0.1
  max: 0.5
  unit: ratio
  note: the 35/120 um replica and the 5/10 um frog cells are both low aspect ratio,
    which the review credits with crack arrest and liquid drainage
- name: keratin nanopillar diameter
  min: 0.0003
  max: 0.0004
  unit: mm
  note: 300-400 nm densely packed pillars coating each epithelial cell, each tipped
    by a nanoscale concave
- name: fibril array period
  min: 0.0005
  max: 0.0005
  unit: mm
  note: 500 nm period with 330 nm rods 5 um tall in the polycaprolactone copy, matching
    the biological spacing
- name: cell side length
  min: 0.01
  max: 0.01
  unit: mm
  note: polygonal epithelial cells of about 10 um side separated by channels of about
    1 um
- name: fibre bonding state
  min: null
  max: null
  unit: null
  note: bonding the rods raised the surface stiffness and shifted the gain to friction
    rather than adhesion, so interfacial bonding is a tuning knob, not a requirement
- name: fibre modulus
  min: 220
  max: 220
  unit: MPa
  note: polycaprolactone at 220 MPa was chosen because PDMS nanopillars collapse and
    polystyrene is too stiff to conform; the target pair is a soft matrix with hard
    fibres
- name: wet adhesion multiplier
  min: 36.5
  max: 36.5
  unit: x
  note: nanopitted composite micropillars reported at about 36.5 times the wet adhesion
    of a frog toe pad, cited by Shi et al. 2021 from their earlier work
- name: test load
  min: 0.001
  max: 0.005
  unit: N
  note: 1-5 mN on a 5 mm glass probe, sheared at 100 um/s over 500 um; adhesion rises
    with load least for the bonded hexagonal array
references:
- doi: 10.1093/icb/icaa037
  arxiv: null
  title: Design of Tree-Frog-Inspired Adhesives
  year: 2020
  resolved: true
- doi: 10.1021/acsnano.7b04994
  arxiv: '1711.09066'
  title: Hybrid Surface Patterns Mimicking the Design of the Adhesive Toe Pad of Tree
    Frog
  year: 2017
  resolved: true
- doi: 10.1116/6.0000747
  arxiv: '2103.03090'
  title: Tree frog-inspired nanopillar arrays for enhancement of adhesion and friction.
  year: 2021
  resolved: true
- doi: 10.1016/j.cis.2023.102862
  arxiv: null
  title: 'Bio-inspired switchable soft adhesion for the boost of adhesive surfaces
    and robotics applications: A brief review.'
  year: 2023
  resolved: true
tags:
- adhere
- conform
- stiffen
- wipe
confidence: 0.45
status: verified
restricted: false
notes: 'Overlap: same biology as blk_keratin_fibril_reinforced_pad_skin and adjacent
  to blk_dense_nanopillar_carpet_on_frog_pad and blk_gradient_stiffness_frog_pad_micropillars,
  but none of those carries a printed-fibre route or tendon-actuated attachment control.
  What is added is a buildable proposal: hard filament plies or posts printed inside
  a soft TPU pad as the fibril reinforcement, a low-aspect-ratio pillar grid for crack
  arrest, and a tensioned printed strap under the pad standing in for the muscle fibres
  that switch attachment on and off, which is also the smart-adhesion strategy the
  switchable-adhesion review asks for. print_scale_mm 20-60 mm is my own choice for
  a pad-plus-reinforcement-shell brick over a finger segment; no source gives a robotic
  size for this mechanism. bio_scale_mm runs from the 300 nm fibril bundle to the
  10 um cell because no source in this batch reports the whole pad. FDM limits: the
  330-500 nm rods cannot be printed, so only the modulus-contrast and ply idea transfers,
  and none of these four sources claims a filament print.'
provenance:
  query: tree frog inspired soft pad friction printed
  seed: g013
  source: s2
  worker: g013
  batch: 3
---

# Fibril-reinforced pad skin with crack arrest

Organism: Tree frogs (Rhacophoridae and Hylidae); keratinised epithelium of the adhesive toe pad.

Structure. Each soft hexagonal epithelial cell is crossed close to its surface by densely packed, oriented hard keratin nanofibrils that are bonded to their neighbours rather than lying loose, and the cell tops carry 300-400 nm nanopillars with a small concave in each tip. Underneath the epidermis the pad has internal fibre reinforcement and muscle fibres the animal can contract.

Function. Gives the pad a stiff, wear and crack resistant skin while the body of the pad stays soft enough to conform, and lets the frog switch attachment by loading the pad instead of peeling it. It supports repeated attach-release on rough wet surfaces without the pad picking up debris or tearing.

Mechanism. The stiff fibrils carry the shear and break the contact into many small independently loaded contacts, while low-aspect-ratio pillars arrest a crack arriving at a pillar boundary instead of letting it run across the whole interface. Raising the surface stiffness by bonding the fibrils adds mostly to friction rather than to normal adhesion, so reinforcement buys shear capacity without buying release force. The review's central complaint is that existing tree-frog adhesives copy only the ventral surface pattern and none of the internal reinforcement or the attachment-control muscle fibres, which is the gap a printed brick can occupy.

Scale: organism 0.0003 to 0.01 mm; proposed brick 20 to 60 mm.

Other print evidence (not FDM):
- PDMS micropillars embedded with vertically aligned polystyrene nanopillars made by soft lithography, with adhesion and friction rising at high matrix to fibre interfacial strength (PDMS/PS, Xue et al. 2017)
- Polycaprolactone nanorod arrays replicated from anodic aluminium oxide templates and embossed with a nickel hexagon shim, then bonded with polydopamine (PCL, Shi et al. 2021)

References:
- Design of Tree-Frog-Inspired Adhesives (2020), doi:10.1093/icb/icaa037
- Hybrid Surface Patterns Mimicking the Design of the Adhesive Toe Pad of Tree Frog (2017), doi:10.1021/acsnano.7b04994
- Tree frog-inspired nanopillar arrays for enhancement of adhesion and friction. (2021), doi:10.1116/6.0000747
- Bio-inspired switchable soft adhesion for the boost of adhesive surfaces and robotics applications: A brief review. (2023), doi:10.1016/j.cis.2023.102862

Notes. Overlap: same biology as blk_keratin_fibril_reinforced_pad_skin and adjacent to blk_dense_nanopillar_carpet_on_frog_pad and blk_gradient_stiffness_frog_pad_micropillars, but none of those carries a printed-fibre route or tendon-actuated attachment control. What is added is a buildable proposal: hard filament plies or posts printed inside a soft TPU pad as the fibril reinforcement, a low-aspect-ratio pillar grid for crack arrest, and a tensioned printed strap under the pad standing in for the muscle fibres that switch attachment on and off, which is also the smart-adhesion strategy the switchable-adhesion review asks for. print_scale_mm 20-60 mm is my own choice for a pad-plus-reinforcement-shell brick over a finger segment; no source gives a robotic size for this mechanism. bio_scale_mm runs from the 300 nm fibril bundle to the 10 um cell because no source in this batch reports the whole pad. FDM limits: the 330-500 nm rods cannot be printed, so only the modulus-contrast and ply idea transfers, and none of these four sources claims a filament print.
