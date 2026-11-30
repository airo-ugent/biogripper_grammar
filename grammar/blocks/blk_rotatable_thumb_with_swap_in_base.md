---
id: blk_rotatable_thumb_with_swap_in_base
name: Rotatable thumb with swap-in base
organism: Homo sapiens (trapeziometacarpal saddle joint; first-metacarpal roll in
  opposition)
structure: One rotation axis between the thumb base and the palm, driven by a servo,
  plus a customisable printed insert that sets the resting angle of the whole thumb
  where it plugs into the palm.
function: Rolling the thumb turns its pad to face the finger pads for pronated precision
  pinch, and swapping the insert re-angles the thumb for a different object set, task,
  or tool without redesigning the digit.
mechanism: Axial rotation of the metacarpal link reorients the contact normals of
  the pulp rather than adding reach, which is the roll component of human thumb opposition.
  Adding this roll to a two-finger-plus-palm pinch gave 5.5 N against 5.6 N without
  it, so the axis buys posture and modularity, not force, and the insert is what makes
  the thumb ray a swappable brick.
bio_scale_mm:
- 50.0
- 60.0
print_scale_mm:
- 55.0
- 85.0
fdm_evidence:
- ISyHand thumb and palm linkages carrying the thumb rotation axis, Fillamentum CPE
  HG100 filament, Richardson 2025
other_print_evidence:
- ISyHand swappable thumb adapter/insert shown as a custom part (Fig. 5 of the paper);
  process and material not stated
actuation:
- servo
- passive
parameters:
- name: thumb roll DoF
  min: 1
  max: 1
  unit: DoF
  note: single XC330-M288-T rotation joint between thumb and palm
- name: thumb flexion DoF
  min: 3
  max: 3
  unit: DoF
  note: three XL330-M288-T servos, same chain as the fingers
- name: pinch force with roll engaged
  min: 5.5
  max: 5.5
  unit: N
  note: mean of five trials, thumb rotation added to the middle-finger-and-palm grip
- name: pinch force without roll
  min: 5.6
  max: 5.6
  unit: N
  note: the comparison trial; the roll axis is not a force contributor
- name: insert angle range
  min: null
  max: null
  unit: deg
  note: customisable insert geometry is stated but no angle range is reported
references:
- doi: null
  arxiv: '2509.26236'
  title: 'ISyHand: A Dexterous Multi-finger Robot Hand with an Articulated Palm'
  year: 2025
  resolved: true
tags:
- grasp
- conform
- reach
confidence: 0.7
status: merged
restricted: false
notes: 'OVERLAP: pairs with finger_root (whose listed source is blk_thumb_saddle_cmc_opposition_joint),
  blk_coaxial_direct_driven_thumb_cmc (already the biology line of library brick dxl_wrist),
  and blk_thumb_abduction_palm_plane_scoop. New here: the swap-in printed insert as
  a modularity mechanism, which is a distinct brick idea from the saddle joint itself
  (an angle set by part geometry, not by a joint), and the measured evidence that
  a roll axis changes posture rather than force. DOUBT: the paper never gives the
  insert''s angular range or how it retains under load, and it does not state the
  insert is printed, so that claim sits in other_print_evidence. bio_scale_mm 50-60
  mm is a derived adult thumb ray length from the source''s ''about 50% larger'' statement;
  print_scale_mm is the printed thumb module of the 255 mm hand scaled toward a cobot
  gripper.'
provenance:
  query: ISyHand
  seed: v013
  source: arxiv
  worker: v013
  batch: 2
---

# Rotatable thumb with swap-in base

Organism: Homo sapiens (trapeziometacarpal saddle joint; first-metacarpal roll in opposition).

Structure. One rotation axis between the thumb base and the palm, driven by a servo, plus a customisable printed insert that sets the resting angle of the whole thumb where it plugs into the palm.

Function. Rolling the thumb turns its pad to face the finger pads for pronated precision pinch, and swapping the insert re-angles the thumb for a different object set, task, or tool without redesigning the digit.

Mechanism. Axial rotation of the metacarpal link reorients the contact normals of the pulp rather than adding reach, which is the roll component of human thumb opposition. Adding this roll to a two-finger-plus-palm pinch gave 5.5 N against 5.6 N without it, so the axis buys posture and modularity, not force, and the insert is what makes the thumb ray a swappable brick.

Scale: organism 50 to 60 mm; proposed brick 55 to 85 mm.

FDM evidence:
- ISyHand thumb and palm linkages carrying the thumb rotation axis, Fillamentum CPE HG100 filament, Richardson 2025

Other print evidence (not FDM):
- ISyHand swappable thumb adapter/insert shown as a custom part (Fig. 5 of the paper); process and material not stated

References:
- ISyHand: A Dexterous Multi-finger Robot Hand with an Articulated Palm (2025), arXiv:2509.26236

Notes. OVERLAP: pairs with finger_root (whose listed source is blk_thumb_saddle_cmc_opposition_joint), blk_coaxial_direct_driven_thumb_cmc (already the biology line of library brick dxl_wrist), and blk_thumb_abduction_palm_plane_scoop. New here: the swap-in printed insert as a modularity mechanism, which is a distinct brick idea from the saddle joint itself (an angle set by part geometry, not by a joint), and the measured evidence that a roll axis changes posture rather than force. DOUBT: the paper never gives the insert's angular range or how it retains under load, and it does not state the insert is printed, so that claim sits in other_print_evidence. bio_scale_mm 50-60 mm is a derived adult thumb ray length from the source's 'about 50% larger' statement; print_scale_mm is the printed thumb module of the 255 mm hand scaled toward a cobot gripper.
