---
id: blk_actively_retractable_setae_friction_gate
name: Actively retractable setae friction gate
organism: Lumbricus terrestris (earthworm), replicated in printed robots
structure: The same per-segment setae, but the worm's body-wall muscle protracts and
  retracts them, so a segment can present bare cuticle or a bed of stiff bristles
  on command. In the printed versions the bristles are mounted so the body can pull
  them off the surface (Das 'Version 2.0, retractable setae'); Ge replicated protrude/retract
  with pneumatic actuators inside 3D-printed casings.
function: 'Lets the animal choose when to grip: a protruded band anchors a segment
  so the next one can be pulled forward, a retracted band lets that segment slide.
  On a gripper it is a bristle pad that can be switched off while the finger is placed
  and switched on to hold or rake.'
mechanism: 'Protrusion changes how deeply the angled bristles engage the surface,
  so the friction coefficient steps between an anchored state and a low-friction state
  at constant supply pressure; with the friction map rather than the wave direction
  as the command, the same hardware crawls forwards and backwards (Ge). Das found
  the gate is worth its plumbing only when its timing matches the peristaltic wave
  (0.167-0.23 Hz): uncoordinated, active friction modulation lost to the passive band.'
bio_scale_mm:
- 3.0
- 10.0
print_scale_mm:
- 30.0
- 70.0
fdm_evidence: []
other_print_evidence:
- Electronics-free peristaltic module with retractable setae (Version 2.0), entirely
  3D printed including the integrated pneumatic logic gates, process/filament not
  stated, Das 2026
- Pneumatically driven segments with setae replication in 3D-printed casings, process/filament
  not stated, Ge 2019
actuation:
- pneumatic
parameters:
- name: seta protrusion stroke
  min: 1
  max: 5
  unit: mm
  note: sources describe protrusion/retraction without a stroke; range proposed for
    a printed gate
- name: engagement (switching) pressure
  min: 1.5
  max: 1.75
  unit: bar
  note: PLG switching pressures of the printed robot that drives the setae, Das 2026
- name: segments per travelling wave
  min: 3
  max: 4
  unit: count
  note: NWP3 / NWP4 / IWP4 configurations, Das 2026
- name: onboard signal tube length
  min: 310
  max: 310
  unit: mm
  note: ring-oscillator total held fixed in Das 2026; sets delay and therefore gate
    timing
- name: gate cycle frequency
  min: 0.167
  max: 0.23
  unit: Hz
  note: measured oscillation rates, Das 2026
- name: seta length
  min: 1.5
  max: 6
  unit: mm
  note: not source-reported; proposed for FDM
- name: seta diameter
  min: 0.4
  max: 2
  unit: mm
  note: 0.4 mm is the seed's smallest printed bristle feature (Hao 2020, resin), also
    the FDM nozzle floor
- name: friction ratio to be gated
  min: 0.48
  max: 1.02
  unit: '-'
  note: mu between the two substrates the gate must span, Das 2026
references:
- doi: 10.1038/s44182-026-00100-4
  arxiv: null
  title: Locomotion analysis of a 3D printed electronics-free peristaltic soft robot
  year: 2026
  resolved: true
- doi: 10.1088/1748-3190/aae7bb
  arxiv: null
  title: An earthworm-inspired friction-controlled soft robot capable of bidirectional
    locomotion
  year: 2019
  resolved: true
tags:
- lock
- brush
- capture
- clean
confidence: 0.55
status: verified
restricted: false
notes: 'OVERLAP: same brick slot as pad_bristle, and shares the bristle geometry of
  the companion ''Earthworm retrorse setae band'' card; the new content is the gate
  itself - no brick in the current library switches its bristles between engaged and
  disengaged (pad_scales and pad_bristle are fixed geometry), so this sits across
  the ''bristle and comb arrays'' and ''lock and hold'' classes. CHOSEN PRINT SCALE:
  30-70 mm, a fingertip pad thick enough to cast a retraction chamber and still be
  stiff in the out-of-plane direction. WHY CONFIDENCE IS ONLY 0.55: the bristles print
  fine, but the engagement depends on a small stroke of a compliant lever or bulging
  chamber, and the two sources that made it work used integrated pneumatic logic in
  a body built around that plumbing; a cobot finger has no such pressure budget, and
  Das''s own result is that an untimed gate is worse than no gate. A tendon-driven
  gate (via the existing route and spool bricks) would suit our gripper better than
  the pneumatic versions in the sources, but no source here built a tendon setae gate,
  so actuation lists only what the sources used. No source names a filament process,
  so fdm_evidence stays empty.'
provenance:
  query: bristlebot printed bristles locomotion
  seed: s089
  source: s2
  worker: s089
  batch: 1
---

# Actively retractable setae friction gate

Organism: Lumbricus terrestris (earthworm), replicated in printed robots.

Structure. The same per-segment setae, but the worm's body-wall muscle protracts and retracts them, so a segment can present bare cuticle or a bed of stiff bristles on command. In the printed versions the bristles are mounted so the body can pull them off the surface (Das 'Version 2.0, retractable setae'); Ge replicated protrude/retract with pneumatic actuators inside 3D-printed casings.

Function. Lets the animal choose when to grip: a protruded band anchors a segment so the next one can be pulled forward, a retracted band lets that segment slide. On a gripper it is a bristle pad that can be switched off while the finger is placed and switched on to hold or rake.

Mechanism. Protrusion changes how deeply the angled bristles engage the surface, so the friction coefficient steps between an anchored state and a low-friction state at constant supply pressure; with the friction map rather than the wave direction as the command, the same hardware crawls forwards and backwards (Ge). Das found the gate is worth its plumbing only when its timing matches the peristaltic wave (0.167-0.23 Hz): uncoordinated, active friction modulation lost to the passive band.

Scale: organism 3 to 10 mm; proposed brick 30 to 70 mm.

Other print evidence (not FDM):
- Electronics-free peristaltic module with retractable setae (Version 2.0), entirely 3D printed including the integrated pneumatic logic gates, process/filament not stated, Das 2026
- Pneumatically driven segments with setae replication in 3D-printed casings, process/filament not stated, Ge 2019

References:
- Locomotion analysis of a 3D printed electronics-free peristaltic soft robot (2026), doi:10.1038/s44182-026-00100-4
- An earthworm-inspired friction-controlled soft robot capable of bidirectional locomotion (2019), doi:10.1088/1748-3190/aae7bb

Notes. OVERLAP: same brick slot as pad_bristle, and shares the bristle geometry of the companion 'Earthworm retrorse setae band' card; the new content is the gate itself - no brick in the current library switches its bristles between engaged and disengaged (pad_scales and pad_bristle are fixed geometry), so this sits across the 'bristle and comb arrays' and 'lock and hold' classes. CHOSEN PRINT SCALE: 30-70 mm, a fingertip pad thick enough to cast a retraction chamber and still be stiff in the out-of-plane direction. WHY CONFIDENCE IS ONLY 0.55: the bristles print fine, but the engagement depends on a small stroke of a compliant lever or bulging chamber, and the two sources that made it work used integrated pneumatic logic in a body built around that plumbing; a cobot finger has no such pressure budget, and Das's own result is that an untimed gate is worse than no gate. A tendon-driven gate (via the existing route and spool bricks) would suit our gripper better than the pneumatic versions in the sources, but no source here built a tendon setae gate, so actuation lists only what the sources used. No source names a filament process, so fdm_evidence stays empty.
