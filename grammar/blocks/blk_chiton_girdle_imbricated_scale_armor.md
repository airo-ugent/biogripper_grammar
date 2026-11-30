---
id: blk_chiton_girdle_imbricated_scale_armor
name: Chiton girdle imbricated scale armor
organism: Rhyssoplax canariensis (chiton; Chitonidae, subfamily Chitoninae)
structure: The thick leathery girdle skirt that runs around the eight dorsal shell
  plates is tiled on its outer face by hundreds of overlapping mineralised scales,
  each with a diamond-prismatic base set in the tissue and a shallow cup-like hook
  leaning over its neighbours. That tile layer sits on a non-mineralised organic fibrous
  mat, and the underside of the girdle carries a second, finer carpet of rod-like
  scales.
function: It protects the soft body from predators and from drying out at low tide
  while still letting the girdle bend, conform to rough rock, and wrinkle locally
  to route water. Together with the overlapping shell plates it gives the animal maneuverability
  as well as coverage.
mechanism: 'The individual scales are nearly rigid aragonite (ca. 97 wt% mineral,
  reduced modulus 79.7 GPa), so protection comes from coverage and flexibility from
  rotation, sliding and bending between neighbours. The overlapping hooks hide the
  ca. 5 um gaps between scale bases, and a thin organic inter-scale matrix bonds the
  tiles into a sheet that keeps its integrity even after the fibrous underlayer is
  stripped away. Net stiffness is therefore orientation dependent: stiff in the direction
  that jams the hooks, compliant in the direction that lets them ride over each other.'
bio_scale_mm:
- 2.0
- 20.0
print_scale_mm:
- 15.0
- 60.0
fdm_evidence: []
other_print_evidence:
- Synthetic flexible scaled-armor analogue with the chiton tessellated-scale organisation,
  parametric modelling plus multi-material 3D printing, materials and process not
  stated as filament in the extracted text (evaluated for orientation-dependent flexibility
  and protection), Connors et al. 2019
actuation:
- passive
- host_jaw
parameters:
- name: dorsal scale length (biology)
  min: 0.1
  max: 0.5
  unit: mm
  note: reported girdle scale size range for R. canariensis
- name: printed tile length
  min: 3
  max: 8
  unit: mm
  note: proposed; roughly 10-20x biological so a tile clears a 0.4 mm FDM feature
    floor
- name: inter-scale spacing (biology)
  min: 0.005
  max: 0.005
  unit: mm
  note: ca. 5 um between adjacent dorsal scales throughout the assembly
- name: printed free gap between tiles
  min: 0.3
  max: 1.2
  unit: mm
  note: proposed; about one nozzle width so tiles can slide and rotate
- name: overlap fraction of tile length
  min: 0.3
  max: 0.7
  unit: ratio
  note: proposed; the source reports dense appreciable overlap qualitatively, not
    as a ratio
- name: soft backing thickness
  min: 1
  max: 5
  unit: mm
  note: proposed TPU mat under the tiles; the biological fibrous layer is 0.01-0.2
    mm
- name: scale hardness (biology)
  min: 3.2
  max: 4.4
  unit: GPa
  note: nanoindentation hardness 3.8 +/- 0.6 GPa of aragonite scales; mineral, not
    reproducible in polymer, so it only sets the required hard/soft contrast
- name: scale reduced modulus (biology)
  min: 75
  max: 84
  unit: GPa
  note: 79.7 +/- 4.6 GPa, n = 96; in a print replace with PETG or PLA tiles against
    a TPU mat
references:
- doi: 10.1038/s41467-019-13215-0
  arxiv: null
  title: Bioinspired design of flexible armor based on chiton scales
  year: 2019
  resolved: true
- doi: 10.1002/hlca.200390096
  arxiv: null
  title: Aragonite Formation in the Chiton (Mollusca) Girdle
  year: 2003
  resolved: true
- doi: 10.1093/gbe/evaa263
  arxiv: null
  title: The Iron-Responsive Genome of the Chiton Acanthopleura granulata
  year: 2020
  resolved: true
