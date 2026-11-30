---
id: blk_lateral_confinement_ring_for_soft_pad
name: Lateral-confinement ring for soft pad
organism: Homo sapiens (human heel fat pad plus its clinical containment device)
structure: 'The pad''s own boundary geometry plus the clinical counterpart: a low,
  stiff cup wall that stands proud of the heel and walls in the fat pad laterally,
  recommended alongside arch taping for heel fat pad syndrome. Biologically the pad
  already has such a boundary, because its septa are anchored to skin and periosteum
  and thinning or spread of the pad is what marks the symptomatic state.'
function: 'Containment restores the cushion without changing the padding material:
  a thin pad that has spread laterally is a thin pad that no longer protects, and
  the reported symptom group had ultrasound thickness 7.23 mm against 10.36 mm, with
  a >= 8.77 mm threshold proposed for a pain-free heel. The device is meant to hold
  the fat up and in so the loaded thickness - not the material - comes back.'
mechanism: 'A soft layer between rigid platens carries load only until it can flow
  sideways; blocking that flow raises the effective normal stiffness of the whole
  brick and its resistance to punch-through while leaving the skin''s local compliance
  untouched, so a thin soft pad can be made to behave like a thick one under a scraping
  point load. The lever is geometric and reversible - gap size, ring height, ring
  wall thickness - so a template can sweep stiffness with one print rather than changing
  filament durometer. The catch from the biology: confinement only works if the compartments
  stay sealed, so a ring outside a leaking (open-cell) infill does nothing.'
bio_scale_mm:
- 7.2
- 20.5
print_scale_mm:
- 25.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- other
parameters:
- name: unloaded_thickness
  min: 19.55
  max: 20.45
  unit: mm
  note: bio radiographic unloaded pad thickness, HFPS vs healthy (Chang 2022) - statistically
    the same, i.e. thickness alone does not explain the pain
- name: loaded_thickness
  min: 11.81
  max: 14.02
  unit: mm
  note: bio loaded pad thickness, healthy vs HFPS means (Chang 2022)
- name: compressibility_ratio
  min: 0.6
  max: 0.69
  unit: '-'
  note: loaded/unloaded thickness; no between-group difference in the same study -
    so tune a brick's ring by absolute loaded thickness, not by this ratio
- name: print_confinement_gap
  min: 0.1
  max: 0.4
  unit: fraction of pad height
  note: 'print proposal: clearance between contact-skin edge and ring inner wall.
    No source gives a value; the bio bracket is that an unconstrained thin pad fails
    and a contained one works'
- name: print_ring_height
  min: 4
  max: 10
  unit: mm
  note: 'print proposal: at least the pad height, so the ring meets a scraping surface
    before the soft skin edge does and cannot be peeled back'
- name: print_ring_wall_thickness
  min: 1.5
  max: 4
  unit: mm
  note: print proposal, PETG or PLA ring against a TPU skin; under about 1.5 mm the
    ring bends out of the way and stops confining
- name: print_ring_openness
  min: 1
  max: 2.5
  unit: '-'
  note: 'print proposal: plan-form aspect of the loop; an open C instead of a closed
    O releases confinement along the opening, which is also how you let the brick
    reach into a corner'
- name: peak_pressure_to_spread
  min: 28.4
  max: 31.7
  unit: N/cm2
  note: bio peak barefoot walking heel pressure (Chang 2022) - reference load for
    the ring's design check
references:
- doi: 10.1186/s13047-022-00568-x
  arxiv: null
  title: What do we actually know about a common cause of plantar heel pain? A scoping
    review of heel fat pad syndrome
  year: 2022
  resolved: true
- doi: 10.1186/1757-1146-4-s1-i14
  arxiv: null
  title: 'The heel fat pad: mechanical properties and clinical applications'
  year: 2011
  resolved: true
- doi: 10.5005/jp-journals-10040-1246
  arxiv: null
  title: 'Different Measurement Methods of Heel Pad Thickness and their Clinical Implications:
    A Narrative Review'
  year: 2022
  resolved: true
- doi: 10.1016/j.clinbiomech.2024.106294
  arxiv: null
  title: Changes in functional characteristics of heel fat pad with age
  year: 2024
  resolved: true
