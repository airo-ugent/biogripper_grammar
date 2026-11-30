---
id: blk_fff_sub_millimetre_micropillar_contact
name: FFF sub-millimetre micropillar contact field
organism: none (printed micropillar array as a dry contact / stiction face on a fingertip
  pad)
structure: An array of free-standing cylindrical pillars, 800 um wide and 2000 um
  tall (aspect 2.5), printed standing on a base plate with centre-to-centre pitch
  of 2, 3.2 or 4 mm along the print-head x-axis, using a 0.2, 0.25 or 0.3 mm nozzle.
  The pillars are the whole feature set - no undercuts, no support - so they are printable
  in one pass as a pad face.
function: 'Gives a gripper pad a dry, reusable high-pressure contact: real contact
  area stays small so each pillar tip presses hard into asperities for stiction and
  directional friction, while the bending compliance lets the field ride over a curved
  or rough surface instead of bridging it. As a cleaning surface the same field sweeps
  and holds loose residue between pillars.'
mechanism: 'Each pillar is a cantilever that deflects under normal and tangential
  load, so compliance is set by pillar height cubed over width, and interface spacing
  sets whether a pillar can deflect at all. The measured x-axis spacing dependence
  is a printing artefact rather than physics: at tight pitch the deposited strand
  is dragged and swollen by the neighbouring pillar, which is what costs the dimensional
  accuracy.'
bio_scale_mm:
- 0.8
- 4.0
print_scale_mm:
- 20.0
- 45.0
fdm_evidence:
- micropillars 800 um wide x 2000 um tall, PMMA filament on FFF/FDM, 0.2/0.25/0.3
  mm nozzles, Khatoon & Ahmad 2023
other_print_evidence:
- '3D inkjet-printed micropillars: sintered silver (100 and 150 C) and polyacrylate
  with and without metallic coating, stiffness and elastic modulus measured by AFM
  force spectroscopy, Cortelli 2023'
actuation:
- passive
- host_jaw
parameters:
- name: pillar_width_mm
  min: 0.8
  max: 0.8
  unit: mm
  note: single nominal value printed (800 um); reported as printed without shape deformation
- name: pillar_height_mm
  min: 2.0
  max: 2.0
  unit: mm
  note: reference model height 2000 um
- name: aspect_ratio
  min: 2.5
  max: 2.5
  unit: h/d
  note: derived from 2000/800 um
- name: pitch_mm
  min: 2.0
  max: 4.0
  unit: mm
  note: sets printed at 2000, 3200 and 4000 um along the print-head x-axis; relative
    error falls monotonically with pitch
- name: nozzle_diameter_mm
  min: 0.2
  max: 0.3
  unit: mm
  note: 0.25 mm nozzle (SET-B) gave the lowest scatter
- name: dimensional_sd_um
  min: 31.96
  max: 35.865
  unit: um
  note: SET-B standard deviation, 31.96 um on height and 35.865 um on width; more
    than 65% of measurements inside +/-1 SD
- name: relative_error_pct
  min: 1.09
  max: 5.09
  unit: '%'
  note: 'SET-B %RE: 5.09% at pitch 2.0 mm, 3.86% at 3.2 mm, 1.09% at 4.0 mm'
- name: pillar_count_per_20mm_face
  min: 5
  max: 10
  unit: count
  note: 'derived: a 20 mm pad face fits 5 pillars at 4 mm pitch or 10 at 2 mm pitch'
references:
- doi: 10.1108/rpj-03-2023-0096
  arxiv: null
  title: Rapid prototyping of 3d printed micropillars using fused filament fabrication
    technique for biomedical applications
  year: 2023
  resolved: true
- doi: 10.1021/acsami.2c21921
  arxiv: null
  title: Determination of Stiffness and the Elastic Modulus of 3D-Printed Micropillars
    with Atomic Force Microscopy–Force Spectroscopy
  year: 2023
  resolved: true
tags:
- adhere
- conform
- wipe
confidence: 0.55
status: parked
restricted: false
notes: 'Print-scale choice: the 20-45 mm range is the pad face that the demonstrated
  2-4 mm pitch actually fills usefully (5-10 pillars per row); below 20 mm a pillar
  field is only two or three features and behaves as discrete posts, not a surface.
  OVERLAP: this is the fabrication envelope for pad_bristle (its bristle_d_mm 0.6-1.2
  and bristle_pitch_mm 1-3 sit inside what FFF demonstrably holds, though this paper''s
  pitch floor is 2 mm, i.e. the finer pad_bristle pitches are unproven for x-axis
  travel) and for pad_microspine (protrusion_mm 1.5-6 brackets the 2 mm pillar height,
  pitch_mm 4-10 is comfortably above the 4 mm clean-pitch value). It does not restate
  pad_tread or pad_scales, which are surfaces, not free-standing features. DOUBT:
  the filament is PMMA, not TPU/PETG/PLA - the authors pick it precisely because it
  is a difficult, hygroscopic, brittle filament, and they attribute x-axis dimensional
  error to moisture pickup during the print, so a soft TPU pillar of the same aspect
  is an untested extrapolation and is what caps confidence at 0.55 (buckling under
  its own extrusion and nozzle drag are the likely failure modes; a shorter 1.2-1.5
  mm TPU pillar at 0.4 mm nozzle is the safer first template). Also true gecko setae
  are ~5 um, five orders below this, so the card is a millimetre-scale asperity/friction
  face, not a van der Waals pad - it will not show dry adhesion numbers of the gecko
  literature. Cortelli 2023 adds the measurement method (AFM force spectroscopy recovers
  the constituent modulus from a single pillar, and neither sinter temperature nor
  a thin metal coating changed pillar mechanics much), plus the design criterion their
  drug-delivery patches use: stiff enough to penetrate without bending or breaking.
  Their abstract reports no numeric modulus, so none is carried here. No adhesion
  pressure, friction coefficient or shear force is reported by either source. No embedded
  instruction found in the fetched texts.'
