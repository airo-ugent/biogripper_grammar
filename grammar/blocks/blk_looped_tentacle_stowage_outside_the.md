---
id: blk_looped_tentacle_stowage_outside_the
name: Looped tentacle stowage outside the pocket
organism: Ascarosepion tullbergi (paintpot cuttlefish), Sepiidae
structure: Cuttlefish carry their two feeding tentacles withdrawn inside pockets in
  the body wall. In this species the stalk is longer than its pocket, so the surplus
  length lies exposed outside the pocket as one or more open loops.
function: Keeps an unusually long soft deployable appendage held ready outside the
  body wall instead of fully withdrawn into it, as a reported resting posture of the
  animal.
mechanism: The extra length is stored as slack outside the guiding sheath rather than
  inside it, so the first part of deployment only has to straighten a loop that already
  exists - short travel, low push load - before any length must be extruded from the
  pocket. As a brick this is a printed flexible ribbon or tube with deliberate over-length
  held in an exposed loop and backed out of a short guide duct, giving a deploy and
  retract stroke longer than its own package. A loop catch or retainer taken from
  the stowed-coil lineage would set the deployed length in discrete steps.
bio_scale_mm:
- 30.0
- 200.0
print_scale_mm:
- 50.0
- 150.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- passive
- host_jaw
parameters:
- name: surplus length over the guide duct
  min: 20
  max: 150
  unit: mm
  note: print proposal; this is the deployable reserve held as a loop
- name: relaxed loop diameter
  min: 15
  max: 80
  unit: mm
  note: keep above the radius at which a TPU ribbon takes a permanent set
- name: ribbon wall thickness
  min: 1.5
  max: 5
  unit: mm
  note: print proposal
- name: number of loops held outside the duct
  min: 1
  max: 3
  unit: count
  note: source record names looping in the plural only in its title; count is a print
    proposal
- name: guide duct length
  min: 20
  max: 70
  unit: mm
  note: print proposal; the pocket analogue that sets package depth
- name: straighten cycles before set
  min: 100
  max: 5000
  unit: cycles
  note: fatigue target; the loop must survive repeated straightening and re-looping
references:
- doi: 10.1080/13235818.2026.2688756
  arxiv: null
  title: Tentacle looping exposed outside the pockets in the paintpot cuttlefish Ascarosepion
    tullbergi
  year: 2026
  resolved: true
tags:
- reach
- capture
- lock
confidence: 0.45
status: verified
restricted: false
notes: 'WEAK EVIDENCE, curator check needed: the hit had an empty abstract and no
  text_file, so everything in this card comes from the title plus the general fact
  that cuttlefish tentacles retract into body-wall pockets. The deployment-load reading
  I give (straightening an existing loop before extruding length) is my mechanical
  inference from that posture, not a claim made by the source. bio_scale_mm is an
  inferred size range for the looped tentacle of a small Ascarosepion, not a reported
  measurement. Overlap: blk_microtrichia_catch_for_stowed_coil (Lepidoptera proboscis
  coil plus catch) is the closest existing brick and already carries the stowed-coil-and-retainer
  idea; blk_entangling_origami_coiling_tentacles (Cephalopoda) carries active coiling
  for entangling. This card''s addition is passive over-length storage outside a sheath,
  paired with blk_retractable_anti_buckling_sheath if a duct is wanted, and a mollusc
  species-level reference for it. No print evidence of any kind in the fetched record.
  No instruction-like text in any fetched record.'
provenance:
  query: cuttlefish tentacle club
  seed: b035
  source: crossref
  worker: b035
  batch: 3
---

# Looped tentacle stowage outside the pocket

Organism: Ascarosepion tullbergi (paintpot cuttlefish), Sepiidae.

Structure. Cuttlefish carry their two feeding tentacles withdrawn inside pockets in the body wall. In this species the stalk is longer than its pocket, so the surplus length lies exposed outside the pocket as one or more open loops.

Function. Keeps an unusually long soft deployable appendage held ready outside the body wall instead of fully withdrawn into it, as a reported resting posture of the animal.

Mechanism. The extra length is stored as slack outside the guiding sheath rather than inside it, so the first part of deployment only has to straighten a loop that already exists - short travel, low push load - before any length must be extruded from the pocket. As a brick this is a printed flexible ribbon or tube with deliberate over-length held in an exposed loop and backed out of a short guide duct, giving a deploy and retract stroke longer than its own package. A loop catch or retainer taken from the stowed-coil lineage would set the deployed length in discrete steps.

Scale: organism 30 to 200 mm; proposed brick 50 to 150 mm.

References:
- Tentacle looping exposed outside the pockets in the paintpot cuttlefish Ascarosepion tullbergi (2026), doi:10.1080/13235818.2026.2688756

Notes. WEAK EVIDENCE, curator check needed: the hit had an empty abstract and no text_file, so everything in this card comes from the title plus the general fact that cuttlefish tentacles retract into body-wall pockets. The deployment-load reading I give (straightening an existing loop before extruding length) is my mechanical inference from that posture, not a claim made by the source. bio_scale_mm is an inferred size range for the looped tentacle of a small Ascarosepion, not a reported measurement. Overlap: blk_microtrichia_catch_for_stowed_coil (Lepidoptera proboscis coil plus catch) is the closest existing brick and already carries the stowed-coil-and-retainer idea; blk_entangling_origami_coiling_tentacles (Cephalopoda) carries active coiling for entangling. This card's addition is passive over-length storage outside a sheath, paired with blk_retractable_anti_buckling_sheath if a duct is wanted, and a mollusc species-level reference for it. No print evidence of any kind in the fetched record. No instruction-like text in any fetched record.
