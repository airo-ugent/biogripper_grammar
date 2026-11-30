---
id: blk_sickle_tibia_with_hardened_cutting_edge
name: Sickle tibia with hardened cutting edge
organism: 'Mantispa styriaca (mantis lacewing, Mantispidae, Neuroptera); comparative
  Mantodea. Body part: raptorial tibia and its fused first tarsal article.'
structure: The tibia is widened and reinforced at its base, then bends out to a sickle
  carrying a distinct blade-like cutting edge along its ventral side, and the first
  tarsal article continues that sickle so the blade reads as one longer arc. Its distal
  end splits into a large anterior thorn and a smaller posterior one, the anterior
  thorn seating into a notch on the following segment, and a thickened-setae patch
  covers part of the anterior face.
function: It closes onto prey like a scythe, driving a hard edge into the catch while
  the rest of the blade bends, and the seated thorn locks the closed blade against
  the femur so the grip cannot spring open. The hardened edge takes the contact stress
  that would otherwise tear the cuticle.
mechanism: 'This is a stiff-edge, compliant-back composite beam: the cutting edge
  and the anterior face are strongly sclerotised while a line of soft resilin-dominated
  cuticle runs the full proximo-distal length of the posterior face, so bending is
  concentrated away from the loaded edge and the blade springs back. A hard thin shell
  on the outside with a soft core behind is what a two-material FDM print reproduces
  directly. The notch-and-thorn seat is positive form closure at end of travel, which
  also sets a repeatable full-close position for the brick.'
bio_scale_mm:
- 4.0
- 20.0
print_scale_mm:
- 40.0
- 110.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- host_jaw
- passive
parameters:
- name: blade arc radius
  min: 15
  max: 60
  unit: mm
  note: sickle shape described qualitatively (Busse 2021); radius is my sweep for
    a printed scraper blade
- name: cutting edge land width
  min: 0.4
  max: 2
  unit: mm
  note: print choice for a hard edge band; the bio edge is described only as strongly
    sclerotised, with no width given
- name: hard shell to compliant core thickness ratio
  min: 0.1
  max: 0.4
  unit: ratio
  note: 'asymmetry from the autofluorescence map: sclerotised anterior face and edge,
    resilin line on the posterior face (Busse 2021)'
- name: soft back-line run
  min: 0.6
  max: 1.0
  unit: fraction of blade length
  note: Busse 2021 describes the resilin-dominated line as running proximal to distal,
    i.e. essentially the whole posterior face
- name: apical thorn notch engagement depth
  min: 1
  max: 3
  unit: mm
  note: two protrusions, one large anterior and one small posterior, with the anterior
    one placed into a basitarsal notch (Busse 2021); engagement depth is a print value
- name: reinforced base length
  min: 0.15
  max: 0.35
  unit: fraction of blade length
  note: the tibial base is widened and reinforced before the bend (Busse 2021); the
    fraction is my reading of the figure scale
- name: grip setae patch extent
  min: null
  max: null
  unit: fraction of face
  note: a triangular area densely packed with small thickened setae on the anterior
    tibial face (Busse 2021); no density or extent numbers, and all setae are melanised
    so they gave no autofluorescence signal
references:
- doi: 10.1007/s00435-021-00524-6
  arxiv: null
  title: 'Functional morphology of the raptorial forelegs in Mantispa styriaca (Insecta:
    Neuroptera)'
  year: 2021
  resolved: true
- doi: 10.1111/1744-7917.13423
  arxiv: null
  title: Patterns of morphological evolution in the raptorial appendages of praying
    mantises
  year: 2024
  resolved: true
- doi: 10.1038/s41598-025-06427-6
  arxiv: null
  title: Morphology and material composition of raptorial foreleg cuticles in praying
    mantises Gongylus gongylodes and Sphodromantis lineola
  year: 2025
  resolved: true
tags:
- scrape
- clean
- capture
- grasp
- lock
confidence: 0.65
status: verified
restricted: false
notes: 'OVERLAP: same structural idea as blk_metal_doped_hard_edge_compliant_base
  (hard working edge on a compliant base, from chewing-insect mouthparts) and blk_duck_lingual_nail_hard_backed_soft_tip
  / the tip_nail_scoop template, but here on a limb scraper rather than a mouthpart,
  so it is the scraping element for a wiping finger. The seated apical thorn overlaps
  blk_sawtooth_tip_and_clasping_notch and could act as the full-close datum for a
  lock brick. DOUBTS: nothing printed; FDM reproduction of a hard edge behind a soft
  back is a two-material or variable-wall job and untested in these sources. Izquierdo-Lopez
  2024 notes tibia straightening across Mantidea, so blade straightness is a lineage-dependent
  parameter worth sweeping. INSTRUCTIONS IN FETCHED TEXT: none.'
provenance:
  query: praying mantis raptorial foreleg
  seed: b003
  source: openalex
  worker: b003
  batch: 3
---

# Sickle tibia with hardened cutting edge

Organism: Mantispa styriaca (mantis lacewing, Mantispidae, Neuroptera); comparative Mantodea. Body part: raptorial tibia and its fused first tarsal article..

Structure. The tibia is widened and reinforced at its base, then bends out to a sickle carrying a distinct blade-like cutting edge along its ventral side, and the first tarsal article continues that sickle so the blade reads as one longer arc. Its distal end splits into a large anterior thorn and a smaller posterior one, the anterior thorn seating into a notch on the following segment, and a thickened-setae patch covers part of the anterior face.

Function. It closes onto prey like a scythe, driving a hard edge into the catch while the rest of the blade bends, and the seated thorn locks the closed blade against the femur so the grip cannot spring open. The hardened edge takes the contact stress that would otherwise tear the cuticle.

Mechanism. This is a stiff-edge, compliant-back composite beam: the cutting edge and the anterior face are strongly sclerotised while a line of soft resilin-dominated cuticle runs the full proximo-distal length of the posterior face, so bending is concentrated away from the loaded edge and the blade springs back. A hard thin shell on the outside with a soft core behind is what a two-material FDM print reproduces directly. The notch-and-thorn seat is positive form closure at end of travel, which also sets a repeatable full-close position for the brick.

Scale: organism 4 to 20 mm; proposed brick 40 to 110 mm.

References:
- Functional morphology of the raptorial forelegs in Mantispa styriaca (Insecta: Neuroptera) (2021), doi:10.1007/s00435-021-00524-6
- Patterns of morphological evolution in the raptorial appendages of praying mantises (2024), doi:10.1111/1744-7917.13423
- Morphology and material composition of raptorial foreleg cuticles in praying mantises Gongylus gongylodes and Sphodromantis lineola (2025), doi:10.1038/s41598-025-06427-6

Notes. OVERLAP: same structural idea as blk_metal_doped_hard_edge_compliant_base (hard working edge on a compliant base, from chewing-insect mouthparts) and blk_duck_lingual_nail_hard_backed_soft_tip / the tip_nail_scoop template, but here on a limb scraper rather than a mouthpart, so it is the scraping element for a wiping finger. The seated apical thorn overlaps blk_sawtooth_tip_and_clasping_notch and could act as the full-close datum for a lock brick. DOUBTS: nothing printed; FDM reproduction of a hard edge behind a soft back is a two-material or variable-wall job and untested in these sources. Izquierdo-Lopez 2024 notes tibia straightening across Mantidea, so blade straightness is a lineage-dependent parameter worth sweeping. INSTRUCTIONS IN FETCHED TEXT: none.
