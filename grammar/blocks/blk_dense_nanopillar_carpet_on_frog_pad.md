---
id: blk_dense_nanopillar_carpet_on_frog_pad
name: Dense nanopillar carpet on frog pad
organism: Tree frogs (closely packed keratin nanopillars on the epithelial cell surface)
structure: Each epithelial cell's free surface is carpeted by tightly packed, vertically
  aligned keratin nanopillars 300-400 nm across, so the pad face is a field of independent
  slender filaments rather than a smooth skin. The artificial equivalent is a polycaprolactone
  nanorod array at 500 nm hexagonal period with 330 nm rods standing 5 um tall, optionally
  subdivided into 20 um hexagonal islands by embossing.
function: It lets a comparatively hard keratin surface make reliable contact with
  rough, contaminated or wet substrates, contributing to the frog's attachment on
  both smooth and rough terrain. In the model arrays the dense nanorod field beat
  the hexagonal micropillar array alone in both adhesion and friction on smooth and
  on roughened (250 nm particle-coated) probes.
mechanism: 'Contact splitting keeps the array''s effective modulus far below the rod
  material''s modulus, so a probe progressively engages more rods as it presses in
  - the loading curve rises in a zigzag as individual rods bend, tilt and slide away
  from the contact point - which absorbs load over a wide range without delaminating
  the whole pad at once. Bundling the rods side to side (polydopamine bridges) raised
  the array stiffness and shifted the benefit to friction rather than adhesion: unbonded
  rods gave the best adhesion, about 6 times the dopamine-bonded hexagonal array and
  2.6 times the plain hexagonal micropillars at 5 mN load. Packing density and rod-to-rod
  bonding are therefore the two knobs that trade conformable adhesion against shear
  resistance.'
bio_scale_mm:
- 0.00033
- 0.005
print_scale_mm:
- 30.0
- 60.0
fdm_evidence: []
other_print_evidence:
- PCL nanorod arrays NRA / HexNRA / dopaNRA / dopaHexNRA replicated from self-ordered
  AAO templates and embossed into hexagonal microfields, polycaprolactone (E about
  220 MPa, melted at 65 C), Shi 2021
- PDMS micropillar field supporting 5 um tall PS nanopillars at 500 nm period (mimicking
  the same carpet at the sub-micron scale), AAO replication plus moulding, Xue 2017
actuation:
- passive
- host_jaw
parameters:
- name: filament diameter (biology)
  min: 0.0003
  max: 0.0004
  unit: mm
  note: keratin nanopillars on the cell surface; moulded PCL rods 330 nm
- name: array period
  min: 0.0005
  max: 0.0005
  unit: mm
  note: 500 nm hexagonal period in both artificial carpets
- name: filament height (biology)
  min: 0.005
  max: 0.01
  unit: mm
  note: 5 um PCL rods; PS rods cast 10 um before shearing to 5 um
- name: filament aspect ratio
  min: 6.0
  max: 20.0
  unit: '-'
  note: derived from the reported height and diameter; governs whether a printed pillar
    buckles or stands
- name: filament material modulus
  min: 220.0
  max: 220.0
  unit: MPa
  note: PCL chosen because PDMS nano-rods would collapse and hard PS would not conform;
    TPU 95A is the nearest printable analogue
- name: printed pillar diameter
  min: 1.0
  max: 3.0
  unit: mm
  note: scaled-up carpet element, one extrusion per pillar
- name: printed pillar height
  min: 3.0
  max: 10.0
  unit: mm
  note: keeps aspect ratio near 3:1 so printed TPU pillars bend rather than tear
