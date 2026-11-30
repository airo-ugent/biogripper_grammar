---
id: blk_recluse_looped_ribbon_silk_pile
name: Recluse looped ribbon silk pile
organism: Loxosceles spp. (recluse spiders), with a cribellate filistatid relative
  ('southern house spider') for comparison
structure: Instead of a round dragline, Loxosceles spins a flat ribbon silk 7-10 micron
  wide and only 50-80 nm thick, with nanopapillae protrusions on its face and a nanofibrillar
  substructure; the 5 nm cribellate fibrils of a close relative show the same fibrils
  and protrusions. The recluse then works these ribbons into loops, a web organisation
  described as previously unknown.
function: 'The ribbon is a wide, thin strand that is compliant across its width and
  stiff along its length, so it can be folded and looped into a springy, high-area
  medium that holds its shape without adhesive droplets. For a gripper the idea is
  a loop-pile wiping face: free-standing loops of flat ribbon that stay open under
  pressure and spring back after the stroke.'
mechanism: A high width-to-thickness ratio makes the strand bend one way easily and
  resist bending the other, so a ribbon can be looped and re-looped without kinking
  into a solid mat. The surface protrusions keep two ribbon faces from laminating
  together over most of their area, the same anti-matting trick the calamistrum uses
  on nanofiber wool, so the pile stays lofted. Looping introduces slack, so the medium
  is pressed and sprung rather than stretched taut, which is what a wiping face needs
  to conform to a curved surface.
bio_scale_mm:
- 0.007
- 0.01
print_scale_mm:
- 30.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
parameters:
- name: ribbon_width
  min: 0.007
  max: 0.01
  unit: mm
  note: 7-10 micron as reported in the abstract
- name: ribbon_thickness
  min: 5.0e-05
  max: 8.0e-05
  unit: mm
  note: 50-80 nm as reported; width-to-thickness ratio of roughly 100 is the property
    worth copying
- name: fibril_diameter
  min: 5.0e-06
  max: 5.0e-06
  unit: mm
  note: 5 nm cribellate fibrils in the relative, reported for comparison; below any
    FDM capability
- name: printed_ribbon_width
  min: 2
  max: 8
  unit: mm
  note: 'our proposal: keep the ribbon flat and wide at print scale; a flat 2-8 mm
    wall printed in TPU is the printable analogue of the cross-section ratio'
- name: loop_height
  min: 3
  max: 10
  unit: mm
  note: our proposal; the source reports that ribbons are formed into loops but gives
    no loop dimensions
references:
- doi: 10.21220/s2h662
  arxiv: null
  title: 'The Thin Ribbon Silk Of The Brown Recluse Spider: Structure, Mechanical
    Behavior, And Biomimicry'
  year: 2016
  resolved: true
tags:
- wipe
- brush
- conform
- capture
confidence: 0.35
status: verified
restricted: false
notes: 'Based on the abstract only - this hit had no fetched full text, so the only
  numbers available are those quoted in the abstract (ribbon 7-10 micron wide, 50-80
  nm thick, 5 nm cribellate fibrils, nanopapillae) and nothing is known about loop
  geometry or any mechanical test result beyond ''typical of other spider silks''.
  No source printed or fabricated a robotic version, so both evidence lists are empty;
  Koebley''s biomimetic work is spin-coating of silkworm silk, a coating process,
  not a print. Low confidence is about the pile, not the concept: continuous FDM loops
  in TPU need sacrificial support or a bridging toolpath and abrade away quickly,
  and if that fails the fallback is a dense flat ribbon brush rather than loops. Overlaps
  pad_bristle (insect grooming setae and combs) as a standing-fiber medium on a tip,
  and shares its anti-matting logic with the calamistrum nanoripple card; the distinct
  contribution is slack-looped flat-ribbon media as a conforming wiping face. Worth
  a targeted re-scout for loop-pile brush printing evidence before this is promoted.'
provenance:
  query: spider silk handling leg combs
  seed: s186
  source: openalex
  worker: s186
  batch: 1
---

# Recluse looped ribbon silk pile

Organism: Loxosceles spp. (recluse spiders), with a cribellate filistatid relative ('southern house spider') for comparison.

Structure. Instead of a round dragline, Loxosceles spins a flat ribbon silk 7-10 micron wide and only 50-80 nm thick, with nanopapillae protrusions on its face and a nanofibrillar substructure; the 5 nm cribellate fibrils of a close relative show the same fibrils and protrusions. The recluse then works these ribbons into loops, a web organisation described as previously unknown.

Function. The ribbon is a wide, thin strand that is compliant across its width and stiff along its length, so it can be folded and looped into a springy, high-area medium that holds its shape without adhesive droplets. For a gripper the idea is a loop-pile wiping face: free-standing loops of flat ribbon that stay open under pressure and spring back after the stroke.

Mechanism. A high width-to-thickness ratio makes the strand bend one way easily and resist bending the other, so a ribbon can be looped and re-looped without kinking into a solid mat. The surface protrusions keep two ribbon faces from laminating together over most of their area, the same anti-matting trick the calamistrum uses on nanofiber wool, so the pile stays lofted. Looping introduces slack, so the medium is pressed and sprung rather than stretched taut, which is what a wiping face needs to conform to a curved surface.

Scale: organism 0.007 to 0.01 mm; proposed brick 30 to 60 mm.

References:
- The Thin Ribbon Silk Of The Brown Recluse Spider: Structure, Mechanical Behavior, And Biomimicry (2016), doi:10.21220/s2h662

Notes. Based on the abstract only - this hit had no fetched full text, so the only numbers available are those quoted in the abstract (ribbon 7-10 micron wide, 50-80 nm thick, 5 nm cribellate fibrils, nanopapillae) and nothing is known about loop geometry or any mechanical test result beyond 'typical of other spider silks'. No source printed or fabricated a robotic version, so both evidence lists are empty; Koebley's biomimetic work is spin-coating of silkworm silk, a coating process, not a print. Low confidence is about the pile, not the concept: continuous FDM loops in TPU need sacrificial support or a bridging toolpath and abrade away quickly, and if that fails the fallback is a dense flat ribbon brush rather than loops. Overlaps pad_bristle (insect grooming setae and combs) as a standing-fiber medium on a tip, and shares its anti-matting logic with the calamistrum nanoripple card; the distinct contribution is slack-looped flat-ribbon media as a conforming wiping face. Worth a targeted re-scout for loop-pile brush printing evidence before this is promoted.
