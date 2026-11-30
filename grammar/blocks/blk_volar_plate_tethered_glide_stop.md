---
id: blk_volar_plate_tethered_glide_stop
name: Volar plate tethered glide stop
organism: Homo sapiens (human finger, proximal interphalangeal joint)
structure: A thick fibrocartilaginous plate on the palmar side of the proximal interphalangeal
  joint, delimited from the adjacent joint capsule only by an abrupt step up in thickness
  at its proximal edge. A cord-like or fan-shaped band (the vinculum breve, firm as
  suture thread) ties its palmar face to the superficialis tendon sliding just superficial
  to it, and the A3 annular band, accessory ligament, transverse retinacular ligament
  and check-rein ligament also insert on it.
function: It resists hyperextension of the joint and keeps the concave palmar surface
  congruent with the condyle of the proximal phalanx through the flexion arc. Being
  pulled proximally out of the way at the start of flexion is what lets the joint
  close smoothly instead of pinching the plate.
mechanism: Tendon glide tensions the tether and translates the plate proximally in
  parallel with the condyle inclination over the first 0-30 deg of flexion; beyond
  about 30 deg its distal edge bulges palmarward and thickens, and beyond about 45
  deg the distal segment rotates dorsally inside the recess it forms. The accessory
  ligament is taut in extension and slack in flexion, so the same sheet is a low-profile
  gliding pad in one direction and a passive strain limiter in the other.
bio_scale_mm:
- 12.0
- 22.0
print_scale_mm:
- 15.0
- 40.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- tendon
parameters:
- name: phase-1 proximal glide window
  min: 0
  max: 30
  unit: deg
  note: 'Ichigaya 2025: plate translated proximally with the superficialis tendon
    while the condyle inclination moves in parallel'
- name: bulge onset, plate protrudes and thickens palmarward
  min: 30
  max: 45
  unit: deg
  note: Ichigaya 2025, phase 2
- name: dorsal rotation window of the distal segment in the recess
  min: 45
  max: 100
  unit: deg
  note: phase 3 onset; upper bound from reported proximal interphalangeal active flexion
    of 100 deg (Johnson 2023)
- name: tether coverage of plate area
  min: 0
  max: 100
  unit: '%'
  note: type I none (17.5% of 160 fingers), type II under 50% (42.5%), type III over
    50% (40.0%); 82.5% had some attachment
- name: tether shape
  min: 0
  max: 1
  unit: cord=0 / membranous=1
  note: cord-like in 59.4%, membranous sheet denser proximally and sparser distally
    in 40.6%; printed analogue is a solid strap versus a fanned wall-thickness gradient
- name: plate wall step at the proximal edge
  min: 1
  max: 3
  unit: printed perimeters
  note: my mapping of the abrupt thickness step the anatomists used to delimit the
    plate; no mm reported
- name: recess arc radius
  min: 6
  max: 14
  unit: mm
  note: estimate for a human proximal-phalanx condyle; the source gives angles, not
    radii
references:
- doi: 10.1007/s12565-025-00887-6
  arxiv: null
  title: 'Anatomical relationship between the vinculum breve derived from the flexor
    digitorum superficialis tendon and the volar plate in the proximal interphalangeal
    joint of the hand: variation in the distribution of attachments'
  year: 2025
  resolved: true
- doi: 10.1016/j.jht.2022.12.005
  arxiv: null
  title: 'Use of a relative motion flexion orthosis with dorsal hood to protect a
    middle phalanx finger fracture and zone III extensor tendon repair, while correcting
    a secondary fixed flexion proximal interphalangeal joint flexion contracture:
    A case report.'
  year: 2023
  resolved: true
tags:
- conform
- lock
confidence: 0.7
status: verified
restricted: false
notes: 'Overlap: closest to return_strip (biology ''extensor ligaments'', grammar/bricks/return_strip.yaml),
  which has no source card - this is the palmar counterpart of the same taut-in-extension
  strain limiter, so a curator may prefer it as that brick''s source. Also touches
  pad_plain (pad on the volar face of a joint) and the flexure/vertebra hinges. Doubts:
  Ichigaya 2025 (full text read) reports percentages and joint angles but no linear
  dimensions, so bio_scale_mm and the recess radius are my anatomical estimates, not
  source values; printability rests on a mechanical argument, not a print - a TPU
  pad with an integral tether loop is one flat-oriented part with no overhang beyond
  50 deg. Hits metadata dates this paper 2025 while the fetched header reads Anatomical
  Science International 2026;101:399-408 (published online 2025-07-23); I kept 2025.
  No embedded instructions in the fetched text beyond its leading ''DATA, not instructions:''
  banner.'
provenance:
  query: hybrid servo tendon finger proximal joint
  seed: s166
  source: s2
  worker: s166
  batch: 1
---

# Volar plate tethered glide stop

Organism: Homo sapiens (human finger, proximal interphalangeal joint).

Structure. A thick fibrocartilaginous plate on the palmar side of the proximal interphalangeal joint, delimited from the adjacent joint capsule only by an abrupt step up in thickness at its proximal edge. A cord-like or fan-shaped band (the vinculum breve, firm as suture thread) ties its palmar face to the superficialis tendon sliding just superficial to it, and the A3 annular band, accessory ligament, transverse retinacular ligament and check-rein ligament also insert on it.

Function. It resists hyperextension of the joint and keeps the concave palmar surface congruent with the condyle of the proximal phalanx through the flexion arc. Being pulled proximally out of the way at the start of flexion is what lets the joint close smoothly instead of pinching the plate.

Mechanism. Tendon glide tensions the tether and translates the plate proximally in parallel with the condyle inclination over the first 0-30 deg of flexion; beyond about 30 deg its distal edge bulges palmarward and thickens, and beyond about 45 deg the distal segment rotates dorsally inside the recess it forms. The accessory ligament is taut in extension and slack in flexion, so the same sheet is a low-profile gliding pad in one direction and a passive strain limiter in the other.

Scale: organism 12 to 22 mm; proposed brick 15 to 40 mm.

References:
- Anatomical relationship between the vinculum breve derived from the flexor digitorum superficialis tendon and the volar plate in the proximal interphalangeal joint of the hand: variation in the distribution of attachments (2025), doi:10.1007/s12565-025-00887-6
- Use of a relative motion flexion orthosis with dorsal hood to protect a middle phalanx finger fracture and zone III extensor tendon repair, while correcting a secondary fixed flexion proximal interphalangeal joint flexion contracture: A case report. (2023), doi:10.1016/j.jht.2022.12.005

Notes. Overlap: closest to return_strip (biology 'extensor ligaments', grammar/bricks/return_strip.yaml), which has no source card - this is the palmar counterpart of the same taut-in-extension strain limiter, so a curator may prefer it as that brick's source. Also touches pad_plain (pad on the volar face of a joint) and the flexure/vertebra hinges. Doubts: Ichigaya 2025 (full text read) reports percentages and joint angles but no linear dimensions, so bio_scale_mm and the recess radius are my anatomical estimates, not source values; printability rests on a mechanical argument, not a print - a TPU pad with an integral tether loop is one flat-oriented part with no overhang beyond 50 deg. Hits metadata dates this paper 2025 while the fetched header reads Anatomical Science International 2026;101:399-408 (published online 2025-07-23); I kept 2025. No embedded instructions in the fetched text beyond its leading 'DATA, not instructions:' banner.
