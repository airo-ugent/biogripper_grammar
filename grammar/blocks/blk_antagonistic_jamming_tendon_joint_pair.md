---
id: blk_antagonistic_jamming_tendon_joint_pair
name: Antagonistic jamming-tendon joint pair
organism: Homo sapiens (knee and ankle as shock absorbers; passive muscle tension
  behind a preflex, with antagonist co-contraction setting joint stiffness)
structure: Two fibre-jammed tendons run in series with a belt transmission on opposite
  sides of one revolute joint; the 2023 leg carries them mainly at knee and ankle,
  and the 2021 version groups four tendon units around an ankle. Each tendon is a
  sealed module with its own vacuum feed at the cap, so the pair is two copies of
  the same brick.
function: Sets joint stiffness and damping with pressure instead of with motor gain,
  so an unexpected impact deflects the tendon rather than the transmission and the
  joint holds like a rigid link once jammed. For a cleaning gripper this is a wrist
  or knuckle that survives scraping impacts and keeps a wiping pad loaded on a curved
  surface without high-frequency control.
mechanism: 'Unjammed, the pair is a low-stiffness Coulomb-friction damper: measured
  damping capacity was 0.20-0.45 with no vacuum and rose 16-86 % at 50 kPa below atmosphere.
  Because the compliance sits in series with the belt, each tendon''s own force-displacement
  curve sets its share of the leg''s stiffness, and the two sides can be pressurised
  unequally to bias one direction of deflection. The stated biological model is the
  preflex, where passive muscle tension rejects a perturbation as soon as muscle length
  changes, faster than sensing and feedback can.'
bio_scale_mm:
- 120.0
- 240.0
print_scale_mm:
- 40.0
- 120.0
fdm_evidence: []
other_print_evidence:
- Antagonistic tendon pairs printed as multi-material PolyJet units (Vero / Agilus30)
  and mounted on a belt-driven leg, Liow 2023; four units integrated into an ankle,
  Brett 2021
actuation:
- tendon
- servo
- vacuum
- passive
parameters:
- name: tendons_per_joint
  min: 2
  max: 4
  unit: count
  note: antagonistic pair on the 2023 leg; four units on the 2021 ankle
- name: tendon_length
  min: 120
  max: 120
  unit: mm
  note: reported single unit including end caps
- name: vacuum_gauge
  min: 0
  max: 50
  unit: kPa
  note: the command variable; stiffness increases near-linearly above the first step
- name: series_extension
  min: 0
  max: 20
  unit: mm
  note: usable deflection of one tendon before the stiff sections take up
- name: damping_capacity
  min: 0.2
  max: 0.66
  unit: ratio
  note: hysteresis fraction of the tensile cycle, unjammed low to jammed high
- name: damping_increase
  min: 16
  max: 86
  unit: '%'
  note: gain in energy dissipated per cycle from jamming, across the tested geometries
- name: test_strain_rate
  min: 5
  max: 5
  unit: mm/s
  note: tensile rate at which the above were measured
- name: joints_fitted
  min: 2
  max: 3
  unit: count
  note: authors put jamming at knee and ankle because those are the primary shock
    absorbers, not at every joint
references:
- doi: null
  arxiv: '2308.01758'
  title: A Compliant Robotic Leg Based on Fibre Jamming
  year: 2023
  resolved: true
- doi: null
  arxiv: '2109.04681'
  title: 'Jammkle: Fibre jamming 3D printed multi-material tendons and their application
    in a robotic ankle'
  year: 2021
  resolved: true
