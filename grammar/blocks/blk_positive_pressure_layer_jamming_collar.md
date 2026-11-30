---
id: blk_positive_pressure_layer_jamming_collar
name: Positive-pressure layer-jamming collar
organism: None named by the sources (inflated beam and vine-inspired growing robots;
  plant tip growth is the stated lineage but no species is given); the 'virtual joint'
  is analogous to a vertebral segment braced by muscle, and the Armadillo xenarthral
  vertebral stiffening card is the closest organic relative - analogy is mine
structure: A row of short jamming collars spaced along a soft beam, each a stack of
  laminae or pressurised chambers inside the body, squeezed together by POSITIVE air
  pressure instead of vacuum. In the source, passive valves with no external wiring
  are opened by an electromagnet carried on a carriage that travels inside the beam;
  the vine-robot relative replaces the laminae with symmetrically distributed local
  chambers at each joint module.
function: It stops an inflatable arm from buckling at an unwanted point and lets the
  designer choose where the arm bends, so a soft beam can carry a cantilevered load
  and change its kinematics while working. For this gripper it is a compliant wrist
  that turns rigid exactly where the tool must push, scrape or hold a payload, while
  the rest of the body stays soft.
mechanism: Positive pressure pushes the stacked laminae together; friction between
  them resists relative sliding, so that collar's bending stiffness jumps while its
  neighbours stay compliant. Stiffening some collars and not others creates relocatable
  'virtual joints'; stiffening many at once gives global rigidity and a longer unsupported
  reach. Because the valves are passive and powered from a moving internal carriage
  rather than from wiring, the number of independently addressable stiffening points
  scales with beam length.
bio_scale_mm:
- 20.0
- 40.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- pneumatic
- tendon
- other
parameters:
- name: collar_count
  min: 2
  max: 8
  unit: count
  note: '''multiple layer jamming elements'', scalable to long beams in the source;
    count itself not given'
- name: collar_length
  min: 15
  max: 40
  unit: mm
  note: proposal - a discrete stiffening pitch that leaves soft hinge zones between
    collars
- name: laminae_per_collar
  min: 3
  max: 12
  unit: count
  note: proposal from the layer-jamming family; more plies give a larger stiffness
    jump
- name: lamina_thickness
  min: 0.6
  max: 1.6
  unit: mm
  note: proposal; three perimeter walls of TPU or a PETG shim
- name: chamber_pressure
  min: null
  max: null
  unit: kPa
  note: '''moderate pressure'' for eversion and ''pressure-tunable'' stiffness per
    the vine-robot abstract; no number available to me'
- name: free_space_payload
  min: 0
  max: 202
  unit: g
  note: demonstrated payload transport of the reconfigurable-pneumatic-joint vine
    robot, useful sizing target for one stiffened wrist collar
references:
- doi: 10.1109/icra40945.2020.9197237
  arxiv: '2002.04728'
  title: Dynamically Reconfigurable Discrete Distributed Stiffness for Inflated Beam
    Robots
  year: 2020
  resolved: true
- doi: null
  arxiv: '2604.15907'
  title: A Reconfigurable Pneumatic Joint Enabling Localized Selective Stiffening
    and Shape Locking in Vine-Inspired Robots
  year: 2026
  resolved: true
tags:
- stiffen
- lock
- reach
- conform
- grasp
confidence: 0.45
status: verified
restricted: false
notes: 'Two things worth stealing: stiffness switched by pushing AIR IN rather than
  pulling a vacuum (a gripper with onboard pneumatics needs no pump and no sealed
  TPU sheath), and discrete locally-addressable stiffening along one body instead
  of one global lock. The second source states its localized stiffening is comparable
  to layer jamming while growing continuously, and reports 202 g payload, so the chamber
  version may be the easier FDM print of the pair - no jamming media at all. Caveats:
  both are abstract-only (no text_file), no fabrication process or geometry is stated,
  so no print evidence is recorded and the ranges are template proposals; the electromagnet-actuated
  passive valves are not printable and I do not propose them as a brick. bio_scale_mm
  is my proposed collar size, not an organism dimension.'
provenance:
  query: tendon jamming
  seed: j004
  source: arxiv
  worker: j004
  batch: 3
---

# Positive-pressure layer-jamming collar

Organism: None named by the sources (inflated beam and vine-inspired growing robots; plant tip growth is the stated lineage but no species is given); the 'virtual joint' is analogous to a vertebral segment braced by muscle, and the Armadillo xenarthral vertebral stiffening card is the closest organic relative - analogy is mine.

Structure. A row of short jamming collars spaced along a soft beam, each a stack of laminae or pressurised chambers inside the body, squeezed together by POSITIVE air pressure instead of vacuum. In the source, passive valves with no external wiring are opened by an electromagnet carried on a carriage that travels inside the beam; the vine-robot relative replaces the laminae with symmetrically distributed local chambers at each joint module.

Function. It stops an inflatable arm from buckling at an unwanted point and lets the designer choose where the arm bends, so a soft beam can carry a cantilevered load and change its kinematics while working. For this gripper it is a compliant wrist that turns rigid exactly where the tool must push, scrape or hold a payload, while the rest of the body stays soft.

Mechanism. Positive pressure pushes the stacked laminae together; friction between them resists relative sliding, so that collar's bending stiffness jumps while its neighbours stay compliant. Stiffening some collars and not others creates relocatable 'virtual joints'; stiffening many at once gives global rigidity and a longer unsupported reach. Because the valves are passive and powered from a moving internal carriage rather than from wiring, the number of independently addressable stiffening points scales with beam length.

Scale: organism 20 to 40 mm; proposed brick 20 to 60 mm.

References:
- Dynamically Reconfigurable Discrete Distributed Stiffness for Inflated Beam Robots (2020), doi:10.1109/icra40945.2020.9197237
- A Reconfigurable Pneumatic Joint Enabling Localized Selective Stiffening and Shape Locking in Vine-Inspired Robots (2026), arXiv:2604.15907

Notes. Two things worth stealing: stiffness switched by pushing AIR IN rather than pulling a vacuum (a gripper with onboard pneumatics needs no pump and no sealed TPU sheath), and discrete locally-addressable stiffening along one body instead of one global lock. The second source states its localized stiffening is comparable to layer jamming while growing continuously, and reports 202 g payload, so the chamber version may be the easier FDM print of the pair - no jamming media at all. Caveats: both are abstract-only (no text_file), no fabrication process or geometry is stated, so no print evidence is recorded and the ranges are template proposals; the electromagnet-actuated passive valves are not printable and I do not propose them as a brick. bio_scale_mm is my proposed collar size, not an organism dimension.
