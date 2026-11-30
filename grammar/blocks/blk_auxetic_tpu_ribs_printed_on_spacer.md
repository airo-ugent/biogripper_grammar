---
id: blk_auxetic_tpu_ribs_printed_on_spacer
name: Auxetic TPU ribs printed on spacer fabric
organism: None reported (re-entrant auxetic lattice printed onto a 3D spacer fabric;
  protective-textile engineering, no organism)
structure: Spacer fabric, that is two knit faces held apart by a monofilament pile,
  carrying a printed lattice of tilted polymer ribs bonded into and through the pile.
  Cloth and print act as one sandwich, typically under 9 mm thick in one layer.
function: In the source it is a protective liner (helmet-liner class) that takes compressive
  impacts and absorbs energy while the fabric face stays comfortable. For a gripper
  it is a conforming, cloth-backed compliance layer that presses a wipe evenly onto
  a curved surface.
mechanism: Compression rotates the tilted ribs, so tilt angle sets the load-deflection
  curve; the 45 degree tilt gave the best compressive and energy-absorption behaviour
  at 50 and 80 percent strain. The print actually bonds because the Z-axis distance
  is chosen so the strand merges into the 3D fabric instead of bridging above it.
  TPU beat PLA for this job, since the rib must flex with the pile rather than crack
  at the yarn contacts.
bio_scale_mm:
- 7.0
- 9.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence:
- Auxetic polymer lattice printed directly onto 3D spacer fabric on an entry-level
  FDM printer; TPU and PLA compared, Yu and Ke 2025
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: rib tilt angle
  min: 0
  max: 90
  unit: deg
  note: composites made at several tilting angles; 45 deg was best in compression
    and energy absorption
- name: one-layer composite thickness
  min: 7
  max: 9
  unit: mm
  note: below 9 mm overall, the 45 deg structure being about 7 mm
- name: compressive strain tested
  min: 50
  max: 80
  unit: '%'
  note: performance quoted at 50 and 80 percent strain
- name: print speed
  min: 30
  max: 40
  unit: mm/s
  note: from the printing-trial optimum
- name: extrusion temperature
  min: 215
  max: 220
  unit: C
  note: optimal range reported
- name: preheating temperature
  min: 209
  max: 209
  unit: C
  note: reported as about 209 C; the abstract does not say whether this is bed or
    nozzle-zone preheat
- name: Z-axis distance to fabric
  min: null
  max: null
  unit: mm
  note: called decisive for combining print with fabric while keeping spacer-fabric
    comfort; no number in the abstract
- name: filament
  min: null
  max: null
  unit: null
  note: TPU preferred over PLA for fabric composites
references:
- doi: 10.1108/ijcst-09-2024-0193
  arxiv: null
  title: Development and compressive performance study of 3D printing auxetic structure-Spacer
    fabric composites
  year: 2025
  resolved: true
tags:
- conform
- stiffen
- wipe
- clean
confidence: 0.8
status: verified
restricted: false
notes: Overlaps the pad_plain family auxetic entries (blk_auxetic_rib_conforming_contact_liner)
  and blk_honeycomb_core_with_jamming_fabric_plies, but adds printed-onto-cloth bonding
  evidence and the 45 deg tilt optimum with its process window. Abstract only, no
  full text for this hit, so the Z-distance optimum is unnamed and the preheat figure
  is ambiguous. No organism, so bio_scale_mm carries the source's own pad thickness
  (7-9 mm) as the functional-unit size.
provenance:
  query: 3D printed hook array fabric attachment
  seed: p009
  source: s2
  worker: p009
  batch: 3
---

# Auxetic TPU ribs printed on spacer fabric

Organism: None reported (re-entrant auxetic lattice printed onto a 3D spacer fabric; protective-textile engineering, no organism).

Structure. Spacer fabric, that is two knit faces held apart by a monofilament pile, carrying a printed lattice of tilted polymer ribs bonded into and through the pile. Cloth and print act as one sandwich, typically under 9 mm thick in one layer.

Function. In the source it is a protective liner (helmet-liner class) that takes compressive impacts and absorbs energy while the fabric face stays comfortable. For a gripper it is a conforming, cloth-backed compliance layer that presses a wipe evenly onto a curved surface.

Mechanism. Compression rotates the tilted ribs, so tilt angle sets the load-deflection curve; the 45 degree tilt gave the best compressive and energy-absorption behaviour at 50 and 80 percent strain. The print actually bonds because the Z-axis distance is chosen so the strand merges into the 3D fabric instead of bridging above it. TPU beat PLA for this job, since the rib must flex with the pile rather than crack at the yarn contacts.

Scale: organism 7 to 9 mm; proposed brick 40 to 90 mm.

FDM evidence:
- Auxetic polymer lattice printed directly onto 3D spacer fabric on an entry-level FDM printer; TPU and PLA compared, Yu and Ke 2025

References:
- Development and compressive performance study of 3D printing auxetic structure-Spacer fabric composites (2025), doi:10.1108/ijcst-09-2024-0193

Notes. Overlaps the pad_plain family auxetic entries (blk_auxetic_rib_conforming_contact_liner) and blk_honeycomb_core_with_jamming_fabric_plies, but adds printed-onto-cloth bonding evidence and the 45 deg tilt optimum with its process window. Abstract only, no full text for this hit, so the Z-distance optimum is unnamed and the preheat figure is ambiguous. No organism, so bio_scale_mm carries the source's own pad thickness (7-9 mm) as the functional-unit size.
