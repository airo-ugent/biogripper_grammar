---
id: blk_monolithic_lattice_gripper_with_embedded
name: Monolithic lattice gripper with embedded waveguides
organism: Loxodonta africana (African elephant) distal trunk morphology
structure: A continuous elastomeric lattice with 12.5 mm cells forms the whole body;
  five pneumatic chambers and six optical waveguide sensors are placed inside it in
  one print from a single soft resin, so actuator, sensor and structure share one
  material with no mechanical interfaces.
function: Works as a self-sensing trunk tip that pinches, scoops and reaches, grips
  fragile items such as grapes, and with a 132 g body lifts more than twice its own
  weight.
mechanism: Pressurising selected chambers elongates, compresses or bends the lattice,
  and because the body is continuous the strain distributes instead of concentrating
  at joints. The same lattice geometry makes each waveguide respond differently to
  touch, to bending and to chamber deformation, which decouples tactile from proprioceptive
  signals in one body. Co-fabrication removes the sensor-actuator-structure impedance
  mismatch, lowering model uncertainty enough that simulation could choose sensor
  placement in only four design iterations.
bio_scale_mm:
- 130.0
- 180.0
print_scale_mm:
- 40.0
- 100.0
fdm_evidence: []
other_print_evidence:
- Monolithic elephant-trunk lattice gripper with 12.5 mm cells, five embedded pneumatic
  chambers and six embedded optical waveguides, single soft resin in one continuous
  3D print (132 g), Trunin, Cafiso, Nardin et al. 2025
actuation:
- pneumatic
- passive
parameters:
- name: lattice_cell_size
  min: 12.5
  max: 12.5
  unit: mm
  note: as built; 6-12.5 mm proposed for an FDM fingertip so at least four cells span
    a 40 mm pad
- name: pneumatic_chamber_count
  min: 5
  max: 5
  unit: count
  note: each independently pressurised; bending, elongation and compression all come
    from the same chamber set
- name: optical_waveguide_count
  min: 6
  max: 6
  unit: count
  note: co-printed; distinguishes touch, bending and chamber deformation
- name: print_events
  min: 1
  max: 1
  unit: count
  note: one continuous print and one material; no assembly and no multi-material junction
- name: chamber_cross_section
  min: null
  max: null
  unit: mm
  note: not given in the abstract; must fit inside the lattice cell pitch
- name: sensor_placement
  min: null
  max: null
  unit: null
  note: chosen by simulation because the body model is uncertain; four design iterations
    to final geometry
references:
- doi: 10.1002/advs.202518878
  arxiv: '2509.20510'
  title: 'MELEGROS: Monolithic Elephant-inspired Gripper with Optical Sensors'
  year: 2025
  resolved: true
tags:
- grasp
- conform
- reach
confidence: 0.5
status: verified
restricted: false
notes: 'Abstract only - this hit has no text_file, so every number here is from the
  abstract and nothing is verified in the body text. OVERLAP: same elephant-trunk
  lattice family as my card 1, but the mechanism differs in that the lattice is the
  actuator (pneumatic) and the sensor host, not a passive tendon track. It is also
  the closest external analogue to the pad_pocket brick (embedded Hall taxel pockets);
  here the sensing is co-fabricated optical waveguide. FDM DOUBT: a TPU lattice with
  airtight printed chambers and light-transmitting embedded guides is the hard part
  of FDM, not the lattice - hence confidence 0.5. The reproducible half is a conforming
  lattice fingertip that bends under pressure in one printed body; the waveguide integration
  probably has to become moulded or post-inserted, which would move it out of ''printed''
  evidence. NO FDM: single soft resin print, process stated as one continuous 3D print
  without naming FDM, so it is in other_print_evidence and not in fdm_evidence. SCALES:
  the source reports no biological dimension, so bio_scale_mm is the elephant''s distal
  trunk cross-section inferred from ELEANOR''s 90 x 65 mm distal section at its stated
  0.5 rescale, i.e. about 130-180 mm; print pair is my choice for a fingertip brick,
  not from the paper (its only stated size is 132 g mass and the 12.5 mm cell).'
provenance:
  query: elephant trunk robot
  seed: s004
  source: arxiv
  worker: s004
  batch: 1
---

# Monolithic lattice gripper with embedded waveguides

Organism: Loxodonta africana (African elephant) distal trunk morphology.

Structure. A continuous elastomeric lattice with 12.5 mm cells forms the whole body; five pneumatic chambers and six optical waveguide sensors are placed inside it in one print from a single soft resin, so actuator, sensor and structure share one material with no mechanical interfaces.

Function. Works as a self-sensing trunk tip that pinches, scoops and reaches, grips fragile items such as grapes, and with a 132 g body lifts more than twice its own weight.

Mechanism. Pressurising selected chambers elongates, compresses or bends the lattice, and because the body is continuous the strain distributes instead of concentrating at joints. The same lattice geometry makes each waveguide respond differently to touch, to bending and to chamber deformation, which decouples tactile from proprioceptive signals in one body. Co-fabrication removes the sensor-actuator-structure impedance mismatch, lowering model uncertainty enough that simulation could choose sensor placement in only four design iterations.

Scale: organism 130 to 180 mm; proposed brick 40 to 100 mm.

Other print evidence (not FDM):
- Monolithic elephant-trunk lattice gripper with 12.5 mm cells, five embedded pneumatic chambers and six embedded optical waveguides, single soft resin in one continuous 3D print (132 g), Trunin, Cafiso, Nardin et al. 2025

References:
- MELEGROS: Monolithic Elephant-inspired Gripper with Optical Sensors (2025), doi:10.1002/advs.202518878

Notes. Abstract only - this hit has no text_file, so every number here is from the abstract and nothing is verified in the body text. OVERLAP: same elephant-trunk lattice family as my card 1, but the mechanism differs in that the lattice is the actuator (pneumatic) and the sensor host, not a passive tendon track. It is also the closest external analogue to the pad_pocket brick (embedded Hall taxel pockets); here the sensing is co-fabricated optical waveguide. FDM DOUBT: a TPU lattice with airtight printed chambers and light-transmitting embedded guides is the hard part of FDM, not the lattice - hence confidence 0.5. The reproducible half is a conforming lattice fingertip that bends under pressure in one printed body; the waveguide integration probably has to become moulded or post-inserted, which would move it out of 'printed' evidence. NO FDM: single soft resin print, process stated as one continuous 3D print without naming FDM, so it is in other_print_evidence and not in fdm_evidence. SCALES: the source reports no biological dimension, so bio_scale_mm is the elephant's distal trunk cross-section inferred from ELEANOR's 90 x 65 mm distal section at its stated 0.5 rescale, i.e. about 130-180 mm; print pair is my choice for a fingertip brick, not from the paper (its only stated size is 132 g mass and the 12.5 mm cell).
