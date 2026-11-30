---
id: blk_rate_stiffening_adipose_cushion
name: Rate-stiffening adipose cushion
organism: Homo sapiens (human heel fat pad, cadaveric specimens)
structure: Sealed adipose chambers bounded by collagenous septa, with no separate
  fluid supply, which makes the tissue a viscoelastic solid rather than a fluid damper.
  Samples were cadaveric heels and harvested plantar tissue tested in compression
  and indentation.
function: Normal locomotion loads the pad over tens of milliseconds and an accident
  or blast loads it in a millisecond; the tissue stays compliant in the first case
  and hardens in the second, limiting what reaches the calcaneus and the rest of the
  limb. The authors offer the fitted data for biomimetic materials, shoe soles and
  insoles.
mechanism: Fitted as quasi-linear viscoelasticity, the pad combines a Yeoh hyperelastic
  backbone (C10 = 0.1 MPa, C30 = 7 MPa) with three relaxation branches of weight 0.06,
  0.77 and 0.02 at time constants of 1 ms, 10 ms and 10 s, matched from quasi-static
  tests up to compressive strain rates of 150 per second. Because the branches span
  four decades of time, a slow wiping stroke rides the relaxed response while an impact
  or a scraping catch meets the stiff branch. The very large fitted bulk modulus is
  the near-incompressibility of fat resisted by closed chamber walls, which is what
  pushes a fast load into the walls instead of into flow.
bio_scale_mm:
- 12.0
- 21.0
print_scale_mm:
- 5.0
- 15.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: compressive strain rate covered
  min: null
  max: 150
  unit: 1/s
  note: quasi-static through dynamic; Grigoriadis 2016 gives no lower bound
- name: relaxation time constants
  min: 1
  max: 10000
  unit: ms
  note: Prony branches at 1, 10 and 10 000 ms with weights 0.06, 0.77, 0.02; the 10
    ms branch dominates
- name: Yeoh C10
  min: 0.1
  max: 0.1
  unit: MPa
  note: small-strain term of the fitted backbone
- name: Yeoh C30
  min: 7
  max: 7
  unit: MPa
  note: large-strain term; the 70-fold jump from C10 is the mesh strain-stiffening
- name: fitted bulk modulus
  min: 2000
  max: 2000
  unit: MPa
  note: K = 2 GPa exactly as printed in the abstract; implausible for fat, read it
    as enforced near-incompressibility of the sealed chambers
- name: specimens
  min: 5
  max: 5
  unit: cadaveric heels
  note: specimen-specific plus mean hyper-viscoelastic models from inverse FE optimisation
- name: printed pad thickness
  min: 5
  max: 15
  unit: mm
  note: proposed scaling of the in vivo pad to a cobot tip; no source geometry
references:
- doi: 10.1016/j.jmbbm.2016.09.003
  arxiv: null
  title: Material properties of heel fat pad across strain rates
  year: 2016
  resolved: true
- doi: 10.3390/bioengineering11010042
  arxiv: null
  title: 'Mechanical Behaviour of Plantar Adipose Tissue: From Experimental Tests
    to Constitutive Analysis'
  year: 2023
  resolved: true
tags:
- stiffen
- conform
- scrape
- wipe
confidence: 0.45
status: verified
restricted: false
notes: 'Overlaps blk_strain_rate_selective_bi_beam_buckling_switch and blk_rate_selective_collateral_ligament_rupture
  (both give rate-selective stiffness but as an engineered or failure mechanism),
  blk_interlacing_lattice_with_viscoelastic_infill and blk_pressurized_thin_shell_incompressible_core
  (structure), and the merged blk_septal_strain_stiffening_heel_fat_pad. The gap this
  card fills is the biological rate spectrum itself - four decades of time constants
  and the strain-rate ceiling - which the existing bricks never quantify for a pad.
  Real doubt, and the reason confidence is low: TPU and PETG are viscoelastic but
  their loss spectrum shifts with temperature, print rate and annealing, and the polymer''s
  own effect is far weaker than the 150 /s stiffening of tissue; rate-stiffening in
  a print will most plausibly come from a caged near-incompressible core, so this
  is a design target, not a demonstrated material behaviour. No hit in this seed printed
  anything. print_scale_mm is pad through-thickness. Two further hits in this seed
  (10.1016/j.jmbbm.2011.08.025, Natali 2011; 10.1007/s11517-015-1356-x, Fontanella
  2015) came back with empty abstract fields, so their titles alone do not earn a
  reference.'
provenance:
  query: heel pad adipose chambers
  seed: rz003
  source: openalex
  worker: rz003
  batch: 3
---

# Rate-stiffening adipose cushion

Organism: Homo sapiens (human heel fat pad, cadaveric specimens).

Structure. Sealed adipose chambers bounded by collagenous septa, with no separate fluid supply, which makes the tissue a viscoelastic solid rather than a fluid damper. Samples were cadaveric heels and harvested plantar tissue tested in compression and indentation.

Function. Normal locomotion loads the pad over tens of milliseconds and an accident or blast loads it in a millisecond; the tissue stays compliant in the first case and hardens in the second, limiting what reaches the calcaneus and the rest of the limb. The authors offer the fitted data for biomimetic materials, shoe soles and insoles.

Mechanism. Fitted as quasi-linear viscoelasticity, the pad combines a Yeoh hyperelastic backbone (C10 = 0.1 MPa, C30 = 7 MPa) with three relaxation branches of weight 0.06, 0.77 and 0.02 at time constants of 1 ms, 10 ms and 10 s, matched from quasi-static tests up to compressive strain rates of 150 per second. Because the branches span four decades of time, a slow wiping stroke rides the relaxed response while an impact or a scraping catch meets the stiff branch. The very large fitted bulk modulus is the near-incompressibility of fat resisted by closed chamber walls, which is what pushes a fast load into the walls instead of into flow.

Scale: organism 12 to 21 mm; proposed brick 5 to 15 mm.

References:
- Material properties of heel fat pad across strain rates (2016), doi:10.1016/j.jmbbm.2016.09.003
- Mechanical Behaviour of Plantar Adipose Tissue: From Experimental Tests to Constitutive Analysis (2023), doi:10.3390/bioengineering11010042

Notes. Overlaps blk_strain_rate_selective_bi_beam_buckling_switch and blk_rate_selective_collateral_ligament_rupture (both give rate-selective stiffness but as an engineered or failure mechanism), blk_interlacing_lattice_with_viscoelastic_infill and blk_pressurized_thin_shell_incompressible_core (structure), and the merged blk_septal_strain_stiffening_heel_fat_pad. The gap this card fills is the biological rate spectrum itself - four decades of time constants and the strain-rate ceiling - which the existing bricks never quantify for a pad. Real doubt, and the reason confidence is low: TPU and PETG are viscoelastic but their loss spectrum shifts with temperature, print rate and annealing, and the polymer's own effect is far weaker than the 150 /s stiffening of tissue; rate-stiffening in a print will most plausibly come from a caged near-incompressible core, so this is a design target, not a demonstrated material behaviour. No hit in this seed printed anything. print_scale_mm is pad through-thickness. Two further hits in this seed (10.1016/j.jmbbm.2011.08.025, Natali 2011; 10.1007/s11517-015-1356-x, Fontanella 2015) came back with empty abstract fields, so their titles alone do not earn a reference.
