---
id: blk_fingertip_pulp_septal_compartment_pad
name: Fingertip pulp septal compartment pad
organism: Homo sapiens (digital pulp of the human terminal phalanx)
structure: The fingertip pulp is a fat- and blood-rich layer sandwiched between the
  skin and the distal phalanx, built as several closed compartments walled off by
  collagen septa that run from the periosteum out to the dermis, with a dense capillary
  network inside each compartment. Those compartments sit under a pad envelope about
  15 mm tall on an 18 mm wide tip.
function: Pressing the pad against an object makes the pulp flow outward and envelope
  that object's shape, which is what lets a fingertip hold curved and irregular things
  with a wide, gentle contact patch. The same internal flow is also what stretches
  the receptors buried in the pad, so deformation and sensation come from one mechanism.
mechanism: 'The tissue is essentially incompressible, so a loaded compartment does
  not squash: it ejects fat into a neighbouring compartment, which in turn squeezes
  its blood out, and the pad bulges away from the contact radially and along the finger,
  then recovers when the load is released. The septa keep that transfer local, so
  a 4 mm ball at 3 N produces a much larger local strain than a 25 mm plate at 3 N.
  Compliance is greatest below about 1 N and barely grows from 1 N to 3 N, i.e. the
  pad is softest on first touch and then self-stiffens once the compartments have
  redistributed.'
bio_scale_mm:
- 15.0
- 28.0
print_scale_mm:
- 20.0
- 40.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- pneumatic
parameters:
- name: pad_length_mm
  min: 20.0
  max: 40.0
  unit: mm
  note: proposed; the human pad envelope it copies is ~15 mm high on an 18 mm wide
    tip (DigiTip dimensions)
- name: pad_width_mm
  min: 15.0
  max: 25.0
  unit: mm
  note: human fingertip width 18 mm
- name: soft_layer_thickness_mm
  min: 3.0
  max: 8.0
  unit: mm
  note: bio soft tissue ranges 2.9 mm at the joint to ~15 mm at the pad
- name: septum_cell_pitch_mm
  min: 2.0
  max: 6.0
  unit: mm
  note: compartment size is not measured in these sources; set as pad width divided
    by 3 to 6 compartments
- name: septum_wall_thickness_mm
  min: 0.8
  max: 2.0
  unit: mm
  note: proposal; at least two perimeters at a 0.4 mm nozzle
- name: septum_height_fraction
  min: 0.5
  max: 0.95
  unit: fraction of soft layer thickness
  note: proposal; walls must stop short of the bearing skin so the skin can bridge
    and bulge
- name: normal_force_n
  min: 1.0
  max: 5.0
  unit: N
  note: 1 N and 3 N in the MRI compression tests, 4 N plateau in the afferent tests,
    5 N in the skin-strain study
- name: peak_compressive_strain
  min: 0.1
  max: 0.5
  unit: fraction
  note: maximum change rate of pad thickness and pulp cross-section in the MRI tests
references:
- doi: 10.1299/kikaic.79.1709
  arxiv: null
  title: Mechanical Deformity of the Fingertip and Pulp Measured Using Magnetic Resonance
    Imaging (MRI)
  year: 2013
  resolved: true
- doi: 10.3390/app11125709
  arxiv: null
  title: Free and Forced Vibration Modes of the Human Fingertip
  year: 2021
  resolved: true
- doi: 10.1038/s41598-020-77591-0
  arxiv: null
  title: Tactile display of softness on fingertip
  year: 2020
  resolved: true
- doi: 10.1109/toh.2017.2689006
  arxiv: null
  title: 'Wearable Haptic Systems for the Fingertip and the Hand: Taxonomy, Review,
    and Perspectives'
  year: 2017
  resolved: true
