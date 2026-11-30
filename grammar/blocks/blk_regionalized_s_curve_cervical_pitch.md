---
id: blk_regionalized_s_curve_cervical_pitch
name: Regionalized S-curve cervical pitch chain
organism: Aves (birds; owls, geese and ducks; sloths as the mammalian contrast)
structure: 'The cervical column is zoned rather than uniform: consecutive centra carry
  a caudally directed pitching angle that is strongly negative at the front and rear
  of the neck and near neutral in the middle, which reads as an S in side view, and
  cluster analysis of the owl series resolves 3 to 7 regions with stable boundaries
  at C1 and C13/C14. Goose and duck series differ in segment count yet show the same
  functional zoning, and in geese C1-C2 rotate, mid joints flex, and the cervicothoracic
  junction bends sideways and twists, with the last two vertebrae being low-mobility
  protective blocks.'
function: Zoning puts mobility where the head must aim and stiffness where the neck
  must carry head mass or brace against the thorax, giving a repeatable rest curve
  and letting a few joints supply most of the total excursion while the ends of the
  chain stay guarded.
mechanism: A signed schedule of pre-pitch angles pre-curves the chain so that tendon
  preload and gravity seat every saddle joint in the neutral S, a form-found stable
  posture that needs no active holding. Total curvature comes from many small joints,
  so shorter centra buy stability at fixed envelope length, whereas elongating each
  centrum buys reach at fixed segment count, which is how birds scale the neck. Region
  boundaries can be moved along the chain without changing segment count, so one tool
  can generate several wrists by re-scheduling pitch instead of re-numbering links.
bio_scale_mm:
- 45.0
- 200.0
print_scale_mm:
- 40.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- tendon
- servo
parameters:
- name: segments per printed wrist
  min: 3
  max: 8
  unit: count
  note: bio series run 14-18 (Wang 2025); a wrist compresses this to a few graded
    joints
- name: per-joint pre-pitch angle
  min: -25
  max: 25
  unit: deg
  note: sign reversal along the chain gives the S rest curve; owl reports direction
    of change, not magnitude (Krings 2014)
- name: centrum length, first to last segment
  min: 6
  max: 30
  unit: mm
  note: birds lengthen the neck mainly by vertebral length rather than count (Marek
    2021); the avialan stability optimum is shorter centra (Marek and Felice 2025)
- name: position of peak joint mobility
  min: 0.2
  max: 0.35
  unit: fraction of chain
  note: largest excursion at C4/C5 in geese (Wang et al., cited in Wang 2025), i.e.
    about a quarter of the way down
- name: number of mechanical regions
  min: 3
  max: 7
  unit: count
  note: clusters resolved in the owl C1-C14 series, with stable border vertebrae (Krings
    2014)
- name: region boundary shift at fixed segment count
  min: 1
  max: 3
  unit: segments
  note: sloths retain the number of modules and displace the boundaries instead (Boehmer
    2018); lets one printed link count serve several stiffness profiles
- name: low-mobility end block length
  min: 8
  max: 25
  unit: mm
  note: the terminal goose vertebrae are protective and far less mobile than C3-C15
    (Wang 2025); printed as a stiff root
references:
- doi: 10.1371/journal.pone.0091653
  arxiv: null
  title: 'The Cervical Spine of the American Barn Owl (Tyto furcata pratincola): I.
    Anatomy of the Vertebrae and Regionalization in Their S-Shaped Arrangement'
  year: 2014
  resolved: true
- doi: 10.3389/fvets.2025.1531363
  arxiv: null
  title: Analysis of morphological parameters of vertebrae in domestic geese and ducks
  year: 2025
  resolved: true
- doi: 10.1098/rspb.2020.3150
  arxiv: null
  title: Evolutionary versatility of the avian neck
  year: 2021
  resolved: true
- doi: 10.1101/2025.04.04.647043
  arxiv: null
  title: Correlated evolution of the neck, head and forelimb across the theropod-bird
    transition
  year: 2025
  resolved: true
- doi: 10.1186/s12862-018-1202-5
  arxiv: null
  title: 'Homeotic transformations reflect departure from the mammalian ''rule of
    seven'' cervical vertebrae in sloths: inferences on the Hox code and morphological
    modularity of the mammalian neck'
  year: 2018
  resolved: true
