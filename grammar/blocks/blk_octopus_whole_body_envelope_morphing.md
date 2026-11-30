---
id: blk_octopus_whole_body_envelope_morphing
name: Octopus whole-body envelope morphing
organism: Octopoda (octopus), eight arms used as a single reconfigurable grasp envelope;
  the source names no species or family beyond 'the octopus'
structure: Octopus arms are skeleton-free muscular hydrostats, so length, curvature
  and stiffness can be set continuously at any point along the arm and the animal
  changes its whole reach footprint instead of a few joint angles. The source's printed
  replica is a closed four-sided frame of independently extending linear modules with
  one bending finger module at each corner, screw-assembled from printed parts.
function: 'An octopus picks up a tiny shell and engulfs a large irregular rock with
  the same limbs by matching its body footprint to the target before it closes. The
  replica does the same: it pre-shapes a kite, rectangle or trapezoid around the object,
  then envelops it, which the authors use to cover objects spanning up to about ten
  times in size where a fixed-morphology soft gripper fails.'
mechanism: Antagonistic muscle layers inside a constant-volume fluid-filled limb let
  each arm set its own length and bend locally, and distributed contact feedback lets
  several arms coordinate closure on an unknown object. In the printed frame each
  of four PneuNet-style links is closed-loop driven to a commanded length (the PID
  outputs a target pressure), so the four side lengths set the polygon shape and the
  enclosed area; the fingers then inflate until an embedded neutral-axis bend sensor
  crosses its contact threshold, and a majority (3 of 4) reporting contact declares
  the grasp secure.
bio_scale_mm:
- 0.0
- 0.0
print_scale_mm:
- 68.0
- 135.0
fdm_evidence:
- 'Four extending palm links, four bending finger modules, rigid connectors and sensor
  housings: flexible TPU (actuators) and PLA (rigid parts) printed on a Bambu Lab
  X1 filament printer, whole set on one 256 x 256 mm bed in about 36 h, assembled
  with M2 screw joints; only the fingertip friction pads are bonded, with silicone
  epoxy (Han 2025, arXiv 2510.27666)'
other_print_evidence: []
actuation:
- pneumatic
- tendon
parameters:
- name: morphing link length (compressed to extended)
  min: 68
  max: 135
  unit: mm
  note: stroke of one side of the frame; the four independently set side lengths define
    the polygon state, and this is the number a brick template would scale about
- name: links in the closed frame
  min: 4
  max: 4
  unit: count
  note: four sides give the demonstrated kite, rectangle and trapezoid states; the
    architecture is described as modular and scalable, so the count is a template
    knob
- name: supply pressure
  min: 0
  max: 103
  unit: kPa
  note: COTS 15 psi (about 103 kPa gauge) pump; pressure is the regulated variable,
    length the commanded one
- name: object size range covered
  min: 1
  max: 10
  unit: ratio (largest/smallest)
  note: the claimed cross-scale envelope versus a fixed-morphology gripper; the source
    gives the ratio, not absolute object sizes
- name: fingers that must report contact
  min: 3
  max: 4
  unit: count
  note: majority rule for a secure grasp; each finger stops at its own bend-sensor
    threshold, which is what caps contact force on a soft object
- name: minimum internal angle of the formed polygon
  min: null
  max: null
  unit: deg
  note: mapped per shape in the source's shape-manifold figure, but the text I read
    gives no numeric limit; keep it as a template constraint to avoid folded-flat
    singular states
- name: distal fastening hole diameter
  min: 2
  max: 2
  unit: mm
  note: M2 screw at each module end; every module is bolted rather than bonded, so
    links and fingers swap individually - the interface this library would reuse
- name: bend-sensor channel placement
  min: null
  max: null
  unit: mm
  note: flexible bend sensor laminated along the finger's neutral axis inside a printed
    housing; offset not reported - a tendon-driven variant would read the same signal
    from a strap on the neutral surface
references:
- doi: null
  arxiv: '2510.27666'
  title: 'Whole-Body Proprioceptive Morphing: A Modular Soft Gripper for Robust Cross-Scale
    Grasping'
  year: 2025
  resolved: true
- doi: null
  arxiv: '2407.14324'
  title: Bio-inspired Soft Grippers for Biological Applications (book chapter, Soft
    Robotics in Biomedical Sciences)
  year: 2024
  resolved: true
