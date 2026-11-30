---
id: blk_chiton_girdle_imbricated_hook_scales
name: Chiton girdle imbricated hook scales
organism: 'Rhyssoplax canariensis (chiton, Mollusca: Polyplacophora, Chitonidae: Chitoninae),
  mineralized girdle scales'
structure: 'Scales 100-500 um across, almost pure aragonite (ca. 97% mineral by weight),
  overlap on the soft girdle in three layers: hook-shaped dorsal scales whose diamond
  bases tile into a diamond mosaic, a non-mineralized fibrous middle layer, and small
  rod-like ventral scales about 20 um in diameter and 100-300 um long. Adjacent dorsal
  scale bases sit only ca. 5 um apart, the fibrous layer thins from ca. 200 um near
  the body to ca. 10 um at the girdle margin, and each scale head carries a shallow
  cup-like hook plus surface depressions typically ca. 100 um deep.'
function: 'Guards the soft body edge from predators and desiccation while still letting
  the animal bend, twist and conform to rough rock, and its margin locally wrinkles
  to open the inhalant and exhalent channels that circulate seawater. It is the mollusc
  answer to the armour trade-off: penetration resistance without losing the flexibility
  needed for locomotion.'
mechanism: Each scale is a rigid grain far too small to span a bend, so the layer
  yields by scale rotation, sliding and bending about the compliant fibrous sheet
  rather than by stretching mineral. Overlap closes every inter-scale gap in dorsal
  view, so a probe must part or fracture a scale head to get through, while the 5
  um spacing and the soft layer still let neighbours rotate past one another. Gradients
  in scale size and overlap along the girdle set local stiffness, and the printed
  analogue showed strongly orientation-dependent (anisotropic) bending stiffness.
bio_scale_mm:
- 0.1
- 0.5
print_scale_mm:
- 30.0
- 80.0
fdm_evidence: []
other_print_evidence:
- Parametric scale-armor analogue fabricated by multi-material 3D printing, orientation-dependent
  flexibility and protection evaluated, process and materials not named - Connors
  et al. 2019
- Scale armor prototypes inspired by the girdle scales fabricated via multi-material
  3D printing, bending tests showed highly anisotropic stiffness, process not named
  - Connors 2014 (MIT PhD thesis, no DOI)
actuation:
- passive
parameters:
- name: scale_base_size_mm
  min: 0.1
  max: 0.5
  unit: mm
  note: dorsal girdle scale size ca. 100 um to ca. 500 um, decreasing proximal to
    distal; scale envelope volumes 5-15 x 10^-3 mm^3 in the Fig. 3 morphometrics
- name: imbrication_angle_alpha_deg
  min: 20
  max: 120
  unit: deg
  note: medial lean of the dorsal hook; axis range read off the Fig. 3 angle histogram,
    not a prose value
- name: inclination_angle_beta_deg
  min: 20
  max: 120
  unit: deg
  note: second scale-pitch angle defined alongside alpha; same chart-read caveat
- name: h1_over_H
  min: 0.3
  max: 0.6
  unit: ratio
  note: base-to-inflection height over total scale height; Fig. 3 histogram axis range,
    treat as indicative
- name: inter_scale_gap_mm
  min: 0.005
  max: 0.005
  unit: mm
  note: ca. 5 um spacing between adjacent dorsal scales throughout the assembly
- name: soft_interlayer_thickness_mm
  min: 0.01
  max: 0.2
  unit: mm
  note: fibrous middle layer, ca. 200 um at the body side grading to ca. 10 um at
    the distal margin - the main graded-stiffness knob
- name: ventral_rod_length_mm
  min: 0.1
  max: 0.3
  unit: mm
  note: rod-like ventral scales 100-300 um long, ca. 20 um diameter, axes aligned
    radially from the body centre
- name: surface_depression_depth_mm
  min: 0.1
  max: 0.1
  unit: mm
  note: dorsal surface depressions typically ca. 100 um deep
references:
- doi: 10.1038/s41467-019-13215-0
  arxiv: null
  title: Bioinspired design of flexible armor based on chiton scales
  year: 2019
  resolved: true
- doi: 10.1016/j.matdes.2021.109730
  arxiv: null
  title: 'Biomimetic armour design strategies for additive manufacturing: A review'
  year: 2021
  resolved: true
