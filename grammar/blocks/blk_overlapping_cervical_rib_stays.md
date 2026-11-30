---
id: blk_overlapping_cervical_rib_stays
name: Overlapping cervical rib stays
organism: Tanystropheus (Triassic archosauromorph with an extremely elongate neck)
structure: Thirteen mostly extraordinarily elongated, slender cervical vertebrae,
  each carrying a long rod-like cervical rib along the side of the neck that overlaps
  the ribs of its neighbours, so near-continuous struts run several segments down
  the neck.
function: It gives very long reach in a slender neck without the neck having to be
  stiff, and it carries tensile load from along the neck down toward its base where
  the body can react it, the same role proposed for sauropod cervical ribs.
mechanism: The rods sit outside the joint's bending axis, so during flexion they slide
  past one another rather than closing the joint, and the first quantitative range-of-motion
  analysis of this neck found it was not extremely stiff as previously assumed and
  that the ribs likely did not impair its movements. Under the animal's own loads
  the ribs are taken in tension and transfer that tension toward the base of the neck,
  stabilising a long slender lever against buckling while leaving it free to bend.
  Convergent elongate-necked amniotes, aquatic and terrestrial, reach this by vertebral
  count versus by vertebral length, which is the wider pattern the paper places it
  in.
bio_scale_mm:
- 200.0
- 900.0
print_scale_mm:
- 60.0
- 150.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- tendon
parameters:
- name: vertebrae in the elongated neck
  min: 13
  max: 13
  unit: count
  note: Tanystropheus, only 13 mostly extraordinarily elongated cervicals (Rytel et
    al. 2026)
- name: joints one rib stay spans
  min: 2
  max: 4
  unit: count
  note: rod-like ribs described as overlapping; the exact overlap count is not in
    the fetched abstract
- name: stay offset from the bending axis
  min: null
  max: null
  unit: mm
  note: ribs lie lateral to the centra, outside the neutral axis, which is what lets
    them slide instead of blocking flexion; not quantified in the fetched text
- name: slenderness of the centra
  min: null
  max: null
  unit: ratio
  note: described as extraordinarily elongated and slender with no dimension in the
    fetched abstract; finite element analysis was run on individual cervical ribs
    and on the neck in different configurations
- name: total arc the stays permit
  min: null
  max: null
  unit: deg
  note: a range-of-motion analysis exists in the paper but its numbers are not in
    the abstract supplied to me
references:
- doi: 10.64898/2026.06.28.735087
  arxiv: null
  title: Biomechanics of the extremely elongated neck of the Triassic archosauromorph
    Tanystropheus
  year: 2026
  resolved: true
- doi: 10.1371/journal.pone.0072187
  arxiv: null
  title: 'Inter-Vertebral Flexibility of the Ostrich Neck: Implications for Estimating
    Sauropod Neck Flexibility'
  year: 2013
  resolved: true
tags:
- reach
- stiffen
- conform
confidence: 0.5
status: verified
restricted: false
notes: 'Weakest card of the set, offered because the mechanism is directly useful:
  external or embedded lateral rods, or a printed spine tube, spanning 2 to 4 joints
  in a TPU chain let a slender reach probe take pull without buckling while still
  bending, which bears on reaching into gaps, corners and concave targets and on a
  long wrist that must not flop under wiping contact. The Tanystropheus item is a
  preprint and I only had its abstract, with no text_file in the hits, so every quantitative
  field except the 13-joint count is null and bio_scale_mm is an order-of-magnitude
  guess for the neck of a several-metre archosauromorph, not a source value. The ostrich
  paper is second-referenced only for comparative neck-flexibility context, not for
  ribs. No printing evidence of any kind. OVERLAP: adds an external tensile stay that
  the log_spiral cards do not have; conceptually adjacent to stiffness-switching cards
  that pre-tension a spine-side element, so it may belong in that class rather than
  the wrists class this seed was filed under.'
provenance:
  query: vertebrate neck vertebrae flexibility range
  seed: s155
  source: openalex
  worker: s155
  batch: 1
---

# Overlapping cervical rib stays

Organism: Tanystropheus (Triassic archosauromorph with an extremely elongate neck).

Structure. Thirteen mostly extraordinarily elongated, slender cervical vertebrae, each carrying a long rod-like cervical rib along the side of the neck that overlaps the ribs of its neighbours, so near-continuous struts run several segments down the neck.

Function. It gives very long reach in a slender neck without the neck having to be stiff, and it carries tensile load from along the neck down toward its base where the body can react it, the same role proposed for sauropod cervical ribs.

Mechanism. The rods sit outside the joint's bending axis, so during flexion they slide past one another rather than closing the joint, and the first quantitative range-of-motion analysis of this neck found it was not extremely stiff as previously assumed and that the ribs likely did not impair its movements. Under the animal's own loads the ribs are taken in tension and transfer that tension toward the base of the neck, stabilising a long slender lever against buckling while leaving it free to bend. Convergent elongate-necked amniotes, aquatic and terrestrial, reach this by vertebral count versus by vertebral length, which is the wider pattern the paper places it in.

Scale: organism 200 to 900 mm; proposed brick 60 to 150 mm.

References:
- Biomechanics of the extremely elongated neck of the Triassic archosauromorph Tanystropheus (2026), doi:10.64898/2026.06.28.735087
- Inter-Vertebral Flexibility of the Ostrich Neck: Implications for Estimating Sauropod Neck Flexibility (2013), doi:10.1371/journal.pone.0072187

Notes. Weakest card of the set, offered because the mechanism is directly useful: external or embedded lateral rods, or a printed spine tube, spanning 2 to 4 joints in a TPU chain let a slender reach probe take pull without buckling while still bending, which bears on reaching into gaps, corners and concave targets and on a long wrist that must not flop under wiping contact. The Tanystropheus item is a preprint and I only had its abstract, with no text_file in the hits, so every quantitative field except the 13-joint count is null and bio_scale_mm is an order-of-magnitude guess for the neck of a several-metre archosauromorph, not a source value. The ostrich paper is second-referenced only for comparative neck-flexibility context, not for ribs. No printing evidence of any kind. OVERLAP: adds an external tensile stay that the log_spiral cards do not have; conceptually adjacent to stiffness-switching cards that pre-tension a spine-side element, so it may belong in that class rather than the wrists class this seed was filed under.
