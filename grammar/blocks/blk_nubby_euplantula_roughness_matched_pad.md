---
id: blk_nubby_euplantula_roughness_matched_pad
name: Nubby euplantula roughness-matched pad faces
organism: Phasmatodea (stick and leaf insects) - tarsal euplantular face; nubby ground-dwellers
  Aretaon asperrimus, Neohirasea maerens, Orestes mouhotii, Xylica oedematosa, Pseudophasma
  velutinum, Sungaya inexpectata, smooth canopy-dwellers Carausius morosus and Cranidium
  gibbosum
structure: 'Surveying 56 species that cover all major phasmatodean lineages, nine
  attachment-microstructure types were distinguished on the same heel-pad organ: smooth,
  flat pads, plateaus, coarse, maze, ridges, pointed acanthae, setae, and three grades
  of ''nubby'' that differ only in the height-to-width ratio of the conical outgrowth
  (small, median, long nubs). All are imaged at a 2 um scale bar except the setose
  type (50 um), so the whole family of variants sits in the few-micrometre regime.'
function: 'The microstructure type selects which substrate the animal can hold on:
  smooth faces are common in tree-dwellers and win on smooth surfaces, nubby faces
  dominate in ground-dwellers and win on micro-rough surfaces, and the arolia plus
  claws handle the ends of the range. Measured whole-system attachment is weakest
  in the 0.3-1.0 um roughness band, and above 12 um asperities the claws take over
  by mechanical interlocking.'
mechanism: 'A nub array is a set of short independent asperity-spanning pillars: their
  height lets the pad bridge surface relief that would otherwise hold a flat face
  off the peaks, so real contact area on micro-rough substrates stays high, while
  on smooth substrates the same nubs cut contact and lose to a flat soft face. Aspect
  ratio, not mere presence, sets which roughness band a face serves, which is why
  three nubby grades map onto ecomorphs rather than onto phylogeny (the same types
  arise repeatedly and independently).'
bio_scale_mm:
- 0.15
- 0.6
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: face microstructure type
  min: null
  max: null
  unit: nominal
  note: 'nine types in Phasmatodea: smooth, flat pads, plateaus, coarse, maze, ridges,
    acanthae, setae, nubby x3 aspect-ratio grades'
- name: nub aspect ratio grade
  min: 0.3
  max: 3.0
  unit: height/diameter
  note: bio is reported only as small/median/long classes; numeric span is my proposal
    for a template sweep
- name: texture feature pitch
  min: 0.4
  max: 2.5
  unit: mm
  note: printed; keep >= the counter's asperity size to be bridged
- name: land (flat contact) area fraction
  min: 0
  max: 100
  unit: '%'
  note: 100% = the smooth tree-dweller face; low land with tall nubs = ground-dweller
    face
- name: counter asperity size to match
  min: 12
  max: 425
  unit: um
  note: the three standardised epoxy replica substrates used for grip tests (12, 35,
    425 um mean particle diameter)
- name: roughness dead band to avoid
  min: 0.3
  max: 12
  unit: um
  note: least whole-system performance at 0.3-1.0 um, and 12 um paper gave the lowest
    pull-off and traction of the four plates
- name: print layer height
  min: 0.08
  max: 0.32
  unit: mm
  note: design knob - the layer ridges themselves are a directional texture at 0.1-0.3
    mm, one order above the insect's
- name: face exchange format
  min: null
  max: null
  unit: nominal
  note: propose a snap-in pad cassette so one finger tests smooth / nubby / ridged
    faces on the same rig
references:
- doi: 10.3389/fevo.2018.00069
  arxiv: null
  title: The Evolution of Tarsal Adhesive Microstructures in Stick and Leaf Insects
    (Phasmatodea)
  year: 2018
  resolved: true
- doi: 10.1242/jeb.209833
  arxiv: null
  title: Complementary effect of attachment devices in stick insects (Phasmatodea)
  year: 2019
  resolved: true
- doi: 10.1007/s00359-022-01570-1
  arxiv: null
  title: Gripping performance in the stick insect Sungaya inexpectata in dependence
    on the pretarsal architecture
  year: 2022
  resolved: true
- doi: 10.1016/j.zool.2011.11.002
  arxiv: null
  title: Adhesive and frictional properties of tarsal attachment pads in two species
    of stick insects (Phasmatodea) with smooth and nubby euplantulae
  year: 2012
  resolved: true