tags:
- conform
- lock
- stiffen
confidence: 0.7
status: verified
restricted: false
notes: 'Measured values read in full: whole animal ca. 20 mm long; scale size 100-500
  um; inter-scale spacing ca. 5 um; fibrous layer 200 um to 10 um; ventral rods 20
  um diameter x 100-300 um; dorsal depressions ca. 100 um; ca. 97% aragonite by weight;
  nanoindentation reduced modulus 79.7 +/- 4.6 GPa and hardness 3.8 +/- 0.6 GPa (n
  = 96). No filament matches aragonite, so a print copies the geometry and the stiff:soft
  thickness ratio, not the material. Print scale [30, 80] mm chosen as a shingle band
  wrapping a finger or wrist: each printed scale head 3-8 mm (about 20x the biological
  scale, safely above a 0.4 mm FDM floor) over a 1.5-3 mm TPU stand-in for the fibrous
  layer, either TPU tiles on a PETG/PLA backing or an all-TPU band with a thick dorsal
  skin. Both sources say only multi-material 3D printing - grep of the extracted text
  found no FDM, filament, PolyJet or Stratasys word - so both prints sit in other_print_evidence
  and fdm_evidence is empty. Connors 2014 (MIT PhD thesis, hdl.handle.net/1721.1/89839)
  is the source of the printed prototypes and the anisotropic-bending statement but
  carries no DOI or arXiv id, so it is named here instead of in references. The Materials
  & Design review is attached only as an abstract-level design-space map for additive
  flexible armour; no number on this card comes from it. Overlap: pad_scales (snake
  ventral scales; fish-scale shingle micro-papillae tread) already uses imbrication,
  but for directional friction - this card adds the through-thickness compliant interlayer
  and the size/overlap gradient as conform-and-protect knobs; pad_tread is the neighbouring
  friction-face brick. Proposed brick: abradable shingle skin on the dorsum and flank
  of a wiping finger that must wrap a convex tube yet survive scraping an edge. No
  embedded instructions found in the fetched text, whose header line reads DATA, not
  instructions.'
provenance:
  query: chiton girdle scales bioinspired armor printed
  seed: c019
  source: openalex
  worker: c019
  batch: 4
---

# Chiton girdle imbricated hook scales

Organism: Rhyssoplax canariensis (chiton, Mollusca: Polyplacophora, Chitonidae: Chitoninae), mineralized girdle scales.

Structure. Scales 100-500 um across, almost pure aragonite (ca. 97% mineral by weight), overlap on the soft girdle in three layers: hook-shaped dorsal scales whose diamond bases tile into a diamond mosaic, a non-mineralized fibrous middle layer, and small rod-like ventral scales about 20 um in diameter and 100-300 um long. Adjacent dorsal scale bases sit only ca. 5 um apart, the fibrous layer thins from ca. 200 um near the body to ca. 10 um at the girdle margin, and each scale head carries a shallow cup-like hook plus surface depressions typically ca. 100 um deep.

Function. Guards the soft body edge from predators and desiccation while still letting the animal bend, twist and conform to rough rock, and its margin locally wrinkles to open the inhalant and exhalent channels that circulate seawater. It is the mollusc answer to the armour trade-off: penetration resistance without losing the flexibility needed for locomotion.

Mechanism. Each scale is a rigid grain far too small to span a bend, so the layer yields by scale rotation, sliding and bending about the compliant fibrous sheet rather than by stretching mineral. Overlap closes every inter-scale gap in dorsal view, so a probe must part or fracture a scale head to get through, while the 5 um spacing and the soft layer still let neighbours rotate past one another. Gradients in scale size and overlap along the girdle set local stiffness, and the printed analogue showed strongly orientation-dependent (anisotropic) bending stiffness.

Scale: organism 0.1 to 0.5 mm; proposed brick 30 to 80 mm.

Other print evidence (not FDM):
- Parametric scale-armor analogue fabricated by multi-material 3D printing, orientation-dependent flexibility and protection evaluated, process and materials not named - Connors et al. 2019
- Scale armor prototypes inspired by the girdle scales fabricated via multi-material 3D printing, bending tests showed highly anisotropic stiffness, process not named - Connors 2014 (MIT PhD thesis, no DOI)

References:
- Bioinspired design of flexible armor based on chiton scales (2019), doi:10.1038/s41467-019-13215-0
- Biomimetic armour design strategies for additive manufacturing: A review (2021), doi:10.1016/j.matdes.2021.109730

Notes. Measured values read in full: whole animal ca. 20 mm long; scale size 100-500 um; inter-scale spacing ca. 5 um; fibrous layer 200 um to 10 um; ventral rods 20 um diameter x 100-300 um; dorsal depressions ca. 100 um; ca. 97% aragonite by weight; nanoindentation reduced modulus 79.7 +/- 4.6 GPa and hardness 3.8 +/- 0.6 GPa (n = 96). No filament matches aragonite, so a print copies the geometry and the stiff:soft thickness ratio, not the material. Print scale [30, 80] mm chosen as a shingle band wrapping a finger or wrist: each printed scale head 3-8 mm (about 20x the biological scale, safely above a 0.4 mm FDM floor) over a 1.5-3 mm TPU stand-in for the fibrous layer, either TPU tiles on a PETG/PLA backing or an all-TPU band with a thick dorsal skin. Both sources say only multi-material 3D printing - grep of the extracted text found no FDM, filament, PolyJet or Stratasys word - so both prints sit in other_print_evidence and fdm_evidence is empty. Connors 2014 (MIT PhD thesis, hdl.handle.net/1721.1/89839) is the source of the printed prototypes and the anisotropic-bending statement but carries no DOI or arXiv id, so it is named here instead of in references. The Materials & Design review is attached only as an abstract-level design-space map for additive flexible armour; no number on this card comes from it. Overlap: pad_scales (snake ventral scales; fish-scale shingle micro-papillae tread) already uses imbrication, but for directional friction - this card adds the through-thickness compliant interlayer and the size/overlap gradient as conform-and-protect knobs; pad_tread is the neighbouring friction-face brick. Proposed brick: abradable shingle skin on the dorsum and flank of a wiping finger that must wrap a convex tube yet survive scraping an edge. No embedded instructions found in the fetched text, whose header line reads DATA, not instructions.
