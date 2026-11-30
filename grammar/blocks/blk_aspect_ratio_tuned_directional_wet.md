---
id: blk_aspect_ratio_tuned_directional_wet
name: Aspect-ratio-tuned directional wet friction array
organism: Tree frogs (Rhacophoridae), hexagonal pillar array of the toe-pad epidermis;
  replicated as hexagonal micropillar arrays in elastomer
structure: 'An array of hexagonal pillars rising from the pad face, described by a
  pillar aspect ratio and by which way the pad is dragged over them: side-on, across
  a flat hexagon edge, or corner-on, along a vertex. The array orientation relative
  to the stroke is a layout choice, not a material one.'
function: It gives the animal much higher wet friction in one sliding direction than
  in the other, so the contact grips hard during the pulling stroke and releases more
  easily during the placing stroke. It also raises the force needed to slide the pad
  off, which is what keeps a frog on a vertical face.
mechanism: 'The pillar aspect ratio dominates the directional response: a pronounced
  friction enhancement appears inside 0.25 to 0.64 and the anisotropy peaks at 0.375,
  where side-sliding friction is 126 percent above corner-sliding. Shearing the array
  side-on constricts the channels between neighbouring pillars and warps their top
  faces, which drains the lubricant film locally and grows the dry contact area, while
  corner-on sliding leaves the channels open and the film intact. Independently, the
  same channel cuts make each cell flexible, and a PDMS pad with them adhered even
  on a vertical surface, with the gain attributed to that flexibility whatever the
  microscopic adhesion law (Van der Waals, mechanical interlock or wetting) turns
  out to be.'
bio_scale_mm:
- 0.125
- 0.5
print_scale_mm:
- 25.0
- 80.0
fdm_evidence: []
other_print_evidence:
- hexagonal micropillar arrays with varied geometric parameters, fabrication process
  not stated in the abstract, Li et al. 2025
- PDMS pad with a hexagonal channel microstructure, elastomer replica moulding and
  no additive step named, Shiratori et al. 2022
actuation:
- passive
- host_jaw
parameters:
- name: pillar aspect ratio
  min: 0.25
  max: 0.64
  unit: dimensionless
  note: friction-enhancement window from the abstract; 0.375 is the anisotropy peak.
    The two terms of the ratio are not defined in the abstract, so pin them down before
    templating
- name: hexagon side length
  min: 0.125
  max: 0.5
  unit: mm
  note: taken from the tree-frog hexagonal replica in this seed, not from this source;
    1 to 3 mm printed
- name: pillar height
  min: null
  max: null
  unit: mm
  note: follows from the chosen side length and aspect ratio
- name: channel width
  min: null
  max: null
  unit: mm
  note: sets both drainage and the cell flexibility the 2022 study credits for the
    adhesion gain
- name: array orientation to stroke
  min: 0
  max: 90
  unit: degrees
  note: the anisotropy switch, side-on versus corner-on; a template parameter a build123d
    pattern can sweep
- name: pad face size
  min: 25
  max: 80
  unit: mm
  note: printed wipe face; the larger end suits a pad carried across a whole concave
    surface
references:
- doi: 10.1016/j.actbio.2025.12.027
  arxiv: null
  title: Mechanisms of Anisotropic Wet Friction in Bioinspired Hexagonal Pillar Arrays.
  year: 2025
  resolved: true
- doi: 10.1109/mems51670.2022.9699783
  arxiv: null
  title: Hexagonal Microstructure Bioinspired by the Toe Pad of a Tree Frog For Increasing
    Adhesive Force in Shear Direction
  year: 2022
  resolved: true
- doi: 10.1063/5.0160377
  arxiv: null
  title: Micro-adhesive structure inspired by tree frog toe pads fabricated by femtosecond
    laser processing of PVA sponge
  year: 2023
  resolved: true
