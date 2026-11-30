---
id: blk_diamond_lattice_displacement_inverter
name: Diamond lattice displacement inverter
organism: none (architected soft metamaterial; engineered, not biological)
structure: A square soft cell perforated either by a diamond-shaped lattice or by
  a diamond void cut into an otherwise solid sheet, printed as the same corner-anchored
  modular unit as its non-inverting counterparts and stacked in a chain.
function: Reverses the direction of a displacement as it passes through the cell,
  so a push in at one face arrives as a pull at the next cell; useful where one linear
  input must drive two opposite-facing fingertips or flip a proximal push into a distal
  closing pull.
mechanism: 'A horizontal input imposed at mid-height loads the diamond''s diagonal
  members in compression, and they rotate and buckle so the output lobe moves opposite
  to the input; chained cells then give a sign-alternating displacement pattern. This
  is the soft-mode inverter compliant mechanism, distinct from cross- and bar-shaped
  lattices, which preserve the sign of the displacement. The price is much stronger
  attenuation: the output-to-input ratio of the inverter cells falls to 0.1 or less
  once three cells are chained, which is exactly what impedance-matched cell design
  has to recover.'
bio_scale_mm:
- 50.0
- 150.0
print_scale_mm:
- 25.0
- 60.0
fdm_evidence: []
other_print_evidence:
- Diamond-shaped-lattice and diamond-perforated-solid unit cells printed in TPU and
  tested in cascades; process named only as '3D-printed' in the source, Xu 2026
actuation:
- passive
- host_jaw
parameters:
- name: unit_cell_size_mm
  min: 50.0
  max: 50.0
  unit: mm
  note: L x L = 50 mm x 50 mm in the paper's comparison of transmitter and inverter
    cells
- name: input_displacement_over_cell
  min: 0.1
  max: 0.1
  unit: fraction of L
  note: D_in = 0.1L at the left-middle port
- name: transmission_sign
  min: -1.0
  max: -1.0
  unit: sign of D_out/D_in
  note: negative for inverter cells; positive for cross- and bar-shaped transmitter
    cells
- name: cascade_count_N
  min: 1
  max: 3
  unit: cells
  note: the inverter keeps |TE| above 0.1 only for the first two cells
- name: transmission_efficiency
  min: 0.1
  max: 1.0
  unit: abs(D_out/D_in)
  note: falls to <= 0.1 from N = 3 for the unintuitive inverter designs
- name: void_shape
  min: null
  max: null
  unit: null
  note: two inverter variants are compared (diamond lattice vs diamond-perforated
    solid); the dimensions are in Supplementary Fig. S1, not in the fetched text
references:
- doi: null
  arxiv: '2607.08966'
  title: Impedance-Guided Programmable Transmission of Localized Deformation in Modular
    Soft Metamaterials
  year: 2026
  resolved: true
tags:
- grasp
- stiffen
confidence: 0.5
status: verified
restricted: false
notes: 'Same source as the impedance-matched cascade card, but a different mechanism
  (direction reversal vs amplitude preservation), so the curator may prefer to merge
  the two into one brick whose sign is a parameter. OVERLAP: flexure (hinge) does
  not reverse direction; log_spiral and vertebra chains propagate bending rather than
  a linear push. bio_scale_mm again has no organism behind it - it is the paper''s
  built scale (50 mm cell, 3-cell chain). Printed evidence is the TPU statement from
  the Introduction with the process unnamed, so it is recorded under other_print_evidence;
  the first 20k characters only were fetched. The attenuation numbers are simulation
  values (nonlinear FEA with a Lopez-Pamies hyperelastic model and the third-medium
  method); the paper validates its printed TPU modules against those predictions but
  the measured inverter curves are not in the fetched window.'
provenance:
  query: metamaterial finger
  seed: s203
  source: arxiv
  worker: s203
  batch: 1
---

# Diamond lattice displacement inverter

Organism: none (architected soft metamaterial; engineered, not biological).

Structure. A square soft cell perforated either by a diamond-shaped lattice or by a diamond void cut into an otherwise solid sheet, printed as the same corner-anchored modular unit as its non-inverting counterparts and stacked in a chain.

Function. Reverses the direction of a displacement as it passes through the cell, so a push in at one face arrives as a pull at the next cell; useful where one linear input must drive two opposite-facing fingertips or flip a proximal push into a distal closing pull.

Mechanism. A horizontal input imposed at mid-height loads the diamond's diagonal members in compression, and they rotate and buckle so the output lobe moves opposite to the input; chained cells then give a sign-alternating displacement pattern. This is the soft-mode inverter compliant mechanism, distinct from cross- and bar-shaped lattices, which preserve the sign of the displacement. The price is much stronger attenuation: the output-to-input ratio of the inverter cells falls to 0.1 or less once three cells are chained, which is exactly what impedance-matched cell design has to recover.

Scale: organism 50 to 150 mm; proposed brick 25 to 60 mm.

Other print evidence (not FDM):
- Diamond-shaped-lattice and diamond-perforated-solid unit cells printed in TPU and tested in cascades; process named only as '3D-printed' in the source, Xu 2026

References:
- Impedance-Guided Programmable Transmission of Localized Deformation in Modular Soft Metamaterials (2026), arXiv:2607.08966

Notes. Same source as the impedance-matched cascade card, but a different mechanism (direction reversal vs amplitude preservation), so the curator may prefer to merge the two into one brick whose sign is a parameter. OVERLAP: flexure (hinge) does not reverse direction; log_spiral and vertebra chains propagate bending rather than a linear push. bio_scale_mm again has no organism behind it - it is the paper's built scale (50 mm cell, 3-cell chain). Printed evidence is the TPU statement from the Introduction with the process unnamed, so it is recorded under other_print_evidence; the first 20k characters only were fetched. The attenuation numbers are simulation values (nonlinear FEA with a Lopez-Pamies hyperelastic model and the third-medium method); the paper validates its printed TPU modules against those predictions but the measured inverter curves are not in the fetched window.
