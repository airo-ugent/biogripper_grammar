---
id: blk_pressure_equalising_chamber_floor_under
name: Pressure-equalising chamber floor under slats
organism: Echeneis naucrates (linesided suckerfish, Echeneidae), anterior cardinal
  sinus forming the floor of the disc's lamellar chambers
structure: Two exceptionally large thin-walled veins, 2.8 to 3.3 mm in diameter (11.2
  to 13.2 per cent of head width), lie directly under the lamellae instead of inside
  the skull as in other fishes; in a related fish the same vessel is 0.84 mm and sits
  inside the neurocranium. When a slat stands up, that vein and its epithelium become
  the floor of the sealed compartment between two slats, with erector and depressor
  muscles flanking it.
function: It keeps the pressure under the attached disc uniform, so one under-rotated
  slat does not become a leak that ends a long ride. The animal gets this without
  a pump, a sensor or any control.
mechanism: On a curved or irregular host the slats rotate by different amounts, so
  neighbouring compartments sit at different sub-ambient pressures. The compliant
  sinus wall bulges passively into whichever compartment pulls hardest, which levels
  the mean pressure under the disc and removes the focal gradients that drive seep
  under the rim. The posterior 30 per cent of the disc, which has no sealed compartments,
  instead relies on a wider rim land and a larger cavity volume, i.e. two independent
  anti-leak strategies in one pad.
bio_scale_mm:
- 2.8
- 30.0
print_scale_mm:
- 40.0
- 80.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- hydraulic
parameters:
- name: sealed_fraction_of_pad_length
  min: 0.6
  max: 0.8
  unit: fraction
  note: 'source: discrete sealed compartments over the anterior about 70 per cent,
    one continuous suction region posteriorly'
- name: floor_membrane_thickness_mm
  min: 0.8
  max: 2.5
  unit: mm
  note: proposed thin printed TPU wall that must deflect at a few kPa without bursting
- name: chamber_pitch_mm
  min: 8.0
  max: 20.0
  unit: mm
  note: proposed; one compartment per slat gap
- name: equalising_port_diameter_mm
  min: 0.6
  max: 3.0
  unit: mm
  note: proposed intercompartment throat sized from the reported 2.8-3.3 mm vessel
    diameter, scaled to the pad
- name: floor_bulge_deflection_mm
  min: 0.3
  max: 1.5
  unit: mm
  note: proposed working travel of the shared floor
- name: rim_land_width_mm
  min: 2.0
  max: 6.0
  unit: mm
  note: source says the posterior land is wider than the anterior one (longer seal
    path, Darcy); absolute widths not reported
- name: hold_tenacity_kPa
  min: 10.0
  max: 100.0
  unit: kPa
  note: 'source: remora tenacity up to about 100 kPa (Zou 2016 comparison); sets the
    pressure the shared chamber must hold'
references:
- doi: 10.1038/s41598-017-06429-z
  arxiv: null
  title: Remora cranial vein morphology and its functional implications for attachment
  year: 2017
  resolved: true
- doi: 10.1038/srep37221
  arxiv: null
  title: The Adhesive System and Anisotropic Shear Force of Guizhou Gastromyzontidae
  year: 2016
  resolved: true
- doi: 10.1096/fasebj.29.1_supplement.865.9
  arxiv: null
  title: Functional Morphology of the Remora Adhesive Disc
  year: 2015
  resolved: true
tags:
- adhere
- conform
- wipe
confidence: 0.4
status: verified
restricted: false
notes: 'Overlap: this is the verified morphometry the existing blk_remora_adaptive_suction_disc
  card was missing - that card flags its own evidence as thin (it was built off two
  unrelated arXiv namesakes) and recommends re-scouting ''remora adhesive disc biomimetic'';
  this seed delivers that morphology. Print translation I propose: a slat deck over
  one shared compliant chamber (or chambers linked by small throats) so an unevenly
  seated pad on a concave target self-levels instead of leaking at the least-conforming
  slat. No print evidence of any kind in this seed for the idea. hydraulic is recorded
  truthfully per brief-03 and is a criterion-2 problem for promotion (no pneumatics,
  SMA or hydraulic drive); the mechanism itself is passive, so the actuation a brick
  needs is passive plus host_jaw squeeze - curator decision. bio_scale_mm min is the
  reported vein diameter, max the derived head width (21-30 mm) that the chamber field
  sits under; the functional unit is the under-disc chamber floor, not the vessel.'
provenance:
  query: remora adhesive disc spinules friction
  seed: g020
  source: openalex
  worker: g020
  batch: 3
---

# Pressure-equalising chamber floor under slats

Organism: Echeneis naucrates (linesided suckerfish, Echeneidae), anterior cardinal sinus forming the floor of the disc's lamellar chambers.

Structure. Two exceptionally large thin-walled veins, 2.8 to 3.3 mm in diameter (11.2 to 13.2 per cent of head width), lie directly under the lamellae instead of inside the skull as in other fishes; in a related fish the same vessel is 0.84 mm and sits inside the neurocranium. When a slat stands up, that vein and its epithelium become the floor of the sealed compartment between two slats, with erector and depressor muscles flanking it.

Function. It keeps the pressure under the attached disc uniform, so one under-rotated slat does not become a leak that ends a long ride. The animal gets this without a pump, a sensor or any control.

Mechanism. On a curved or irregular host the slats rotate by different amounts, so neighbouring compartments sit at different sub-ambient pressures. The compliant sinus wall bulges passively into whichever compartment pulls hardest, which levels the mean pressure under the disc and removes the focal gradients that drive seep under the rim. The posterior 30 per cent of the disc, which has no sealed compartments, instead relies on a wider rim land and a larger cavity volume, i.e. two independent anti-leak strategies in one pad.

Scale: organism 2.8 to 30 mm; proposed brick 40 to 80 mm.

References:
- Remora cranial vein morphology and its functional implications for attachment (2017), doi:10.1038/s41598-017-06429-z
- The Adhesive System and Anisotropic Shear Force of Guizhou Gastromyzontidae (2016), doi:10.1038/srep37221
- Functional Morphology of the Remora Adhesive Disc (2015), doi:10.1096/fasebj.29.1_supplement.865.9

Notes. Overlap: this is the verified morphometry the existing blk_remora_adaptive_suction_disc card was missing - that card flags its own evidence as thin (it was built off two unrelated arXiv namesakes) and recommends re-scouting 'remora adhesive disc biomimetic'; this seed delivers that morphology. Print translation I propose: a slat deck over one shared compliant chamber (or chambers linked by small throats) so an unevenly seated pad on a concave target self-levels instead of leaking at the least-conforming slat. No print evidence of any kind in this seed for the idea. hydraulic is recorded truthfully per brief-03 and is a criterion-2 problem for promotion (no pneumatics, SMA or hydraulic drive); the mechanism itself is passive, so the actuation a brick needs is passive plus host_jaw squeeze - curator decision. bio_scale_mm min is the reported vein diameter, max the derived head width (21-30 mm) that the chamber field sits under; the functional unit is the under-disc chamber floor, not the vessel.
