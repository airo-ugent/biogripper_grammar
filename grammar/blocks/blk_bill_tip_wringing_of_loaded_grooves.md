---
id: blk_bill_tip_wringing_of_loaded_grooves
name: Bill-tip wringing of loaded grooves
organism: Trochilidae (hummingbirds), including Amazilia cyanifrons (indigo-capped
  hummingbird)
structure: 'A fluid-handling pair rather than a single part: a bill whose tips and
  base open out of phase, and a tongue base carrying flexible flaps that sweep the
  floor of the mouth, with the tips forming a narrow squeeze collar around the grooved
  tongue.'
function: 'Moves the captured liquid from the trap to the throat, which is the second
  half of the job and the half a gripper needs to release cleaning fluid or wipe a
  probe at the bottom of a crevice. Three complementary actions: distal wringing,
  tongue raking, basal expansion.'
mechanism: On protrusion the bill opens only at its tips and just enough for the tongue
  to squeeze past, so the tips compress it dorsoventrally and wring fluid out of the
  grooves where the intraoral capacity is smallest; on retraction the tips are held
  wider so the loaded trap can pass. The tongue base then rakes the liquid pooled
  in the mouth toward the throat with its flexible flaps, while the base of the bill
  stays open, phase-shifted from the tip, to make room. Transport in the sealed part
  of the channel is a combination of pressure-driven Poiseuille flow and wall-motion-driven
  Couette flow.
bio_scale_mm:
- 1.0
- 6.0
print_scale_mm:
- 10.0
- 25.0
fdm_evidence: []
other_print_evidence: []
actuation:
- host_jaw
- servo
- passive
parameters:
- name: protrusion gape (squeeze aperture)
  min: 0.5
  max: 2
  unit: mm
  note: bill opened only at the tip and only enough for the tongue to squeeze past
    (PNAS 2011)
- name: retraction to protrusion gape ratio
  min: 1.2
  max: 3
  unit: ratio
  note: PNAS 2011 reports the gape is wider while the loaded tongue is retracted but
    gives no number; range is my proposal
- name: tip to base opening phase offset
  min: 0.1
  max: 0.5
  unit: fraction of cycle
  note: JEB 2023 reports phase-shifted tip and base opening; no value in the abstract,
    range is my proposal
- name: collar radial interference on the probe
  min: 0.2
  max: 0.6
  unit: mm
  note: design proposal for a squeeze-off seal where a TPU collar lips a grooved probe
- name: wringing stroke length
  min: 5
  max: 15
  unit: mm
  note: 'bio: wringing occurs near the bill tip where intraoral capacity drops (JEB
    2023)'
- name: rake flap height at the probe base
  min: 2
  max: 6
  unit: mm
  note: 'bio: flexible tongue-base flaps sweep the pooled liquid; JEB 2023 gives no
    dimension'
- name: cycle rate
  min: 1
  max: 17
  unit: Hz
  note: bio about 17 Hz licking (PNAS 2011)
references:
- doi: 10.1242/jeb.245074
  arxiv: null
  title: 'Nectar feeding beyond the tongue: hummingbirds drink using phase-shifted
    bill opening, flexible tongue flaps and wringing at the tips'
  year: 2023
  resolved: true
- doi: 10.1073/pnas.1016944108
  arxiv: null
  title: The hummingbird tongue is a fluid trap, not a capillary tube
  year: 2011
  resolved: true
- doi: 10.1098/rsif.2024.0286
  arxiv: null
  title: Upper bill bending as an adaptation for nectar feeding in hummingbirds
  year: 2024
  resolved: true
