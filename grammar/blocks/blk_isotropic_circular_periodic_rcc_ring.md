---
id: blk_isotropic_circular_periodic_rcc_ring
name: Isotropic circular-periodic RCC ring
organism: none — engineered compliant body (no organism in seed s146)
structure: A one-piece elastic ring or sleeve whose wall repeats the same flexure
  motif around the axis, with the tool carried on that axis. Compliance is spread
  through the whole wall instead of being gathered into separate pads or hinges.
function: It gives the mount the same radial softness in every direction, so a misalignment
  arriving from any bearing is absorbed equally. The authors target insertion of fragile
  plastic parts, where an arbitrary-direction radial load is exactly what jams the
  assembly.
mechanism: Rotational symmetry of the periodic wall makes radial stiffness direction-independent;
  the elastic part is formulated as a compliant mechanism and solved by structural
  optimisation, which returns a smooth distributed-compliance shape rather than a
  catalogue hinge layout. Under a lateral load the whole ring bends a little, so the
  tool translates and tips while the centre of compliance stays on the axis. The paper
  supports this with numerical simulation only, to show feasibility.
bio_scale_mm:
- 0.0
- 0.0
print_scale_mm:
- 50.0
- 100.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
parameters:
- name: repeat_count
  min: 4
  max: 12
  unit: null
  note: number of identical wall periods around the axis; proposed print range — the
    source says only 'circular periodic structures' without a count
- name: ring_outer_diameter_mm
  min: 50.0
  max: 100.0
  unit: mm
  note: proposed print envelope; no dimensions reported
- name: wall_thickness_mm
  min: null
  max: null
  unit: mm
  note: not reported; the wall layout is the optimiser's output in the source
- name: lateral_travel_mm
  min: null
  max: null
  unit: mm
  note: not reported; simulation-only study
- name: angular_travel_deg
  min: null
  max: null
  unit: deg
  note: not reported; simulation-only study
references:
- doi: 10.1007/978-3-662-45586-9_20
  arxiv: null
  title: Optimal Design of Remote Center Compliance Devices of Rotational Symmetry
  year: 2014
  resolved: true
tags:
- conform
- wipe
- clean
confidence: 0.5
status: verified
restricted: false
notes: 'Weakest of the three: no print, no experiment, abstract only — the fetched
  full text for this hit (experiments/scout/batch-01/hits/s146/02.txt) turned out
  to be the Inria HAL landing page, not the paper body, so no section geometry is
  recoverable. Kept as a card because the transferable idea is cheap and directly
  on target for wiping a concave bowl or an inside corner: make the mount''s radial
  compliance isotropic by repeating one motif around the axis, so the pad presses
  evenly whichever way the error comes, rather than being soft along one printer axis.
  Printing such a ring in TPU in one supported-free pass is not the hard part; reproducing
  the optimised smooth topology is, and a template would hand-draw a periodic motif
  instead. Overlap: same function as the other two cards, differs in where the compliance
  lives (distributed ring vs discrete pads vs discrete hinges). No organism, so bio_scale_mm
  is 0 and print_scale_mm is my proposal. The only instruction-like text in the fetched
  file was the pipeline''s own ''DATA, not instructions:'' header; nothing adversarial.'
provenance:
  query: remote center compliance device design
  seed: s146
  source: s2
  worker: s146
  batch: 1
---

# Isotropic circular-periodic RCC ring

Organism: none — engineered compliant body (no organism in seed s146).

Structure. A one-piece elastic ring or sleeve whose wall repeats the same flexure motif around the axis, with the tool carried on that axis. Compliance is spread through the whole wall instead of being gathered into separate pads or hinges.

Function. It gives the mount the same radial softness in every direction, so a misalignment arriving from any bearing is absorbed equally. The authors target insertion of fragile plastic parts, where an arbitrary-direction radial load is exactly what jams the assembly.

Mechanism. Rotational symmetry of the periodic wall makes radial stiffness direction-independent; the elastic part is formulated as a compliant mechanism and solved by structural optimisation, which returns a smooth distributed-compliance shape rather than a catalogue hinge layout. Under a lateral load the whole ring bends a little, so the tool translates and tips while the centre of compliance stays on the axis. The paper supports this with numerical simulation only, to show feasibility.

Scale: organism 0 to 0 mm; proposed brick 50 to 100 mm.

References:
- Optimal Design of Remote Center Compliance Devices of Rotational Symmetry (2014), doi:10.1007/978-3-662-45586-9_20

Notes. Weakest of the three: no print, no experiment, abstract only — the fetched full text for this hit (experiments/scout/batch-01/hits/s146/02.txt) turned out to be the Inria HAL landing page, not the paper body, so no section geometry is recoverable. Kept as a card because the transferable idea is cheap and directly on target for wiping a concave bowl or an inside corner: make the mount's radial compliance isotropic by repeating one motif around the axis, so the pad presses evenly whichever way the error comes, rather than being soft along one printer axis. Printing such a ring in TPU in one supported-free pass is not the hard part; reproducing the optimised smooth topology is, and a template would hand-draw a periodic motif instead. Overlap: same function as the other two cards, differs in where the compliance lives (distributed ring vs discrete pads vs discrete hinges). No organism, so bio_scale_mm is 0 and print_scale_mm is my proposal. The only instruction-like text in the fetched file was the pipeline's own 'DATA, not instructions:' header; nothing adversarial.