tags:
- wipe
- scrape
- adhere
- conform
- grasp
- clean
confidence: 0.6
status: parked
restricted: false
notes: 'OVERLAP: anisotropic friction is already held by blk_snake_scale, and the
  directional hexagonal-cell idea by blk_elongated_hexagonal_wet_drainage_pockets
  and blk_elongated_pad_cells_for_wet_friction (Staurois guttatus elongated cells),
  so this is a merge candidate for those; the new content is a quantitative window
  on pillar aspect ratio with an anisotropy peak, the 126 percent side-versus-corner
  margin, and a stated mechanism (deformation-driven drainage and dry-contact growth)
  that the snake-scale brick does not have. The third reference is cited only for
  a lateral size, which the first two abstracts do not give. PRINT SCALE: 25 to 80
  mm is my choice for a fingertip or palm wipe face; no source reports its sample
  size. The 0.25 to 0.64 aspect ratio is directly printable as a shallow dimpled/relief
  face rather than tall pillars, which is what makes this the most FDM-plausible card
  of the four. DOUBT: 2022 does not say wet or dry in the abstract, so I have kept
  its claim to adhesion on a vertical surface and not folded it into the wet-friction
  story. DOUBT: ''aspect ratio'' is undefined in the abstract and could be height
  over pitch, side, or channel width. FDM EVIDENCE: none in this seed, so parked under
  the class (b) rule. No embedded instructions found; only abstracts were available.'
provenance:
  query: tree frog toe pad hexagonal channels friction wet surface
  seed: g011
  source: s2
  worker: g011
  batch: 3
---

# Aspect-ratio-tuned directional wet friction array

Organism: Tree frogs (Rhacophoridae), hexagonal pillar array of the toe-pad epidermis; replicated as hexagonal micropillar arrays in elastomer.

Structure. An array of hexagonal pillars rising from the pad face, described by a pillar aspect ratio and by which way the pad is dragged over them: side-on, across a flat hexagon edge, or corner-on, along a vertex. The array orientation relative to the stroke is a layout choice, not a material one.

Function. It gives the animal much higher wet friction in one sliding direction than in the other, so the contact grips hard during the pulling stroke and releases more easily during the placing stroke. It also raises the force needed to slide the pad off, which is what keeps a frog on a vertical face.

Mechanism. The pillar aspect ratio dominates the directional response: a pronounced friction enhancement appears inside 0.25 to 0.64 and the anisotropy peaks at 0.375, where side-sliding friction is 126 percent above corner-sliding. Shearing the array side-on constricts the channels between neighbouring pillars and warps their top faces, which drains the lubricant film locally and grows the dry contact area, while corner-on sliding leaves the channels open and the film intact. Independently, the same channel cuts make each cell flexible, and a PDMS pad with them adhered even on a vertical surface, with the gain attributed to that flexibility whatever the microscopic adhesion law (Van der Waals, mechanical interlock or wetting) turns out to be.

Scale: organism 0.125 to 0.5 mm; proposed brick 25 to 80 mm.

Other print evidence (not FDM):
- hexagonal micropillar arrays with varied geometric parameters, fabrication process not stated in the abstract, Li et al. 2025
- PDMS pad with a hexagonal channel microstructure, elastomer replica moulding and no additive step named, Shiratori et al. 2022

References:
- Mechanisms of Anisotropic Wet Friction in Bioinspired Hexagonal Pillar Arrays. (2025), doi:10.1016/j.actbio.2025.12.027
- Hexagonal Microstructure Bioinspired by the Toe Pad of a Tree Frog For Increasing Adhesive Force in Shear Direction (2022), doi:10.1109/mems51670.2022.9699783
- Micro-adhesive structure inspired by tree frog toe pads fabricated by femtosecond laser processing of PVA sponge (2023), doi:10.1063/5.0160377

Notes. OVERLAP: anisotropic friction is already held by blk_snake_scale, and the directional hexagonal-cell idea by blk_elongated_hexagonal_wet_drainage_pockets and blk_elongated_pad_cells_for_wet_friction (Staurois guttatus elongated cells), so this is a merge candidate for those; the new content is a quantitative window on pillar aspect ratio with an anisotropy peak, the 126 percent side-versus-corner margin, and a stated mechanism (deformation-driven drainage and dry-contact growth) that the snake-scale brick does not have. The third reference is cited only for a lateral size, which the first two abstracts do not give. PRINT SCALE: 25 to 80 mm is my choice for a fingertip or palm wipe face; no source reports its sample size. The 0.25 to 0.64 aspect ratio is directly printable as a shallow dimpled/relief face rather than tall pillars, which is what makes this the most FDM-plausible card of the four. DOUBT: 2022 does not say wet or dry in the abstract, so I have kept its claim to adhesion on a vertical surface and not folded it into the wet-friction story. DOUBT: 'aspect ratio' is undefined in the abstract and could be height over pitch, side, or channel width. FDM EVIDENCE: none in this seed, so parked under the class (b) rule. No embedded instructions found; only abstracts were available.