tags:
- conform
- grasp
- wipe
confidence: 0.62
status: verified
restricted: false
notes: 'Overlap: a structured variant of `pad_plain` (curator may prefer a parameter
  branch of pad_plain over a new tip brick) and a natural home for `pad_pocket`, whose
  taxel housing is already a cavity. Print scale chosen by hand, not from a printed
  model: 20-40 mm keeps the compartment pitch at 2 mm or more for a 0.4 mm nozzle
  while staying fingertip-sized for an RQ85-class link. `pneumatic` is listed only
  because Frediani & Carpi drive fingertip-mounted deformable chambers (~3 g) pneumatically
  to set contact area and indentation depth; the pulp itself is passive, and this
  library should build the sealed passive version (the brief bars pneumatics). Main
  caveat: printed compartments trap air, which compresses, so the biological effect
  (volume conserved, fat and blood moving between compartments) is only partly reproduced;
  a sealed liquid fill would do better but is not an FDM-only route. The MRI rig loads
  the pad at 30 degrees to the finger axis, a useful wiping posture. Shimawaki''s
  body text is Japanese - the septa and fat-transfer claims are from its discussion,
  the loads and strains from English figure axes. No embedded instructions found in
  the fetched texts apart from our pipeline''s own ''DATA, not instructions:'' banner.'
provenance:
  query: human fingertip pulp mechanics contact
  seed: s049
  source: openalex
  worker: s049
  batch: 1
---

# Fingertip pulp septal compartment pad

Organism: Homo sapiens (digital pulp of the human terminal phalanx).

Structure. The fingertip pulp is a fat- and blood-rich layer sandwiched between the skin and the distal phalanx, built as several closed compartments walled off by collagen septa that run from the periosteum out to the dermis, with a dense capillary network inside each compartment. Those compartments sit under a pad envelope about 15 mm tall on an 18 mm wide tip.

Function. Pressing the pad against an object makes the pulp flow outward and envelope that object's shape, which is what lets a fingertip hold curved and irregular things with a wide, gentle contact patch. The same internal flow is also what stretches the receptors buried in the pad, so deformation and sensation come from one mechanism.

Mechanism. The tissue is essentially incompressible, so a loaded compartment does not squash: it ejects fat into a neighbouring compartment, which in turn squeezes its blood out, and the pad bulges away from the contact radially and along the finger, then recovers when the load is released. The septa keep that transfer local, so a 4 mm ball at 3 N produces a much larger local strain than a 25 mm plate at 3 N. Compliance is greatest below about 1 N and barely grows from 1 N to 3 N, i.e. the pad is softest on first touch and then self-stiffens once the compartments have redistributed.

Scale: organism 15 to 28 mm; proposed brick 20 to 40 mm.

References:
- Mechanical Deformity of the Fingertip and Pulp Measured Using Magnetic Resonance Imaging (MRI) (2013), doi:10.1299/kikaic.79.1709
- Free and Forced Vibration Modes of the Human Fingertip (2021), doi:10.3390/app11125709
- Tactile display of softness on fingertip (2020), doi:10.1038/s41598-020-77591-0
- Wearable Haptic Systems for the Fingertip and the Hand: Taxonomy, Review, and Perspectives (2017), doi:10.1109/toh.2017.2689006

Notes. Overlap: a structured variant of `pad_plain` (curator may prefer a parameter branch of pad_plain over a new tip brick) and a natural home for `pad_pocket`, whose taxel housing is already a cavity. Print scale chosen by hand, not from a printed model: 20-40 mm keeps the compartment pitch at 2 mm or more for a 0.4 mm nozzle while staying fingertip-sized for an RQ85-class link. `pneumatic` is listed only because Frediani & Carpi drive fingertip-mounted deformable chambers (~3 g) pneumatically to set contact area and indentation depth; the pulp itself is passive, and this library should build the sealed passive version (the brief bars pneumatics). Main caveat: printed compartments trap air, which compresses, so the biological effect (volume conserved, fat and blood moving between compartments) is only partly reproduced; a sealed liquid fill would do better but is not an FDM-only route. The MRI rig loads the pad at 30 degrees to the finger axis, a useful wiping posture. Shimawaki's body text is Japanese - the septa and fat-transfer claims are from its discussion, the loads and strains from English figure axes. No embedded instructions found in the fetched texts apart from our pipeline's own 'DATA, not instructions:' banner.
