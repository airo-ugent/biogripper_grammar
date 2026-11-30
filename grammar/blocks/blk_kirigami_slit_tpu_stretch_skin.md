---
id: blk_kirigami_slit_tpu_stretch_skin
name: Kirigami slit TPU stretch skin
organism: None reported (kirigami cut-sheet pattern, a paper-cut engineering abstraction;
  no organism in the source)
structure: A thin elastomer sheet perforated with an ordered array of slit cuts (three
  slit configurations compared in the source), whose inter-slit ligaments act as hinges
  that rotate and open when the sheet is pulled.
function: 'In the source it is a flexible strain sensor: the slits localize strain
  so small stretches give large resistance change (gauge factor up to about 18). For
  a gripper brick it would let a printed skin stretch and drape over curved fingers
  or curved cleaned surfaces without buckling while reading its own deformation.'
mechanism: Under tension the cuts open and the ligaments rotate, concentrating deformation
  at the slit tips; slit ratio, slit layout, sheet thickness and substrate set where
  strain localizes and how far the sheet stretches. Printing it in conductive TPU
  makes one element serve as both compliant skin and strain readout.
bio_scale_mm:
- 20.0
- 80.0
print_scale_mm:
- 40.0
- 120.0
fdm_evidence:
- 'Kirigami strain-sensor sheets, three slit-pattern configurations with slit ratio/thickness/substrate
  varied, conductive TPU by FDM (RSM-optimized: 1.81% dimensional deviation, GF 18.10,
  126.38% elongation) — Sari 2026'
- Graphene and graphene/polymer stretchable-conductor parts printed by fused deposition
  modeling among other processes (review) — Wu 2023
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: slit pattern configuration
  min: null
  max: null
  unit: null
  note: Source compares three slit configurations (Patterns A-C); geometry governs
    strain localization and sensitivity
- name: slit ratio
  min: null
  max: null
  unit: null
  note: Optimized by response surface methodology in the source; numeric range not
    stated in the abstract I read
- name: sheet thickness
  min: null
  max: null
  unit: mm
  note: RSM factor; influences manufacturability and mechanical robustness per source;
    values not in the abstract
- name: substrate type
  min: null
  max: null
  unit: null
  note: Flexible vs rigid substrate was a factor in the source; affects printing of
    the fine slits
- name: usable elongation
  min: 0
  max: 126.38
  unit: '%'
  note: Elongation achieved by the optimized FDM TPU kirigami
- name: gauge factor (self-sensing)
  min: null
  max: 18.1
  unit: '-'
  note: Optimized sensitivity of the printed slit sheet
- name: dimensional deviation of printed slits
  min: null
  max: 1.81
  unit: '%'
  note: FDM accuracy cost of the slit geometry; expect ~2% deviation in a template
references:
- doi: 10.1007/s44397-026-00072-y
  arxiv: null
  title: Multi-response optimization of 3D printed kirigami designs for enhancing
    flexible strain sensors
  year: 2026
  resolved: true
- doi: 10.3390/ma16165681
  arxiv: null
  title: 3D Printed Graphene and Graphene/Polymer Composites for Multifunctional Applications
  year: 2023
  resolved: true
tags:
- conform
- wrap
- wipe
confidence: 0.8
status: verified
restricted: false
notes: 'No organism: engineering kirigami, same no-organism precedent as this batch''s
  waterbomb-panel card. bio_scale_mm is nominal because the source gives no specimen
  size in the abstract; print_scale_mm chosen as a wrap-around skin patch for a cobot
  finger segment. Overlap: adds to blk_kirigami_cut_pattern_finger_shell, blk_kirigami_stretch_relief_skin_wrap
  and blk_multi_stable_kirigami_trigger_segment with real FDM-TPU printability evidence
  (1.81% deviation, 2.07 min build), the slit-ratio/thickness/substrate parameter
  knobs, and a self-sensing readout (GF 18.1) those bricks do not carry.'
provenance:
  query: 3D printed cleaning brush flexible filament
  seed: t012
  source: openalex
  worker: t012
  batch: 2
---

# Kirigami slit TPU stretch skin

Organism: None reported (kirigami cut-sheet pattern, a paper-cut engineering abstraction; no organism in the source).

Structure. A thin elastomer sheet perforated with an ordered array of slit cuts (three slit configurations compared in the source), whose inter-slit ligaments act as hinges that rotate and open when the sheet is pulled.

Function. In the source it is a flexible strain sensor: the slits localize strain so small stretches give large resistance change (gauge factor up to about 18). For a gripper brick it would let a printed skin stretch and drape over curved fingers or curved cleaned surfaces without buckling while reading its own deformation.

Mechanism. Under tension the cuts open and the ligaments rotate, concentrating deformation at the slit tips; slit ratio, slit layout, sheet thickness and substrate set where strain localizes and how far the sheet stretches. Printing it in conductive TPU makes one element serve as both compliant skin and strain readout.

Scale: organism 20 to 80 mm; proposed brick 40 to 120 mm.

FDM evidence:
- Kirigami strain-sensor sheets, three slit-pattern configurations with slit ratio/thickness/substrate varied, conductive TPU by FDM (RSM-optimized: 1.81% dimensional deviation, GF 18.10, 126.38% elongation) — Sari 2026
- Graphene and graphene/polymer stretchable-conductor parts printed by fused deposition modeling among other processes (review) — Wu 2023

References:
- Multi-response optimization of 3D printed kirigami designs for enhancing flexible strain sensors (2026), doi:10.1007/s44397-026-00072-y
- 3D Printed Graphene and Graphene/Polymer Composites for Multifunctional Applications (2023), doi:10.3390/ma16165681

Notes. No organism: engineering kirigami, same no-organism precedent as this batch's waterbomb-panel card. bio_scale_mm is nominal because the source gives no specimen size in the abstract; print_scale_mm chosen as a wrap-around skin patch for a cobot finger segment. Overlap: adds to blk_kirigami_cut_pattern_finger_shell, blk_kirigami_stretch_relief_skin_wrap and blk_multi_stable_kirigami_trigger_segment with real FDM-TPU printability evidence (1.81% deviation, 2.07 min build), the slit-ratio/thickness/substrate parameter knobs, and a self-sensing readout (GF 18.1) those bricks do not carry.
