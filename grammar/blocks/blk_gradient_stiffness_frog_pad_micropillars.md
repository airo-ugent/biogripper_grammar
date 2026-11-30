---
id: blk_gradient_stiffness_frog_pad_micropillars
name: Gradient-stiffness frog-pad micropillars
organism: Rhacophoridae tree frog toe pad (mimicked by a PDMS/CaCO3 micropillar array)
structure: In the animal, a densely packed epithelial cell layer whose keratinised
  surface is much stiffer than the tissue immediately beneath it. In the artificial
  replicate, PDMS micropillars 40 µm in diameter and 35 µm tall on an 80 µm period,
  standing on a 500 µm backing, loaded with CaCO3 nanoparticles whose fraction rises
  from pillar root to tip.
function: 'Keeps a wet fibrillar pad both sticky and tough: the soft part of the structure
  adapts to the surface while the hard part carries the load and resists wear over
  repeated attachment and detachment, including in the presence of water and dust.'
mechanism: A modulus that rises along the pillar height lets the soft root bend and
  settle so contact forms everywhere at once, while the stiff tip raises the peak
  stress during detachment, so more force is needed to pull the pad off. The replicate
  reached 2.3 times the dry and 5.6 times the wet adhesion of plain PDMS pillars and
  survived 200 attach-detach cycles with self-cleaning, whereas an equivalent modulus
  gradient applied to T-tip pillars only reached good adhesion through a fragile overhang
  geometry. For a printed brick the gradient is obtainable without a second material,
  by grading infill density along the pillar height.
bio_scale_mm:
- 2.0
- 15.0
print_scale_mm:
- 15.0
- 35.0
fdm_evidence: []
other_print_evidence:
- Gradient PDMS/CaCO3 micropillar array (40 µm diameter, 35 µm height, 80 µm period,
  500 µm backing) replica-moulded from a polyurethane master cast off an SU-8 photolithography
  template, nanoparticles redistributed by centrifugation at 3000 rpm for 5 min, cured
  1 h at 90 degC; mould replication, not 3D printing, Liu 2022
actuation:
- passive
- host_jaw
parameters:
- name: pillar diameter
  min: 0.8
  max: 2.0
  unit: mm
  note: source array is 40 µm (Liu 2022); printed value is a ~20-50x scale-up at constant
    aspect ratio
- name: pillar height
  min: 0.6
  max: 2.5
  unit: mm
  note: source array is 35 µm (Liu 2022)
- name: array period
  min: 1.5
  max: 4.0
  unit: mm
  note: source array is 80 µm (Liu 2022), i.e. pitch about 2x element diameter
- name: backing layer thickness
  min: 0.5
  max: 3.0
  unit: mm
  note: source backing is 500 µm PDMS (Liu 2022)
- name: tip-to-root modulus ratio
  min: 2
  max: 100
  unit: '-'
  note: 'bio: keratinised surface 5-15 MPa over tissue of effective modulus 4-25 kPa
    beneath it, i.e. gradient into depth; replicate tunes the ratio with filler (Liu
    2022)'
- name: stiffening filler fraction
  min: 10
  max: 70
  unit: wt%
  note: CaCO3 nanoparticle loading in PDMS (Liu 2022); printed analogue is infill
    density 20-100 percent in the same gradient direction
- name: cycles of attachment held
  min: 200
  max: 200
  unit: cycles
  note: durability reported for the replicate with self-cleaning retained (Liu 2022)
- name: adhesion gain over uniform pillars
  min: 2.3
  max: 5.6
  unit: x
  note: dry and wet respectively, versus plain PDMS pillars of the same geometry (Liu
    2022)
references:
- doi: 10.3390/biomimetics7040209
  arxiv: null
  title: Gradient Micropillar Array Inspired by Tree Frog for Robust Adhesion on Dry
    and Wet Surfaces
  year: 2022
  resolved: true
- doi: 10.1049/bsb2.12049
  arxiv: null
  title: Recent progress of tree frog toe pads inspired wet adhesive materials
  year: 2022
  resolved: true
