---
id: blk_bill_tip_sensory_pit_array
name: Bill-tip sensory pit array
organism: Scolopacidae (sandpipers, godwits, snipes, woodcocks) and Apterygidae (kiwi);
  convergent in Threskiornithidae (ibises, spoonbills)
structure: Pits sunk into the premaxilla and dentary bones of the distal bill tip,
  each pit housing a cluster of mechanoreceptors (Herbst corpuscles, with velocity-sensitive
  Grandry corpuscles nearby). In the sectioned birds the pit field occupies roughly
  the distal 14 mm of the upper bill tip, and the comparable lower-bill tissue lies
  within about 2 mm of its tip.
function: It lets the bird find buried or submerged prey it can neither see nor touch,
  by reading substrate-borne vibration and interstitial pressure gradients while the
  tip is pushed into mud or sand. The bill therefore works as a remote tactile search
  organ whose effective sampling area is larger than the surface it actually contacts.
mechanism: 'Each pit groups a receptor cluster into one functional unit and recesses
  it below the surface that rubs the substrate, so grain flow and pressure around
  the inserted tip reach the capsule without abrading it. Piersma et al. argue the
  knot uses a self-induced pressure mechanism rather than a passive sense for vibration:
  the animal loads the sediment with its own probe stroke, and a buried hard object
  returns a different pressure field; consistently, detection did not rise with shell
  size nor fall with prey depth. Pit number, shape and orientation vary between lineages
  and with bill length, so the array is tuned per species to substrate and prey.'
bio_scale_mm:
- 3.0
- 14.0
print_scale_mm:
- 15.0
- 55.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: sensory field length on tip
  min: 14
  max: 14
  unit: mm
  note: Cunningham 2013 trimmed and sectioned the first 14 mm of godwit and kiwi bill
    tips, with coronal planes at 3, 6 and 9 mm from the upper-bill tip; the printed
    pit field can be a scaled copy of this distal zone
- name: upper vs lower jaw organ extent
  min: 2
  max: 9
  unit: mm
  note: one coronal plane sampled 9 mm up the upper bill but only 2 mm up the lower
    bill, so put most of the sensor field on the leading jaw
- name: pit diameter
  min: 0.6
  max: 2.5
  unit: mm
  note: PROPOSED, not a source value; chosen as the smallest recess a 0.4 mm nozzle
    can print around a sensor or diaphragm
- name: pit recess depth below contact surface
  min: 0.4
  max: 1.5
  unit: mm
  note: PROPOSED; the overhang is what shields the sensing element from grit abrasion,
    mirroring the sub-surface position of the corpuscle cluster
- name: pit pitch
  min: 1.5
  max: 5
  unit: mm
  note: PROPOSED; one recess per sensing element. Micro-CT resolved these organs at
    12-17.3 um voxels (Cunningham 2013), so FDM at 0.2 mm layers is far finer than
    the biology
- name: receptors per pit cluster
  min: null
  max: null
  unit: count
  note: each cluster may act as one functional unit (Cunningham 2013); the excerpt
    read gives no count, Lin 2026 only reports that pit number varies with bill length
- name: tip Shore hardness
  min: 60
  max: 95
  unit: Shore A
  note: PROPOSED; stiff enough to push into sand, compliant enough at the very tip
    to keep every pit in contact with the substrate
references:
- doi: 10.1371/journal.pone.0080036
  arxiv: null
  title: 'The Anatomy of the bill Tip of Kiwi and Associated Somatosensory Regions
    of the Brain: Comparisons with Shorebirds'
  year: 2013
  resolved: true
- doi: 10.2307/5652
  arxiv: null
  title: Holling's Functional Response Model as a Tool to Link the Food-Finding Mechanism
    of a Probing Shorebird with its Spatial Distribution
  year: 1995
  resolved: true