tags:
- wipe
- clean
- capture
- reach
confidence: 0.7
status: verified
restricted: false
notes: 'This is the unload half of the hummingbird cycle and the most directly printable
  of the seed: a compliant grooved probe run through a squeeze-off collar strips its
  load where the gripper wants it deposited, and the same collar cleans the probe
  on the way back out. Overlaps: ''Bristle seal with sliding membrane wiper'' is the
  closest existing brick (a sliding wiper stripping a shaft), then ''Giraffe tongue
  licking wipe stroke'' and ''Sloth forelimb footpad wipe'' for the wipe stroke, ''Concentric
  sliding-spring tongue sheaths'' and ''Retractable anti-buckling sheath'' for a sheath
  riding a slender probe, ''Beak pinch-and-draw fibre stripping tomia'' for a pinch-and-draw
  stroke, and cards 1 and 3 above for the loading half. Highest confidence in this
  batch because the mechanism is a squeeze seal rather than a capillary effect: jaw
  closing already provides the stroke and the interference fit, so host_jaw is the
  primary actuation with servo as an alternative if the collar must actuate independently
  of grip. Risk: a wringing seal needs the probe lubricated and the lips aligned,
  so expect fluid-dependence in the release rate and possible media smearing at the
  collar mouth. print_scale_mm (10 to 25 mm collar) is my proposal; no source built
  one. The 2014 UConn dissertation (chapter 4, bill tip mechanics and internal structures
  that offload nectar) matches this card but its hit carries no DOI or arXiv id, so
  the schema anyOf forbids citing it here.'
provenance:
  query: hummingbird tongue fluid trapping
  seed: r142
  source: openalex
  worker: r142
  batch: 2
---

# Bill-tip wringing of loaded grooves

Organism: Trochilidae (hummingbirds), including Amazilia cyanifrons (indigo-capped hummingbird).

Structure. A fluid-handling pair rather than a single part: a bill whose tips and base open out of phase, and a tongue base carrying flexible flaps that sweep the floor of the mouth, with the tips forming a narrow squeeze collar around the grooved tongue.

Function. Moves the captured liquid from the trap to the throat, which is the second half of the job and the half a gripper needs to release cleaning fluid or wipe a probe at the bottom of a crevice. Three complementary actions: distal wringing, tongue raking, basal expansion.

Mechanism. On protrusion the bill opens only at its tips and just enough for the tongue to squeeze past, so the tips compress it dorsoventrally and wring fluid out of the grooves where the intraoral capacity is smallest; on retraction the tips are held wider so the loaded trap can pass. The tongue base then rakes the liquid pooled in the mouth toward the throat with its flexible flaps, while the base of the bill stays open, phase-shifted from the tip, to make room. Transport in the sealed part of the channel is a combination of pressure-driven Poiseuille flow and wall-motion-driven Couette flow.

Scale: organism 1 to 6 mm; proposed brick 10 to 25 mm.

References:
- Nectar feeding beyond the tongue: hummingbirds drink using phase-shifted bill opening, flexible tongue flaps and wringing at the tips (2023), doi:10.1242/jeb.245074
- The hummingbird tongue is a fluid trap, not a capillary tube (2011), doi:10.1073/pnas.1016944108
- Upper bill bending as an adaptation for nectar feeding in hummingbirds (2024), doi:10.1098/rsif.2024.0286

Notes. This is the unload half of the hummingbird cycle and the most directly printable of the seed: a compliant grooved probe run through a squeeze-off collar strips its load where the gripper wants it deposited, and the same collar cleans the probe on the way back out. Overlaps: 'Bristle seal with sliding membrane wiper' is the closest existing brick (a sliding wiper stripping a shaft), then 'Giraffe tongue licking wipe stroke' and 'Sloth forelimb footpad wipe' for the wipe stroke, 'Concentric sliding-spring tongue sheaths' and 'Retractable anti-buckling sheath' for a sheath riding a slender probe, 'Beak pinch-and-draw fibre stripping tomia' for a pinch-and-draw stroke, and cards 1 and 3 above for the loading half. Highest confidence in this batch because the mechanism is a squeeze seal rather than a capillary effect: jaw closing already provides the stroke and the interference fit, so host_jaw is the primary actuation with servo as an alternative if the collar must actuate independently of grip. Risk: a wringing seal needs the probe lubricated and the lips aligned, so expect fluid-dependence in the release rate and possible media smearing at the collar mouth. print_scale_mm (10 to 25 mm collar) is my proposal; no source built one. The 2014 UConn dissertation (chapter 4, bill tip mechanics and internal structures that offload nectar) matches this card but its hit carries no DOI or arXiv id, so the schema anyOf forbids citing it here.
