---
id: blk_printed_shear_pad_compliant_wrist_disc
name: Printed shear-pad compliant wrist disc
organism: None - engineered all-compliant printed RCC disc, printed analogue of a
  rubber-metal shear pad stack
structure: A single disc-shaped element that bolts between arm and gripper, carrying
  its elastic shearing pads as integral printed laminae rather than as bonded rubber-and-steel
  layers, sized by an optimisation loop over finite-element models.
function: 'It gives sensorless error compensation: position and angular mismatch between
  tool and part are absorbed by pad deformation, so contact force stays low and the
  insertion or wiping stroke does not jam or scrape. Liu and Huang report a printed
  prototype that corrected offsets to plus/minus 6 mm and tilts to plus/minus 4 deg
  with no sensing or feedback.'
mechanism: 'The pads are loaded in shear across a soft direction and in compression
  along a stiff one, so translation and rotation combine around a fixed remote center
  placed at the tool tip, exactly as in a bonded elastomer pad. Making the element
  printed replaces the bond constraint with printed geometry: the soft shear path
  is set by lamina thickness and layout, and the stiff path by the connected printed
  web, which is why a surrogate-assisted search over pad shape is needed to hold both
  at once. Measured effect of the optimised printed shape: maximum assembly force
  fell 76 percent and 68 percent against a commercial device for a -2 mm offset and
  a -2 deg tilt, and 93 percent and 70 percent against running with no compliance
  device.'
bio_scale_mm:
- 20.0
- 100.0
print_scale_mm:
- 60.0
- 120.0
fdm_evidence: []
other_print_evidence:
- RCC device with elastic shearing pads, prototype fabricated using 3D printing, filament/material
  not stated, Liu & Huang 2026
actuation:
- passive
parameters:
- name: lateral offset absorbed
  min: 0
  max: 6
  unit: mm
  note: printed prototype, Liu & Huang 2026 (plus/minus 6 mm)
- name: angular deviation absorbed
  min: 0
  max: 4
  unit: deg
  note: printed prototype, Liu & Huang 2026 (plus/minus 4 deg)
- name: shear-pad lamina thickness
  min: null
  max: null
  unit: mm
  note: the printed stand-in for elastomer layer thickness; the 1996 linear-range
    guide of about 1 mm per layer is the closest sourced bound
- name: shear path count
  min: null
  max: null
  unit: '-'
  note: number of printed pads in the disc; not stated in the abstract
- name: remote-center projection
  min: null
  max: null
  unit: mm
  note: should be set to the tool tip; in a print it scales with pad mounting radius
    per Joo 1996
- name: force reduction versus no compliance
  min: 70
  max: 93
  unit: '%'
  note: at -2 mm and -2 deg error cases respectively, Liu & Huang 2026
- name: force reduction versus commercial RCC
  min: 68
  max: 76
  unit: '%'
  note: same two error cases, Liu & Huang 2026
references:
- doi: 10.1109/tmech.2026.3694352
  arxiv: null
  title: Optimal Design of a Remote Center Compliance Device for Peg-in-Hole Assembly
    Using a Novel Multistrategy Whale Optimization Algorithm
  year: 2026
  resolved: true
- doi: 10.1109/robot.1996.503792
  arxiv: null
  title: On the mechanics of elastomer shear pads for remote center compliance (RCC)
  year: 1996
  resolved: true
