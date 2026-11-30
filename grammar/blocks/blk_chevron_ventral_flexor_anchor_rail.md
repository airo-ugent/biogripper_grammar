---
id: blk_chevron_ventral_flexor_anchor_rail
name: Chevron ventral flexor anchor rail
organism: Prehensile-tailed platyrrhines (Ateles, Alouatta, Cebus), contrasted with
  non-prehensile forms
structure: Beneath the caudal centra lie chevron bones and hemal arches, which German
  reports as larger and significantly different in the prehensile-tailed forms, and
  these carry flexor caudae brevis, the muscle she describes as keeping monkeys and
  tail together. She also records them as the hardest features to compare, because
  hemal arches are often lost from specimens and the muscle attachments are indistinct.
function: When the tail hangs or grips, the ventral flexors must pull the tail body
  onto the branch, and the chevrons give that muscle a ventral lever offset from the
  joint axis instead of a line running straight along it.
mechanism: Anchoring a shared flexor below the axis of each joint converts one cable's
  tension into a closing moment over several joints, so the chain tightens onto the
  object rather than merely shortening, and the same struts resist the loaded ventral
  side bowing open. German places the extra restraint against unintentional abduction
  or rotation while hanging in the robust processes the more massive muscles pull
  on, which is the same offsetting trick on the lateral side. For a brick this is
  a ventral rail with one anchor per joint, spaced so a single tendon closes every
  distal link at once.
bio_scale_mm:
- 4.0
- 40.0
print_scale_mm:
- 25.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- passive
parameters:
- name: chevron_height_below_axis_mm
  min: 1.5
  max: 8
  unit: mm
  note: proposed; the offset that turns cable tension into closing moment. German
    gives only a significance statement, no dimension, and says the arches are difficult
    to measure
- name: chevron_pitch_to_link_length
  min: 0.6
  max: 1.0
  unit: ratio
  note: proposed; whether one strut per link or one between links
- name: shared_tendon_joints
  min: 2
  max: 6
  unit: count
  note: proposed; joints a single ventral flexor line closes at once
- name: link_length_mm
  min: 10
  max: 45
  unit: mm
  note: proposed
- name: ventral_anchor_bore_diameter_mm
  min: 1.6
  max: 4.0
  unit: mm
  note: proposed for 1 to 3 mm cord
- name: wall_loops
  min: 2
  max: 5
  unit: count
  note: proposed slicer route for strengthening the rail without changing its shape
references:
- doi: 10.1002/ajpa.1330580414
  arxiv: null
  title: The Functional Morphology of Caudal Vertebrae in New World Monkeys
  year: 1982
  resolved: true
tags:
- grasp
- wrap
- lock
confidence: 0.5
status: merged
restricted: false
notes: 'Weakest of the set on evidence: German mentions chevrons and hemal arches
  in one Discussion sentence, calls them significantly different in prehensile forms
  without a measurement, and states that they are hard to assess across animals, so
  every value here is proposed. The mechanism is a plain mechanical argument, which
  is why the card survives promotion criterion 1 without a print. OVERLAP: blk_spider_monkey_prehensile_tail_chain
  already carries the library''s only FDM precedent for printed tendon-guiding processes
  on a segment chain (Tough PLA, Doerfler 2023), which I read about in a batch-01
  note but did not read here, so it is not in my evidence lists; also overlaps blk_offset_tendon_nodes_on_a_vertebra,
  blk_beaded_string / the jamming_string brick, and the `route` brick. Do not confuse
  with the syngnathid hemal-spine cards blk_parallel_myoseptal_bands_as_tendon and
  blk_tilted_vertebral_borders_precurve_the - same anatomical word, different taxon
  and different structure. bio_scale_mm [4, 40] is my estimate for one vertebra with
  its chevron; print_scale_mm [25, 120] = a 3 to 6 link finger with a continuous ventral
  rail.'
provenance:
  query: The functional morphology of caudal vertebrae in New World monkeys
  seed: h01
  source: human
  worker: h01
  batch: 2
---

# Chevron ventral flexor anchor rail

Organism: Prehensile-tailed platyrrhines (Ateles, Alouatta, Cebus), contrasted with non-prehensile forms.

Structure. Beneath the caudal centra lie chevron bones and hemal arches, which German reports as larger and significantly different in the prehensile-tailed forms, and these carry flexor caudae brevis, the muscle she describes as keeping monkeys and tail together. She also records them as the hardest features to compare, because hemal arches are often lost from specimens and the muscle attachments are indistinct.

Function. When the tail hangs or grips, the ventral flexors must pull the tail body onto the branch, and the chevrons give that muscle a ventral lever offset from the joint axis instead of a line running straight along it.

Mechanism. Anchoring a shared flexor below the axis of each joint converts one cable's tension into a closing moment over several joints, so the chain tightens onto the object rather than merely shortening, and the same struts resist the loaded ventral side bowing open. German places the extra restraint against unintentional abduction or rotation while hanging in the robust processes the more massive muscles pull on, which is the same offsetting trick on the lateral side. For a brick this is a ventral rail with one anchor per joint, spaced so a single tendon closes every distal link at once.

Scale: organism 4 to 40 mm; proposed brick 25 to 120 mm.

References:
- The Functional Morphology of Caudal Vertebrae in New World Monkeys (1982), doi:10.1002/ajpa.1330580414

Notes. Weakest of the set on evidence: German mentions chevrons and hemal arches in one Discussion sentence, calls them significantly different in prehensile forms without a measurement, and states that they are hard to assess across animals, so every value here is proposed. The mechanism is a plain mechanical argument, which is why the card survives promotion criterion 1 without a print. OVERLAP: blk_spider_monkey_prehensile_tail_chain already carries the library's only FDM precedent for printed tendon-guiding processes on a segment chain (Tough PLA, Doerfler 2023), which I read about in a batch-01 note but did not read here, so it is not in my evidence lists; also overlaps blk_offset_tendon_nodes_on_a_vertebra, blk_beaded_string / the jamming_string brick, and the `route` brick. Do not confuse with the syngnathid hemal-spine cards blk_parallel_myoseptal_bands_as_tendon and blk_tilted_vertebral_borders_precurve_the - same anatomical word, different taxon and different structure. bio_scale_mm [4, 40] is my estimate for one vertebra with its chevron; print_scale_mm [25, 120] = a 3 to 6 link finger with a continuous ventral rail.
