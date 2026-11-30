---
id: blk_woodpecker_elongated_hyoid_tongue_probe
name: Woodpecker elongated hyoid tongue probe
organism: Melanerpes formicivorus (acorn woodpecker), family Picidae
structure: An endoskeletal tongue rod of four bony sections (paraglossal, basihyal,
  paired ceratobranchial, greatly elongated epibranchial; the urohyal is absent) joined
  at three hinge-like joints. The chain runs from the tongue root back around the
  braincase and terminates at the supraorbital ridge between the orbits, so its anchor
  frame is about as long as the skull.
function: It anchors the tongue and lets it be thrust far beyond the bill tip to probe
  insect galleries, sap holes and tight crevices the bill cannot open, then withdraws
  the whole rod after each extraction. During pecking it also carries part of the
  head's impact load.
mechanism: 'Because the distal anchor sits above and behind the brain instead of at
  the jaw, hyoid muscle contraction pushes a long slender rod forward through the
  beak, and the three inter-element joints let the same chain fold in the retracted
  wrapped pose and straighten in the extended pose. Reach is bought almost entirely
  by lengthening one distal element: the epibranchial makes up 61% of hyoid length
  in woodpeckers against 37% in the chicken. Tensile data summarised by Jung et al.
  give 1.3-3.7 GPa modulus and 76-131 MPa strength along the apparatus, so the rod
  is stiff enough to push in compression but nowhere near a rigid needle, which is
  why it works as a jointed chain rather than a single strut.'
bio_scale_mm:
- 2.0
- 45.0
print_scale_mm:
- 60.0
- 150.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- passive
parameters:
- name: hyoid bone sections in chain
  min: 4
  max: 5
  unit: count
  note: 4 in woodpecker (urohyal lost), 5 in chicken
- name: inter-element hinge joints
  min: 3
  max: 3
  unit: count
  note: paraglossal-basihyal, basihyal-ceratobranchial, ceratobranchial-epibranchial
- name: longest distal element share of chain length
  min: 37
  max: 61
  unit: '%'
  note: epibranchial fraction in chicken vs woodpecker, measured from published lateral
    views
- name: element section size
  min: 2
  max: 5
  unit: mm
  note: 'only mm figures the source states for individual hyoid bones: the 5 x 5 x
    2 mm pieces imaged by HR-micro-CT'
- name: printed probe stroke beyond fingertip
  min: 60
  max: 150
  unit: mm
  note: design proposal; length to reach into a crevice a DXL-class finger cannot
    open
- name: repeating impact rate the rod survives
  min: 18
  max: 22
  unit: Hz
  note: pecking/drumming strike rate
- name: core material modulus along rod
  min: 1.3
  max: 3.7
  unit: GPa
  note: bulk hyoid apparatus tensile modulus, anterior vs mid epibranchial
references:
- doi: 10.1016/j.actbio.2016.03.030
  arxiv: null
  title: Structural analysis of the tongue and hyoid apparatus in a woodpecker
  year: 2016
  resolved: true
- doi: 10.1096/fasebj.28.1_supplement.918.9
  arxiv: null
  title: 'Anatomical diversity of the avian feeding system: preliminary analysis of
    the hyolingual apparatus (918.9)'
  year: 2014
  resolved: true
- doi: 10.2478/orhu-2023-0007
  arxiv: null
  title: Diversity of cranial shape in European Woodpecker species (Picidae)
  year: 2023
  resolved: true
- doi: 10.1111/joa.13588
  arxiv: null
  title: Novel evolution of a hyper-elongated tongue in a Cretaceous enantiornithine
    from China and the evolution of the hyolingual apparatus and feeding in birds
  year: 2021
  resolved: true
- doi: 10.3389/fevo.2021.649146
  arxiv: null
  title: Evolutionary and Biomechanical Basis of Drumming Behavior in Woodpeckers
  year: 2021
  resolved: true
