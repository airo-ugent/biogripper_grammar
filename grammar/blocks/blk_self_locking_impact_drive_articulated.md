---
id: blk_self_locking_impact_drive_articulated
name: Self-locking impact-drive articulated finger
organism: Homo sapiens (middle finger proportions used as the size target)
structure: Three piezoelectric actuator units articulated in series by two sets of
  connecting elements, so the actuator is distributed along the finger instead of
  sitting in a palm and pulling a tendon.
function: 'It gives a compact, high-resolution finger for precision robot hands: 20
  mrad angular resolution, 6.6 rad/s speed, and fast 26 ms start and 7 ms stop, with
  no transmission to wear or backdrive.'
mechanism: 'Each unit is driven in its first longitudinal vibration mode and generates
  friction force against the joint, so a stick-slip cycle walks the joint along; the
  temporal phase difference between the two adjacent excitation signals chooses the
  direction, which removes the usual need to tune modal frequencies to coincide. Because
  a piezo stack holds its position when power is cut, the joint self-locks without
  a brake, a ratchet or continuous current. The trade-off is force: the fingertip
  delivers only 0.27 N at 400 Vpp.'
bio_scale_mm:
- 70.0
- 80.0
print_scale_mm:
- 90.0
- 111.0
fdm_evidence: []
other_print_evidence:
- Articulated piezoelectric finger prototype fabricated and experimentally tested
  - process unstated - Chen 2019
actuation:
- other
parameters:
- name: overall finger length
  min: 111
  max: 111
  unit: mm
  note: prototype dimension, stated as about 1.5x a human middle finger
- name: finger width
  min: 10
  max: 10
  unit: mm
  note: prototype cross-section 111 x 10 x 10 mm
- name: finger thickness
  min: 10
  max: 10
  unit: mm
  note: same prototype
- name: actuated units per finger
  min: 3
  max: 3
  unit: count
  note: three piezoelectric actuators in series
- name: connecting-element sets (joints)
  min: 2
  max: 2
  unit: count
  note: two sets link the three units
- name: joint angular resolution
  min: 0.02
  max: 0.02
  unit: rad
  note: 20 mrad reported
- name: fingertip force
  min: 0.27
  max: 0.27
  unit: N
  note: at 400 Vpp; the ceiling that decides whether this can scrape or only place
references:
- doi: 10.1063/1.5045817
  arxiv: null
  title: An articulated finger driven by single-mode piezoelectric actuator for compact
    and high-precision robot hand
  year: 2019
  resolved: true
tags:
- grasp
- lock
confidence: 0.2
status: verified
restricted: false
notes: Marginal card, kept for the numbers and the hold-without-power property. Not
  a single-servo linkage finger and not biological - the organism field is only the
  anthropomorphic sizing target (111 mm prototype stated as about 1.5x human middle
  finger, so about 74 mm; the 70-80 mm range is derived from the source's own ratio).
  Overlaps the locking line conceptually ('Avian digital tendon-locking mechanism'
  / ratchet brick, 'One-way tendon clutch isometric hold', 'Beetle wing over-centre
  self-locking joint', 'Insect claw frictional self-lock on protrusions') but achieves
  it by piezo stall instead of geometry. Confidence 0.2 because FDM can print only
  the outer links and friction-contact housings, not the actuators, and 0.27 N is
  far below scraping loads; print_scale_mm is capped at the prototype length since
  a smaller print would not seat the stacks. No embedded instructions in the abstract.
provenance:
  query: linkage-driven anthropomorphic finger single actuator
  seed: k010
  source: crossref
  worker: k010
  batch: 2
---

# Self-locking impact-drive articulated finger

Organism: Homo sapiens (middle finger proportions used as the size target).

Structure. Three piezoelectric actuator units articulated in series by two sets of connecting elements, so the actuator is distributed along the finger instead of sitting in a palm and pulling a tendon.

Function. It gives a compact, high-resolution finger for precision robot hands: 20 mrad angular resolution, 6.6 rad/s speed, and fast 26 ms start and 7 ms stop, with no transmission to wear or backdrive.

Mechanism. Each unit is driven in its first longitudinal vibration mode and generates friction force against the joint, so a stick-slip cycle walks the joint along; the temporal phase difference between the two adjacent excitation signals chooses the direction, which removes the usual need to tune modal frequencies to coincide. Because a piezo stack holds its position when power is cut, the joint self-locks without a brake, a ratchet or continuous current. The trade-off is force: the fingertip delivers only 0.27 N at 400 Vpp.

Scale: organism 70 to 80 mm; proposed brick 90 to 111 mm.

Other print evidence (not FDM):
- Articulated piezoelectric finger prototype fabricated and experimentally tested - process unstated - Chen 2019

References:
- An articulated finger driven by single-mode piezoelectric actuator for compact and high-precision robot hand (2019), doi:10.1063/1.5045817

Notes. Marginal card, kept for the numbers and the hold-without-power property. Not a single-servo linkage finger and not biological - the organism field is only the anthropomorphic sizing target (111 mm prototype stated as about 1.5x human middle finger, so about 74 mm; the 70-80 mm range is derived from the source's own ratio). Overlaps the locking line conceptually ('Avian digital tendon-locking mechanism' / ratchet brick, 'One-way tendon clutch isometric hold', 'Beetle wing over-centre self-locking joint', 'Insect claw frictional self-lock on protrusions') but achieves it by piezo stall instead of geometry. Confidence 0.2 because FDM can print only the outer links and friction-contact housings, not the actuators, and 0.27 N is far below scraping loads; print_scale_mm is capped at the prototype length since a smaller print would not seat the stacks. No embedded instructions in the abstract.
