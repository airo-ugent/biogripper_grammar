---
id: blk_regional_neck_flexibility_gradient
name: Regional neck flexibility gradient
organism: 'Aves (birds): Struthio camelus and Andalgalornis steulleti'
structure: A cervical column divided into three bending regions with different capabilities,
  separated by single transitional vertebrae whose articular faces change abruptly,
  whose caudal lacuna between the zygapophyses opens up and whose neural spine shifts
  position, at C5 and C9 in Andalgalornis. The middle region accounts for no more
  than 35 percent of the neck.
function: It concentrates bending where the animal wants it, keeps the base of the
  neck stiff to carry the head and to take the stresses of a downstroke, and gives
  the front of the neck its own ventral bias. The result is an S-shaped neck whose
  bend is programmed segment by segment rather than uniform.
mechanism: 'Boas'' pattern, applied by Tambussi and colleagues: region 1 flexes ventrally,
  region 2 flexes dorsally, region 3 is limited in both, and the boundaries are those
  single transitional vertebrae. The measurements back it, with ostrich dorsal excursion
  12 to 19 deg at C3-C6, 19.6 to 25.6 deg at C7-C11 and 13 to 15 deg with no ventral
  flexion at all at C12-C15 (Cobley 2013), and per-joint ventral and dorsal angle
  pairs in Andalgalornis running 30 and 20, 18 and 27, 11 and 40, 9 and 43, 4 and
  45, 0 and 36, 10 and 30, 5 and 27, 0 and 10 from V4-V5 down to V12-V13, so the asymmetry
  flips sign along the chain and total ROM collapses at the base. The stiff base is
  reinforced rather than hinged, high neural spines in region 3 marking where downstroke
  stress concentrates, and Cetacea reach the same endpoint by fusing small cervicals
  outright, trading head mobility for stability (Mallo 2021).'
bio_scale_mm:
- 100.0
- 600.0
print_scale_mm:
- 50.0
- 150.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- tendon
parameters:
- name: per-joint dorsal stop along the chain
  min: 10
  max: 45
  unit: deg
  note: 'Andalgalornis goniometer table: 45 deg at V8-V9 mid-column down to 10 deg
    at V12-V13 at the base (Tambussi 2012)'
- name: per-joint ventral stop along the chain
  min: 0
  max: 30
  unit: deg
  note: 'same table: 30 deg at V4-V5, exactly 0 deg at V9-V10 and V12-V13 (Tambussi
    2012)'
- name: middle-region dorsal ROM, tissues intact
  min: 19.6
  max: 25.6
  unit: deg
  note: ostrich C7-C11 (Cobley 2013)
- name: base-region dorsal ROM, tissues intact
  min: 13
  max: 15
  unit: deg
  note: ostrich C12-C15, where ventral flexion is zero (Cobley 2013)
- name: number of bending regions
  min: 3
  max: 3
  unit: count
  note: R1 ventral-biased, R2 dorsal-biased, R3 limited (Boas in Tambussi 2012; matching
    tripartite pattern in Cobley 2013)
- name: fraction of joints that may be highly mobile
  min: 0.3
  max: 0.35
  unit: fraction
  note: R2 vertebrae do not exceed 35 percent of all neck vertebrae (Tambussi 2012,
    Table 3)
- name: cervical count of the chain
  min: 1
  max: 25
  unit: count
  note: amphibians and snakes 1-3, most mammals 7, sloths 8-10 units before the first
    sternal rib, birds 9-25 with swans at 23-25 (Mallo 2021; Bohmer 2018)
references:
- doi: 10.1371/journal.pone.0037701
  arxiv: null
  title: Flexibility along the Neck of the Neogene Terror Bird Andalgalornis steulleti
    (Aves Phorusrhacidae)
  year: 2012
  resolved: true
- doi: 10.1371/journal.pone.0072187
  arxiv: null
  title: 'Inter-Vertebral Flexibility of the Ostrich Neck: Implications for Estimating
    Sauropod Neck Flexibility'
  year: 2013
  resolved: true
- doi: 10.3390/d13070289
  arxiv: null
  title: 'Of Necks, Trunks and Tails: Axial Skeletal Diversity among Vertebrates'
  year: 2021
  resolved: true
- doi: 10.1186/s12862-018-1202-5
  arxiv: null
  title: Homeotic transformations reflect departure from the mammalian rule of seven
    cervical vertebrae in sloths
  year: 2018
  resolved: true