tags:
- wipe
- clean
- conform
- grasp
confidence: 0.78
status: verified
restricted: false
notes: 'OVERLAP: closest existing brick is blk_Ground-beetle tarsal spine array (bricks.json:2168)
  - spines for rough substrates, but no roughness-band data; also related to pad_bristle
  family (blk_tapered_rooted_hair_bristle_array) and to pad_plain''s blk_lateral_confinement_ring_for_soft_pad.
  NEW EVIDENCE this card adds: the nine-type taxonomy of pad-face microstructure with
  three aspect-ratio grades, the ecomorph (not phylogeny) mapping, and quantitative
  roughness bands (worst 0.3-1.0 um, claws engage >12 um, standard plates 12/35/425
  um) from 10.1242/jeb.209833 and the full text of 10.3389/fevo.2018.00069 - a design
  rule no current brick carries. The 2012 Zoology paper (Bußhardt, Wolf & Gorb) is
  titled for exactly this smooth-vs-nubby comparison and I include it because its
  bibliographic record was in the seed hits, but its abstract field came back EMPTY
  and I could not read the full text (4-text budget used on 02/06/07.txt), so I cite
  it only for the existence of the smooth/nubby performance split and used no number
  from it. FDM: nothing printed; the microstructures are 2 um scale, so the printed
  brick is a roughness-matching texture at FDM scale, matched to real cleaning counters
  and cloth, not a copy of the insect feature size. print_scale_mm = wipe-face plate
  proposal.'
provenance:
  query: stick insect euplantulae friction
  seed: b002
  source: openalex
  worker: b002
  batch: 3
---

# Nubby euplantula roughness-matched pad faces

Organism: Phasmatodea (stick and leaf insects) - tarsal euplantular face; nubby ground-dwellers Aretaon asperrimus, Neohirasea maerens, Orestes mouhotii, Xylica oedematosa, Pseudophasma velutinum, Sungaya inexpectata, smooth canopy-dwellers Carausius morosus and Cranidium gibbosum.

Structure. Surveying 56 species that cover all major phasmatodean lineages, nine attachment-microstructure types were distinguished on the same heel-pad organ: smooth, flat pads, plateaus, coarse, maze, ridges, pointed acanthae, setae, and three grades of 'nubby' that differ only in the height-to-width ratio of the conical outgrowth (small, median, long nubs). All are imaged at a 2 um scale bar except the setose type (50 um), so the whole family of variants sits in the few-micrometre regime.

Function. The microstructure type selects which substrate the animal can hold on: smooth faces are common in tree-dwellers and win on smooth surfaces, nubby faces dominate in ground-dwellers and win on micro-rough surfaces, and the arolia plus claws handle the ends of the range. Measured whole-system attachment is weakest in the 0.3-1.0 um roughness band, and above 12 um asperities the claws take over by mechanical interlocking.

Mechanism. A nub array is a set of short independent asperity-spanning pillars: their height lets the pad bridge surface relief that would otherwise hold a flat face off the peaks, so real contact area on micro-rough substrates stays high, while on smooth substrates the same nubs cut contact and lose to a flat soft face. Aspect ratio, not mere presence, sets which roughness band a face serves, which is why three nubby grades map onto ecomorphs rather than onto phylogeny (the same types arise repeatedly and independently).

Scale: organism 0.15 to 0.6 mm; proposed brick 20 to 60 mm.

References:
- The Evolution of Tarsal Adhesive Microstructures in Stick and Leaf Insects (Phasmatodea) (2018), doi:10.3389/fevo.2018.00069
- Complementary effect of attachment devices in stick insects (Phasmatodea) (2019), doi:10.1242/jeb.209833
- Gripping performance in the stick insect Sungaya inexpectata in dependence on the pretarsal architecture (2022), doi:10.1007/s00359-022-01570-1
- Adhesive and frictional properties of tarsal attachment pads in two species of stick insects (Phasmatodea) with smooth and nubby euplantulae (2012), doi:10.1016/j.zool.2011.11.002

Notes. OVERLAP: closest existing brick is blk_Ground-beetle tarsal spine array (bricks.json:2168) - spines for rough substrates, but no roughness-band data; also related to pad_bristle family (blk_tapered_rooted_hair_bristle_array) and to pad_plain's blk_lateral_confinement_ring_for_soft_pad. NEW EVIDENCE this card adds: the nine-type taxonomy of pad-face microstructure with three aspect-ratio grades, the ecomorph (not phylogeny) mapping, and quantitative roughness bands (worst 0.3-1.0 um, claws engage >12 um, standard plates 12/35/425 um) from 10.1242/jeb.209833 and the full text of 10.3389/fevo.2018.00069 - a design rule no current brick carries. The 2012 Zoology paper (Bußhardt, Wolf & Gorb) is titled for exactly this smooth-vs-nubby comparison and I include it because its bibliographic record was in the seed hits, but its abstract field came back EMPTY and I could not read the full text (4-text budget used on 02/06/07.txt), so I cite it only for the existence of the smooth/nubby performance split and used no number from it. FDM: nothing printed; the microstructures are 2 um scale, so the printed brick is a roughness-matching texture at FDM scale, matched to real cleaning counters and cloth, not a copy of the insect feature size. print_scale_mm = wipe-face plate proposal.
