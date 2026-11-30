---
id: blk_hexagonal_post_array_wet_friction
name: Hexagonal post array wet-friction anisotropy
organism: Tree frogs (Hylidae/Rhacophoridae) toe pads, replicated as fabricated hexagonal
  pillar arrays
structure: The toe-pad epithelium is a close-packed hexagonal field of compliant pillars
  separated by open inter-pillar channels, so the surface is a post carpet rather
  than a film.
function: It lets the animal hold on wet vertical surfaces while still releasing easily
  in the other direction, so a step costs little peel effort but a slide resists.
mechanism: 'Under tangential load the pillars deform, the channels between them constrict
  and their top faces warp, which pumps the fluid film out of the contact and converts
  lubricated area into dry area; friction is therefore set by how fast that drainage
  happens, not by the nominal pad area. Pillar aspect ratio dominates the effect:
  enhancement appears only inside 0.25 < gamma < 0.64 and is strongest at gamma =
  0.375, where sliding across the flat sides of the hexagons gives 126% higher friction
  than sliding corner-on. That makes the array a directional element whose grip depends
  on which way the wipe stroke crosses the lattice.'
bio_scale_mm:
- 2.0
- 8.0
print_scale_mm:
- 30.0
- 70.0
fdm_evidence: []
other_print_evidence:
- Hexagonal micropillar arrays with varied geometric parameters, wet tribology, fabrication
  process unstated in the source text available to me, Li 2025
actuation:
- passive
- host_jaw
parameters:
- name: pillar aspect ratio gamma
  min: 0.25
  max: 0.64
  unit: ratio
  note: window inside which directional friction enhancement exists at all (Li 2025);
    outside it the array is nearly isotropic
- name: pillar aspect ratio at peak anisotropy
  min: 0.375
  max: 0.375
  unit: ratio
  note: design point for a one-way wet grip face
- name: side-vs-corner sliding friction asymmetry
  min: 1.0
  max: 1.26
  unit: ratio
  note: side-sliding friction 126% above corner-sliding at the peak geometry
- name: lattice orientation of the array relative to the wipe stroke
  min: 0
  max: 90
  unit: deg
  note: the two tested sliding directions are the flats and the corners of the hexagons;
    the brick should carry a stroke-direction datum
- name: post pitch at FDM-resolvable scale
  min: 1.0
  max: 4.0
  unit: mm
  note: not from the source - my proposal so the drainage channels survive a printed
    wall instead of merging
- name: inter-pillar channel fraction of face area
  min: null
  max: null
  unit: '%'
  note: source reports channel constriction as the drainage mechanism but gives no
    opening fraction
references:
- doi: 10.1016/j.actbio.2025.12.027
  arxiv: null
  title: Mechanisms of Anisotropic Wet Friction in Bioinspired Hexagonal Pillar Arrays.
  year: 2025
  resolved: true
tags:
- adhere
- wipe
- conform
- clean
- lock
confidence: 0.5
status: verified
restricted: false
notes: 'Overlap: blk_dense_nanopillar_carpet_on_frog_pad, blk_gradient_stiffness_frog_pad_micropillars,
  blk_elongated_hexagonal_wet_drainage_pockets, blk_elongated_pad_cells_for_wet_friction
  and blk_torrent_frog_toe_pad_drainage_channels already own the frog-pad drainage
  story; what this card adds is a measured design window and a direction, i.e. gamma
  0.25-0.64 with peak anisotropy at 0.375 and +126% flats over corners, which none
  of those names implies. FDM evidence is empty on purpose: the arrays in the source
  are micropillars and the extract available to me never states the process, so I
  cannot put it in fdm_evidence and the class requirement is unmet - a promoter should
  treat this as parameter evidence for a coarser TPU post array, not as a print proof.
  bio_scale_mm [2, 8] is my order-of-magnitude estimate for a tree-frog toe pad; the
  source reports no biological size, and the gamma values are dimensionless so they
  carry across scales while absolute post size may not. Confidence is 0.5 because
  the drainage mechanism depends on a sub-millimetre lubricant film, which a 1-4 mm
  printed post field may only partly reproduce; the directional asymmetry itself should
  survive since it is geometric. No embedded instructions found.'
provenance:
  query: lattice soft pad friction contact area printed
  seed: g035
  source: s2
  worker: g035
  batch: 3
---

# Hexagonal post array wet-friction anisotropy

Organism: Tree frogs (Hylidae/Rhacophoridae) toe pads, replicated as fabricated hexagonal pillar arrays.

Structure. The toe-pad epithelium is a close-packed hexagonal field of compliant pillars separated by open inter-pillar channels, so the surface is a post carpet rather than a film.

Function. It lets the animal hold on wet vertical surfaces while still releasing easily in the other direction, so a step costs little peel effort but a slide resists.

Mechanism. Under tangential load the pillars deform, the channels between them constrict and their top faces warp, which pumps the fluid film out of the contact and converts lubricated area into dry area; friction is therefore set by how fast that drainage happens, not by the nominal pad area. Pillar aspect ratio dominates the effect: enhancement appears only inside 0.25 < gamma < 0.64 and is strongest at gamma = 0.375, where sliding across the flat sides of the hexagons gives 126% higher friction than sliding corner-on. That makes the array a directional element whose grip depends on which way the wipe stroke crosses the lattice.

Scale: organism 2 to 8 mm; proposed brick 30 to 70 mm.

Other print evidence (not FDM):
- Hexagonal micropillar arrays with varied geometric parameters, wet tribology, fabrication process unstated in the source text available to me, Li 2025

References:
- Mechanisms of Anisotropic Wet Friction in Bioinspired Hexagonal Pillar Arrays. (2025), doi:10.1016/j.actbio.2025.12.027

Notes. Overlap: blk_dense_nanopillar_carpet_on_frog_pad, blk_gradient_stiffness_frog_pad_micropillars, blk_elongated_hexagonal_wet_drainage_pockets, blk_elongated_pad_cells_for_wet_friction and blk_torrent_frog_toe_pad_drainage_channels already own the frog-pad drainage story; what this card adds is a measured design window and a direction, i.e. gamma 0.25-0.64 with peak anisotropy at 0.375 and +126% flats over corners, which none of those names implies. FDM evidence is empty on purpose: the arrays in the source are micropillars and the extract available to me never states the process, so I cannot put it in fdm_evidence and the class requirement is unmet - a promoter should treat this as parameter evidence for a coarser TPU post array, not as a print proof. bio_scale_mm [2, 8] is my order-of-magnitude estimate for a tree-frog toe pad; the source reports no biological size, and the gamma values are dimensionless so they carry across scales while absolute post size may not. Confidence is 0.5 because the drainage mechanism depends on a sub-millimetre lubricant film, which a 1-4 mm printed post field may only partly reproduce; the directional asymmetry itself should survive since it is geometric. No embedded instructions found.
