---
id: blk_lateral_band_folding_at_pip
name: Lateral band folding at PIP
organism: Homo sapiens (human finger)
structure: Two lateral bands that run along the dorsolateral sides of the PIP, cross
  the joint line, and merge distally into the terminal tendon on the distal phalanx.
  They are held dorsal to the joint axis by the web and can slide over the phalangeal
  head.
function: They make the PIP and DIP extend and flex together, and they let the intrinsic
  muscles abduct the finger while flexing the MCP with the finger outstretched. If
  they migrate volar to the axis, as in a boutonniere injury, they reverse sign and
  become PIP flexors.
mechanism: 'While the band stays dorsal to the PIP axis its tension extends the joint;
  a mechanical stop makes the band path fold at large enough flexion, transferring
  the excursion into the terminal tendon so the DIP follows the PIP. A four-tendon
  finger built on this rule uses running and sliding fits, which gave its authors
  a concise kinematic model that predicts tendon excursion from a known pose and drove
  grasps on an underactuated hand. The same geometry is length-critical in the clinic:
  6.4-7 mm of extra tendon length costs 35 degrees or more of composite flexion, so
  the band routing sets the joint coupling ratio and its tolerance.'
bio_scale_mm:
- 12.0
- 30.0
print_scale_mm:
- 20.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- servo
- passive
parameters:
- name: band offset behind joint axis
  min: 0.5
  max: 3
  unit: mm
  note: keeps the band dorsal so its action stays extension
- name: flexion at which the stop engages
  min: 35
  max: 70
  unit: deg
  note: bands 'fold' only at large enough flexion (Schultz and Rake 2020)
- name: PIP to DIP coupling ratio
  min: 0.5
  max: 1.5
  unit: '-'
  note: design range; set by where the channel crosses the axis
- name: channel running/sliding fit clearance
  min: 0.2
  max: 0.6
  unit: mm
  note: the paper notes the design admits running and sliding fits
- name: tendon length tolerance
  min: 6.4
  max: 7
  unit: mm
  note: shortening of this size loses 35 deg or more of composite flexion
- name: composite flexion loss from shortening
  min: 35
  max: 35
  unit: deg
  note: animal model reported in Griffin 2012
- name: extensor working line load
  min: 19.3
  max: 29.3
  unit: N
  note: 2.99 kg index to 1.97 kg little finger at the proximal phalanx (Ketchum, in
    Griffin 2012)
- name: band thickness
  min: 1
  max: 3
  unit: mm
  note: design value for a printed band or printed-and-threaded strap
references:
- doi: 10.1088/1748-3190/abc6b5
  arxiv: null
  title: A four-tendon robotic finger with tendon transmission inspired by the human
    extensor mechanism
  year: 2020
  resolved: true
- doi: 10.2174/1874325001206010036
  arxiv: null
  title: Management of Extensor Tendon Injuries
  year: 2012
  resolved: true
tags:
- grasp
- lock
confidence: 0.7
status: verified
restricted: false
notes: Overlaps route and flexure; adds the mechanical-stop idea (a hard printed stop
  that flips a coupling ratio) which no existing brick carries, and it is a candidate
  feature for dxl_joint. Schultz and Rake describe running and sliding fits but not
  the fabrication process, so nothing goes in fdm_evidence and the robotic version
  is not listed as printed. bio_scale_mm is the PIP-to-DIP band region of an adult
  finger, estimated from segment anatomy since the sources give no dimensions. print_scale
  chosen so the band channel and stop fit on the middle-phalanx segment of a cobot
  finger (two printed phalanges, 20-45 mm).
provenance:
  query: human finger extensor mechanism tendon
  seed: s173
  source: openalex
  worker: s173
  batch: 1
---

# Lateral band folding at PIP

Organism: Homo sapiens (human finger).

Structure. Two lateral bands that run along the dorsolateral sides of the PIP, cross the joint line, and merge distally into the terminal tendon on the distal phalanx. They are held dorsal to the joint axis by the web and can slide over the phalangeal head.

Function. They make the PIP and DIP extend and flex together, and they let the intrinsic muscles abduct the finger while flexing the MCP with the finger outstretched. If they migrate volar to the axis, as in a boutonniere injury, they reverse sign and become PIP flexors.

Mechanism. While the band stays dorsal to the PIP axis its tension extends the joint; a mechanical stop makes the band path fold at large enough flexion, transferring the excursion into the terminal tendon so the DIP follows the PIP. A four-tendon finger built on this rule uses running and sliding fits, which gave its authors a concise kinematic model that predicts tendon excursion from a known pose and drove grasps on an underactuated hand. The same geometry is length-critical in the clinic: 6.4-7 mm of extra tendon length costs 35 degrees or more of composite flexion, so the band routing sets the joint coupling ratio and its tolerance.

Scale: organism 12 to 30 mm; proposed brick 20 to 45 mm.

References:
- A four-tendon robotic finger with tendon transmission inspired by the human extensor mechanism (2020), doi:10.1088/1748-3190/abc6b5
- Management of Extensor Tendon Injuries (2012), doi:10.2174/1874325001206010036

Notes. Overlaps route and flexure; adds the mechanical-stop idea (a hard printed stop that flips a coupling ratio) which no existing brick carries, and it is a candidate feature for dxl_joint. Schultz and Rake describe running and sliding fits but not the fabrication process, so nothing goes in fdm_evidence and the robotic version is not listed as printed. bio_scale_mm is the PIP-to-DIP band region of an adult finger, estimated from segment anatomy since the sources give no dimensions. print_scale chosen so the band channel and stop fit on the middle-phalanx segment of a cobot finger (two printed phalanges, 20-45 mm).
