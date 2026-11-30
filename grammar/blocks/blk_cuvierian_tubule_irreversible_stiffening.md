---
id: blk_cuvierian_tubule_irreversible_stiffening
name: Cuvierian tubule irreversible stiffening snare
organism: Holothuria forskali (sea cucumber)
structure: A sac bearing hollow, highly elongatable tubules whose wall has an inner
  connective-tissue layer of collagen fibrils in a proteoglycan matrix. That layer
  contains tensilin-like transcripts (six of them) and tensilin-immunoreactive elongated
  cells that look like type 1 neurosecretory cells, possibly juxtaligamental cells.
function: Cuvierian tubules are discharged on attack and thread out into the attacker;
  the reviewed fact is that their inner connective tissue stiffens irreversibly, so
  whatever shape the tubule is deployed into it sets there and keeps holding. The
  animal regenerates the tubules afterwards.
mechanism: 'Table 1 of the 2025 review codes this tissue Is - irreversible stiffening
  - the only such entry in the whole list of mutable collagenous structures, so the
  deployed state is permanent and needs no continuing control to hold load. The 2023
  review reports the tubule''s tensilin-like proteins and tensilin-containing cells
  and concludes the tubule''s connective tissue is a catch tissue and its tensilin
  a candidate stiffener, which points at fibril aggregation and cross-bridging as
  the setting mechanism. A lock that only ever goes one way is mechanically simpler
  to print than the reversible kind: set it with tension, heat or solvent and it stays.'
bio_scale_mm:
- 5.0
- 100.0
print_scale_mm:
- 30.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- hydraulic
- passive
- other
parameters:
- name: deployed strand length
  min: 20
  max: 150
  unit: mm
  note: proposal for a printed tether or snare; the fetched text reports no tubule
    dimensions
- name: strand diameter
  min: 0.8
  max: 3
  unit: mm
  note: proposal, floor set by what a 0.4 mm nozzle can lay that survives being pulled
- name: stiffening magnitude after deployment
  min: null
  max: null
  unit: x
  note: coded Is in Table 1; no number in the fetched text
- name: trigger for setting
  min: null
  max: null
  unit: '-'
  note: source attributes it to a tensilin-like stiffener acting on the ECM; contact/ionic
    trigger not quantified in the fetched text
- name: self-tightening braid helix angle
  min: 15
  max: 45
  unit: deg
  note: proposal for a printed loop that grips tighter as its own tail is tensioned
- name: filaments per snare bundle
  min: 3
  max: 12
  unit: count
  note: proposal; the tubules come as a branched bundle, source gives no count in
    the fetched text
references:
- doi: 10.3390/md21030140
  arxiv: null
  title: Possible Mechanisms of Stiffness Changes Induced by Stiffeners and Softeners
    in Catch Connective Tissue of Echinoderms
  year: 2023
  resolved: true
- doi: 10.3390/encyclopedia5040185
  arxiv: null
  title: 'Strength in Weakness: The Mutable Collagenous Tissue of Echinoderms'
  year: 2025
  resolved: true
tags:
- lock
- capture
- brush
confidence: 0.4
status: verified
restricted: false
notes: 'Disclosure: the ejected-and-entangles function is background knowledge, NOT
  in what I fetched - the fetched texts only code the tubule''s inner connective-tissue
  layer as irreversible stiffening (Is, Table 1) and describe its tensilin expression;
  the review''s Section 6 on the biological significance of MCT lies beyond the 20k-character
  cut, so I could not confirm it. Card kept for the one genuinely new mechanic in
  the seed - a lock that is set once and then holds with no control authority - which
  a gripper could use as a deployable tether, a snag brush for corners, or a bundle
  of printed filaments that jam into a rigid nest when tensioned (Chinese-finger-trap
  logic). Confidence 0.4 because that printing route is my inference and no source
  demonstrated any print. Overlaps: with ''jamming_string'' (tension/vacuum jamming
  to a rigid state) and, as a filament array, with ''pad_bristle''. Both evidence
  lists empty: nothing in this seed printed anything. bio_scale 5-100 mm is my estimate
  for tubule-to-bundle scale (no dimension reported); print_scale 30-120 mm is my
  choice for a deployable tether/loop that still fits a fingertip envelope.'
provenance:
  query: echinoderm catch connective tissue mechanics
  seed: s017
  source: openalex
  worker: s017
  batch: 1
---

# Cuvierian tubule irreversible stiffening snare

Organism: Holothuria forskali (sea cucumber).

Structure. A sac bearing hollow, highly elongatable tubules whose wall has an inner connective-tissue layer of collagen fibrils in a proteoglycan matrix. That layer contains tensilin-like transcripts (six of them) and tensilin-immunoreactive elongated cells that look like type 1 neurosecretory cells, possibly juxtaligamental cells.

Function. Cuvierian tubules are discharged on attack and thread out into the attacker; the reviewed fact is that their inner connective tissue stiffens irreversibly, so whatever shape the tubule is deployed into it sets there and keeps holding. The animal regenerates the tubules afterwards.

Mechanism. Table 1 of the 2025 review codes this tissue Is - irreversible stiffening - the only such entry in the whole list of mutable collagenous structures, so the deployed state is permanent and needs no continuing control to hold load. The 2023 review reports the tubule's tensilin-like proteins and tensilin-containing cells and concludes the tubule's connective tissue is a catch tissue and its tensilin a candidate stiffener, which points at fibril aggregation and cross-bridging as the setting mechanism. A lock that only ever goes one way is mechanically simpler to print than the reversible kind: set it with tension, heat or solvent and it stays.

Scale: organism 5 to 100 mm; proposed brick 30 to 120 mm.

References:
- Possible Mechanisms of Stiffness Changes Induced by Stiffeners and Softeners in Catch Connective Tissue of Echinoderms (2023), doi:10.3390/md21030140
- Strength in Weakness: The Mutable Collagenous Tissue of Echinoderms (2025), doi:10.3390/encyclopedia5040185

Notes. Disclosure: the ejected-and-entangles function is background knowledge, NOT in what I fetched - the fetched texts only code the tubule's inner connective-tissue layer as irreversible stiffening (Is, Table 1) and describe its tensilin expression; the review's Section 6 on the biological significance of MCT lies beyond the 20k-character cut, so I could not confirm it. Card kept for the one genuinely new mechanic in the seed - a lock that is set once and then holds with no control authority - which a gripper could use as a deployable tether, a snag brush for corners, or a bundle of printed filaments that jam into a rigid nest when tensioned (Chinese-finger-trap logic). Confidence 0.4 because that printing route is my inference and no source demonstrated any print. Overlaps: with 'jamming_string' (tension/vacuum jamming to a rigid state) and, as a filament array, with 'pad_bristle'. Both evidence lists empty: nothing in this seed printed anything. bio_scale 5-100 mm is my estimate for tubule-to-bundle scale (no dimension reported); print_scale 30-120 mm is my choice for a deployable tether/loop that still fits a fingertip envelope.
