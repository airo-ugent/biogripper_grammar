---
id: blk_strain_deployed_kirigami_scraper_flap
name: Strain-deployed kirigami scraper flap
organism: none; slotted polyimide film flaps and a dual-cam deployer on a capsule
  biopsy robot
structure: Slots in a flat film leave the skin flush in transit; stretching the film
  buckles the panels outward into sharp protrusions, each backed by an internal fan-shaped
  cavity that catches the cut.
function: Keeps the device low-profile through a route too small for forceps, then
  cuts and rolls a shallow disc on contact and retains it for histology.
mechanism: Axial strain becomes out-of-plane rotation because the slotted hinges have
  almost no bending stiffness, giving a stable 34 degree deployment at 15 percent
  strain. Penetration self-limits at the film stiffness and protrusion geometry, median
  0.61 mm (range 0.46-0.66 mm) on porcine tissue, and rotation after entry turns puncture
  into a rotary scrape.
bio_scale_mm:
- 0.46
- 0.66
print_scale_mm:
- 30.0
- 80.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- tendon
parameters:
- name: film_youngs_modulus
  min: 20
  max: 20
  unit: MPa
  note: bench-measured for the polyimide film; softer TPU filament lands in the same
    modulus decade, which is what makes a print plausible
- name: applied_strain
  min: 15
  max: 15
  unit: percent
  note: strain holding the reported deployment angle
- name: deployment_angle
  min: 34
  max: 34
  unit: deg
  note: stable angle at 15 percent strain
- name: penetration_depth
  min: 0.46
  max: 0.66
  unit: mm
  note: reported engagement depth; the source gives no flap size, which is why bio_scale_mm
    is this range
- name: collected_mass
  min: 10.9
  max: 18.9
  unit: mg
  note: stomach to intestine yield, comparable to forceps
- name: print_flap_height
  min: 3
  max: 8
  unit: mm
  note: proposed, about tenfold scale-up since 0.5 mm is below FDM feature resolution
- name: hinge_slot_width
  min: 0.8
  max: 2
  unit: mm
  note: proposed, at least one printed wall so the hinge survives cycling
- name: flap_count_around_axis
  min: 3
  max: 8
  unit: count
  note: proposed; source gives no count
references:
- doi: null
  arxiv: '2602.06207'
  title: Bioinspired Kirigami Capsule Robot for Minimally Invasive Gastrointestinal
    Biopsy
  year: 2026
  resolved: true
tags:
- scrape
- capture
- reach
confidence: 0.45
status: verified
restricted: false
notes: 'Abstract only, no text file supplied, and it is the source of every number
  above. Both evidence lists empty deliberately: the flaps are polyimide film on a
  dual cam and the source names no additive process, so there is no FDM build and
  no print by another process to record. print_scale_mm 30-80 mm is my choice for
  a fingertip lip that stows flush to enter a tube and protrudes to scrape outward.
  Confidence is low because the two things that make it work, near-zero hinge stiffness
  and a sharp edge, are exactly what a 5-150 mm filament print struggles with: expect
  a TPU hinge to tear or a PETG hinge to yield instead of holding 34 degrees. Overlap:
  pad_microspine prints hinged protrusions in a soft pad freed at a print pause, and
  tip_bistable owns flat-to-protruding snap; new here is strain-driven non-bistable
  deployment with a stated angle-versus-strain pair, self-limited engagement depth
  and a retention cavity. Doubt: a biopsy capsule is a weak donor for a cleaning gripper,
  so only the stow-and-protrude geometry is carded.'
provenance:
  query: robot scraping
  seed: k001
  source: arxiv
  worker: k001
  batch: 4
---

# Strain-deployed kirigami scraper flap

Organism: none; slotted polyimide film flaps and a dual-cam deployer on a capsule biopsy robot.

Structure. Slots in a flat film leave the skin flush in transit; stretching the film buckles the panels outward into sharp protrusions, each backed by an internal fan-shaped cavity that catches the cut.

Function. Keeps the device low-profile through a route too small for forceps, then cuts and rolls a shallow disc on contact and retains it for histology.

Mechanism. Axial strain becomes out-of-plane rotation because the slotted hinges have almost no bending stiffness, giving a stable 34 degree deployment at 15 percent strain. Penetration self-limits at the film stiffness and protrusion geometry, median 0.61 mm (range 0.46-0.66 mm) on porcine tissue, and rotation after entry turns puncture into a rotary scrape.

Scale: organism 0.46 to 0.66 mm; proposed brick 30 to 80 mm.

References:
- Bioinspired Kirigami Capsule Robot for Minimally Invasive Gastrointestinal Biopsy (2026), arXiv:2602.06207

Notes. Abstract only, no text file supplied, and it is the source of every number above. Both evidence lists empty deliberately: the flaps are polyimide film on a dual cam and the source names no additive process, so there is no FDM build and no print by another process to record. print_scale_mm 30-80 mm is my choice for a fingertip lip that stows flush to enter a tube and protrudes to scrape outward. Confidence is low because the two things that make it work, near-zero hinge stiffness and a sharp edge, are exactly what a 5-150 mm filament print struggles with: expect a TPU hinge to tear or a PETG hinge to yield instead of holding 34 degrees. Overlap: pad_microspine prints hinged protrusions in a soft pad freed at a print pause, and tip_bistable owns flat-to-protruding snap; new here is strain-driven non-bistable deployment with a stated angle-versus-strain pair, self-limited engagement depth and a retention cavity. Doubt: a biopsy capsule is a weak donor for a cleaning gripper, so only the stow-and-protrude geometry is carded.
