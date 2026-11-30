---
id: blk_push_pull_multi_backbone_bending_segment
name: Push-pull multi-backbone bending segment
organism: Serpentes / vertebrate epaxial muscle bands (multi-backbone continuum robot
  analogue)
structure: Two end fittings joined by several parallel elastic backbones spaced around
  a hollow core, each backbone held in tension or compression by its own wire or rod
  running in its own channel from the base; the central lumen stays clear.
function: Bends the distal segment toward any azimuth and holds a chosen curvature
  while still transmitting axial push and pull, so a tool, camera or wiping pad at
  the tip can be aimed inside a confined cavity. The free core lets a medium, instrument
  or another tendon pass through the same brick.
mechanism: 'Shortening one backbone while paying out its neighbour forces the elastic
  strips onto a circular arc whose radius follows the applied strain, and the segment''s
  overall length is unchanged, unlike tube-sliding probes that must change exposed
  length to change curvature. Because the backbones carry load axially in both senses,
  the same envelope pulls larger tip loads than a concentric-tube probe, and the surgical
  literature''s stated cost is simply a larger diameter. The characteristic failure
  mode is loss of wire tension: slack tendons introduce hysteresis that dominates
  tooltip pose until it is compensated.'
bio_scale_mm:
- 10.0
- 50.0
print_scale_mm:
- 50.0
- 150.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- servo
- passive
parameters:
- name: backbone count
  min: 3
  max: 4
  unit: count
  note: several backbones in push-pull per the chapter's description of MBCRs
- name: bending DOF per segment
  min: 2
  max: 2
  unit: count
  note: 'source example: 2 DOF bent by 4 wires on a single flexured backbone'
- name: tendon count
  min: 4
  max: 8
  unit: count
  note: PROPOSED; 4 per bending segment as in the cited device
- name: backbone ring radius
  min: 3
  max: 12
  unit: mm
  note: PROPOSED; the diameter the chapter names as the cost of this architecture
- name: backbone strip thickness
  min: 1
  max: 4
  unit: mm
  note: PROPOSED for printed PETG spring strips
- name: segment length
  min: 20
  max: 80
  unit: mm
  note: PROPOSED; stack 1-2 segments to reach 150 mm
- name: minimum bend radius to segment length
  min: 0.5
  max: 1.5
  unit: ratio
  note: PROPOSED; radius is controllable by strain without length change
- name: central lumen diameter
  min: 3
  max: 10
  unit: mm
  note: PROPOSED; must pass a tool or tendon; for scale, a single-port surgical access
    tube is reported at 30-40 mm diameter
references:
- doi: 10.1142/9789813232266_0008
  arxiv: '1906.04852'
  title: Snake-Like Robots for Minimally Invasive, Single Port, and Intraluminal Surgeries
  year: 2019
  resolved: true
- doi: null
  arxiv: '2303.05704'
  title: A Data-Driven Model with Hysteresis Compensation for I2RIS Robot
  year: 2023
  resolved: true
tags:
- reach
- conform
confidence: 0.72
status: verified
restricted: false
notes: 'REGISTRY: candidate source card for the empty `route` family (intersegmental
  muscle bands) - the push-pull channel layout and the positive-tension invariant
  are routing facts, not segment facts. OVERLAP: same bending-chain neighbourhood
  as blk_log_spiral (SpiRobs) and blk_beaded_string, but this is NOT jamming: curvature
  is set by commanded strain in antagonistic members, so it should stay a distinct
  brick. arXiv 2303.05704 is cited for the hysteresis constraint only - wire-driven
  snake bending needs tension-state compensation, and their model reaches 0.4 deg
  accuracy on a 2-DOF intraocular probe (60%/70% improvement in yaw/pitch), which
  is the accuracy argument for keeping routing pretensioned. SCALES: no millimetres
  reported (the source''s tube-diameter numeral sits in math mode and was stripped);
  bio_scale_mm is a snake vertebral/muscle-band segment from general morphology, print_scale_mm
  chosen as one printed bending segment plus end fittings inside a 150 mm print. PRINTING:
  no print evidence of any kind in this seed; a built multi-backbone transoral system
  and a built wire-driven probe are the physical precedents, and the printed analogue
  (3-4 PETG spring strips between printed end caps, TPU tendon channels) is conventional
  geometry. Other architectures the chapter names as alternatives worth a later seed:
  wire-actuated spherical spacers and disks, sliding hemispherical links, wire-compressed
  cams, linkages and a discrete transmission listed only as ''interlocking joints''.'
provenance:
  query: snake robot confined spaces
  seed: s138
  source: arxiv
  worker: s138
  batch: 1
---

# Push-pull multi-backbone bending segment

Organism: Serpentes / vertebrate epaxial muscle bands (multi-backbone continuum robot analogue).

Structure. Two end fittings joined by several parallel elastic backbones spaced around a hollow core, each backbone held in tension or compression by its own wire or rod running in its own channel from the base; the central lumen stays clear.

Function. Bends the distal segment toward any azimuth and holds a chosen curvature while still transmitting axial push and pull, so a tool, camera or wiping pad at the tip can be aimed inside a confined cavity. The free core lets a medium, instrument or another tendon pass through the same brick.

Mechanism. Shortening one backbone while paying out its neighbour forces the elastic strips onto a circular arc whose radius follows the applied strain, and the segment's overall length is unchanged, unlike tube-sliding probes that must change exposed length to change curvature. Because the backbones carry load axially in both senses, the same envelope pulls larger tip loads than a concentric-tube probe, and the surgical literature's stated cost is simply a larger diameter. The characteristic failure mode is loss of wire tension: slack tendons introduce hysteresis that dominates tooltip pose until it is compensated.

Scale: organism 10 to 50 mm; proposed brick 50 to 150 mm.

References:
- Snake-Like Robots for Minimally Invasive, Single Port, and Intraluminal Surgeries (2019), doi:10.1142/9789813232266_0008
- A Data-Driven Model with Hysteresis Compensation for I2RIS Robot (2023), arXiv:2303.05704

Notes. REGISTRY: candidate source card for the empty `route` family (intersegmental muscle bands) - the push-pull channel layout and the positive-tension invariant are routing facts, not segment facts. OVERLAP: same bending-chain neighbourhood as blk_log_spiral (SpiRobs) and blk_beaded_string, but this is NOT jamming: curvature is set by commanded strain in antagonistic members, so it should stay a distinct brick. arXiv 2303.05704 is cited for the hysteresis constraint only - wire-driven snake bending needs tension-state compensation, and their model reaches 0.4 deg accuracy on a 2-DOF intraocular probe (60%/70% improvement in yaw/pitch), which is the accuracy argument for keeping routing pretensioned. SCALES: no millimetres reported (the source's tube-diameter numeral sits in math mode and was stripped); bio_scale_mm is a snake vertebral/muscle-band segment from general morphology, print_scale_mm chosen as one printed bending segment plus end fittings inside a 150 mm print. PRINTING: no print evidence of any kind in this seed; a built multi-backbone transoral system and a built wire-driven probe are the physical precedents, and the printed analogue (3-4 PETG spring strips between printed end caps, TPU tendon channels) is conventional geometry. Other architectures the chapter names as alternatives worth a later seed: wire-actuated spherical spacers and disks, sliding hemispherical links, wire-compressed cams, linkages and a discrete transmission listed only as 'interlocking joints'.
