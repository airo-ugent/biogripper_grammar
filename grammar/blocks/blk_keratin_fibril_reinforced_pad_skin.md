---
id: blk_keratin_fibril_reinforced_pad_skin
name: Keratin fibril reinforced pad skin
organism: Tree frogs (keratinised epithelium of the adhesive toe pad)
structure: 'The pad''s epithelium is a natural composite: soft hexagonal cells crossed
  by densely packed, vertically oriented keratin nanofibrils about 300-400 nm in diameter,
  set at 60-90 degrees to the pad surface and bonded into the surrounding matrix,
  with only a thin soft layer left over their tips. The biomimetic version is a PDMS
  micropillar matrix (E about 2 MPa) containing perpendicular PS nanopillars (E about
  3 GPa) at 500 nm period and 330 nm rod diameter.'
function: It gives a skin soft enough to conform to wet rock and glass yet tough enough
  to survive abrasion and tearing during climbing, and it reinforces the pad directionally
  along the loading axis of a jump or slip. In the artificial composite, the embedded
  rods raised both adhesion and friction relative to unreinforced PDMS pillars.
mechanism: Load is transferred from the soft matrix into the aligned stiff rods, so
  the fibril phase carries shear and normal stress while the array geometry, not the
  rod material, sets the apparent compliance; where the rods were covalently bonded
  to the matrix the pull-off force rose, whereas unbonded rods lowered adhesion below
  the plain PDMS pillar, so interfacial bonding is the controlling variable. The subsurface
  stiff phase also redistributes contact stress, shifting the normal-stress maximum
  from the pillar edge toward the centre (finite-element peak 1.39 times the mean
  at a rod centre) so detachment must initiate in the middle of the contact, and a
  thinner soft cover over a stiff core raises the detachment force further.
bio_scale_mm:
- 0.01
- 0.02
print_scale_mm:
- 40.0
- 70.0
fdm_evidence: []
other_print_evidence:
- Composite PDMS micropillars with embedded vertically aligned PS nanopillars (Comp+
  with vinyl-bonded rods, Comp unbonded), cast and embossed from AAO template plus
  Ni mold, Xue 2017
- PCL nanorod arrays bundled side-to-side by polydopamine coating (dopaNRA, dopaHexNRA),
  moulded from AAO and embossed with Ni shim, polycaprolactone, Shi 2021
actuation:
- passive
- host_jaw
parameters:
- name: fibril tilt to pad surface
  min: 60.0
  max: 90.0
  unit: deg
  note: reported orientation of keratin nanofibrils in frog/rrock frog epithelium
- name: keratin nanofibril diameter
  min: 0.0003
  max: 0.0004
  unit: mm
  note: densely packed nanopillars covering the cell surface
- name: stiff phase modulus
  min: 3000.0
  max: 3000.0
  unit: MPa
  note: PS rods in the model; PETG or PLA infill is the printable counterpart
- name: soft matrix modulus
  min: 2.0
  max: 2.0
  unit: MPa
  note: PDMS matrix in the model; shore-95A TPU is the printable counterpart
- name: stiff inclusion volume fraction
  min: 0.1
  max: 0.39
  unit: fraction
  note: 0.39 used in the rule-of-mixtures estimate; sweep low because a bonded 39
    percent fraction gave an apparent E 500x the matrix
- name: soft cover thickness over stiff core (biomimetic)
  min: 0.0001
  max: 0.0001
  unit: mm
  note: t about 100 nm; thinner cover moved peak stress to the contact centre and
    raised pull-off
- name: printed inclusion diameter
  min: 1.0
  max: 4.0
  unit: mm
  note: second-extruder rods or chopped-fibre strands standing normal to the pad face
- name: printed soft skin thickness over stiff core
  min: 0.4
  max: 2.0
  unit: mm
  note: template knob that replaces the unprintable 100 nm cover; thinnest printable
    skin keeps the stress peak central
references:
- doi: 10.1021/acsnano.7b04994
  arxiv: '1711.09066'
  title: Hybrid Surface Patterns Mimicking the Design of the Adhesive Toe Pad of Tree
    Frog
  year: 2017
  resolved: true
- doi: 10.1116/6.0000747
  arxiv: '2103.03090'
  title: Tree frog-inspired nanopillar arrays for enhancement of adhesion and friction
  year: 2021
  resolved: true
