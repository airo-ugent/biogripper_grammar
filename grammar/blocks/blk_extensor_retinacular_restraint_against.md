---
id: blk_extensor_retinacular_restraint_against
name: Extensor retinacular restraint against bowstringing
organism: Homo sapiens (human dorsal extensor retinacula)
structure: 'Fibrous bands that clamp the dorsal tendons down onto bone: the extensor
  retinaculum over the wrist divides them into six compartments, and thinner retinacular
  slings hold the central and terminal slips to the phalanges. The slips themselves
  are flat and broad over the finger joints, semicircular in cross-section proximally
  and a biconcave disk distally.'
function: They stop tendons bowstringing away from the joint under load, so pull becomes
  joint rotation rather than wasted excursion, and they keep each tendon on its own
  path. Weak distal extension can survive an injury through retinacular tenodesis
  alone, which shows how much of the mechanism's action depends on restraint.
mechanism: Restraint holds the tendon close to the joint centre, fixing a small and
  repeatable moment arm; releasing it distally is what lets the lateral bands migrate
  volar and reverse their action in a boutonniere deformity. The same restraint presses
  a flat slip against bone, which spreads pressure but also makes the tissue prone
  to adhesion, so a printed version wants a thicker strap running in a low-friction
  channel (0.3-0.5 measured for soft tissue on bone, 0.4 used in the FE hand model).
  Printed as a dorsal bridge with snap-in clips over the tendon groove, it also lets
  the moment arm be tuned by seating a clip further forward or back on a cammed surface,
  and a flexible sheath over that surface is what augments the fingertip force-velocity
  workspace.
bio_scale_mm:
- 15.0
- 45.0
print_scale_mm:
- 12.0
- 40.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- passive
parameters:
- name: clip spacing along segment
  min: 8
  max: 25
  unit: mm
  note: design value; wrist retinaculum splits six compartments over a short span
- name: clip opening width
  min: 2
  max: 6
  unit: mm
  note: for Dyneema or thread lines; printed strap version needs 4-6 mm
- name: tendon-to-axis distance (moment arm)
  min: 3
  max: 12
  unit: mm
  note: set by which clip position is used
- name: channel clearance
  min: 0.2
  max: 0.6
  unit: mm
  note: running fit so the line glides without pinching
- name: restraint height over bone surface
  min: 1
  max: 4
  unit: mm
  note: keeps the line off the hinge axis, design value
- name: channel friction coefficient
  min: 0.3
  max: 0.5
  unit: '-'
  note: soft tissue on bone; 0.4 used in the FE hand model
- name: tendon working load
  min: 19
  max: 29
  unit: N
  note: finger extensor tension range (Ketchum, in Griffin 2012)
- name: strap thickness
  min: 1.6
  max: 4
  unit: mm
  note: biological slip is thin and broad, so print it thicker than anatomy
references:
- doi: 10.2174/1874325001206010036
  arxiv: null
  title: Management of Extensor Tendon Injuries
  year: 2012
  resolved: true
- doi: 10.1109/tnsre.2022.3146906
  arxiv: null
  title: Biomechanical Analysis of the Effect of the Finger Extensor Mechanism on
    Hand Grasping Performance
  year: 2022
  resolved: true
- doi: 10.1109/tro.2022.3200006
  arxiv: null
  title: 'An Anthropomorphic Robotic Finger With Innate Human-Finger-Like Biomechanical
    Advantages Part I: Design, Ligamentous Joint, and Extensor Mechanism'
  year: 2022
  resolved: true
tags:
- grasp
- reach
- conform
confidence: 0.85
status: verified
restricted: false
notes: 'Overlaps route: this is the restraint/pulley side of tendon routing, and the
  suggestion is that the route template carry a dorsal clip pattern rather than a
  plain groove. Simplest brick in this seed to print and test, hence the high confidence,
  but note the anatomical restraint named in the source sits at the wrist, so the
  finger version is an analogy; the sources give no dimensions for the finger retinacula
  and the sizes here are printed-geometry proposals. bio_scale_mm is the width of
  the restrained tendon region (adult wrist retinaculum to finger sling), print_scale
  a clip bridge for a 6-10 mm finger segment. No print evidence in any source read.'
provenance:
  query: human finger extensor mechanism tendon
  seed: s173
  source: openalex
  worker: s173
  batch: 1
---

# Extensor retinacular restraint against bowstringing

Organism: Homo sapiens (human dorsal extensor retinacula).

Structure. Fibrous bands that clamp the dorsal tendons down onto bone: the extensor retinaculum over the wrist divides them into six compartments, and thinner retinacular slings hold the central and terminal slips to the phalanges. The slips themselves are flat and broad over the finger joints, semicircular in cross-section proximally and a biconcave disk distally.

Function. They stop tendons bowstringing away from the joint under load, so pull becomes joint rotation rather than wasted excursion, and they keep each tendon on its own path. Weak distal extension can survive an injury through retinacular tenodesis alone, which shows how much of the mechanism's action depends on restraint.

Mechanism. Restraint holds the tendon close to the joint centre, fixing a small and repeatable moment arm; releasing it distally is what lets the lateral bands migrate volar and reverse their action in a boutonniere deformity. The same restraint presses a flat slip against bone, which spreads pressure but also makes the tissue prone to adhesion, so a printed version wants a thicker strap running in a low-friction channel (0.3-0.5 measured for soft tissue on bone, 0.4 used in the FE hand model). Printed as a dorsal bridge with snap-in clips over the tendon groove, it also lets the moment arm be tuned by seating a clip further forward or back on a cammed surface, and a flexible sheath over that surface is what augments the fingertip force-velocity workspace.

Scale: organism 15 to 45 mm; proposed brick 12 to 40 mm.

References:
- Management of Extensor Tendon Injuries (2012), doi:10.2174/1874325001206010036
- Biomechanical Analysis of the Effect of the Finger Extensor Mechanism on Hand Grasping Performance (2022), doi:10.1109/tnsre.2022.3146906
- An Anthropomorphic Robotic Finger With Innate Human-Finger-Like Biomechanical Advantages Part I: Design, Ligamentous Joint, and Extensor Mechanism (2022), doi:10.1109/tro.2022.3200006

Notes. Overlaps route: this is the restraint/pulley side of tendon routing, and the suggestion is that the route template carry a dorsal clip pattern rather than a plain groove. Simplest brick in this seed to print and test, hence the high confidence, but note the anatomical restraint named in the source sits at the wrist, so the finger version is an analogy; the sources give no dimensions for the finger retinacula and the sizes here are printed-geometry proposals. bio_scale_mm is the width of the restrained tendon region (adult wrist retinaculum to finger sling), print_scale a clip bridge for a 6-10 mm finger segment. No print evidence in any source read.
