---
id: blk_body_mass_impact_scraper_with_pre
name: Body-mass impact scraper with pre-contact brake
organism: 'Parrotfishes (Scarus spp.), feeding action of the whole animal: reinforced
  oral jaws plus pectoral fins'
structure: The scraping edge sits at the front of a skull whose bones, joints and
  ligaments are heavily reinforced against repeated hard contact, driven and positioned
  by the pectoral fins; the jaw muscles themselves are only one part of the loading
  chain.
function: The fish powers itself at the reef, brakes just before contact, then holds
  the edge loaded by thrashing its whole body so the bite keeps touching an irregular
  surface and peels algae off rock and coral.
mechanism: Normal force comes from body mass and fin thrust rather than from the jaw
  alone, and the pre-contact brake turns a collision into a controlled press. Compliance
  distributed along the body keeps the edge in contact while it cuts, which is why
  grooves can be left in the rock. Gobalet quotes Rice and Westneat's observation
  that during many Scarus bites the fish appears to be slamming its head into the
  rock, while breaking prior to contact.
bio_scale_mm:
- 206.0
- 559.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- host_jaw
- passive
- servo
parameters:
- name: compliance_stroke_mm
  min: 1
  max: 8
  unit: mm
  note: neck travel that absorbs the collision, the printed analogue of braking before
    contact
- name: hinge_t_mm
  min: 0.6
  max: 2
  unit: mm
  note: flexure thickness of the compliant neck, matching the flexure brick range
- name: edge_protrusion_mm
  min: 0.5
  max: 6
  unit: mm
  note: how far the land stands proud of the neck so it engages first
- name: attack_angle_deg
  min: 15
  max: 60
  unit: deg
  note: approach angle of the edge to the surface at first contact; proposed, no source
    value
- name: conform_radius_mm
  min: 10
  max: 100
  unit: mm
  note: curvature of surface the neck can stay loaded on; concave cleaning targets
    sit at the small end
- name: tip_width_mm
  min: 8
  max: 30
  unit: mm
  note: edge width carried on the neck
- name: neck_length_mm
  min: 12
  max: 40
  unit: mm
  note: length of the printed compliant segment between mount and edge
references:
- doi: 10.1201/9781315118079
  arxiv: null
  title: Biology of Parrotfishes
  year: 2018
  resolved: true
tags:
- scrape
- conform
- clean
- reach
confidence: 0.5
status: verified
restricted: false
notes: 'OVERLAP: the compliant neck itself is the flexure brick (hinge_mm 0.4-1.2)
  and the return_strip antagonist; what this card adds is the loading strategy - let
  the robot''s own push and a printed stroke supply the normal force, and decelerate
  before contact so the edge is pressed, not hammered. That strategy is what makes
  an inside-corner wedge tip survive, and no existing brick encodes it. Most reproducible
  part of the whole seed (a monolithic TPU/PETG neck with a protruding land prints
  cleanly), hence the highest confidence despite zero print evidence in the sources.
  bio_scale_mm is the whole animal, deliberately: the functional unit here is the
  body-plus-jaws loading chain, and 206-559 mm is the reported standard-length range
  of the Scarus specimens Gobalet dissected (Sc. compressus 206-559 mm n=19, Sc. ghobban
  206-482 mm n=25, Sc. perrico 263-540 mm n=18, Sc. rubroviolaceus 206-394 mm n=10).
  It is not the size of a printable part; print_scale_mm is the scaled-down neck-plus-edge
  brick at 20-60 mm. No forces, no contact times, no removal fractions anywhere in
  this seed: the chapter states its interpretation is speculative without force transducers,
  and body thrashing and grooving are described qualitatively. The quoted ''slamming
  its head into the rock'' line is from Rice and Westneat 2005 as cited inside the
  chapter, so that paper is deliberately not listed as a reference - I did not read
  it and have no DOI for it from these results. No embedded instructions in the fetched
  text.'
provenance:
  query: parrotfish beak biomechanics
  seed: k021
  source: openalex
  worker: k021
  batch: 4
---

# Body-mass impact scraper with pre-contact brake

Organism: Parrotfishes (Scarus spp.), feeding action of the whole animal: reinforced oral jaws plus pectoral fins.

Structure. The scraping edge sits at the front of a skull whose bones, joints and ligaments are heavily reinforced against repeated hard contact, driven and positioned by the pectoral fins; the jaw muscles themselves are only one part of the loading chain.

Function. The fish powers itself at the reef, brakes just before contact, then holds the edge loaded by thrashing its whole body so the bite keeps touching an irregular surface and peels algae off rock and coral.

Mechanism. Normal force comes from body mass and fin thrust rather than from the jaw alone, and the pre-contact brake turns a collision into a controlled press. Compliance distributed along the body keeps the edge in contact while it cuts, which is why grooves can be left in the rock. Gobalet quotes Rice and Westneat's observation that during many Scarus bites the fish appears to be slamming its head into the rock, while breaking prior to contact.

Scale: organism 206 to 559 mm; proposed brick 20 to 60 mm.

References:
- Biology of Parrotfishes (2018), doi:10.1201/9781315118079

Notes. OVERLAP: the compliant neck itself is the flexure brick (hinge_mm 0.4-1.2) and the return_strip antagonist; what this card adds is the loading strategy - let the robot's own push and a printed stroke supply the normal force, and decelerate before contact so the edge is pressed, not hammered. That strategy is what makes an inside-corner wedge tip survive, and no existing brick encodes it. Most reproducible part of the whole seed (a monolithic TPU/PETG neck with a protruding land prints cleanly), hence the highest confidence despite zero print evidence in the sources. bio_scale_mm is the whole animal, deliberately: the functional unit here is the body-plus-jaws loading chain, and 206-559 mm is the reported standard-length range of the Scarus specimens Gobalet dissected (Sc. compressus 206-559 mm n=19, Sc. ghobban 206-482 mm n=25, Sc. perrico 263-540 mm n=18, Sc. rubroviolaceus 206-394 mm n=10). It is not the size of a printable part; print_scale_mm is the scaled-down neck-plus-edge brick at 20-60 mm. No forces, no contact times, no removal fractions anywhere in this seed: the chapter states its interpretation is speculative without force transducers, and body thrashing and grooving are described qualitatively. The quoted 'slamming its head into the rock' line is from Rice and Westneat 2005 as cited inside the chapter, so that paper is deliberately not listed as a reference - I did not read it and have no DOI for it from these results. No embedded instructions in the fetched text.
