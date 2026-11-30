---
id: blk_mollusc_radular_tooth_ribbon
name: Mollusc radular tooth ribbon
organism: Mollusca radula (chitons and grazing gastropods), e.g. Chaetopleura spp.
structure: A flexible chitinous ribbon, stretched over a cartilaginous support on
  a muscular hydrostat, carries many transverse rows of mineralised teeth; new rows
  form behind and old worn rows are shed in front.
function: 'Rasps algae, biofilm and encrusting growth off rock: the animal presses
  the ribbon onto the surface, sweeps it, and continuously replaces dulled teeth.'
mechanism: Each hard tooth is bonded into a soft backing, so the array conforms to
  the rock while the tips alone take the wear and the load. The support plate presents
  a cutting edge only where the ribbon is pressed, so conformity and force are decoupled.
  Because scraping is shared over many small teeth, worn or broken elements do not
  stop the rasp, and shedding keeps a fresh edge available.
bio_scale_mm:
- 5.0
- 40.0
print_scale_mm:
- 50.0
- 90.0
fdm_evidence: []
other_print_evidence:
- Printed pin/holder array with brass nail hard tips press-fitted into polycarbonate
  elastic elements, i.e. hard elements carried in a compliant printed body (Nagaoka
  2026); print process not named
actuation:
- passive
- tendon
- servo
- host_jaw
parameters:
- name: tooth elements per pad
  min: 21
  max: 66
  unit: count
  note: element counts demonstrated in the two printed pin arrays
- name: element pitch
  min: 5
  max: 8
  unit: mm
  note: lower bound set by the 5 mm spring bore; published pitch lost in text extraction
- name: insert tip diameter
  min: 2
  max: 5
  unit: mm
  note: brass nail tips used in both prototypes
- name: per element load
  min: 0
  max: 5
  unit: N
  note: modelled normal force range (Nagaoka)
- name: array holding / scrape force
  min: 5
  max: 34
  unit: N
  note: measured engagement forces per unit
- name: grain size engaged
  min: 0.3
  max: 0.5
  unit: mm
  note: '#40 sandpaper test surfaces in both papers'
- name: conformable relief
  min: 10
  max: 200
  unit: mm
  note: 20 mm test relief (Kato) up to the 100-200 mm rock scale Nagaoka sized its
    unit for
references:
- doi: null
  arxiv: '2603.16543'
  title: A Pin-Array Structured Climbing Robot for Stable Locomotion on Steep Rocky
    Terrain
  year: 2026
  resolved: true
- doi: 10.1109/robio55434.2022.10011858
  arxiv: '2601.08143'
  title: A Pin-Array Structure for Gripping and Shape Recognition of Convex and Concave
    Terrain Profiles
  year: 2026
  resolved: true
tags:
- scrape
- clean
- conform
confidence: 0.6
status: parked
restricted: false
notes: 'Most directly useful for this gripper''s scraping duty on concave surfaces,
  and the one card whose printed form is genuinely dual-material: a TPU backing with
  press-fitted PETG or brass pins, replaceable when worn. Overlaps pad_bristle (bristle
  arrays for debris capture) and pad_scales; differs by carrying hard replaceable
  tips. PROVENANCE CAVEAT: no biological source in this seed - the radula analogy
  is mine, and bio_scale_mm (radular ribbon) is my estimate, not source-reported.
  The sources'' consumable-tip evidence is the brass nails in printed pins, which
  is what makes replaceability credible at print scale.'
provenance:
  query: pin array gripper
  seed: s062
  source: arxiv
  worker: s062
  batch: 1
---

# Mollusc radular tooth ribbon

Organism: Mollusca radula (chitons and grazing gastropods), e.g. Chaetopleura spp..

Structure. A flexible chitinous ribbon, stretched over a cartilaginous support on a muscular hydrostat, carries many transverse rows of mineralised teeth; new rows form behind and old worn rows are shed in front.

Function. Rasps algae, biofilm and encrusting growth off rock: the animal presses the ribbon onto the surface, sweeps it, and continuously replaces dulled teeth.

Mechanism. Each hard tooth is bonded into a soft backing, so the array conforms to the rock while the tips alone take the wear and the load. The support plate presents a cutting edge only where the ribbon is pressed, so conformity and force are decoupled. Because scraping is shared over many small teeth, worn or broken elements do not stop the rasp, and shedding keeps a fresh edge available.

Scale: organism 5 to 40 mm; proposed brick 50 to 90 mm.

Other print evidence (not FDM):
- Printed pin/holder array with brass nail hard tips press-fitted into polycarbonate elastic elements, i.e. hard elements carried in a compliant printed body (Nagaoka 2026); print process not named

References:
- A Pin-Array Structured Climbing Robot for Stable Locomotion on Steep Rocky Terrain (2026), arXiv:2603.16543
- A Pin-Array Structure for Gripping and Shape Recognition of Convex and Concave Terrain Profiles (2026), doi:10.1109/robio55434.2022.10011858

Notes. Most directly useful for this gripper's scraping duty on concave surfaces, and the one card whose printed form is genuinely dual-material: a TPU backing with press-fitted PETG or brass pins, replaceable when worn. Overlaps pad_bristle (bristle arrays for debris capture) and pad_scales; differs by carrying hard replaceable tips. PROVENANCE CAVEAT: no biological source in this seed - the radula analogy is mine, and bio_scale_mm (radular ribbon) is my estimate, not source-reported. The sources' consumable-tip evidence is the brass nails in printed pins, which is what makes replaceability credible at print scale.