tags:
- conform
- stiffen
- scrape
- wipe
- reach
confidence: 0.7
status: merged
restricted: false
notes: 'OVERLAP: no existing brick is a confinement ring for a pad; the nearest are
  blk_digital_cushion_hemispherical_preload (preload geometry) and blk_auxetic_lattice_orientation_tuned_caging_finger
  (tuning a lattice''s response by wall orientation), plus the two heel-pad bricks
  for the padding itself. Value for the library: stiffness control by geometry at
  assembly time, which is a template parameter, not a material choice - and it is
  the one mechanism here with a real clinical device behind it rather than only anatomy.
  DOUBT / honesty: the sources recommend viscoelastic heel cups and low-dye arch taping
  but the scoping review''s own conclusion is that there are NO randomised trials
  of them and the evidence base is thin, so the mechanism claim is my mechanical reading
  of confinement, with the bio anchor being the pad-thinning data (7.23 vs 10.36 mm,
  >= 8.77 mm threshold) rather than a proven treatment effect. The arch-taping half
  of the same recommendation set is a tension-band device, closer to existing tether
  bricks, and I did not build a card on it. The viscoelastic heel cups are commercial
  moulded products and their process is never stated in the fetched text, so they
  are NOT in either print-evidence list. ''other'' in actuation is only for a version
  where the ring is a separate clamped part swapped by the host gripper. Embedded
  instructions: none found in the fetched texts.'
provenance:
  query: heel fat pad septa structure
  seed: z001
  source: openalex
  worker: z001
  batch: 2
---

# Lateral-confinement ring for soft pad

Organism: Homo sapiens (human heel fat pad plus its clinical containment device).

Structure. The pad's own boundary geometry plus the clinical counterpart: a low, stiff cup wall that stands proud of the heel and walls in the fat pad laterally, recommended alongside arch taping for heel fat pad syndrome. Biologically the pad already has such a boundary, because its septa are anchored to skin and periosteum and thinning or spread of the pad is what marks the symptomatic state.

Function. Containment restores the cushion without changing the padding material: a thin pad that has spread laterally is a thin pad that no longer protects, and the reported symptom group had ultrasound thickness 7.23 mm against 10.36 mm, with a >= 8.77 mm threshold proposed for a pain-free heel. The device is meant to hold the fat up and in so the loaded thickness - not the material - comes back.

Mechanism. A soft layer between rigid platens carries load only until it can flow sideways; blocking that flow raises the effective normal stiffness of the whole brick and its resistance to punch-through while leaving the skin's local compliance untouched, so a thin soft pad can be made to behave like a thick one under a scraping point load. The lever is geometric and reversible - gap size, ring height, ring wall thickness - so a template can sweep stiffness with one print rather than changing filament durometer. The catch from the biology: confinement only works if the compartments stay sealed, so a ring outside a leaking (open-cell) infill does nothing.

Scale: organism 7.2 to 20.5 mm; proposed brick 25 to 60 mm.

References:
- What do we actually know about a common cause of plantar heel pain? A scoping review of heel fat pad syndrome (2022), doi:10.1186/s13047-022-00568-x
- The heel fat pad: mechanical properties and clinical applications (2011), doi:10.1186/1757-1146-4-s1-i14
- Different Measurement Methods of Heel Pad Thickness and their Clinical Implications: A Narrative Review (2022), doi:10.5005/jp-journals-10040-1246
- Changes in functional characteristics of heel fat pad with age (2024), doi:10.1016/j.clinbiomech.2024.106294

Notes. OVERLAP: no existing brick is a confinement ring for a pad; the nearest are blk_digital_cushion_hemispherical_preload (preload geometry) and blk_auxetic_lattice_orientation_tuned_caging_finger (tuning a lattice's response by wall orientation), plus the two heel-pad bricks for the padding itself. Value for the library: stiffness control by geometry at assembly time, which is a template parameter, not a material choice - and it is the one mechanism here with a real clinical device behind it rather than only anatomy. DOUBT / honesty: the sources recommend viscoelastic heel cups and low-dye arch taping but the scoping review's own conclusion is that there are NO randomised trials of them and the evidence base is thin, so the mechanism claim is my mechanical reading of confinement, with the bio anchor being the pad-thinning data (7.23 vs 10.36 mm, >= 8.77 mm threshold) rather than a proven treatment effect. The arch-taping half of the same recommendation set is a tension-band device, closer to existing tether bricks, and I did not build a card on it. The viscoelastic heel cups are commercial moulded products and their process is never stated in the fetched text, so they are NOT in either print-evidence list. 'other' in actuation is only for a version where the ring is a separate clamped part swapped by the host gripper. Embedded instructions: none found in the fetched texts.