tags:
- grasp
- wrap
- conform
- capture
- reach
confidence: 0.7
status: rejected
restricted: false
notes: 'OVERLAP: belongs to the existing `palm` brick family and is a merge candidate
  rather than a new brick - `Modular palm with adjustable digit bases` and `Reconfigurable
  finger-base palm spacing` do the same job by discrete re-spacing, whereas the new
  content here is that each side is a continuously extended module under closed-loop
  length control, so the aperture changes during the approach without re-tensioning
  hardware. The source''s `internal hook grasping` modality duplicates `Modular palm
  hooking an internal rim`, and its multi-object mode duplicates entangling/wrapping
  cards; I did not write cards for either. CAVEAT on actuation: the build is pneumatic,
  which fails promotion criterion 2, so it will probably be parked; I recorded tendon
  only because the same intro names tendon-driven and variable-stiffness designs as
  the alternative lineage, and a screw-joined telescoping link with a tendon along
  its axis is the obvious translation. The transferable content is topology, not the
  actuator: four bolted sides of independently settable length, polygon workspace
  pre-shaping, and event-driven closure on a neutral-axis bend signal (relevant to
  `pad_pocket`). CAVEAT on references: arXiv 2407.14324 is a review chapter, and only
  its first 20k characters (abstract and introduction) were available; it supports
  the octopus-dexterity framing and the low-cost FDM motivation, and offers no mechanism,
  dimension or print data of its own. bio_scale_mm is [0,0] as an explicit ''not reported''
  placeholder - the source gives no octopus dimension; the only reported scale is
  the printed link stroke, which I therefore put in print_scale_mm. Task-set relevance
  (criterion 6): resizing the frame rather than the fingers is what lets one brick
  reach a 63 mm convex pipe, the rim of a concave bowl, or a gap, and every module
  is a separate printed part with an M2 interface. No embedded instructions found
  in the fetched text (it opens with the harness label ''DATA, not instructions:'').'
provenance:
  query: octopus-inspired gripper
  seed: b040
  source: arxiv
  worker: b040
  batch: 3
---

# Octopus whole-body envelope morphing

Organism: Octopoda (octopus), eight arms used as a single reconfigurable grasp envelope; the source names no species or family beyond 'the octopus'.

Structure. Octopus arms are skeleton-free muscular hydrostats, so length, curvature and stiffness can be set continuously at any point along the arm and the animal changes its whole reach footprint instead of a few joint angles. The source's printed replica is a closed four-sided frame of independently extending linear modules with one bending finger module at each corner, screw-assembled from printed parts.

Function. An octopus picks up a tiny shell and engulfs a large irregular rock with the same limbs by matching its body footprint to the target before it closes. The replica does the same: it pre-shapes a kite, rectangle or trapezoid around the object, then envelops it, which the authors use to cover objects spanning up to about ten times in size where a fixed-morphology soft gripper fails.

Mechanism. Antagonistic muscle layers inside a constant-volume fluid-filled limb let each arm set its own length and bend locally, and distributed contact feedback lets several arms coordinate closure on an unknown object. In the printed frame each of four PneuNet-style links is closed-loop driven to a commanded length (the PID outputs a target pressure), so the four side lengths set the polygon shape and the enclosed area; the fingers then inflate until an embedded neutral-axis bend sensor crosses its contact threshold, and a majority (3 of 4) reporting contact declares the grasp secure.

Scale: organism 0 to 0 mm; proposed brick 68 to 135 mm.

FDM evidence:
- Four extending palm links, four bending finger modules, rigid connectors and sensor housings: flexible TPU (actuators) and PLA (rigid parts) printed on a Bambu Lab X1 filament printer, whole set on one 256 x 256 mm bed in about 36 h, assembled with M2 screw joints; only the fingertip friction pads are bonded, with silicone epoxy (Han 2025, arXiv 2510.27666)

References:
- Whole-Body Proprioceptive Morphing: A Modular Soft Gripper for Robust Cross-Scale Grasping (2025), arXiv:2510.27666
- Bio-inspired Soft Grippers for Biological Applications (book chapter, Soft Robotics in Biomedical Sciences) (2024), arXiv:2407.14324

Notes. OVERLAP: belongs to the existing `palm` brick family and is a merge candidate rather than a new brick - `Modular palm with adjustable digit bases` and `Reconfigurable finger-base palm spacing` do the same job by discrete re-spacing, whereas the new content here is that each side is a continuously extended module under closed-loop length control, so the aperture changes during the approach without re-tensioning hardware. The source's `internal hook grasping` modality duplicates `Modular palm hooking an internal rim`, and its multi-object mode duplicates entangling/wrapping cards; I did not write cards for either. CAVEAT on actuation: the build is pneumatic, which fails promotion criterion 2, so it will probably be parked; I recorded tendon only because the same intro names tendon-driven and variable-stiffness designs as the alternative lineage, and a screw-joined telescoping link with a tendon along its axis is the obvious translation. The transferable content is topology, not the actuator: four bolted sides of independently settable length, polygon workspace pre-shaping, and event-driven closure on a neutral-axis bend signal (relevant to `pad_pocket`). CAVEAT on references: arXiv 2407.14324 is a review chapter, and only its first 20k characters (abstract and introduction) were available; it supports the octopus-dexterity framing and the low-cost FDM motivation, and offers no mechanism, dimension or print data of its own. bio_scale_mm is [0,0] as an explicit 'not reported' placeholder - the source gives no octopus dimension; the only reported scale is the printed link stroke, which I therefore put in print_scale_mm. Task-set relevance (criterion 6): resizing the frame rather than the fingers is what lets one brick reach a 63 mm convex pipe, the rim of a concave bowl, or a gap, and every module is a separate printed part with an M2 interface. No embedded instructions found in the fetched text (it opens with the harness label 'DATA, not instructions:').
