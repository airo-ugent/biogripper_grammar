---
id: blk_slender_probing_digit_with_recurved_claw
name: Slender probing digit with recurved claw
organism: Elektorornis chenguangi (Cretaceous enantiornithine); Daubentonia madagascariensis
  (aye-aye) and Dactylopsila trivirgata (striped possum) as extant analogs
structure: One digit far longer and thinner than its neighbours, carrying the proportionally
  largest recurved claw on the appendage, and working alongside stout digits or incisors
  that break into the wood.
function: It reaches deep into a hole the animal first opens in woody substrate to
  find and drag out arthropod prey that no other digit can touch. In the fossil the
  same elongate third digit is read as a tactile prober in a wooded environment.
mechanism: 'The paper''s comparative finding is a pairing rule: every extant taxon
  that probes inside hard substrate couples the elongate probe with a second robust
  structure that makes the entry, so the slender element only ever works inside an
  already-opened bore. Loading is then along the pull-out direction, with the recurved
  terminal element hooking prey or a gallery lip, so the design needs bending stiffness
  down the length and almost no force capability at the tip. The wall of the bore,
  not the animal, holds the probe from buckling.'
bio_scale_mm:
- 15.0
- 60.0
print_scale_mm:
- 80.0
- 150.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: probe length to neighbour digit length
  min: 1.5
  max: 4
  unit: ratio
  note: source says only 'substantially longer'; my range
- name: slenderness ratio, exposed length to shaft width
  min: 15
  max: 40
  unit: ratio
  note: proposal; drives PETG/PLA choice over TPU
- name: tip shaft diameter
  min: 2
  max: 5
  unit: mm
  note: sets the narrowest gap the brick can enter
- name: base shaft diameter
  min: 4
  max: 9
  unit: mm
  note: taper base into the mount
- name: terminal claw recurve radius
  min: 3
  max: 12
  unit: mm
  note: the 'large, elongate, recurved' ungual; no number given
- name: hook throat opening
  min: 1
  max: 6
  unit: mm
  note: must pass a prey body or bristle tip but not the substrate lip
- name: working reach depth
  min: 20
  max: 100
  unit: mm
  note: depth of the cavity the brick must see into
references:
- doi: 10.3389/fevo.2021.654156
  arxiv: null
  title: Exploring the Ecomorphology of Two Cretaceous Enantiornithines With Unique
    Pedal Morphology
  year: 2021
  resolved: true
tags:
- reach
- capture
- clean
confidence: 0.7
status: verified
restricted: false
notes: 'NEW relative to the library: no aye-aye, Elektorornis or probing-digit brick
  exists. Nearest is blk_crevice_wedging_tapered_probe_tip (earthworm: the whole body
  tapers into a crevice under its own axial force) and blk_reciprocating_segmented_insertion_probe
  (wasp ovipositor: actively steered, segmented, driven); this card is a passive slender
  cantilever whose reach is bought by pairing with a penetrator, and blk_antagonistic_pre_curved_tube_probe
  covers the steering of such a tube. Actionable content for the grammar is the pairing
  rule: ship this brick only with a chisel/wedge partner (tip_nail_scoop or the crevice
  wedge), never alone. Confidence is for a 3-5 mm x ~120 mm PETG or PLA probe with
  a printed recurved hook; TPU alone would be too floppy, and a compliant wrist brick
  would be needed to absorb side load. Print size chosen as a cobot probe finger (80-150
  mm) because the source built nothing: at that length a 2-5 mm tip still enters a
  gouged bore, and > 150 mm exceeds the FDM band without buckling. EVIDENCE LIMITS:
  the source reports no digit measurements (Fig. 1 and 3 scale bars are 5 mm and apply
  to the fossils) and no lengths for the aye-aye or possum digits, so bio_scale_mm
  spans the small fossil foot to an aye-aye hand by my estimate, and the ratios above
  are proposals.'
provenance:
  query: woodpecker tongue barbed tip prey extraction
  seed: c021
  source: openalex
  worker: c021
  batch: 2
---

# Slender probing digit with recurved claw

Organism: Elektorornis chenguangi (Cretaceous enantiornithine); Daubentonia madagascariensis (aye-aye) and Dactylopsila trivirgata (striped possum) as extant analogs.

Structure. One digit far longer and thinner than its neighbours, carrying the proportionally largest recurved claw on the appendage, and working alongside stout digits or incisors that break into the wood.

Function. It reaches deep into a hole the animal first opens in woody substrate to find and drag out arthropod prey that no other digit can touch. In the fossil the same elongate third digit is read as a tactile prober in a wooded environment.

Mechanism. The paper's comparative finding is a pairing rule: every extant taxon that probes inside hard substrate couples the elongate probe with a second robust structure that makes the entry, so the slender element only ever works inside an already-opened bore. Loading is then along the pull-out direction, with the recurved terminal element hooking prey or a gallery lip, so the design needs bending stiffness down the length and almost no force capability at the tip. The wall of the bore, not the animal, holds the probe from buckling.

Scale: organism 15 to 60 mm; proposed brick 80 to 150 mm.

References:
- Exploring the Ecomorphology of Two Cretaceous Enantiornithines With Unique Pedal Morphology (2021), doi:10.3389/fevo.2021.654156

Notes. NEW relative to the library: no aye-aye, Elektorornis or probing-digit brick exists. Nearest is blk_crevice_wedging_tapered_probe_tip (earthworm: the whole body tapers into a crevice under its own axial force) and blk_reciprocating_segmented_insertion_probe (wasp ovipositor: actively steered, segmented, driven); this card is a passive slender cantilever whose reach is bought by pairing with a penetrator, and blk_antagonistic_pre_curved_tube_probe covers the steering of such a tube. Actionable content for the grammar is the pairing rule: ship this brick only with a chisel/wedge partner (tip_nail_scoop or the crevice wedge), never alone. Confidence is for a 3-5 mm x ~120 mm PETG or PLA probe with a printed recurved hook; TPU alone would be too floppy, and a compliant wrist brick would be needed to absorb side load. Print size chosen as a cobot probe finger (80-150 mm) because the source built nothing: at that length a 2-5 mm tip still enters a gouged bore, and > 150 mm exceeds the FDM band without buckling. EVIDENCE LIMITS: the source reports no digit measurements (Fig. 1 and 3 scale bars are 5 mm and apply to the fossils) and no lengths for the aye-aye or possum digits, so bio_scale_mm spans the small fossil foot to an aye-aye hand by my estimate, and the ratios above are proposals.
