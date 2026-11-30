---
id: blk_elbow_olecranon_bony_end_stop
name: Elbow olecranon bony end-stop
organism: Mammalia (elbow ulnohumeral joint; vertebrate zygapophyseal facet stops)
structure: A bony process on the posterior ulna that seats into a fossa of the humerus
  at full extension, so the range limit is set by bone geometry rather than by soft
  tissue alone, with a fibrocartilaginous interface at the contact.
function: Blocks hyperextension at a fixed, repeatable angle so the limb can be loaded
  in compression without the joint over-straightening, and leaves the rest of the
  range free.
mechanism: 'A hard geometric stop: as the joint closes the process engages its recess
  and further rotation becomes impossible, converting the load path to bearing contact
  instead of ligament tension. U-Arm makes the same choice deliberately for printed
  leader arms, setting physical joint limits narrower than the commercial follower
  arms they copy, which covers normal tabletop work while preventing the extreme postures
  that compromise the printed structure or drop a gravity-loaded joint; KUKAloha layers
  a graduated version in software, adding a restoring torque only once a joint nears
  its soft limit and the leader-follower error exceeds a threshold, so free motion
  in the interior is untouched.'
bio_scale_mm:
- 20.0
- 90.0
print_scale_mm:
- 22.0
- 60.0
fdm_evidence:
- PLA joint bodies carrying the narrower physical joint limits of the three leader
  configurations, PLA, U-Arm (Zou et al.) 2025, arXiv 2509.02437
other_print_evidence:
- GELLO scaled joint links whose joint ordering reproduces the target arm's limits,
  process unstated, Wu et al. 2023, arXiv 2309.13037
actuation:
- passive
- servo
parameters:
- name: leader joint limit vs follower joint limit
  min: null
  max: null
  unit: deg
  note: U-Arm deliberately sets narrower limits than the commercial arm; its per-config
    Table III values were not machine-readable in the fetched text
- name: printed wall thickness
  min: 4
  max: 4
  unit: mm
  note: PLA minimum wall in the same parts, sized for strength (arXiv 2509.02437)
- name: rigid-stop overhang (process depth)
  min: 2
  max: 6
  unit: mm
  note: my proposal for the engaging lug; no source dimension
- name: compliant bumper thickness
  min: 1
  max: 3
  unit: mm
  note: my proposal for a TPU impact layer ahead of the hard stop, to imitate the
    cartilage interface and stop PLA chipping
- name: soft-limit engagement band
  min: 5
  max: 20
  unit: deg
  note: my proposal for where the KUKAloha-style restoring torque should ramp in before
    the hard block
- name: encoder range to keep inside
  min: 0
  max: 270
  unit: deg
  note: Zhongling encoder limit, so the stop must land within it (arXiv 2509.02437)
references:
- doi: null
  arxiv: '2509.02437'
  title: 'U-ARM : Ultra low-cost general teleoperation interface for robot manipulation'
  year: 2025
  resolved: true
- doi: null
  arxiv: '2603.20129'
  title: 'KUKAloha: A General, Low-Cost, and Shared-Control based Teleoperation Framework
    for Construction Robot Arm'
  year: 2026
  resolved: true
- doi: null
  arxiv: '2309.13037'
  title: 'GELLO: A General, Low-Cost, and Intuitive Teleoperation Framework for Robot
    Manipulators'
  year: 2023
  resolved: true
tags:
- lock
- reach
- stiffen
confidence: 0.85
status: verified
restricted: false
notes: 'Overlaps intervertebral (brittle-star boss-and-recess lock) and vertebra:
  the geometry language is the same (a process into a recess), but this card adds
  a printed-joint reason to do it, namely protecting PLA walls and staying inside
  the encoder range, and a two-stage version (soft ramp then hard block) that neither
  existing brick records. Overlaps dxl_joint and dxl_wrist as a feature of those parts
  rather than a new part. bio_scale_mm is my estimate for a mammalian elbow joint
  unit; no source reports anatomy. Two-material print (PETG/PLA stop plus TPU bumper)
  is my proposal and is not evidenced in these sources.'
provenance:
  query: low-cost robot arm teleoperation
  seed: s169
  source: arxiv
  worker: s169
  batch: 1
---

# Elbow olecranon bony end-stop

Organism: Mammalia (elbow ulnohumeral joint; vertebrate zygapophyseal facet stops).

Structure. A bony process on the posterior ulna that seats into a fossa of the humerus at full extension, so the range limit is set by bone geometry rather than by soft tissue alone, with a fibrocartilaginous interface at the contact.

Function. Blocks hyperextension at a fixed, repeatable angle so the limb can be loaded in compression without the joint over-straightening, and leaves the rest of the range free.

Mechanism. A hard geometric stop: as the joint closes the process engages its recess and further rotation becomes impossible, converting the load path to bearing contact instead of ligament tension. U-Arm makes the same choice deliberately for printed leader arms, setting physical joint limits narrower than the commercial follower arms they copy, which covers normal tabletop work while preventing the extreme postures that compromise the printed structure or drop a gravity-loaded joint; KUKAloha layers a graduated version in software, adding a restoring torque only once a joint nears its soft limit and the leader-follower error exceeds a threshold, so free motion in the interior is untouched.

Scale: organism 20 to 90 mm; proposed brick 22 to 60 mm.

FDM evidence:
- PLA joint bodies carrying the narrower physical joint limits of the three leader configurations, PLA, U-Arm (Zou et al.) 2025, arXiv 2509.02437

Other print evidence (not FDM):
- GELLO scaled joint links whose joint ordering reproduces the target arm's limits, process unstated, Wu et al. 2023, arXiv 2309.13037

References:
- U-ARM : Ultra low-cost general teleoperation interface for robot manipulation (2025), arXiv:2509.02437
- KUKAloha: A General, Low-Cost, and Shared-Control based Teleoperation Framework for Construction Robot Arm (2026), arXiv:2603.20129
- GELLO: A General, Low-Cost, and Intuitive Teleoperation Framework for Robot Manipulators (2023), arXiv:2309.13037

Notes. Overlaps intervertebral (brittle-star boss-and-recess lock) and vertebra: the geometry language is the same (a process into a recess), but this card adds a printed-joint reason to do it, namely protecting PLA walls and staying inside the encoder range, and a two-stage version (soft ramp then hard block) that neither existing brick records. Overlaps dxl_joint and dxl_wrist as a feature of those parts rather than a new part. bio_scale_mm is my estimate for a mammalian elbow joint unit; no source reports anatomy. Two-material print (PETG/PLA stop plus TPU bumper) is my proposal and is not evidenced in these sources.