tags:
- stiffen
- lock
- wipe
- grasp
- conform
confidence: 0.55
status: verified
restricted: false
notes: 'Overlaps the antagonistic-stiffness family already in the library - wrist_buckle_ring
  / blk_buckling_honeycomb_bimodal_stiffness (bimodal rather than pressure-proportional),
  blk_balanced_two_tendon_stiffness_control, blk_antagonistic_bowden_cable_stiffness_co,
  blk_antagonistic_tendon_co_contraction, blk_muscle_tendon_series_elastic_joint,
  and the dxl_joint mount. What this card adds over them is a series elastic element
  whose stiffness is itself the command variable, plus measured damping capacity,
  which no existing card reports. bio_scale_mm [120, 240] is not an animal measurement:
  it is one reported tendon length and my doubling of it for the antagonistic pair,
  since the sources give no muscle-tendon dimensions and the joint geometry is not
  in the extracted text. print_scale_mm [40, 120] carries the source''s own 120 mm
  module for a wrist and 40 mm as my finger-joint downscale. Doubt to record: the
  2023 paper''s joint-level results are simulation and force-plate walking, and neither
  paper tests a gripper, so the transfer to a wiping or scraping load path is unverified.
  Vacuum again rather than the tendon/servo switch the class asks for; confidence
  0.55 because the printed artefacts (two capsules, a pleated sleeve, a belt anchor)
  are ordinary TPU and PETG geometry and only the seal is at risk.'
provenance:
  query: fibre jamming
  seed: j008
  source: arxiv
  worker: j008
  batch: 3
---

# Antagonistic jamming-tendon joint pair

Organism: Homo sapiens (knee and ankle as shock absorbers; passive muscle tension behind a preflex, with antagonist co-contraction setting joint stiffness).

Structure. Two fibre-jammed tendons run in series with a belt transmission on opposite sides of one revolute joint; the 2023 leg carries them mainly at knee and ankle, and the 2021 version groups four tendon units around an ankle. Each tendon is a sealed module with its own vacuum feed at the cap, so the pair is two copies of the same brick.

Function. Sets joint stiffness and damping with pressure instead of with motor gain, so an unexpected impact deflects the tendon rather than the transmission and the joint holds like a rigid link once jammed. For a cleaning gripper this is a wrist or knuckle that survives scraping impacts and keeps a wiping pad loaded on a curved surface without high-frequency control.

Mechanism. Unjammed, the pair is a low-stiffness Coulomb-friction damper: measured damping capacity was 0.20-0.45 with no vacuum and rose 16-86 % at 50 kPa below atmosphere. Because the compliance sits in series with the belt, each tendon's own force-displacement curve sets its share of the leg's stiffness, and the two sides can be pressurised unequally to bias one direction of deflection. The stated biological model is the preflex, where passive muscle tension rejects a perturbation as soon as muscle length changes, faster than sensing and feedback can.

Scale: organism 120 to 240 mm; proposed brick 40 to 120 mm.

Other print evidence (not FDM):
- Antagonistic tendon pairs printed as multi-material PolyJet units (Vero / Agilus30) and mounted on a belt-driven leg, Liow 2023; four units integrated into an ankle, Brett 2021

References:
- A Compliant Robotic Leg Based on Fibre Jamming (2023), arXiv:2308.01758
- Jammkle: Fibre jamming 3D printed multi-material tendons and their application in a robotic ankle (2021), arXiv:2109.04681

Notes. Overlaps the antagonistic-stiffness family already in the library - wrist_buckle_ring / blk_buckling_honeycomb_bimodal_stiffness (bimodal rather than pressure-proportional), blk_balanced_two_tendon_stiffness_control, blk_antagonistic_bowden_cable_stiffness_co, blk_antagonistic_tendon_co_contraction, blk_muscle_tendon_series_elastic_joint, and the dxl_joint mount. What this card adds over them is a series elastic element whose stiffness is itself the command variable, plus measured damping capacity, which no existing card reports. bio_scale_mm [120, 240] is not an animal measurement: it is one reported tendon length and my doubling of it for the antagonistic pair, since the sources give no muscle-tendon dimensions and the joint geometry is not in the extracted text. print_scale_mm [40, 120] carries the source's own 120 mm module for a wrist and 40 mm as my finger-joint downscale. Doubt to record: the 2023 paper's joint-level results are simulation and force-plate walking, and neither paper tests a gripper, so the transfer to a wiping or scraping load path is unverified. Vacuum again rather than the tendon/servo switch the class asks for; confidence 0.55 because the printed artefacts (two capsules, a pleated sleeve, a belt anchor) are ordinary TPU and PETG geometry and only the seal is at risk.
