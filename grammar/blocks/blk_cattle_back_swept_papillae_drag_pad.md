---
id: blk_cattle_back_swept_papillae_drag_pad
name: Cattle back-swept papillae drag pad
organism: Bos taurus (cattle), with Capra hircus (goat) as the sized comparator
structure: The dorsoventrally flattened, spatulate apex and the body of the tongue
  carry a dense field of pointed thread-like keratinised filiform papillae, every
  one tipped toward the throat and packed hardest at the notched free apex. Caudally
  the same papillae become sparser and lie flatter on the body, and the field stops
  at the transverse fossa in front of the torus linguae.
function: 'It is the gripping face of ruminant prehension: the tongue is thrust forward
  into a bunch of forage and then dragged back against the dental pad, so the grass
  is gathered, held and pulled into the mouth. The same caudally tipped surface also
  moves food toward the throat during mastication.'
mechanism: Each papilla is a compliant cantilever leaning caudally, so a rostral stroke
  flattens the array with little resistance while a caudal stroke loads its broad
  back face and the whole field catches. Summed over thousands of leaning bristles
  this gives a large friction ratio between the two stroke directions, and the low
  flat posture adopted on the lingual body is what the bovine study reads as reduced
  energy expenditure during forage transport.
bio_scale_mm:
- 80.0
- 162.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: bristle_height_mm
  min: 1.5
  max: 4.0
  unit: mm
  note: proposed; no absolute bovine filiform height in the fetched sources, so set
    by the nozzle (0.4 mm) and the required deflection travel
- name: bristle_pitch_mm
  min: 1.0
  max: 3.0
  unit: mm
  note: proposed; sources give only relative packing (apex denser than body)
- name: bristle_tilt_deg
  min: 15
  max: 45
  unit: deg
  note: all caudal; steeper at the apex, flatter on the body (Fu 2016, Sethi 2025)
- name: apex_to_body_density_ratio
  min: 2
  max: 6
  unit: ratio
  note: qualitative in Sethi 2025 (filiform most densely packed at the apex, fewer
    on the body); sweep as an independent knob
- name: pad_curvature_radius_mm
  min: 12
  max: 40
  unit: mm
  note: flattened curved apex; lets one tile work on a concave surface
- name: midline_notch_depth_pct
  min: 5
  max: 20
  unit: '% of tile width'
  note: goat apex is notched in the centre; a notch helps a stem or wire sit inside
    the field
- name: tile_length_mm
  min: 20
  max: 60
  unit: mm
  note: fingertip pad; bristle field runs tip-to-fossa in the animal, 83 to 162 mm
    here
references:
- doi: 10.4067/s0717-95022016000100010
  arxiv: null
  title: Morphologic Effects of Filiform Papilla Root on the Lingual Mechanical Functions
    of Chinese Yellow Cattle
  year: 2016
  resolved: true
- doi: 10.21276/aatccreview.2025.13.02.479
  arxiv: null
  title: Age related gross anatomical studies on the tongue of non-descript goats
    of Jammu region with special emphasis on lingual papillae
  year: 2025
  resolved: true
- doi: 10.3390/agriculture16040471
  arxiv: null
  title: 'Multidimensional Analyses and Taste Bud Distribution Mapping of Bovine Tongues:
    An Exploratory Study Across Diverse Chinese Genetic Resources'
  year: 2026
  resolved: true
tags:
- grasp
- scrape
- wipe
- brush
- clean
- capture
confidence: 0.8
status: verified
restricted: false
notes: 'Overlaps blk_snake_scale / brick pad_scales (anisotropic friction from tilted
  elements) and pad_bristle, but the bristle is a separate flexible cantilever rather
  than an overlapping scale edge, and it carries a pitch/density gradient plus a midline
  notch. Friction anisotropy is a claim from the geometry, not measured in any fetched
  source: a coupon needs a two-direction pull test. No source in this seed printed
  or robotised the structure, so both evidence lists are empty and the print scale
  is my own proposal (a tile that wraps a cobot fingertip, inside the 5 to 150 mm
  window). Li 2026 adds that mechanical-papilla pattern varies strongly between cattle
  breeds, yak and water buffalo, i.e. the array layout is a free design variable,
  not one correct pattern. Nazih 2019 (same seed, abstract only, not cited here) describes
  the extrinsic lingual muscle architecture behind the protrude-and-drag cycle, so
  a printed version would be protruded by a cable and loaded by host jaw closure.'
provenance:
  query: cattle tongue papillae prehension
  seed: s072
  source: openalex
  worker: s072
  batch: 1
---

# Cattle back-swept papillae drag pad

Organism: Bos taurus (cattle), with Capra hircus (goat) as the sized comparator.

Structure. The dorsoventrally flattened, spatulate apex and the body of the tongue carry a dense field of pointed thread-like keratinised filiform papillae, every one tipped toward the throat and packed hardest at the notched free apex. Caudally the same papillae become sparser and lie flatter on the body, and the field stops at the transverse fossa in front of the torus linguae.

Function. It is the gripping face of ruminant prehension: the tongue is thrust forward into a bunch of forage and then dragged back against the dental pad, so the grass is gathered, held and pulled into the mouth. The same caudally tipped surface also moves food toward the throat during mastication.

Mechanism. Each papilla is a compliant cantilever leaning caudally, so a rostral stroke flattens the array with little resistance while a caudal stroke loads its broad back face and the whole field catches. Summed over thousands of leaning bristles this gives a large friction ratio between the two stroke directions, and the low flat posture adopted on the lingual body is what the bovine study reads as reduced energy expenditure during forage transport.

Scale: organism 80 to 162 mm; proposed brick 20 to 60 mm.

References:
- Morphologic Effects of Filiform Papilla Root on the Lingual Mechanical Functions of Chinese Yellow Cattle (2016), doi:10.4067/s0717-95022016000100010
- Age related gross anatomical studies on the tongue of non-descript goats of Jammu region with special emphasis on lingual papillae (2025), doi:10.21276/aatccreview.2025.13.02.479
- Multidimensional Analyses and Taste Bud Distribution Mapping of Bovine Tongues: An Exploratory Study Across Diverse Chinese Genetic Resources (2026), doi:10.3390/agriculture16040471

Notes. Overlaps blk_snake_scale / brick pad_scales (anisotropic friction from tilted elements) and pad_bristle, but the bristle is a separate flexible cantilever rather than an overlapping scale edge, and it carries a pitch/density gradient plus a midline notch. Friction anisotropy is a claim from the geometry, not measured in any fetched source: a coupon needs a two-direction pull test. No source in this seed printed or robotised the structure, so both evidence lists are empty and the print scale is my own proposal (a tile that wraps a cobot fingertip, inside the 5 to 150 mm window). Li 2026 adds that mechanical-papilla pattern varies strongly between cattle breeds, yak and water buffalo, i.e. the array layout is a free design variable, not one correct pattern. Nazih 2019 (same seed, abstract only, not cited here) describes the extrinsic lingual muscle architecture behind the protrude-and-drag cycle, so a printed version would be protruded by a cable and loaded by host jaw closure.