tags:
- conform
- adhere
- stiffen
- wipe
confidence: 0.55
status: verified
restricted: false
notes: 'Printable as a dual-material pad: soft TPU body with perpendicular PETG/PLA
  rods (or a stiff printed core with a thin TPU skin) whose bond to the matrix is
  the make-or-break parameter. The Comp versus Comp+ result is the load-bearing warning
  for a printed version: stiff inclusions that are NOT bonded to the matrix made adhesion
  worse than a plain soft pad, so an unbonded insert-moulded or drop-in core could
  underperform pad_plain. Overlaps pad_plain (this is a reinforced variant of the
  same plain-tip geometry) and touches stiffness switching only in the passive sense
  of locally raised modulus, so no duplicate of an existing brick''s mechanism. bio_scale_mm
  is the reinforced cell/pillar domain because the sources report no whole-pad size;
  print_scale_mm taken from the library''s fingertip mount sizes (rq85_finger, rm49,
  iso50). Fibril spacing itself is far below FDM resolution, so only the composite
  logic transfers, which is why confidence is mid-range.'
provenance:
  query: hexagonal friction pad
  seed: s056
  source: arxiv
  worker: s056
  batch: 1
---

# Keratin fibril reinforced pad skin

Organism: Tree frogs (keratinised epithelium of the adhesive toe pad).

Structure. The pad's epithelium is a natural composite: soft hexagonal cells crossed by densely packed, vertically oriented keratin nanofibrils about 300-400 nm in diameter, set at 60-90 degrees to the pad surface and bonded into the surrounding matrix, with only a thin soft layer left over their tips. The biomimetic version is a PDMS micropillar matrix (E about 2 MPa) containing perpendicular PS nanopillars (E about 3 GPa) at 500 nm period and 330 nm rod diameter.

Function. It gives a skin soft enough to conform to wet rock and glass yet tough enough to survive abrasion and tearing during climbing, and it reinforces the pad directionally along the loading axis of a jump or slip. In the artificial composite, the embedded rods raised both adhesion and friction relative to unreinforced PDMS pillars.

Mechanism. Load is transferred from the soft matrix into the aligned stiff rods, so the fibril phase carries shear and normal stress while the array geometry, not the rod material, sets the apparent compliance; where the rods were covalently bonded to the matrix the pull-off force rose, whereas unbonded rods lowered adhesion below the plain PDMS pillar, so interfacial bonding is the controlling variable. The subsurface stiff phase also redistributes contact stress, shifting the normal-stress maximum from the pillar edge toward the centre (finite-element peak 1.39 times the mean at a rod centre) so detachment must initiate in the middle of the contact, and a thinner soft cover over a stiff core raises the detachment force further.

Scale: organism 0.01 to 0.02 mm; proposed brick 40 to 70 mm.

Other print evidence (not FDM):
- Composite PDMS micropillars with embedded vertically aligned PS nanopillars (Comp+ with vinyl-bonded rods, Comp unbonded), cast and embossed from AAO template plus Ni mold, Xue 2017
- PCL nanorod arrays bundled side-to-side by polydopamine coating (dopaNRA, dopaHexNRA), moulded from AAO and embossed with Ni shim, polycaprolactone, Shi 2021

References:
- Hybrid Surface Patterns Mimicking the Design of the Adhesive Toe Pad of Tree Frog (2017), doi:10.1021/acsnano.7b04994
- Tree frog-inspired nanopillar arrays for enhancement of adhesion and friction (2021), doi:10.1116/6.0000747

Notes. Printable as a dual-material pad: soft TPU body with perpendicular PETG/PLA rods (or a stiff printed core with a thin TPU skin) whose bond to the matrix is the make-or-break parameter. The Comp versus Comp+ result is the load-bearing warning for a printed version: stiff inclusions that are NOT bonded to the matrix made adhesion worse than a plain soft pad, so an unbonded insert-moulded or drop-in core could underperform pad_plain. Overlaps pad_plain (this is a reinforced variant of the same plain-tip geometry) and touches stiffness switching only in the passive sense of locally raised modulus, so no duplicate of an existing brick's mechanism. bio_scale_mm is the reinforced cell/pillar domain because the sources report no whole-pad size; print_scale_mm taken from the library's fingertip mount sizes (rq85_finger, rm49, iso50). Fibril spacing itself is far below FDM resolution, so only the composite logic transfers, which is why confidence is mid-range.
