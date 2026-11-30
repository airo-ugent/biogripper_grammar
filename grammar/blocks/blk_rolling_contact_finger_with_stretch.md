---
id: blk_rolling_contact_finger_with_stretch
name: Rolling-contact finger with stretch-driven elastic members
organism: Homo sapiens (finger joints, whose rotational axes migrate through flexion)
structure: An anthropomorphic finger of rigid phalanges joined by rolling-contact
  joints, with two tendon drives routed through the segments and springs or elastic
  members that stretch as the finger flexes.
function: It reproduces natural finger motion with a compact, low-cost, lightweight
  build, and the authors report it reaching a wide workspace while doing both delicate
  and forceful tasks.
mechanism: Rolling contact replaces a pinned hinge, so the joint centre moves along
  an arc the way a biological joint axis shifts, which keeps the tendon moment arms
  closer to constant through flexion. The two antagonistic tendons drive flexion and
  extension while the stretch-driven elastic members store energy and synchronise
  the joints, so control stays simple - position mode or force mode, with a digital
  twin used to check the kinematic and dynamic model. Synchronised joint movement
  is what the authors credit for fine-motor capability.
bio_scale_mm:
- 70.0
- 100.0
print_scale_mm:
- 80.0
- 120.0
fdm_evidence: []
other_print_evidence:
- Anthropomorphic finger designed in CAD and fabricated by rapid prototyping - process
  and material not stated - Chungsangsatiporn 2023 (Chulalongkorn thesis)
actuation:
- tendon
- passive
parameters:
- name: tendon drives per finger
  min: 2
  max: 2
  unit: count
  note: dual tendon drives (antagonistic)
- name: rolling-contact joint arc radius
  min: null
  max: null
  unit: mm
  note: not reported; set as a fraction of phalanx length to place the migrating axis
    where a human joint puts it
- name: passive elastic member stretch
  min: null
  max: null
  unit: '% strain'
  note: stretch-driven return; the abstract gives no strain range
- name: phalanx length
  min: 25
  max: 40
  unit: mm
  note: proposed template range only - source reports no dimensions
- name: tendon routing moment arm
  min: null
  max: null
  unit: mm
  note: not reported; this is the parameter the rolling contact is meant to hold roughly
    constant
references:
- doi: 10.58837/chula.the.2023.850
  arxiv: null
  title: Design and fabrication of an anthropomorphic robotic finger with dual tendon
    drives and passive stretch-driven elastic members
  year: null
  resolved: true
tags:
- grasp
- wrap
- conform
confidence: 0.7
status: verified
restricted: false
notes: 'Overlaps the existing rolling-contact line: ''Compliant rolling-contact finger
  joint'', ''Cable-tensioned rolling-contact joint'', ''Interphalangeal rolling-and-gliding
  condyle'' and the rolling_contact segment template. New content is the pairing of
  rolling contact with stretch-driven elastic members as the joint synchroniser, plus
  the claim that rapid prototyping achieved it. Year is null because Crossref returns
  none for this repository record. bio_scale_mm assumed human finger; print_scale_mm
  80-120 mm matches a full printed finger segment chain, and the 25-40 mm phalanx
  range is my proposal, not the source. The thesis says ''rapid prototyping'' without
  naming a process, so it sits in other_print_evidence and not in fdm_evidence. No
  embedded instructions found in any fetched text in this session.'
provenance:
  query: linkage-driven anthropomorphic finger single actuator
  seed: k010
  source: crossref
  worker: k010
  batch: 2
---

# Rolling-contact finger with stretch-driven elastic members

Organism: Homo sapiens (finger joints, whose rotational axes migrate through flexion).

Structure. An anthropomorphic finger of rigid phalanges joined by rolling-contact joints, with two tendon drives routed through the segments and springs or elastic members that stretch as the finger flexes.

Function. It reproduces natural finger motion with a compact, low-cost, lightweight build, and the authors report it reaching a wide workspace while doing both delicate and forceful tasks.

Mechanism. Rolling contact replaces a pinned hinge, so the joint centre moves along an arc the way a biological joint axis shifts, which keeps the tendon moment arms closer to constant through flexion. The two antagonistic tendons drive flexion and extension while the stretch-driven elastic members store energy and synchronise the joints, so control stays simple - position mode or force mode, with a digital twin used to check the kinematic and dynamic model. Synchronised joint movement is what the authors credit for fine-motor capability.

Scale: organism 70 to 100 mm; proposed brick 80 to 120 mm.

Other print evidence (not FDM):
- Anthropomorphic finger designed in CAD and fabricated by rapid prototyping - process and material not stated - Chungsangsatiporn 2023 (Chulalongkorn thesis)

References:
- Design and fabrication of an anthropomorphic robotic finger with dual tendon drives and passive stretch-driven elastic members (None), doi:10.58837/chula.the.2023.850

Notes. Overlaps the existing rolling-contact line: 'Compliant rolling-contact finger joint', 'Cable-tensioned rolling-contact joint', 'Interphalangeal rolling-and-gliding condyle' and the rolling_contact segment template. New content is the pairing of rolling contact with stretch-driven elastic members as the joint synchroniser, plus the claim that rapid prototyping achieved it. Year is null because Crossref returns none for this repository record. bio_scale_mm assumed human finger; print_scale_mm 80-120 mm matches a full printed finger segment chain, and the 25-40 mm phalanx range is my proposal, not the source. The thesis says 'rapid prototyping' without naming a process, so it sits in other_print_evidence and not in fdm_evidence. No embedded instructions found in any fetched text in this session.
