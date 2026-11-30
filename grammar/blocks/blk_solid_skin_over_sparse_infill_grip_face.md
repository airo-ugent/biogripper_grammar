---
id: blk_solid_skin_over_sparse_infill_grip_face
name: Solid skin over sparse-infill grip face
organism: 'None in the source (FDM PETG inserts versus bulk polypropylene for robotic
  gripping). Nearest biological model: hairless friction skin over a compartmented
  dermis, a paw pad or fingertip pulp.'
structure: 'A printed gripping insert: a thin dense contact face carried over the
  hexagonal infill cells of a PETG body, like the epidermis of a pad stretched over
  its fat chambers.'
function: In a pad the tough thin skin does the gripping while the compartments below
  carry load without adding mass. In the brick the contact face has to stay flat under
  the slider, so the substrate should be light yet must not print its way up into
  the friction signal.
mechanism: Under progressive scratch from 5 to 100 N the PETG insert with 30 % hexagonal
  infill showed heterogeneous groove depth, intermittent ridge tearing and friction
  fluctuations tied to the internal infill structure, whereas bulk PP gave smoother
  friction profiles and more stable plastic flow. Paduraru et al. 2026 read the response
  out geometrically through an elasto-plastic conical indentation model, deriving
  indentation pressures and elastic-plastic transition radii from the groove profile,
  and propose specific frictional work and ridge-to-trace volumetric ratio as the
  two selection indices.
bio_scale_mm:
- 10.0
- 40.0
print_scale_mm:
- 20.0
- 80.0
fdm_evidence:
- robotic gripping-interface inserts with 30 % hexagonal infill, PETG, FDM, scratch-tested
  5-100 N against bulk polypropylene inserts, Paduraru et al. 2026
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: infill_density
  min: 30
  max: 100
  unit: '%'
  note: Paduraru et al. 2026 printed PETG at 30 % hexagonal; Frunzaverde et al. 2022
    fixed 100 % explicitly to stop the mesostructure disturbing the friction
- name: infill_pattern
  min: null
  max: null
  unit: '-'
  note: hexagonal in the source; the cell walls lying under the contact face are what
    the slider catches on
- name: scratch_normal_load
  min: 5
  max: 100
  unit: N
  note: progressive band used on the printed inserts (bulk PP run to 150 N)
- name: hex_cell_size
  min: null
  max: null
  unit: mm
  note: sets the pitch of the friction ripple; not reported in the abstract
- name: wall_lines_under_contact_face
  min: 2
  max: 8
  unit: '-'
  note: 'proposal: a skin thick enough to bridge one infill cell so the wall does
    not reach the surface; Frunzaverde et al. 2022 used 2'
- name: layer_thickness
  min: 0.1
  max: 0.3
  unit: mm
  note: ordinary FDM band; interacts with the ridge anisotropy card
- name: specific_frictional_work
  min: null
  max: null
  unit: '-'
  note: index 1 of Paduraru et al. 2026 for friction stability of an insert material
- name: ridge_to_trace_volume_ratio
  min: null
  max: null
  unit: '-'
  note: index 2 of Paduraru et al. 2026, the ploughing and wear component of the scratch
    groove
references:
- doi: 10.3390/polym18070891
  arxiv: null
  title: Tribomechanical Behaviour and Elasto-Plastic Contact Response of 3D-Printed
    Versus Conventional Polymer Inserts in Robotic Gripping Interfaces
  year: 2026
  resolved: true
tags:
- grasp
- wipe
- scrape
- conform
confidence: 0.8
status: merged
restricted: false
notes: 'Overlaps blk_infill_graded_tpu_friction_face and the pad_plain substrate family
  (blk_heel_pad_compartmented_lattice, blk_paw_pad_trilayer_hydrostatic_cushion, blk_interlacing_lattice_with_viscoelastic)
  - but with the opposite message: this is the evidence that a sparse infill under
  a friction face makes the grip unsteady, so a graded-infill brick needs a solid
  skin and the card should be read as a design constraint on those two. Sibling seed
  g009 lists the same DOI (10.3390/polym18070891) in its hits, so expect a duplicate
  reference there. Doubt: PETG at 30 % hexagonal is not TPU, the scratch rig is a
  single asperity rather than a pad, and the paper compares printed against bulk rather
  than printing a bio structure; bio_scale_mm is my estimate for a primate pulp or
  paw pad, and print_scale_mm takes 30 mm from the cube edge of the Frunzaverde friction
  specimens as its lower middle and 80 mm as a full finger insert.'
provenance:
  query: variable friction fingertip 3D printed
  seed: g015
  source: s2
  worker: g015
  batch: 3
---

# Solid skin over sparse-infill grip face

Organism: None in the source (FDM PETG inserts versus bulk polypropylene for robotic gripping). Nearest biological model: hairless friction skin over a compartmented dermis, a paw pad or fingertip pulp..

Structure. A printed gripping insert: a thin dense contact face carried over the hexagonal infill cells of a PETG body, like the epidermis of a pad stretched over its fat chambers.

Function. In a pad the tough thin skin does the gripping while the compartments below carry load without adding mass. In the brick the contact face has to stay flat under the slider, so the substrate should be light yet must not print its way up into the friction signal.

Mechanism. Under progressive scratch from 5 to 100 N the PETG insert with 30 % hexagonal infill showed heterogeneous groove depth, intermittent ridge tearing and friction fluctuations tied to the internal infill structure, whereas bulk PP gave smoother friction profiles and more stable plastic flow. Paduraru et al. 2026 read the response out geometrically through an elasto-plastic conical indentation model, deriving indentation pressures and elastic-plastic transition radii from the groove profile, and propose specific frictional work and ridge-to-trace volumetric ratio as the two selection indices.

Scale: organism 10 to 40 mm; proposed brick 20 to 80 mm.

FDM evidence:
- robotic gripping-interface inserts with 30 % hexagonal infill, PETG, FDM, scratch-tested 5-100 N against bulk polypropylene inserts, Paduraru et al. 2026

References:
- Tribomechanical Behaviour and Elasto-Plastic Contact Response of 3D-Printed Versus Conventional Polymer Inserts in Robotic Gripping Interfaces (2026), doi:10.3390/polym18070891

Notes. Overlaps blk_infill_graded_tpu_friction_face and the pad_plain substrate family (blk_heel_pad_compartmented_lattice, blk_paw_pad_trilayer_hydrostatic_cushion, blk_interlacing_lattice_with_viscoelastic) - but with the opposite message: this is the evidence that a sparse infill under a friction face makes the grip unsteady, so a graded-infill brick needs a solid skin and the card should be read as a design constraint on those two. Sibling seed g009 lists the same DOI (10.3390/polym18070891) in its hits, so expect a duplicate reference there. Doubt: PETG at 30 % hexagonal is not TPU, the scratch rig is a single asperity rather than a pad, and the paper compares printed against bulk rather than printing a bio structure; bio_scale_mm is my estimate for a primate pulp or paw pad, and print_scale_mm takes 30 mm from the cube edge of the Frunzaverde friction specimens as its lower middle and 80 mm as a full finger insert.