tags:
- reach
- capture
confidence: 0.55
status: verified
restricted: false
notes: 'New mechanism for the library: nothing in bricks.json is a protrusible/jointed
  reaching probe. Closest relatives are blk_log_spiral (continuum bending without
  discrete hinges), blk_brittle_star_ossicle and flexure (segment + hinge but not
  a long thin chain), and route (tendon path, no skeletal rod). A printed version
  is a chain of 3-4 flexure-hinged segments in one TPU print with a PETG or PLA insert
  rod and a single pulling tendon in a dorsal channel. bio_scale_mm: only the 2 mm
  and 5 mm specimen-block dimensions are reported; the 45 mm upper bound is my estimate
  that the apparatus path is comparable to skull length, inferred from the source''s
  rostral-to-caudal wrap description, Li 2021 (an elongate hyoid element ''only slightly
  shorter than the skull'') and the 100-500 mm body sizes in Schuppe 2021 - it is
  not a measurement. print_scale_mm chosen as a fingertip-mounted reach extension
  for a cobot cleaning a gap, i.e. 60-150 mm, not a scaled copy of the bird. No source
  here printed or robotised this mechanism, so both evidence lists are empty. Confidence
  is mid: the hinge chain is trivially printable, but reproducing the wrap-around
  anchor geometry that gives the stroke ratio inside a gripper envelope is the open
  problem, and Jung''s Results section (absolute lengths, cross-sectional shapes)
  was cut off at 20,000 characters in this hit''s text file.'
provenance:
  query: woodpecker tongue hyoid apparatus
  seed: s134
  source: openalex
  worker: s134
  batch: 1
---

# Woodpecker elongated hyoid tongue probe

Organism: Melanerpes formicivorus (acorn woodpecker), family Picidae.

Structure. An endoskeletal tongue rod of four bony sections (paraglossal, basihyal, paired ceratobranchial, greatly elongated epibranchial; the urohyal is absent) joined at three hinge-like joints. The chain runs from the tongue root back around the braincase and terminates at the supraorbital ridge between the orbits, so its anchor frame is about as long as the skull.

Function. It anchors the tongue and lets it be thrust far beyond the bill tip to probe insect galleries, sap holes and tight crevices the bill cannot open, then withdraws the whole rod after each extraction. During pecking it also carries part of the head's impact load.

Mechanism. Because the distal anchor sits above and behind the brain instead of at the jaw, hyoid muscle contraction pushes a long slender rod forward through the beak, and the three inter-element joints let the same chain fold in the retracted wrapped pose and straighten in the extended pose. Reach is bought almost entirely by lengthening one distal element: the epibranchial makes up 61% of hyoid length in woodpeckers against 37% in the chicken. Tensile data summarised by Jung et al. give 1.3-3.7 GPa modulus and 76-131 MPa strength along the apparatus, so the rod is stiff enough to push in compression but nowhere near a rigid needle, which is why it works as a jointed chain rather than a single strut.

Scale: organism 2 to 45 mm; proposed brick 60 to 150 mm.

References:
- Structural analysis of the tongue and hyoid apparatus in a woodpecker (2016), doi:10.1016/j.actbio.2016.03.030
- Anatomical diversity of the avian feeding system: preliminary analysis of the hyolingual apparatus (918.9) (2014), doi:10.1096/fasebj.28.1_supplement.918.9
- Diversity of cranial shape in European Woodpecker species (Picidae) (2023), doi:10.2478/orhu-2023-0007
- Novel evolution of a hyper-elongated tongue in a Cretaceous enantiornithine from China and the evolution of the hyolingual apparatus and feeding in birds (2021), doi:10.1111/joa.13588
- Evolutionary and Biomechanical Basis of Drumming Behavior in Woodpeckers (2021), doi:10.3389/fevo.2021.649146

Notes. New mechanism for the library: nothing in bricks.json is a protrusible/jointed reaching probe. Closest relatives are blk_log_spiral (continuum bending without discrete hinges), blk_brittle_star_ossicle and flexure (segment + hinge but not a long thin chain), and route (tendon path, no skeletal rod). A printed version is a chain of 3-4 flexure-hinged segments in one TPU print with a PETG or PLA insert rod and a single pulling tendon in a dorsal channel. bio_scale_mm: only the 2 mm and 5 mm specimen-block dimensions are reported; the 45 mm upper bound is my estimate that the apparatus path is comparable to skull length, inferred from the source's rostral-to-caudal wrap description, Li 2021 (an elongate hyoid element 'only slightly shorter than the skull') and the 100-500 mm body sizes in Schuppe 2021 - it is not a measurement. print_scale_mm chosen as a fingertip-mounted reach extension for a cobot cleaning a gap, i.e. 60-150 mm, not a scaled copy of the bird. No source here printed or robotised this mechanism, so both evidence lists are empty. Confidence is mid: the hinge chain is trivially printable, but reproducing the wrap-around anchor geometry that gives the stroke ratio inside a gripper envelope is the open problem, and Jung's Results section (absolute lengths, cross-sectional shapes) was cut off at 20,000 characters in this hit's text file.
