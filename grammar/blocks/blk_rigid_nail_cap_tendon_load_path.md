---
id: blk_rigid_nail_cap_tendon_load_path
name: Rigid nail cap tendon load path
organism: Homo sapiens (distal phalanx, nail bed and palmar digital pulp)
structure: A hard printed cap over the dorsal and distal fingertip joined to a flexible
  phalangeal shell, with the guiding tendon routed along the volar side and captured
  at the joint by pulley-like retainers, so the cap and the pulp rather than the nail
  close the load path.
function: For the wearer it moves contact pressure off the nail bed, which bruises
  and delaminates under repeated pressing (half of astronauts in pressurised gloves
  report nail injury), onto palmar tissue with redundant blood supply, while the fingertip
  still presses and grasps.
mechanism: Tendon tension is redirected at the joint by the printed retainers, so
  the pull vector lands on the rigid cap and the vascular-rich volar surface instead
  of stretching the dorsal nail fold; the compliant shell between cap and base keeps
  the joint free to bend while the cap itself carries the normal load. The cap therefore
  doubles as the structural termination of the tendon, as an ungual sheath terminates
  a flexor tendon.
bio_scale_mm:
- 12.0
- 25.0
print_scale_mm:
- 12.0
- 28.0
fdm_evidence: []
other_print_evidence:
- Fingertip cap and phalangeal frame of the force-augmentation exoskeleton, lightweight
  3D printed, material and process not stated, Carroll 2023
- Phalangeal frames in flexible silicone (cast/moulded elastomer), Carroll 2023
actuation:
- tendon
- servo
- passive
- other
parameters:
- name: cap_coverage_length
  min: 8
  max: 16
  unit: mm
  note: proposed extent of rigid cap over the distal phalanx; source gives no mm
- name: cap_wall
  min: 1
  max: 3
  unit: mm
  note: proposed PLA/PETG wall for a printed cap of this type
- name: flexible_shell_wall
  min: 1
  max: 3
  unit: mm
  note: proposed wall where the source uses a flexible silicone frame
- name: pulley_retainer_count
  min: 1
  max: 3
  unit: count
  note: proposed; the source follows the human flexor pulley system without giving
    a count
- name: tendon_diameter
  min: 0.3
  max: 0.8
  unit: mm
  note: proposed; source specifies guided carbon-fibre tendons, not a diameter
- name: volar_load_offset
  min: 2
  max: 6
  unit: mm
  note: proposed distance from nail line to tendon load line - the parameter that
    sets how much pressure leaves the nail bed
references:
- doi: 10.32865/2346/94768
  arxiv: null
  title: Implementing a Biorobotic Spacesuit Glove Solution to Optimize Crew Performance
    for Planetary Surface Operations
  year: 2023
  resolved: true
- doi: 10.1088/2516-1091/add8d5
  arxiv: null
  title: 'Hand exoprosthesis mechatronic structure and actuation approaches: a systematic
    review of recent developments and trends'
  year: 2025
  resolved: true
tags:
- grasp
- scrape
- wipe
- conform
confidence: 0.7
status: verified
restricted: false
notes: Overlaps blk_claw_rim_with_soft_pad_synergy (rigid rim carries load while soft
  pad conforms), blk_annular_pulley_tendon_trochlea and blk_flexor_tendon_sheath_and_insertion_anchor
  (the retainer half), the tip_nail_scoop brick family (nail-backed distal cap), and
  touches blk_digital_cushion_hemispherical_preload_pad. New content is the explicit
  pressure-shifting duty of the cap (nail bed to volar pulp) plus a printable cap-and-frame
  geometry, which is on-point for a pressing or scraping fingertip brick that must
  take a reaction without a soft pad carrying the shear. Confidence 0.7 because the
  cap and retainers print cleanly in PLA/PETG while the silicone frame needs a cast
  or a TPU substitute. Sources report no dimensions; all mm values are scout proposals
  at human fingertip scale. Actuation includes other for the EMG-triggered assist
  named in the abstract.
provenance:
  query: tendon-driven hand Dynamixel spool pulley 3D printed
  seed: v023
  source: s2
  worker: v023
  batch: 2
---

# Rigid nail cap tendon load path

Organism: Homo sapiens (distal phalanx, nail bed and palmar digital pulp).

Structure. A hard printed cap over the dorsal and distal fingertip joined to a flexible phalangeal shell, with the guiding tendon routed along the volar side and captured at the joint by pulley-like retainers, so the cap and the pulp rather than the nail close the load path.

Function. For the wearer it moves contact pressure off the nail bed, which bruises and delaminates under repeated pressing (half of astronauts in pressurised gloves report nail injury), onto palmar tissue with redundant blood supply, while the fingertip still presses and grasps.

Mechanism. Tendon tension is redirected at the joint by the printed retainers, so the pull vector lands on the rigid cap and the vascular-rich volar surface instead of stretching the dorsal nail fold; the compliant shell between cap and base keeps the joint free to bend while the cap itself carries the normal load. The cap therefore doubles as the structural termination of the tendon, as an ungual sheath terminates a flexor tendon.

Scale: organism 12 to 25 mm; proposed brick 12 to 28 mm.

Other print evidence (not FDM):
- Fingertip cap and phalangeal frame of the force-augmentation exoskeleton, lightweight 3D printed, material and process not stated, Carroll 2023
- Phalangeal frames in flexible silicone (cast/moulded elastomer), Carroll 2023

References:
- Implementing a Biorobotic Spacesuit Glove Solution to Optimize Crew Performance for Planetary Surface Operations (2023), doi:10.32865/2346/94768
- Hand exoprosthesis mechatronic structure and actuation approaches: a systematic review of recent developments and trends (2025), doi:10.1088/2516-1091/add8d5

Notes. Overlaps blk_claw_rim_with_soft_pad_synergy (rigid rim carries load while soft pad conforms), blk_annular_pulley_tendon_trochlea and blk_flexor_tendon_sheath_and_insertion_anchor (the retainer half), the tip_nail_scoop brick family (nail-backed distal cap), and touches blk_digital_cushion_hemispherical_preload_pad. New content is the explicit pressure-shifting duty of the cap (nail bed to volar pulp) plus a printable cap-and-frame geometry, which is on-point for a pressing or scraping fingertip brick that must take a reaction without a soft pad carrying the shear. Confidence 0.7 because the cap and retainers print cleanly in PLA/PETG while the silicone frame needs a cast or a TPU substitute. Sources report no dimensions; all mm values are scout proposals at human fingertip scale. Actuation includes other for the EMG-triggered assist named in the abstract.
