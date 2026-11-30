---
id: blk_ligamentum_elasticum_spinal_span
name: Ligamentum elasticum spinal span
organism: Struthio camelus (ostrich) and Phorusrhacidae (Andalgalornis steulleti)
structure: An elastic ligament running along the dorsal midline of the cervical column,
  attached between successive neural spines and laminae, inferred as the ligamentum
  elasticum interespinale and interlaminare, so one span crosses many joints instead
  of one. In Andalgalornis the spines it anchors to are bifurcated from C7 to C12,
  with a broad interval between the prongs and a deep caudal fossa for insertion.
function: It carries the long neck and, in the terror bird, a proportionally very
  large head with little continuous muscle activity, springs the neck back up after
  it has been bent to its maximum ventral angle during a strike, and helps set the
  neutral posture. In the ostrich it is still restraining the column after every long
  and single-segment muscle has been taken off.
mechanism: Because a single elastic span crosses several joints, flexing any one of
  them stretches the same band, so passive resistance scales with the total bend of
  the chain rather than with the local joint angle, and the further the neck curls
  the harder it is pulled back toward neutral. Cobley and colleagues removed this
  ligament last in a six-stage cumulative series, after all tissue, then long dorsal,
  long ventral and lateral muscles, then the single-segment muscles, which is why
  measured flexibility kept rising at each stage and why osteology alone misjudges
  the restraint. The bifid spines widen and deepen the attachment, spreading the band's
  pull over a broad dorsal area instead of a single point and leaving a midline groove
  between the prongs.
bio_scale_mm:
- 250.0
- 700.0
print_scale_mm:
- 60.0
- 150.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- tendon
parameters:
- name: vertebral levels crossed by one elastic span
  min: 6
  max: 13
  unit: levels
  note: Andalgalornis bifid interspinal region C7-C12; measured ostrich column C3-C15
    (Tambussi 2012; Cobley 2013)
- name: dorsal excursion per joint with the span in place
  min: 12
  max: 25.6
  unit: deg
  note: ostrich with all tissues intact (Cobley 2013)
- name: chain-wide dorsal arc of the spanned region, derived
  min: 156
  max: 333
  unit: deg
  note: my arithmetic, 13 joints times the 12-25.6 deg per-joint dorsal excursions
    of Cobley 2013; not a source value
- name: ROM gain when the span is released
  min: null
  max: null
  unit: deg
  note: measured as the last tissue-removal stage in Cobley 2013; the fetched 20k
    characters give the pre-removal angles but not that delta
- name: rank of the span among flexion restraints
  min: 5
  max: 5
  unit: prior tissue groups
  note: five other tissue groups were removed before the ligamentum elasticum (Cobley
    2013)
- name: bifid spine prong spacing at the anchor
  min: null
  max: null
  unit: mm
  note: C7-C12 spines are bifurcated with a broad interval and a deep posterior fossa
    (Tambussi 2012); no dimension given
- name: anchor fossa depth as fraction of spine height
  min: null
  max: null
  unit: ratio
  note: fossae are described as very deep and elliptical, largest in C3 and again
    through the C7-C12 band; qualitative only in the fetched text
references:
- doi: 10.1371/journal.pone.0072187
  arxiv: null
  title: 'Inter-Vertebral Flexibility of the Ostrich Neck: Implications for Estimating
    Sauropod Neck Flexibility'
  year: 2013
  resolved: true
- doi: 10.1371/journal.pone.0037701
  arxiv: null
  title: Flexibility along the Neck of the Neogene Terror Bird Andalgalornis steulleti
    (Aves Phorusrhacidae)
  year: 2012
  resolved: true
tags:
- conform
- stiffen
- reach
- lock
confidence: 0.75
status: verified
restricted: false
notes: 'Primary purpose: give the registry brick return_strip, family antagonist,
  biology extensor ligaments, which currently has no source card, a real vertebrate
  reference with counts and angles, and give route, also source-less, the bifid-spine
  twin anchor plus midline groove as a segment detail. A printed version is a TPU
  strip or cord stapled over 4 to 8 segment spines spanning 60 to 150 mm: it returns
  the chain to neutral after a wipe stroke, biases the wrist against droop under cloth
  contact, and its resistance grows with total curl. OVERLAP: shares a through-span
  cord with the promoted beaded-string card (jamming_string) but the cord here is
  elastic and never jams; it is a source card for return_strip rather than a duplicate
  of it. Both sources are anatomy and palaeontology and neither printed anything,
  so the evidence lists are empty; the mechanical print argument is that a 2 to 4
  mm thick TPU strip running over printed PETG prongs is trivially printable and tunable
  by span length alone. bio_scale_mm is an estimate for the spanned cervical column
  of a 1.4 m tall animal, since no absolute lengths are reported in the fetched texts.'
provenance:
  query: vertebrate neck vertebrae flexibility range
  seed: s155
  source: openalex
  worker: s155
  batch: 1
---

# Ligamentum elasticum spinal span

Organism: Struthio camelus (ostrich) and Phorusrhacidae (Andalgalornis steulleti).

Structure. An elastic ligament running along the dorsal midline of the cervical column, attached between successive neural spines and laminae, inferred as the ligamentum elasticum interespinale and interlaminare, so one span crosses many joints instead of one. In Andalgalornis the spines it anchors to are bifurcated from C7 to C12, with a broad interval between the prongs and a deep caudal fossa for insertion.

Function. It carries the long neck and, in the terror bird, a proportionally very large head with little continuous muscle activity, springs the neck back up after it has been bent to its maximum ventral angle during a strike, and helps set the neutral posture. In the ostrich it is still restraining the column after every long and single-segment muscle has been taken off.

Mechanism. Because a single elastic span crosses several joints, flexing any one of them stretches the same band, so passive resistance scales with the total bend of the chain rather than with the local joint angle, and the further the neck curls the harder it is pulled back toward neutral. Cobley and colleagues removed this ligament last in a six-stage cumulative series, after all tissue, then long dorsal, long ventral and lateral muscles, then the single-segment muscles, which is why measured flexibility kept rising at each stage and why osteology alone misjudges the restraint. The bifid spines widen and deepen the attachment, spreading the band's pull over a broad dorsal area instead of a single point and leaving a midline groove between the prongs.

Scale: organism 250 to 700 mm; proposed brick 60 to 150 mm.

References:
- Inter-Vertebral Flexibility of the Ostrich Neck: Implications for Estimating Sauropod Neck Flexibility (2013), doi:10.1371/journal.pone.0072187
- Flexibility along the Neck of the Neogene Terror Bird Andalgalornis steulleti (Aves Phorusrhacidae) (2012), doi:10.1371/journal.pone.0037701

Notes. Primary purpose: give the registry brick return_strip, family antagonist, biology extensor ligaments, which currently has no source card, a real vertebrate reference with counts and angles, and give route, also source-less, the bifid-spine twin anchor plus midline groove as a segment detail. A printed version is a TPU strip or cord stapled over 4 to 8 segment spines spanning 60 to 150 mm: it returns the chain to neutral after a wipe stroke, biases the wrist against droop under cloth contact, and its resistance grows with total curl. OVERLAP: shares a through-span cord with the promoted beaded-string card (jamming_string) but the cord here is elastic and never jams; it is a source card for return_strip rather than a duplicate of it. Both sources are anatomy and palaeontology and neither printed anything, so the evidence lists are empty; the mechanical print argument is that a 2 to 4 mm thick TPU strip running over printed PETG prongs is trivially printable and tunable by span length alone. bio_scale_mm is an estimate for the spanned cervical column of a 1.4 m tall animal, since no absolute lengths are reported in the fetched texts.
