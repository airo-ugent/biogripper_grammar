---
id: blk_staggered_offset_bill_tip_elements
name: Staggered offset bill-tip elements
organism: Apteryx mantelli (North Island brown kiwi), single adult male specimen
structure: The two distal elements of the bill, the premaxilla of the upper mandible
  and the dentary of the lower, are separate narrow tubes each in its own keratin
  rhamphotheca, and they do not end level with one another. The study sections one
  kiwi tip at planes 3, 6 and 9 mm from the upper-bill tip while the matching coronal
  cut lies only 2 mm from the lower-bill tip, so that specimen's lower sheath projects
  roughly 7 mm beyond the upper.
function: The source attaches no function to the offset; what it establishes is that
  probing is done by two independent slender elements whose natural relative position
  had to be pinned with cling film, not by one solid point. A gripper reading of that
  geometry is a thin two-blade probe whose longer blade enters first and whose short
  blade can then be closed onto what the long blade found.
mechanism: Two thin beams of unequal reach slide past each other, so the assembly
  reaches deeper than either element alone while each keeps a small cross-section
  for the slot. Staggering the two sensor-bearing rims also keeps one rim out of the
  other's shadow, which is what a symmetric twin-finger probe entering a narrow gap
  cannot do.
bio_scale_mm:
- 2.0
- 9.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: tip offset between the two elements
  min: 2
  max: 7
  unit: mm
  note: 'source arithmetic: the same cut surface is 9 mm up the upper rhamphotheca
    and 2 mm up the lower in one specimen; the 7 mm figure is my subtraction, not
    a stated measurement'
- name: element spacing sampled
  min: 3
  max: 9
  unit: mm
  note: 'source: the coronal section planes from the upper-bill tip'
- name: printed blade width
  min: 2
  max: 5
  unit: mm
  note: proposed; two blades must fit side by side inside the target gap
- name: printed offset
  min: 5
  max: 20
  unit: mm
  note: proposed; scaled from the ~7 mm biological offset so the long blade clears
    a cloth thickness before the short one loads
- name: blade thickness ratio
  min: null
  max: null
  unit: ratio
  note: not reported; the supplied text does not measure the two elements against
    each other
references:
- doi: 10.1371/journal.pone.0080036
  arxiv: null
  title: 'The Anatomy of the bill Tip of Kiwi and Associated Somatosensory Regions
    of the Brain: Comparisons with Shorebirds'
  year: 2013
  resolved: true
tags:
- reach
- capture
- clean
confidence: 0.3
status: verified
restricted: false
notes: 'Weakest of the three and kept because the geometry is directly useful for
  thin-gap pinching, but flagged honestly: the offset is inferred by subtraction from
  two section positions in one specimen, the source never interprets it, and the pincer
  function in the function and mechanism fields is mine, not the paper''s. Overlaps
  the corner-and-gap family blk_crevice_wedging_tapered_probe_tip (bricks.json:1227)
  and is close to the self-adaptive finger-pair literature, but its real collision
  risk is seed c024 ''rhynchokinesis bill tip opening probing'' (brief-02.md:304),
  which is the active tip-opening mechanism this card deliberately does not claim;
  if c024 returns a card, merge there rather than here. Not represented among the
  promoted bricks in the index list at bricks.json:1-140 (no bill-tip or mandible-offset
  brick exists). No printed version, empty evidence lists, confidence 0.3.'
provenance:
  query: kiwi bill probing tip
  seed: c016
  source: crossref
  worker: c016
  batch: 2
---

# Staggered offset bill-tip elements

Organism: Apteryx mantelli (North Island brown kiwi), single adult male specimen.

Structure. The two distal elements of the bill, the premaxilla of the upper mandible and the dentary of the lower, are separate narrow tubes each in its own keratin rhamphotheca, and they do not end level with one another. The study sections one kiwi tip at planes 3, 6 and 9 mm from the upper-bill tip while the matching coronal cut lies only 2 mm from the lower-bill tip, so that specimen's lower sheath projects roughly 7 mm beyond the upper.

Function. The source attaches no function to the offset; what it establishes is that probing is done by two independent slender elements whose natural relative position had to be pinned with cling film, not by one solid point. A gripper reading of that geometry is a thin two-blade probe whose longer blade enters first and whose short blade can then be closed onto what the long blade found.

Mechanism. Two thin beams of unequal reach slide past each other, so the assembly reaches deeper than either element alone while each keeps a small cross-section for the slot. Staggering the two sensor-bearing rims also keeps one rim out of the other's shadow, which is what a symmetric twin-finger probe entering a narrow gap cannot do.

Scale: organism 2 to 9 mm; proposed brick 40 to 90 mm.

References:
- The Anatomy of the bill Tip of Kiwi and Associated Somatosensory Regions of the Brain: Comparisons with Shorebirds (2013), doi:10.1371/journal.pone.0080036

Notes. Weakest of the three and kept because the geometry is directly useful for thin-gap pinching, but flagged honestly: the offset is inferred by subtraction from two section positions in one specimen, the source never interprets it, and the pincer function in the function and mechanism fields is mine, not the paper's. Overlaps the corner-and-gap family blk_crevice_wedging_tapered_probe_tip (bricks.json:1227) and is close to the self-adaptive finger-pair literature, but its real collision risk is seed c024 'rhynchokinesis bill tip opening probing' (brief-02.md:304), which is the active tip-opening mechanism this card deliberately does not claim; if c024 returns a card, merge there rather than here. Not represented among the promoted bricks in the index list at bricks.json:1-140 (no bill-tip or mandible-offset brick exists). No printed version, empty evidence lists, confidence 0.3.