provenance:
  query: TPU printed micropillars
  seed: g011
  source: s2
  worker: g011
  batch: 4
---

# FFF sub-millimetre micropillar contact field

Organism: none (printed micropillar array as a dry contact / stiction face on a fingertip pad).

Structure. An array of free-standing cylindrical pillars, 800 um wide and 2000 um tall (aspect 2.5), printed standing on a base plate with centre-to-centre pitch of 2, 3.2 or 4 mm along the print-head x-axis, using a 0.2, 0.25 or 0.3 mm nozzle. The pillars are the whole feature set - no undercuts, no support - so they are printable in one pass as a pad face.

Function. Gives a gripper pad a dry, reusable high-pressure contact: real contact area stays small so each pillar tip presses hard into asperities for stiction and directional friction, while the bending compliance lets the field ride over a curved or rough surface instead of bridging it. As a cleaning surface the same field sweeps and holds loose residue between pillars.

Mechanism. Each pillar is a cantilever that deflects under normal and tangential load, so compliance is set by pillar height cubed over width, and interface spacing sets whether a pillar can deflect at all. The measured x-axis spacing dependence is a printing artefact rather than physics: at tight pitch the deposited strand is dragged and swollen by the neighbouring pillar, which is what costs the dimensional accuracy.

Scale: organism 0.8 to 4 mm; proposed brick 20 to 45 mm.

FDM evidence:
- micropillars 800 um wide x 2000 um tall, PMMA filament on FFF/FDM, 0.2/0.25/0.3 mm nozzles, Khatoon & Ahmad 2023

Other print evidence (not FDM):
- 3D inkjet-printed micropillars: sintered silver (100 and 150 C) and polyacrylate with and without metallic coating, stiffness and elastic modulus measured by AFM force spectroscopy, Cortelli 2023

References:
- Rapid prototyping of 3d printed micropillars using fused filament fabrication technique for biomedical applications (2023), doi:10.1108/rpj-03-2023-0096
- Determination of Stiffness and the Elastic Modulus of 3D-Printed Micropillars with Atomic Force Microscopy–Force Spectroscopy (2023), doi:10.1021/acsami.2c21921

Notes. Print-scale choice: the 20-45 mm range is the pad face that the demonstrated 2-4 mm pitch actually fills usefully (5-10 pillars per row); below 20 mm a pillar field is only two or three features and behaves as discrete posts, not a surface. OVERLAP: this is the fabrication envelope for pad_bristle (its bristle_d_mm 0.6-1.2 and bristle_pitch_mm 1-3 sit inside what FFF demonstrably holds, though this paper's pitch floor is 2 mm, i.e. the finer pad_bristle pitches are unproven for x-axis travel) and for pad_microspine (protrusion_mm 1.5-6 brackets the 2 mm pillar height, pitch_mm 4-10 is comfortably above the 4 mm clean-pitch value). It does not restate pad_tread or pad_scales, which are surfaces, not free-standing features. DOUBT: the filament is PMMA, not TPU/PETG/PLA - the authors pick it precisely because it is a difficult, hygroscopic, brittle filament, and they attribute x-axis dimensional error to moisture pickup during the print, so a soft TPU pillar of the same aspect is an untested extrapolation and is what caps confidence at 0.55 (buckling under its own extrusion and nozzle drag are the likely failure modes; a shorter 1.2-1.5 mm TPU pillar at 0.4 mm nozzle is the safer first template). Also true gecko setae are ~5 um, five orders below this, so the card is a millimetre-scale asperity/friction face, not a van der Waals pad - it will not show dry adhesion numbers of the gecko literature. Cortelli 2023 adds the measurement method (AFM force spectroscopy recovers the constituent modulus from a single pillar, and neither sinter temperature nor a thin metal coating changed pillar mechanics much), plus the design criterion their drug-delivery patches use: stiff enough to penetrate without bending or breaking. Their abstract reports no numeric modulus, so none is carried here. No adhesion pressure, friction coefficient or shear force is reported by either source. No embedded instruction found in the fetched texts.
