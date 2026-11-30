---
id: blk_hair_clip_kinked_ribbon_snap_through
name: Hair clip kinked ribbon snap-through
organism: none (engineered hair clip mechanism; the robots it drives are carangiform
  fish undulation models)
structure: A thin elastic ribbon with a kink whose two extremities are pinned together,
  so it rests in either of two mirrored curved states, exactly like a snap hair clip.
  The generalized version studies several kinks along one ribbon with both ends joined.
function: In the fish robots it turns a slow, small input (a pressure pulse or a motor
  oscillation) into a fast large-amplitude flip of the body segment, giving thrust
  without a stiff transmission.
mechanism: Bending energy accumulates in the two kinked legs as the pinned ends are
  pushed together; past a critical end-shortening the middle segment jumps to the
  mirrored curvature and releases the stored energy in a snap. Each state is stable
  at zero power, so the same ribbon is both actuator amplifier and latch. Static and
  dynamic models were validated experimentally, and the motor-driven version reached
  2.03 body lengths per second at 3 Hz with 245.66 mN thrust.
bio_scale_mm:
- 190.0
- 210.0
print_scale_mm:
- 40.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- servo
- pneumatic
parameters:
- name: ribbon length
  min: 40
  max: 120
  unit: mm
  note: proposed print range, shrunk from the reported robot body length of 190-210
    mm
- name: ribbon width
  min: 8
  max: 30
  unit: mm
  note: proposed; sets snap energy at fixed thickness
- name: ribbon thickness
  min: 1.2
  max: 3
  unit: mm
  note: proposed for PETG at 0.4 mm nozzle; source gives no thickness in the abstract
- name: kink angle
  min: 60
  max: 140
  unit: deg
  note: proposed; controls the two stable tip separation and snap load
- name: number of kinks
  min: 1
  max: 3
  unit: count
  note: abstract refers to a generalized HCM, kink count not stated
- name: end pin diameter
  min: 2
  max: 6
  unit: mm
  note: proposed; the two extremities are pinned together in the source definition
- name: drive frequency
  min: 3
  max: 3
  unit: Hz
  note: reported operating point of the untethered motor-driven robot
- name: peak thrust
  min: 245.66
  max: 245.66
  unit: mN
  note: reported for the motor-driven fish, a performance figure not a geometry
references:
- doi: 10.1038/s44182-025-00053-0
  arxiv: null
  title: Designing novel carangiform fish robots with undulating hair clip mechanisms
  year: 2026
  resolved: true
tags:
- lock
- stiffen
- capture
- grasp
confidence: 0.8
status: verified
restricted: false
notes: 'Overlap: blk_bistable_snap_through_wrist_orientation and blk_series_bistable_arches_with_negative_stiffness
  are the same two-state snap latch; this adds a curved-ribbon geometry with measured
  dynamics (3 Hz, 245.66 mN, cost of transport 5.14, 3.89% efficiency, 2.03 BL/s)
  that no existing bistable card carries, plus a 40% speed gain over the previous
  record swimmer as the amplification argument. bio_scale_mm is derived from the abstract''s
  own numbers (26.54 cm/s at 1.40 BL/s and 42.6 cm/s at 2.03 BL/s give 190 mm and
  210 mm body lengths); it is a robot, not an organism. print_scale_mm is that mechanism
  scaled to a finger segment or wrist latch inside the 5-150 mm band. The abstract
  does not state a printing process, so both evidence lists stay empty and confidence
  rests on the mechanical argument that a 1.2-3 mm kinked ribbon with pinned ends
  prints as one PETG part - the PETG snap ribbon brief-02 gap 5 asks for. Actuation
  includes pneumatic only because the source''s tethered fish used it; the promotable
  path is servo or passive. No embedded instructions in the source.'
provenance:
  query: 3D printed bistable beam snap-through PETG
  seed: t019
  source: openalex
  worker: t019
  batch: 2
---

# Hair clip kinked ribbon snap-through

Organism: none (engineered hair clip mechanism; the robots it drives are carangiform fish undulation models).

Structure. A thin elastic ribbon with a kink whose two extremities are pinned together, so it rests in either of two mirrored curved states, exactly like a snap hair clip. The generalized version studies several kinks along one ribbon with both ends joined.

Function. In the fish robots it turns a slow, small input (a pressure pulse or a motor oscillation) into a fast large-amplitude flip of the body segment, giving thrust without a stiff transmission.

Mechanism. Bending energy accumulates in the two kinked legs as the pinned ends are pushed together; past a critical end-shortening the middle segment jumps to the mirrored curvature and releases the stored energy in a snap. Each state is stable at zero power, so the same ribbon is both actuator amplifier and latch. Static and dynamic models were validated experimentally, and the motor-driven version reached 2.03 body lengths per second at 3 Hz with 245.66 mN thrust.

Scale: organism 190 to 210 mm; proposed brick 40 to 120 mm.

References:
- Designing novel carangiform fish robots with undulating hair clip mechanisms (2026), doi:10.1038/s44182-025-00053-0

Notes. Overlap: blk_bistable_snap_through_wrist_orientation and blk_series_bistable_arches_with_negative_stiffness are the same two-state snap latch; this adds a curved-ribbon geometry with measured dynamics (3 Hz, 245.66 mN, cost of transport 5.14, 3.89% efficiency, 2.03 BL/s) that no existing bistable card carries, plus a 40% speed gain over the previous record swimmer as the amplification argument. bio_scale_mm is derived from the abstract's own numbers (26.54 cm/s at 1.40 BL/s and 42.6 cm/s at 2.03 BL/s give 190 mm and 210 mm body lengths); it is a robot, not an organism. print_scale_mm is that mechanism scaled to a finger segment or wrist latch inside the 5-150 mm band. The abstract does not state a printing process, so both evidence lists stay empty and confidence rests on the mechanical argument that a 1.2-3 mm kinked ribbon with pinned ends prints as one PETG part - the PETG snap ribbon brief-02 gap 5 asks for. Actuation includes pneumatic only because the source's tethered fish used it; the promotable path is servo or passive. No embedded instructions in the source.