tags:
- conform
- stiffen
- wrap
- scrape
- wipe
confidence: 0.55
status: parked
restricted: false
notes: 'Overlap: pad_scales / blk_snake_scale and blk_pangolin_imbricated_scale_shingle_skin
  (both imbricated scale skins) and blk_boxfish_tessellated_scute_armor (abutting
  tiles); blk_chiton_eight_valve_curl_lock_chain is the same animal''s dorsal plates,
  not the girdle. What this card adds is the mollusc girdle version - rigid hook-cup
  tiles bonded only by a thin inter-scale matrix on a soft fibrous mat, plus the only
  printed analogue in this seed (Connors 2019, whose abstract states multi-material
  3D printing; the full text I have stops before the methods, so the process is unconfirmed
  and no specimen dimensions were readable - deliberately NOT filed as FDM evidence).
  Treves 2003 is cited for the 97-98 wt% aragonite / 2-3 wt% glycosylated-protein
  composition and the crystal-order heterogeneity of girdle sclerites; Varney 2020
  only for the ''spine- or scale-like sclerites'' framing of girdle tissue from its
  abstract. print_scale_mm chosen as a cobot fingertip or wrist band (15-60 mm) with
  tiles upscaled to 3-8 mm. A curator lead that I could not cite under the reference
  rule: ''Armed on the back: Hidden biomineralized scales in the ventral girdle of
  chiton Acanthopleura loochooana'', doi 10.1016/j.actbio.2024.09.009 (2024) - the
  hit carried no abstract and no full text.'
provenance:
  query: chiton girdle scales
  seed: b036
  source: openalex
  worker: b036
  batch: 3
---

# Chiton girdle imbricated scale armor

Organism: Rhyssoplax canariensis (chiton; Chitonidae, subfamily Chitoninae).

Structure. The thick leathery girdle skirt that runs around the eight dorsal shell plates is tiled on its outer face by hundreds of overlapping mineralised scales, each with a diamond-prismatic base set in the tissue and a shallow cup-like hook leaning over its neighbours. That tile layer sits on a non-mineralised organic fibrous mat, and the underside of the girdle carries a second, finer carpet of rod-like scales.

Function. It protects the soft body from predators and from drying out at low tide while still letting the girdle bend, conform to rough rock, and wrinkle locally to route water. Together with the overlapping shell plates it gives the animal maneuverability as well as coverage.

Mechanism. The individual scales are nearly rigid aragonite (ca. 97 wt% mineral, reduced modulus 79.7 GPa), so protection comes from coverage and flexibility from rotation, sliding and bending between neighbours. The overlapping hooks hide the ca. 5 um gaps between scale bases, and a thin organic inter-scale matrix bonds the tiles into a sheet that keeps its integrity even after the fibrous underlayer is stripped away. Net stiffness is therefore orientation dependent: stiff in the direction that jams the hooks, compliant in the direction that lets them ride over each other.

Scale: organism 2 to 20 mm; proposed brick 15 to 60 mm.

Other print evidence (not FDM):
- Synthetic flexible scaled-armor analogue with the chiton tessellated-scale organisation, parametric modelling plus multi-material 3D printing, materials and process not stated as filament in the extracted text (evaluated for orientation-dependent flexibility and protection), Connors et al. 2019

References:
- Bioinspired design of flexible armor based on chiton scales (2019), doi:10.1038/s41467-019-13215-0
- Aragonite Formation in the Chiton (Mollusca) Girdle (2003), doi:10.1002/hlca.200390096
- The Iron-Responsive Genome of the Chiton Acanthopleura granulata (2020), doi:10.1093/gbe/evaa263

Notes. Overlap: pad_scales / blk_snake_scale and blk_pangolin_imbricated_scale_shingle_skin (both imbricated scale skins) and blk_boxfish_tessellated_scute_armor (abutting tiles); blk_chiton_eight_valve_curl_lock_chain is the same animal's dorsal plates, not the girdle. What this card adds is the mollusc girdle version - rigid hook-cup tiles bonded only by a thin inter-scale matrix on a soft fibrous mat, plus the only printed analogue in this seed (Connors 2019, whose abstract states multi-material 3D printing; the full text I have stops before the methods, so the process is unconfirmed and no specimen dimensions were readable - deliberately NOT filed as FDM evidence). Treves 2003 is cited for the 97-98 wt% aragonite / 2-3 wt% glycosylated-protein composition and the crystal-order heterogeneity of girdle sclerites; Varney 2020 only for the 'spine- or scale-like sclerites' framing of girdle tissue from its abstract. print_scale_mm chosen as a cobot fingertip or wrist band (15-60 mm) with tiles upscaled to 3-8 mm. A curator lead that I could not cite under the reference rule: 'Armed on the back: Hidden biomineralized scales in the ventral girdle of chiton Acanthopleura loochooana', doi 10.1016/j.actbio.2024.09.009 (2024) - the hit carried no abstract and no full text.