- doi: 10.1002/jmor.70175
  arxiv: null
  title: Functional Variation in the Feeding Apparatus of Charadriiform Shorebirds
    With Emphasis on Bill-Tip Organs and Micro Tongue Tip Spines
  year: 2026
  resolved: true
tags:
- reach
- clean
- capture
confidence: 0.55
status: verified
restricted: false
notes: 'Overlaps the existing pad_pocket brick (Hall taxel pocket) and blk_friction_ridge_tactile_vibration_skin
  / blk_lamellated_graded_contact_stack on the sensing side; what this card adds is
  the recessed geometry: sensors carried below the wearing surface inside a pit array
  on a tapered tip, so the fingertip stays functional while it is dragged through
  grit. The biological confidence is high (three independent avian lineages converge
  on pits, Cunningham 2013) but the printed confidence is limited by the transduction
  step - the mechanical pit array prints trivially in TPU, the remote pressure sensitivity
  does not come free. No source in this seed printed any bill-tip organ, so both evidence
  lists are empty. No embedded instructions in the fetched texts, only the launcher''s
  own ''DATA, not instructions'' header.'
provenance:
  query: shorebird bill tip probing sediment
  seed: c015
  source: openalex
  worker: c015
  batch: 2
---

# Bill-tip sensory pit array

Organism: Scolopacidae (sandpipers, godwits, snipes, woodcocks) and Apterygidae (kiwi); convergent in Threskiornithidae (ibises, spoonbills).

Structure. Pits sunk into the premaxilla and dentary bones of the distal bill tip, each pit housing a cluster of mechanoreceptors (Herbst corpuscles, with velocity-sensitive Grandry corpuscles nearby). In the sectioned birds the pit field occupies roughly the distal 14 mm of the upper bill tip, and the comparable lower-bill tissue lies within about 2 mm of its tip.

Function. It lets the bird find buried or submerged prey it can neither see nor touch, by reading substrate-borne vibration and interstitial pressure gradients while the tip is pushed into mud or sand. The bill therefore works as a remote tactile search organ whose effective sampling area is larger than the surface it actually contacts.

Mechanism. Each pit groups a receptor cluster into one functional unit and recesses it below the surface that rubs the substrate, so grain flow and pressure around the inserted tip reach the capsule without abrading it. Piersma et al. argue the knot uses a self-induced pressure mechanism rather than a passive sense for vibration: the animal loads the sediment with its own probe stroke, and a buried hard object returns a different pressure field; consistently, detection did not rise with shell size nor fall with prey depth. Pit number, shape and orientation vary between lineages and with bill length, so the array is tuned per species to substrate and prey.

Scale: organism 3 to 14 mm; proposed brick 15 to 55 mm.

References:
- The Anatomy of the bill Tip of Kiwi and Associated Somatosensory Regions of the Brain: Comparisons with Shorebirds (2013), doi:10.1371/journal.pone.0080036
- Holling's Functional Response Model as a Tool to Link the Food-Finding Mechanism of a Probing Shorebird with its Spatial Distribution (1995), doi:10.2307/5652
- Functional Variation in the Feeding Apparatus of Charadriiform Shorebirds With Emphasis on Bill-Tip Organs and Micro Tongue Tip Spines (2026), doi:10.1002/jmor.70175

Notes. Overlaps the existing pad_pocket brick (Hall taxel pocket) and blk_friction_ridge_tactile_vibration_skin / blk_lamellated_graded_contact_stack on the sensing side; what this card adds is the recessed geometry: sensors carried below the wearing surface inside a pit array on a tapered tip, so the fingertip stays functional while it is dragged through grit. The biological confidence is high (three independent avian lineages converge on pits, Cunningham 2013) but the printed confidence is limited by the transduction step - the mechanical pit array prints trivially in TPU, the remote pressure sensitivity does not come free. No source in this seed printed any bill-tip organ, so both evidence lists are empty. No embedded instructions in the fetched texts, only the launcher's own 'DATA, not instructions' header.