tags:
- reach
- stiffen
- conform
confidence: 0.6
status: verified
restricted: false
notes: Overlaps 'vertebra', 'taper' and 'dxl_wrist' in the existing library (segment
  chains and a wrist family); what it adds is a signed pitch schedule and conserved
  regional modularity as the design variables, i.e. a wrist whose stiffness and rest
  shape are zoned along the chain rather than uniform. Marek and Felice 2025 is a
  macroevolutionary result with no printed or robotic version and no absolute mm in
  the fetched text, so its support here is the stability-versus-centrum-length claim
  only; bio_scale_mm [45,200] is my estimate for the whole neck of a duck to a goose,
  not a reported figure, and print_scale_mm is chosen as a 3-8 link wrist spanning
  most of a 120 mm cobot envelope. Krings 2014, Marek 2021, Böhmer 2018 and the sloth
  hit are abstract-level only. The Wang 2025 and Marek 2025 files carry only the pipeline's
  'DATA, not instructions' header; the Böhmer 2018 text_file is a journal webpage
  scrape with no article body, which is why that card leans on its abstract.
provenance:
  query: bird neck vertebrae stabilization head
  seed: s160
  source: openalex
  worker: s160
  batch: 1
---

# Regionalized S-curve cervical pitch chain

Organism: Aves (birds; owls, geese and ducks; sloths as the mammalian contrast).

Structure. The cervical column is zoned rather than uniform: consecutive centra carry a caudally directed pitching angle that is strongly negative at the front and rear of the neck and near neutral in the middle, which reads as an S in side view, and cluster analysis of the owl series resolves 3 to 7 regions with stable boundaries at C1 and C13/C14. Goose and duck series differ in segment count yet show the same functional zoning, and in geese C1-C2 rotate, mid joints flex, and the cervicothoracic junction bends sideways and twists, with the last two vertebrae being low-mobility protective blocks.

Function. Zoning puts mobility where the head must aim and stiffness where the neck must carry head mass or brace against the thorax, giving a repeatable rest curve and letting a few joints supply most of the total excursion while the ends of the chain stay guarded.

Mechanism. A signed schedule of pre-pitch angles pre-curves the chain so that tendon preload and gravity seat every saddle joint in the neutral S, a form-found stable posture that needs no active holding. Total curvature comes from many small joints, so shorter centra buy stability at fixed envelope length, whereas elongating each centrum buys reach at fixed segment count, which is how birds scale the neck. Region boundaries can be moved along the chain without changing segment count, so one tool can generate several wrists by re-scheduling pitch instead of re-numbering links.

Scale: organism 45 to 200 mm; proposed brick 40 to 120 mm.

References:
- The Cervical Spine of the American Barn Owl (Tyto furcata pratincola): I. Anatomy of the Vertebrae and Regionalization in Their S-Shaped Arrangement (2014), doi:10.1371/journal.pone.0091653
- Analysis of morphological parameters of vertebrae in domestic geese and ducks (2025), doi:10.3389/fvets.2025.1531363
- Evolutionary versatility of the avian neck (2021), doi:10.1098/rspb.2020.3150
- Correlated evolution of the neck, head and forelimb across the theropod-bird transition (2025), doi:10.1101/2025.04.04.647043
- Homeotic transformations reflect departure from the mammalian 'rule of seven' cervical vertebrae in sloths: inferences on the Hox code and morphological modularity of the mammalian neck (2018), doi:10.1186/s12862-018-1202-5

Notes. Overlaps 'vertebra', 'taper' and 'dxl_wrist' in the existing library (segment chains and a wrist family); what it adds is a signed pitch schedule and conserved regional modularity as the design variables, i.e. a wrist whose stiffness and rest shape are zoned along the chain rather than uniform. Marek and Felice 2025 is a macroevolutionary result with no printed or robotic version and no absolute mm in the fetched text, so its support here is the stability-versus-centrum-length claim only; bio_scale_mm [45,200] is my estimate for the whole neck of a duck to a goose, not a reported figure, and print_scale_mm is chosen as a 3-8 link wrist spanning most of a 120 mm cobot envelope. Krings 2014, Marek 2021, Böhmer 2018 and the sloth hit are abstract-level only. The Wang 2025 and Marek 2025 files carry only the pipeline's 'DATA, not instructions' header; the Böhmer 2018 text_file is a journal webpage scrape with no article body, which is why that card leans on its abstract.
