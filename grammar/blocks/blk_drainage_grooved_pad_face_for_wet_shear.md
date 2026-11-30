---
id: blk_drainage_grooved_pad_face_for_wet_shear
name: Drainage-grooved pad face for wet shear
organism: None reported in this seed - macro-grooved elastomer pad face (Hong et al.
  2026); the biological counterpart is anuran toe-pad fluid channels
structure: A macroscopic groove pattern worked into the outer skin of the soft gripper
  pad, so the contact face is ridged instead of smooth, while the same membrane still
  seals the granular fill underneath.
function: Recovers friction on wet and submerged surfaces, where a trapped water film
  otherwise collapses the grip. On a 50 mm cylinder the grooved face raised dry holding
  force from 14.46 N to 23.40 N and kept a small average advantage under water.
mechanism: 'A fluid film between two smooth faces carries part of the load and starves
  the contact of friction. Compression flattens the grooves and gives the liquid somewhere
  to go, so real contact area and with it shear and torque capacity come back. It
  is a trade-off rather than a free gain: on the steepest 20 degree cone, where continuous
  conformal contact matters more than interlocking, the grooved face dropped to 8.36
  N against 14.51 N for the flat face.'
bio_scale_mm:
- 50.0
- 90.0
print_scale_mm:
- 40.0
- 80.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: groove_pitch
  min: null
  max: null
  unit: mm
  note: not reported in the available text; 0.5-3 mm is my proposal for a printed
    TPU face
- name: groove_depth
  min: null
  max: null
  unit: mm
  note: not reported; must stay well under pad thickness so the seal is not cut through
- name: groove_direction
  min: null
  max: null
  unit: deg
  note: orientation relative to the shear path not reported; drainage wants channels
    running across the slip direction (my reading)
- name: object_slope_total
  min: 14
  max: 24
  unit: deg
  note: sloped household items surveyed in the paper, 7-12 degrees per face
- name: dry_gain_on_cylinder
  min: 14.46
  max: 23.4
  unit: N
  note: flat face to grooved face on the smallest cylinder
- name: loss_on_steep_cone
  min: 8.36
  max: 14.51
  unit: N
  note: grooved face against flat face on the 20 degree cone
references:
- doi: null
  arxiv: '2609.12927'
  title: Robust Underwater Grasping of Sloped Objects with a Waterproof Passive Adaptive
    Gripper
  year: 2026
  resolved: true
tags:
- grasp
- conform
- wipe
- clean
confidence: 0.85
status: verified
restricted: false
notes: 'Directly useful for the wiping brief: a printed TPU or PETG fingertip face
  with drainage channels for wet or soapy surfaces, and the paper''s own warning that
  a grooved face loses on steeply sloped geometry. Overlaps the wet-contact pad family
  blk_tree_frog_hexagonal_drainage_pad, blk_tree_frog_hexagonal_toe_pad_cells, blk_torrent_frog_toe_pad_drainage_channels,
  blk_elongated_hexagonal_wet_drainage_pockets, blk_elongated_pad_cells_for_wet_friction
  and blk_primate_friction_ridge_moisture_pad, plus blk_patterned_skin_for_a_jamming_palm
  on the engineered side and blk_air_entrapping_underwater_mushroom_array on the submerged
  side; the pad_plain brick holds the plain TPU friction face. New content is the
  measured grooved-versus-flat crossover, which is a template selection rule rather
  than another microstructure. bio_scale_mm [50,90] is the object range, not an organism;
  no organism is named. No print evidence at all: the grooves are worked into a heat-sealed
  TPU membrane, so this card is material- and data-supported but has empty fdm_evidence
  and other_print_evidence, which the class rule would normally exclude. No embedded
  instructions found.'
provenance:
  query: friction pad gripper
  seed: g003
  source: arxiv
  worker: g003
  batch: 3
---

# Drainage-grooved pad face for wet shear

Organism: None reported in this seed - macro-grooved elastomer pad face (Hong et al. 2026); the biological counterpart is anuran toe-pad fluid channels.

Structure. A macroscopic groove pattern worked into the outer skin of the soft gripper pad, so the contact face is ridged instead of smooth, while the same membrane still seals the granular fill underneath.

Function. Recovers friction on wet and submerged surfaces, where a trapped water film otherwise collapses the grip. On a 50 mm cylinder the grooved face raised dry holding force from 14.46 N to 23.40 N and kept a small average advantage under water.

Mechanism. A fluid film between two smooth faces carries part of the load and starves the contact of friction. Compression flattens the grooves and gives the liquid somewhere to go, so real contact area and with it shear and torque capacity come back. It is a trade-off rather than a free gain: on the steepest 20 degree cone, where continuous conformal contact matters more than interlocking, the grooved face dropped to 8.36 N against 14.51 N for the flat face.

Scale: organism 50 to 90 mm; proposed brick 40 to 80 mm.

References:
- Robust Underwater Grasping of Sloped Objects with a Waterproof Passive Adaptive Gripper (2026), arXiv:2609.12927

Notes. Directly useful for the wiping brief: a printed TPU or PETG fingertip face with drainage channels for wet or soapy surfaces, and the paper's own warning that a grooved face loses on steeply sloped geometry. Overlaps the wet-contact pad family blk_tree_frog_hexagonal_drainage_pad, blk_tree_frog_hexagonal_toe_pad_cells, blk_torrent_frog_toe_pad_drainage_channels, blk_elongated_hexagonal_wet_drainage_pockets, blk_elongated_pad_cells_for_wet_friction and blk_primate_friction_ridge_moisture_pad, plus blk_patterned_skin_for_a_jamming_palm on the engineered side and blk_air_entrapping_underwater_mushroom_array on the submerged side; the pad_plain brick holds the plain TPU friction face. New content is the measured grooved-versus-flat crossover, which is a template selection rule rather than another microstructure. bio_scale_mm [50,90] is the object range, not an organism; no organism is named. No print evidence at all: the grooves are worked into a heat-sealed TPU membrane, so this card is material- and data-supported but has empty fdm_evidence and other_print_evidence, which the class rule would normally exclude. No embedded instructions found.