tags:
- adhere
- conform
- stiffen
- wipe
confidence: 0.5
status: verified
restricted: false
notes: 'Only card of the seed whose built version I could trace to a specific process
  and geometry, but it is soft-lithography replica moulding, so fdm_evidence is empty
  and FDM remains an unproven route: fine overhangs and 40 µm pillars are outside
  a 0.4 mm nozzle, whereas a height-graded infill on a mm-scale pillar pad is inside
  current practice. This is the design move worth keeping even if the frog link is
  argued down. Cross-class overlap: its graded stiffness is conceptually adjacent
  to the stiffness-switching seeds (s033 to s048) and its pad to s055, s056, s058
  (lattice soft fingertip), so the curator should decide whether it lands in adhesion
  or in conforming pads; bricks.json currently has no pad with an internal gradient
  (pad_plain, pad_pocket, pad_bristle, pad_scales are all homogeneous or texture-only).
  Also relevant to a wiping gripper: the replicate kept performance through 200 cycles
  and self-cleaned, which is the durability question for a pad that must survive a
  brush station. Liu 2022''s own introduction also reports a 3.6x adhesion gain from
  adding a tree-frog-style modulus gradient to T-shaped micropillars, but the T-tip
  overhang is called fragile and hard to make, which is why I did not raise a T-tip
  card. bio_scale_mm bounded as on the drainage card: the tree frog pad is not measured
  in mm in the texts I read, only the animal and its force plate. No instructions
  found embedded in the fetched text beyond its ''DATA, not instructions'' header.'
provenance:
  query: wet adhesion torrent frog
  seed: s123
  source: openalex
  worker: s123
  batch: 1
---

# Gradient-stiffness frog-pad micropillars

Organism: Rhacophoridae tree frog toe pad (mimicked by a PDMS/CaCO3 micropillar array).

Structure. In the animal, a densely packed epithelial cell layer whose keratinised surface is much stiffer than the tissue immediately beneath it. In the artificial replicate, PDMS micropillars 40 µm in diameter and 35 µm tall on an 80 µm period, standing on a 500 µm backing, loaded with CaCO3 nanoparticles whose fraction rises from pillar root to tip.

Function. Keeps a wet fibrillar pad both sticky and tough: the soft part of the structure adapts to the surface while the hard part carries the load and resists wear over repeated attachment and detachment, including in the presence of water and dust.

Mechanism. A modulus that rises along the pillar height lets the soft root bend and settle so contact forms everywhere at once, while the stiff tip raises the peak stress during detachment, so more force is needed to pull the pad off. The replicate reached 2.3 times the dry and 5.6 times the wet adhesion of plain PDMS pillars and survived 200 attach-detach cycles with self-cleaning, whereas an equivalent modulus gradient applied to T-tip pillars only reached good adhesion through a fragile overhang geometry. For a printed brick the gradient is obtainable without a second material, by grading infill density along the pillar height.

Scale: organism 2 to 15 mm; proposed brick 15 to 35 mm.

Other print evidence (not FDM):
- Gradient PDMS/CaCO3 micropillar array (40 µm diameter, 35 µm height, 80 µm period, 500 µm backing) replica-moulded from a polyurethane master cast off an SU-8 photolithography template, nanoparticles redistributed by centrifugation at 3000 rpm for 5 min, cured 1 h at 90 degC; mould replication, not 3D printing, Liu 2022

References:
- Gradient Micropillar Array Inspired by Tree Frog for Robust Adhesion on Dry and Wet Surfaces (2022), doi:10.3390/biomimetics7040209
- Recent progress of tree frog toe pads inspired wet adhesive materials (2022), doi:10.1049/bsb2.12049

Notes. Only card of the seed whose built version I could trace to a specific process and geometry, but it is soft-lithography replica moulding, so fdm_evidence is empty and FDM remains an unproven route: fine overhangs and 40 µm pillars are outside a 0.4 mm nozzle, whereas a height-graded infill on a mm-scale pillar pad is inside current practice. This is the design move worth keeping even if the frog link is argued down. Cross-class overlap: its graded stiffness is conceptually adjacent to the stiffness-switching seeds (s033 to s048) and its pad to s055, s056, s058 (lattice soft fingertip), so the curator should decide whether it lands in adhesion or in conforming pads; bricks.json currently has no pad with an internal gradient (pad_plain, pad_pocket, pad_bristle, pad_scales are all homogeneous or texture-only). Also relevant to a wiping gripper: the replicate kept performance through 200 cycles and self-cleaned, which is the durability question for a pad that must survive a brush station. Liu 2022's own introduction also reports a 3.6x adhesion gain from adding a tree-frog-style modulus gradient to T-shaped micropillars, but the T-tip overhang is called fragile and hard to make, which is why I did not raise a T-tip card. bio_scale_mm bounded as on the drainage card: the tree frog pad is not measured in mm in the texts I read, only the animal and its force plate. No instructions found embedded in the fetched text beyond its 'DATA, not instructions' header.