tags:
- conform
- reach
confidence: 0.78
status: verified
restricted: false
notes: 'This is the printed-evidence card for the seed''s query tail (''3D printed''):
  it is the same physics as the Elastomer-metal shear laminate card but with the bonded
  stack replaced by one printed part, which is the form our library needs, and it
  is the only hit that both printed an RCC and quantified what the print absorbed.
  OVERLAP: shares mechanism with blk_shear_loaded_elastomer_pad_rcc_mount (parked,
  line 3705) and with card 1 here; keep it as the print-fabrication and sizing reference
  for that brick rather than as a second brick. Confidence sits below a pure-TPU part
  because a monolithic soft print loses the bonded-plate constraint that produces
  the huge axial-versus-shear ratio: the realistic print is TPU shear laminae with
  printed-in rigid rings or a PETG second material, and I found no source that printed
  that hybrid. Liu & Huang 2026 is the single printed data point in this seed and
  its abstract does not name FDM, TPU, PETG or PLA, so fdm_evidence stays empty on
  the no-inference rule - worth a follow-up fetch of the paper''s fabrication section
  if the orchestrator wants FDM-grade evidence for this class. print_scale_mm 60-120
  mm is my estimate for a cobot gripper wrist disc that must swallow plus/minus 6
  mm of shear; the sources give no part dimensions. Note the 2026 DOI is the IEEE/ASME
  TMECH record and its stated results come only from the abstract.'
provenance:
  query: remote center compliance elastomer shear pads 3D printed
  seed: t021
  source: s2
  worker: t021
  batch: 2
---

# Printed shear-pad compliant wrist disc

Organism: None - engineered all-compliant printed RCC disc, printed analogue of a rubber-metal shear pad stack.

Structure. A single disc-shaped element that bolts between arm and gripper, carrying its elastic shearing pads as integral printed laminae rather than as bonded rubber-and-steel layers, sized by an optimisation loop over finite-element models.

Function. It gives sensorless error compensation: position and angular mismatch between tool and part are absorbed by pad deformation, so contact force stays low and the insertion or wiping stroke does not jam or scrape. Liu and Huang report a printed prototype that corrected offsets to plus/minus 6 mm and tilts to plus/minus 4 deg with no sensing or feedback.

Mechanism. The pads are loaded in shear across a soft direction and in compression along a stiff one, so translation and rotation combine around a fixed remote center placed at the tool tip, exactly as in a bonded elastomer pad. Making the element printed replaces the bond constraint with printed geometry: the soft shear path is set by lamina thickness and layout, and the stiff path by the connected printed web, which is why a surrogate-assisted search over pad shape is needed to hold both at once. Measured effect of the optimised printed shape: maximum assembly force fell 76 percent and 68 percent against a commercial device for a -2 mm offset and a -2 deg tilt, and 93 percent and 70 percent against running with no compliance device.

Scale: organism 20 to 100 mm; proposed brick 60 to 120 mm.

Other print evidence (not FDM):
- RCC device with elastic shearing pads, prototype fabricated using 3D printing, filament/material not stated, Liu & Huang 2026

References:
- Optimal Design of a Remote Center Compliance Device for Peg-in-Hole Assembly Using a Novel Multistrategy Whale Optimization Algorithm (2026), doi:10.1109/tmech.2026.3694352
- On the mechanics of elastomer shear pads for remote center compliance (RCC) (1996), doi:10.1109/robot.1996.503792

Notes. This is the printed-evidence card for the seed's query tail ('3D printed'): it is the same physics as the Elastomer-metal shear laminate card but with the bonded stack replaced by one printed part, which is the form our library needs, and it is the only hit that both printed an RCC and quantified what the print absorbed. OVERLAP: shares mechanism with blk_shear_loaded_elastomer_pad_rcc_mount (parked, line 3705) and with card 1 here; keep it as the print-fabrication and sizing reference for that brick rather than as a second brick. Confidence sits below a pure-TPU part because a monolithic soft print loses the bonded-plate constraint that produces the huge axial-versus-shear ratio: the realistic print is TPU shear laminae with printed-in rigid rings or a PETG second material, and I found no source that printed that hybrid. Liu & Huang 2026 is the single printed data point in this seed and its abstract does not name FDM, TPU, PETG or PLA, so fdm_evidence stays empty on the no-inference rule - worth a follow-up fetch of the paper's fabrication section if the orchestrator wants FDM-grade evidence for this class. print_scale_mm 60-120 mm is my estimate for a cobot gripper wrist disc that must swallow plus/minus 6 mm of shear; the sources give no part dimensions. Note the 2026 DOI is the IEEE/ASME TMECH record and its stated results come only from the abstract.