tags:
- conform
- reach
- stiffen
- lock
confidence: 0.68
status: verified
restricted: false
notes: 'The brick is a chain template whose per-joint stops vary along its length,
  so one servo or one tendon at the base produces a programmed bend that conforms
  at mid-chain and stays rigid where the pad or the Dynamixel housing mounts, which
  is the wrist requirement in the brief; a servo is listed in notes rather than in
  actuation because none of these sources describes a driven version. This is the
  strongest numerical card of the seed because Tambussi''s angle table gives nine
  paired stops. OVERLAP: taper (blk_log_spiral, brittle-star and seahorse tapers)
  grades a chain by segment SIZE, this grades it by joint STOP angles at constant
  segment size, so it is a variant of the same design knob and a candidate merge with
  taper. The cetacean fusion sentence is folded in here as the extreme end of the
  gradient, printing selected joints solid, and is not promoted to its own card because
  it would duplicate the existing lock bricks intervertebral and jamming_string. Mallo
  2021 and Bohmer 2018 are cited only for vertebral counts and the fusion-for-stability
  statement read in the review text. Tambussi''s and Cobley''s angles are osteological
  or goniometer readings that exclude soft tissue, so printed stops need the clearance
  discussed in the saddle-joint card. No printing evidence in any source here; sizes
  are per-chain estimates derived from a 1.4 m tall animal with 13 neck vertebrae
  and a 1 cm figure scale bar, because no absolute lengths are reported.'
provenance:
  query: vertebrate neck vertebrae flexibility range
  seed: s155
  source: openalex
  worker: s155
  batch: 1
---

# Regional neck flexibility gradient

Organism: Aves (birds): Struthio camelus and Andalgalornis steulleti.

Structure. A cervical column divided into three bending regions with different capabilities, separated by single transitional vertebrae whose articular faces change abruptly, whose caudal lacuna between the zygapophyses opens up and whose neural spine shifts position, at C5 and C9 in Andalgalornis. The middle region accounts for no more than 35 percent of the neck.

Function. It concentrates bending where the animal wants it, keeps the base of the neck stiff to carry the head and to take the stresses of a downstroke, and gives the front of the neck its own ventral bias. The result is an S-shaped neck whose bend is programmed segment by segment rather than uniform.

Mechanism. Boas' pattern, applied by Tambussi and colleagues: region 1 flexes ventrally, region 2 flexes dorsally, region 3 is limited in both, and the boundaries are those single transitional vertebrae. The measurements back it, with ostrich dorsal excursion 12 to 19 deg at C3-C6, 19.6 to 25.6 deg at C7-C11 and 13 to 15 deg with no ventral flexion at all at C12-C15 (Cobley 2013), and per-joint ventral and dorsal angle pairs in Andalgalornis running 30 and 20, 18 and 27, 11 and 40, 9 and 43, 4 and 45, 0 and 36, 10 and 30, 5 and 27, 0 and 10 from V4-V5 down to V12-V13, so the asymmetry flips sign along the chain and total ROM collapses at the base. The stiff base is reinforced rather than hinged, high neural spines in region 3 marking where downstroke stress concentrates, and Cetacea reach the same endpoint by fusing small cervicals outright, trading head mobility for stability (Mallo 2021).

Scale: organism 100 to 600 mm; proposed brick 50 to 150 mm.

References:
- Flexibility along the Neck of the Neogene Terror Bird Andalgalornis steulleti (Aves Phorusrhacidae) (2012), doi:10.1371/journal.pone.0037701
- Inter-Vertebral Flexibility of the Ostrich Neck: Implications for Estimating Sauropod Neck Flexibility (2013), doi:10.1371/journal.pone.0072187
- Of Necks, Trunks and Tails: Axial Skeletal Diversity among Vertebrates (2021), doi:10.3390/d13070289
- Homeotic transformations reflect departure from the mammalian rule of seven cervical vertebrae in sloths (2018), doi:10.1186/s12862-018-1202-5

Notes. The brick is a chain template whose per-joint stops vary along its length, so one servo or one tendon at the base produces a programmed bend that conforms at mid-chain and stays rigid where the pad or the Dynamixel housing mounts, which is the wrist requirement in the brief; a servo is listed in notes rather than in actuation because none of these sources describes a driven version. This is the strongest numerical card of the seed because Tambussi's angle table gives nine paired stops. OVERLAP: taper (blk_log_spiral, brittle-star and seahorse tapers) grades a chain by segment SIZE, this grades it by joint STOP angles at constant segment size, so it is a variant of the same design knob and a candidate merge with taper. The cetacean fusion sentence is folded in here as the extreme end of the gradient, printing selected joints solid, and is not promoted to its own card because it would duplicate the existing lock bricks intervertebral and jamming_string. Mallo 2021 and Bohmer 2018 are cited only for vertebral counts and the fusion-for-stability statement read in the review text. Tambussi's and Cobley's angles are osteological or goniometer readings that exclude soft tissue, so printed stops need the clearance discussed in the saddle-joint card. No printing evidence in any source here; sizes are per-chain estimates derived from a 1.4 m tall animal with 13 neck vertebrae and a 1 cm figure scale bar, because no absolute lengths are reported.
