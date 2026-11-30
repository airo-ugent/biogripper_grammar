---
id: blk_elephant_trunk_active_envelope_stiffness
name: Elephant trunk active envelope stiffness
organism: Elephantidae (elephant trunk wrapping grasp); realised in cable and SMA-spring
  trunk robots
structure: 'An envelope grasp in which the distal appendage curls into a socket that
  matches the object contour, plus its modular robot version: each module is bent
  by cable tension and its equivalent bending stiffness is set by shape-memory-alloy
  springs, so the envelope shape is commanded rather than only assumed passively.'
function: Holds irregular or fragile items by matching the contact envelope to their
  contour, spreading load over a large area instead of pinching two points.
mechanism: Most trunk robots underactuate and therefore only passively adapt to a
  contour; raising cable tension bends a module while the spring's equivalent stiffness
  sets how far that tension curls it, which is what turns passive draping into a controlled
  envelope. The source derives the mapping between tension force and the tension angle
  between modules, builds D-H forward kinematics and a Monte-Carlo workspace, and
  verifies the bending-envelope grasp on objects of various shapes. A tensegrity manipulation
  variant reaches controllable multimodal deformation with clustered cable elements,
  whose rest length governs cable slack during bending, and decouples curvature from
  direction between adjacent segments.
bio_scale_mm:
- 50.0
- 1000.0
print_scale_mm:
- 40.0
- 130.0
fdm_evidence: []
other_print_evidence:
- 'Sun and Gu 2025: modular cable and SMA-spring elephant-trunk robot prototype built
  and tested on objects of various shapes; fabrication process not stated in the abstract'
- 'Chen et al. 2025: two-module preprogrammable bend-twist tensegrity manipulator
  fabricated and experimentally tested; process not stated in the abstract'
actuation:
- tendon
- sma
- servo
parameters:
- name: module_count
  min: 2
  max: 2
  unit: null
  note: two preprogrammable bend-twist modules in the tensegrity prototype; the Actuators
    paper's module count is not stated in the retrieved abstract
- name: cable_tension_N
  min: null
  max: null
  unit: N
  note: the static model maps tension force to inter-module angle; numeric range not
    in the retrieved abstract
- name: inter_module_tension_angle_deg
  min: null
  max: null
  unit: deg
  note: the commanded envelope variable in the cable-tension mapping
- name: module_equivalent_bending_stiffness
  min: null
  max: null
  unit: null
  note: tuned through the SMA springs in the source; a printable substitute is a layer
    or fibre-jamming insert, which is the stiffness-switching class of this batch
- name: cable_rest_length_slack
  min: null
  max: null
  unit: null
  note: clustered-cable rest length controls cable slack during bending in the tensegrity
    variant
references:
- doi: 10.3390/act14020100
  arxiv: null
  title: Envelope Morphology of an Elephant Trunk-like Robot Based on Differential
    Cable–SMA Spring Actuation
  year: 2025
  resolved: true
- doi: 10.1177/21695172251406752
  arxiv: null
  title: 'Multimodal Deformation in Tensegrity Manipulators: Preprogrammable Bend-Twist
    Modules for Dexterous Grasping Inspired by Elephant Trunks'
  year: 2025
  resolved: true
tags:
- wrap
- grasp
- stiffen
- lock
confidence: 0.5
status: verified
restricted: false
notes: 'Flagged for the curator: promotion criterion 2 excludes SMA, so the SMA spring
  is recorded truthfully but the printable claim is only the modular body plus a tendon-tensioned
  stiffness insert. Closest existing bricks are jamming_string (beaded-string jamming
  joint) and ratchet (power-free hold); this card''s distinct idea is commanding envelope
  shape by tension-versus-stiffness ratio rather than jamming after contact, and it
  overlaps the wrap geometry of blk_log_spiral. Both sources are abstracts only, so
  no geometry numbers were available and parameters are placeholders; confidence is
  for the printed segment geometry, not for the SMA behaviour. Both sources appear
  in this batch under other mechanism classes too (stiffness switching), which the
  curator may want to re-file.'
provenance:
  query: elephant trunk grasping biomechanics
  seed: s003
  source: s2
  worker: s003
  batch: 1
---

# Elephant trunk active envelope stiffness

Organism: Elephantidae (elephant trunk wrapping grasp); realised in cable and SMA-spring trunk robots.

Structure. An envelope grasp in which the distal appendage curls into a socket that matches the object contour, plus its modular robot version: each module is bent by cable tension and its equivalent bending stiffness is set by shape-memory-alloy springs, so the envelope shape is commanded rather than only assumed passively.

Function. Holds irregular or fragile items by matching the contact envelope to their contour, spreading load over a large area instead of pinching two points.

Mechanism. Most trunk robots underactuate and therefore only passively adapt to a contour; raising cable tension bends a module while the spring's equivalent stiffness sets how far that tension curls it, which is what turns passive draping into a controlled envelope. The source derives the mapping between tension force and the tension angle between modules, builds D-H forward kinematics and a Monte-Carlo workspace, and verifies the bending-envelope grasp on objects of various shapes. A tensegrity manipulation variant reaches controllable multimodal deformation with clustered cable elements, whose rest length governs cable slack during bending, and decouples curvature from direction between adjacent segments.

Scale: organism 50 to 1000 mm; proposed brick 40 to 130 mm.

Other print evidence (not FDM):
- Sun and Gu 2025: modular cable and SMA-spring elephant-trunk robot prototype built and tested on objects of various shapes; fabrication process not stated in the abstract
- Chen et al. 2025: two-module preprogrammable bend-twist tensegrity manipulator fabricated and experimentally tested; process not stated in the abstract

References:
- Envelope Morphology of an Elephant Trunk-like Robot Based on Differential Cable–SMA Spring Actuation (2025), doi:10.3390/act14020100
- Multimodal Deformation in Tensegrity Manipulators: Preprogrammable Bend-Twist Modules for Dexterous Grasping Inspired by Elephant Trunks (2025), doi:10.1177/21695172251406752

Notes. Flagged for the curator: promotion criterion 2 excludes SMA, so the SMA spring is recorded truthfully but the printable claim is only the modular body plus a tendon-tensioned stiffness insert. Closest existing bricks are jamming_string (beaded-string jamming joint) and ratchet (power-free hold); this card's distinct idea is commanding envelope shape by tension-versus-stiffness ratio rather than jamming after contact, and it overlaps the wrap geometry of blk_log_spiral. Both sources are abstracts only, so no geometry numbers were available and parameters are placeholders; confidence is for the printed segment geometry, not for the SMA behaviour. Both sources appear in this batch under other mechanism classes too (stiffness switching), which the curator may want to re-file.
