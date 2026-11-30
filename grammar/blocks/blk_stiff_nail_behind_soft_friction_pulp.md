---
id: blk_stiff_nail_behind_soft_friction_pulp
name: Stiff nail behind soft friction pulp
organism: Homo sapiens (fingernail plate behind the digital pulp; the source explicitly
  calls its ribbons nails and its silicone lining finger pulps)
structure: A hard semi-rigid backing 0.762 mm thick and 15 mm wide (E = 1730 MPa)
  carries the pinch load, while a soft elastomeric sheet bonded to its contact side
  deforms onto the object and raises the friction coefficient.
function: It lets a fingertip press hard enough to raise a wrinkle in a limp sheet
  and then grip that wrinkle without letting it slip, the way a human pinch-lifts
  cloth off a table. Without the stiff backing a purely soft fingertip bends away,
  never reaches the fabric buckling load, and the sheet slides off.
mechanism: 'The pinch must clear two thresholds before friction can even matter: the
  friction of the sheet on the table, and the fabric''s Euler critical load pi^2 E
  I / (0.65 W)^2, which is why a nail-grade backing is needed. The soft facing then
  supplies the static friction that holds the small gathered bundle, since only a
  cusp of the cloth is actually pinched. Measured cloth holding forces were 0.5-1.3
  N over fabric and leather samples and 1.32 N for a single fabric layer versus 1.65
  N for a t-shirt, against 2.0-4.5 N for rigid objects at the same prestress.'
bio_scale_mm:
- 15.0
- 48.0
print_scale_mm:
- 12.0
- 25.0
fdm_evidence: []
other_print_evidence:
- nail-analogue ribbons in 0.762 mm PETG sheet, laser cut, Xiong 2023
- pulp-analogue lining in Ecoflex 10 silicone rubber sheet, process not stated (sheet
  stock bonded on), Xiong 2023
actuation:
- servo
- passive
parameters:
- name: stiff backing thickness
  min: 0.381
  max: 1.524
  unit: mm
  note: 0.762 mm chosen for a balance of nail stiffness and safe interaction
- name: backing width (contact strip)
  min: 15
  max: 15
  unit: mm
  note: the ribbon width h; the pinch line that meets the cloth
- name: backing Young's modulus
  min: 1730
  max: 1730
  unit: MPa
  note: PETG sheet value used in the FE model (Poisson 0.38); a PETG or PLA FDM wall
    is the same order, a TPU one is not
- name: soft facing thickness
  min: null
  max: null
  unit: mm
  note: Ecoflex 10 sheets are used and their role stated but no thickness or measured
    friction coefficient survives in the extracted text
- name: pinch span available to wrinkle the sheet
  min: 32
  max: 86
  unit: mm
  note: W in the fabric buckling load; wider is easier to lift
- name: fingers per cloth grasp
  min: 1
  max: 2
  unit: count
  note: two fingers hold single-layer cloth; the source points to HCM arrays for heavier
    sheets
references:
- doi: null
  arxiv: '2301.09688'
  title: Rapid grasping of fabric using bionic soft grippers with elastic instability
  year: 2023
  resolved: true
tags:
- grasp
- wipe
- conform
- capture
confidence: 0.7
status: verified
restricted: false
notes: 'OVERLAP: sits with blk_fingernail_plate_behind_the_pad (bricks.json:1832),
  blk_fingernail_backed_soft_fingertip_pad (:5738), blk_human_fingertip_pulp_pad_for_pinch
  (:2348), blk_soft_tpu_fingertip_with_embedded_nail and blk_printed_backplate_under_soft_fingertip_pad
  (:6998) - the family is well covered, and the new content here is the cloth-specific
  reason for the nail: the limp-sheet force threshold (fabric Euler buckling load
  plus table friction) and the measured 0.5-1.65 N cloth holding forces that a TPU
  facing must beat. fdm_evidence is deliberately empty: the source prints only the
  mount in PLA, never the nail or the facing, so no filament print of this bilayer
  is claimed. print_scale_mm 12-25 mm is my proposal for a cobot fingertip pad, bounded
  by the source''s 15 mm contact strip and 48 mm root gap. Doubt: Ecoflex is moulded/cast
  silicone, so a printed brick would substitute a TPU 95A or Shore-00 moulded skin
  over a PETG/PLA nail plate; the bond line is the likely failure point in a wipe
  stroke.'
provenance:
  query: cloth pinch grasp
  seed: m004
  source: arxiv
  worker: m004
  batch: 3
---

# Stiff nail behind soft friction pulp

Organism: Homo sapiens (fingernail plate behind the digital pulp; the source explicitly calls its ribbons nails and its silicone lining finger pulps).

Structure. A hard semi-rigid backing 0.762 mm thick and 15 mm wide (E = 1730 MPa) carries the pinch load, while a soft elastomeric sheet bonded to its contact side deforms onto the object and raises the friction coefficient.

Function. It lets a fingertip press hard enough to raise a wrinkle in a limp sheet and then grip that wrinkle without letting it slip, the way a human pinch-lifts cloth off a table. Without the stiff backing a purely soft fingertip bends away, never reaches the fabric buckling load, and the sheet slides off.

Mechanism. The pinch must clear two thresholds before friction can even matter: the friction of the sheet on the table, and the fabric's Euler critical load pi^2 E I / (0.65 W)^2, which is why a nail-grade backing is needed. The soft facing then supplies the static friction that holds the small gathered bundle, since only a cusp of the cloth is actually pinched. Measured cloth holding forces were 0.5-1.3 N over fabric and leather samples and 1.32 N for a single fabric layer versus 1.65 N for a t-shirt, against 2.0-4.5 N for rigid objects at the same prestress.

Scale: organism 15 to 48 mm; proposed brick 12 to 25 mm.

Other print evidence (not FDM):
- nail-analogue ribbons in 0.762 mm PETG sheet, laser cut, Xiong 2023
- pulp-analogue lining in Ecoflex 10 silicone rubber sheet, process not stated (sheet stock bonded on), Xiong 2023

References:
- Rapid grasping of fabric using bionic soft grippers with elastic instability (2023), arXiv:2301.09688

Notes. OVERLAP: sits with blk_fingernail_plate_behind_the_pad (bricks.json:1832), blk_fingernail_backed_soft_fingertip_pad (:5738), blk_human_fingertip_pulp_pad_for_pinch (:2348), blk_soft_tpu_fingertip_with_embedded_nail and blk_printed_backplate_under_soft_fingertip_pad (:6998) - the family is well covered, and the new content here is the cloth-specific reason for the nail: the limp-sheet force threshold (fabric Euler buckling load plus table friction) and the measured 0.5-1.65 N cloth holding forces that a TPU facing must beat. fdm_evidence is deliberately empty: the source prints only the mount in PLA, never the nail or the facing, so no filament print of this bilayer is claimed. print_scale_mm 12-25 mm is my proposal for a cobot fingertip pad, bounded by the source's 15 mm contact strip and 48 mm root gap. Doubt: Ecoflex is moulded/cast silicone, so a printed brick would substitute a TPU 95A or Shore-00 moulded skin over a PETG/PLA nail plate; the bond line is the likely failure point in a wipe stroke.
