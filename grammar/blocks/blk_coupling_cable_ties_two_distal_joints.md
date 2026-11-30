---
id: blk_coupling_cable_ties_two_distal_joints
name: Coupling cable ties two distal joints
organism: Homo sapiens / Mammalia (finger PIP-DIP insertion arrangement and intertendinous
  connections of the digital flexors)
structure: A short non-stretch cable ties the PIP joint to the DIP joint along the
  volar side of the last two phalanges, running separately from the actuation cable
  that continues to the distal phalanx. The thumb repeats the pattern with its own
  flexor cable spanning MCP and IP.
function: It stops the two distal joints splaying apart as the fingertip hooks over
  an object, so the last segment curls as a unit and traps the object against the
  segment the knuckle already seated. One command therefore fixes a fingertip posture
  instead of leaving the distal joint to be chosen by contact alone.
mechanism: The tie is a tension-only constraint between two hinge angles, so it binds
  the joints during flexion while the passive per-joint returns still extend each
  of them on their own. In simulation it is just another spatial tendon over wrapping
  geometry, which is what makes the coupling representable rather than a lumped synergy.
  A printed version is a tie-rod or a cable through two printed eyelets, so the coupling
  ratio is set by anchor positions.
bio_scale_mm:
- 35.0
- 55.0
print_scale_mm:
- 40.0
- 60.0
fdm_evidence:
- Phalanges with the printed anchor and routing bosses that carry both the actuation
  and the PIP-DIP coupling cable, PLA, Wang 2026
other_print_evidence: []
actuation:
- tendon
- passive
- servo
parameters:
- name: Joints tied per finger
  min: 2
  max: 2
  unit: count
  note: PIP and DIP only; MCP is left to the staged return (paper).
- name: Joints tied in the thumb
  min: 2
  max: 2
  unit: count
  note: MCP and IP, 'as PIP and DIP are on the fingers' (paper).
- name: Spatial tendons per finger in the model
  min: 4
  max: 4
  unit: count
  note: Actuation cable, coupling cable and two extension springs, all modelled as
    tendons (paper).
- name: Tie span, PIP axis to DIP axis
  min: 18
  max: 30
  unit: mm
  note: Human middle and distal phalanx lengths; not given by the source.
- name: Eyelet / tie-rod bore
  min: 1.5
  max: 3.0
  unit: mm
  note: Proposed printed geometry for a 1-2 mm braided tie; no figure in the source.
- name: Coupling cable stretch
  min: null
  max: null
  unit: percent
  note: Source specifies braided Kevlar/Vectran for low stretch on the actuation lines;
    the coupling line is stated to be a cable but its material is not given.
- name: Coupling ratio (DIP flexion per PIP flexion)
  min: 1
  max: 1
  unit: rad/rad
  note: Source says only that the two 'flex together'; a rigid tie gives 1:1. Print-time
    anchor placement is the knob to move off that.
references:
- doi: null
  arxiv: '2608.28578'
  title: 'Aero Hand Open: A Simulation-Ready Tendon-Driven Hand for Dexterous Manipulation
    Learning'
  year: 2026
  resolved: true
tags:
- grasp
- wrap
- conform
confidence: 0.75
status: merged
restricted: false
notes: 'Overlap: blk_interphalangeal_tendon_coupled_hinge, blk_intertendinous_coupling_of_finger,
  blk_human_finger_inter_joint_coupling and blk_flexor_tenodesis_joint_coupling already
  cover the biology. The increment is printed evidence and the modelling claim: the
  tie is a tension-only tendon whose wrapping bodies come straight from the CAD, so
  a brick can reproduce the coupling deterministically instead of approximating a
  synergy, and the same element serves on the thumb MCP-IP pair. bio_scale_mm = PIP
  plus DIP segments of an adult finger, print_scale_mm = a two-segment distal sub-finger;
  neither number is reported by the source (its dimensions are blanked in the extraction).
  Confidence 0.75 because the geometry is trivially printable in PETG or PLA and the
  load path is simple, but the fidelity of a printed eyelet to a braided cable under
  the paper''s cable tensions is untested here.'
provenance:
  query: Aero Hand Open
  seed: f04
  source: arxiv
  worker: f04
  batch: 2
---

# Coupling cable ties two distal joints

Organism: Homo sapiens / Mammalia (finger PIP-DIP insertion arrangement and intertendinous connections of the digital flexors).

Structure. A short non-stretch cable ties the PIP joint to the DIP joint along the volar side of the last two phalanges, running separately from the actuation cable that continues to the distal phalanx. The thumb repeats the pattern with its own flexor cable spanning MCP and IP.

Function. It stops the two distal joints splaying apart as the fingertip hooks over an object, so the last segment curls as a unit and traps the object against the segment the knuckle already seated. One command therefore fixes a fingertip posture instead of leaving the distal joint to be chosen by contact alone.

Mechanism. The tie is a tension-only constraint between two hinge angles, so it binds the joints during flexion while the passive per-joint returns still extend each of them on their own. In simulation it is just another spatial tendon over wrapping geometry, which is what makes the coupling representable rather than a lumped synergy. A printed version is a tie-rod or a cable through two printed eyelets, so the coupling ratio is set by anchor positions.

Scale: organism 35 to 55 mm; proposed brick 40 to 60 mm.

FDM evidence:
- Phalanges with the printed anchor and routing bosses that carry both the actuation and the PIP-DIP coupling cable, PLA, Wang 2026

References:
- Aero Hand Open: A Simulation-Ready Tendon-Driven Hand for Dexterous Manipulation Learning (2026), arXiv:2608.28578

Notes. Overlap: blk_interphalangeal_tendon_coupled_hinge, blk_intertendinous_coupling_of_finger, blk_human_finger_inter_joint_coupling and blk_flexor_tenodesis_joint_coupling already cover the biology. The increment is printed evidence and the modelling claim: the tie is a tension-only tendon whose wrapping bodies come straight from the CAD, so a brick can reproduce the coupling deterministically instead of approximating a synergy, and the same element serves on the thumb MCP-IP pair. bio_scale_mm = PIP plus DIP segments of an adult finger, print_scale_mm = a two-segment distal sub-finger; neither number is reported by the source (its dimensions are blanked in the extraction). Confidence 0.75 because the geometry is trivially printable in PETG or PLA and the load path is simple, but the fidelity of a printed eyelet to a braided cable under the paper's cable tensions is untested here.