- name: printed pillar pitch
  min: 2.0
  max: 5.0
  unit: mm
  note: gap sets the effective modulus; adjacent pillars may be left fused to mimic
    the bonded (higher friction) state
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
- brush
- wipe
confidence: 0.4
status: verified
restricted: false
notes: 'Only the coarse regime transfers: 300-400 nm rods are three orders below FDM
  resolution, so a printed version is a mm-scale pillar carpet that reproduces contact
  splitting and progressive engagement, not the nano-carpet itself. Overlaps pad_bristle
  (insect grooming setae and combs, tip family, still status=template) in geometry
  - short dense filaments on a pad - but the purpose differs: pad_bristle grooms and
  captures debris with spaced stiff setae, this is a densely packed compliant carpet
  whose whole point is conformal contact plus shear, so it is worth keeping as a separate
  tip template and the two should be tested against each other. The bonded-versus-free
  rod result is directly actionable for a printed array (fuse neighbours or leave
  them free). bio_scale_mm is the reported rod cross-section to rod height because
  the functional unit here is the carpet itself; a whole toe pad is not sized in either
  source.'
provenance:
  query: hexagonal friction pad
  seed: s056
  source: arxiv
  worker: s056
  batch: 1
---

# Dense nanopillar carpet on frog pad

Organism: Tree frogs (closely packed keratin nanopillars on the epithelial cell surface).

Structure. Each epithelial cell's free surface is carpeted by tightly packed, vertically aligned keratin nanopillars 300-400 nm across, so the pad face is a field of independent slender filaments rather than a smooth skin. The artificial equivalent is a polycaprolactone nanorod array at 500 nm hexagonal period with 330 nm rods standing 5 um tall, optionally subdivided into 20 um hexagonal islands by embossing.

Function. It lets a comparatively hard keratin surface make reliable contact with rough, contaminated or wet substrates, contributing to the frog's attachment on both smooth and rough terrain. In the model arrays the dense nanorod field beat the hexagonal micropillar array alone in both adhesion and friction on smooth and on roughened (250 nm particle-coated) probes.

Mechanism. Contact splitting keeps the array's effective modulus far below the rod material's modulus, so a probe progressively engages more rods as it presses in - the loading curve rises in a zigzag as individual rods bend, tilt and slide away from the contact point - which absorbs load over a wide range without delaminating the whole pad at once. Bundling the rods side to side (polydopamine bridges) raised the array stiffness and shifted the benefit to friction rather than adhesion: unbonded rods gave the best adhesion, about 6 times the dopamine-bonded hexagonal array and 2.6 times the plain hexagonal micropillars at 5 mN load. Packing density and rod-to-rod bonding are therefore the two knobs that trade conformable adhesion against shear resistance.

Scale: organism 0.00033 to 0.005 mm; proposed brick 30 to 60 mm.

Other print evidence (not FDM):
- PCL nanorod arrays NRA / HexNRA / dopaNRA / dopaHexNRA replicated from self-ordered AAO templates and embossed into hexagonal microfields, polycaprolactone (E about 220 MPa, melted at 65 C), Shi 2021
- PDMS micropillar field supporting 5 um tall PS nanopillars at 500 nm period (mimicking the same carpet at the sub-micron scale), AAO replication plus moulding, Xue 2017

References:
- Hybrid Surface Patterns Mimicking the Design of the Adhesive Toe Pad of Tree Frog (2017), doi:10.1021/acsnano.7b04994
- Tree frog-inspired nanopillar arrays for enhancement of adhesion and friction (2021), doi:10.1116/6.0000747

Notes. Only the coarse regime transfers: 300-400 nm rods are three orders below FDM resolution, so a printed version is a mm-scale pillar carpet that reproduces contact splitting and progressive engagement, not the nano-carpet itself. Overlaps pad_bristle (insect grooming setae and combs, tip family, still status=template) in geometry - short dense filaments on a pad - but the purpose differs: pad_bristle grooms and captures debris with spaced stiff setae, this is a densely packed compliant carpet whose whole point is conformal contact plus shear, so it is worth keeping as a separate tip template and the two should be tested against each other. The bonded-versus-free rod result is directly actionable for a printed array (fuse neighbours or leave them free). bio_scale_mm is the reported rod cross-section to rod height because the functional unit here is the carpet itself; a whole toe pad is not sized in either source.
