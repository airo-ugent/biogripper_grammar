---
id: blk_harvester_ant_two_point_shell_fracture
name: Harvester-ant two-point shell fracture grip
organism: Messor wasmanni (granivorous harvester ant), major and worker castes, Myrmicinae
structure: Robust mandibles with a broad masticatory margin and stout apical teeth,
  operated as an opposed pair that straddles a gastropod shell and presses on two
  points of its curved wall.
function: Fractures snail shells recovered in colony middens so the soft parts can
  be eaten; the same tools handle and process seed. Fracture locations in midden shells
  show where the ants chose to load them.
mechanism: 'The shell wall is a brittle laminate, so it fails in bending along the
  weakest available line: juvenile growth stages, thin whorl shoulders and unreinforced
  regions gave way at substantially lower force than adult reinforced regions. Placing
  the two load points on a weak line therefore buys the break at far lower mandible
  force than squeezing harder. Retention on a slippery curved surface comes from the
  apical teeth biting in plus the concave inner faces wrapping the whorl, so the shell
  does not spin out as load rises.'
bio_scale_mm:
- 1.0
- 8.0
print_scale_mm:
- 30.0
- 80.0
fdm_evidence: []
other_print_evidence: []
actuation:
- host_jaw
- tendon
- servo
parameters:
- name: two-point load span on curved wall
  min: 3
  max: 30
  unit: mm
  note: proposed; the span between contact points sets the bending moment, source
    quantifies forces but gives no geometry
- name: load direction angle to shell tangent
  min: 30
  max: 90
  unit: deg
  note: proposed; normal loading favours bending fracture over crushing slip
- name: gape
  min: 5
  max: 40
  unit: mm
  note: proposed; must straddle the whole shell width, drives finger length
- name: apical teeth per mandible
  min: 1
  max: 6
  unit: count
  note: source describes a masticatory margin, not a fine tooth row
- name: tooth tip radius
  min: 0.3
  max: 1.5
  unit: mm
  note: proposed; small enough to bite a wet curved surface without slipping
- name: concave retaining-face radius
  min: 4
  max: 25
  unit: mm
  note: proposed; matched to the object curvature, conforming wrap without form closure
- name: closing force capacity
  min: 1
  max: 40
  unit: N
  note: proposed envelope; the source measured shell-breaking forces that 'varied
    widely' but reports no absolute value in the abstract
references:
- doi: 10.1116/6.0005368
  arxiv: null
  title: Shell damage and mandible mechanics in the ant Messor wasmanni
  year: 2026
  resolved: true
- doi: 10.1101/2021.08.26.457866
  arxiv: null
  title: Comparative analysis of mandible morphology in four ant species with different
    foraging and nesting habits
  year: 2021
  resolved: true
tags:
- grasp
- capture
- lock
- conform
confidence: 0.6
status: verified
restricted: false
notes: 'The transferable idea is two-part, and only the first part is a brick: (a)
  a stiff wide-gape toothed pair with a concave retaining face, printable as a fingertip
  for breaking hard deposits, calcified crust or dried soil off curved surfaces; (b)
  a force-control strategy - probe the surface and load the weakest line rather than
  maximise squeeze - which belongs in the grasping policy, not the geometry, and which
  I could not find a card for. The same paper''s nanoindentation result (hardness
  and Young''s modulus highest at the masticatory margin of majors, zinc enriched
  at cutting edges) is carded separately rather than duplicated here. Overlap: blk_sharpness_limited_thin_sheet_cutting
  (Atta leaf cutting) and blk_bend_away_soft_finger_crush_limiter (opposite intent
  - that brick limits force, this one concentrates it). No FDM evidence; the 2026
  Biointerphases paper is ecology plus fracture mechanics, and printed nothing. bio_scale_mm
  mixes mandible and shell sizes and is my estimate - abstract gives neither. The
  40 N upper force bound is a gripper-side guess, flagged as proposed.'
provenance:
  query: ant mandible grasping
  seed: b007
  source: crossref
  worker: b007
  batch: 3
---

# Harvester-ant two-point shell fracture grip

Organism: Messor wasmanni (granivorous harvester ant), major and worker castes, Myrmicinae.

Structure. Robust mandibles with a broad masticatory margin and stout apical teeth, operated as an opposed pair that straddles a gastropod shell and presses on two points of its curved wall.

Function. Fractures snail shells recovered in colony middens so the soft parts can be eaten; the same tools handle and process seed. Fracture locations in midden shells show where the ants chose to load them.

Mechanism. The shell wall is a brittle laminate, so it fails in bending along the weakest available line: juvenile growth stages, thin whorl shoulders and unreinforced regions gave way at substantially lower force than adult reinforced regions. Placing the two load points on a weak line therefore buys the break at far lower mandible force than squeezing harder. Retention on a slippery curved surface comes from the apical teeth biting in plus the concave inner faces wrapping the whorl, so the shell does not spin out as load rises.

Scale: organism 1 to 8 mm; proposed brick 30 to 80 mm.

References:
- Shell damage and mandible mechanics in the ant Messor wasmanni (2026), doi:10.1116/6.0005368
- Comparative analysis of mandible morphology in four ant species with different foraging and nesting habits (2021), doi:10.1101/2021.08.26.457866

Notes. The transferable idea is two-part, and only the first part is a brick: (a) a stiff wide-gape toothed pair with a concave retaining face, printable as a fingertip for breaking hard deposits, calcified crust or dried soil off curved surfaces; (b) a force-control strategy - probe the surface and load the weakest line rather than maximise squeeze - which belongs in the grasping policy, not the geometry, and which I could not find a card for. The same paper's nanoindentation result (hardness and Young's modulus highest at the masticatory margin of majors, zinc enriched at cutting edges) is carded separately rather than duplicated here. Overlap: blk_sharpness_limited_thin_sheet_cutting (Atta leaf cutting) and blk_bend_away_soft_finger_crush_limiter (opposite intent - that brick limits force, this one concentrates it). No FDM evidence; the 2026 Biointerphases paper is ecology plus fracture mechanics, and printed nothing. bio_scale_mm mixes mandible and shell sizes and is my estimate - abstract gives neither. The 40 N upper force bound is a gripper-side guess, flagged as proposed.
