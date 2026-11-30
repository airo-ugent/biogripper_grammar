---
id: blk_floor_squeegee_blade_shear_not_smear
name: Floor-squeegee blade, shear not smear
organism: none (two-link toilet floor-cleaning robot, wiping tool carried on the distal
  link)
structure: 'A flat wiper face pressed onto the tile and dragged by a 2-link arm: links
  of 400 mm and 250 mm from the base, stowed in a 200 mm-wide wall recess, one unit
  covering half the floor of a stall sized 1100 mm wide x 1500 mm deep x 800 mm high.
  The source used a commercial floor-cleaning wipe sheet as the contact skin.'
function: Removes splashed and dried urine film from the floor in front of the bowl,
  the highest-priority surface after the bowl itself in the surveyed stalls.
mechanism: The arm replays a taught path (angles sampled every 0.1 s) that traces
  the curve of the bowl and repeats the heavy passes three times, so removal depends
  on shear at the tool-floor interface exceeding the film's adhesion to the tile.
  The paper's own failure diagnosis is that tip-floor friction was too small, turning
  the stroke into a light caress that thins the droplet instead of lifting it, and
  the image-difference evaluator cannot see a smeared film, so the measured removal
  rate overstates cleanliness. A lifting leading edge on a lamella-backed blade is
  the fix the source asks for.
bio_scale_mm:
- 0.0
- 0.0
print_scale_mm:
- 30.0
- 70.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- host_jaw
- passive
parameters:
- name: blade_contact_width_mm
  min: 30
  max: 70
  unit: mm
  note: proposed; the source reports no blade geometry, only a commercial wipe sheet
- name: leading_lip_mm
  min: 0.8
  max: 2.0
  unit: mm
  note: proposed lifting lip, printable as a soft TPU edge on a PETG backing
- name: lip_drag_angle_deg
  min: 20
  max: 45
  unit: deg
  note: proposed; sets whether the stroke shears the film or rides over it
- name: lamella_backing_mm
  min: 1.2
  max: 3.0
  unit: mm
  note: proposed backing to convert arm translation into edge load
- name: normal_preload_N
  min: null
  max: null
  unit: N
  note: not reported anywhere in the paper; shear, not normal load, is the missing
    variable
- name: urine_removal_rate_pct
  min: 94.51
  max: 99.97
  unit: '%'
  note: 'measured outcome to beat: mean 99.00%, variance 2.48 %^2 over 20 trials of
    20 random fluorescent mock-urine drops'
references:
- doi: 10.1299/jsmermd.2018.2a1-h10
  arxiv: null
  title: Two Links Arm Type Toilet Floor Cleaning Robot
  year: 2018
  resolved: true
tags:
- wipe
- scrape
- clean
- conform
confidence: 0.45
status: verified
restricted: false
notes: 'Application paper, no biological model: bio_scale_mm is [0,0] by convention
  and print_scale_mm [30,70] is the blade contact width a fingertip brick can carry,
  extending the library''s 8-30 mm tip family so one stroke spans a wiping pass. Overlaps
  pad_tread (knurled TPU friction face) and adds application-side evidence that a
  low-friction wipe skin fails; overlaps tip_nail_scoop for the leading lip. No FDM
  print reported (SOLIDWORKS model sent out for fabrication, process unstated), so
  both evidence fields are empty. Full text read.'
provenance:
  query: toilet cleaning robot
  seed: k014
  source: openalex
  worker: k014
  batch: 4
---

# Floor-squeegee blade, shear not smear

Organism: none (two-link toilet floor-cleaning robot, wiping tool carried on the distal link).

Structure. A flat wiper face pressed onto the tile and dragged by a 2-link arm: links of 400 mm and 250 mm from the base, stowed in a 200 mm-wide wall recess, one unit covering half the floor of a stall sized 1100 mm wide x 1500 mm deep x 800 mm high. The source used a commercial floor-cleaning wipe sheet as the contact skin.

Function. Removes splashed and dried urine film from the floor in front of the bowl, the highest-priority surface after the bowl itself in the surveyed stalls.

Mechanism. The arm replays a taught path (angles sampled every 0.1 s) that traces the curve of the bowl and repeats the heavy passes three times, so removal depends on shear at the tool-floor interface exceeding the film's adhesion to the tile. The paper's own failure diagnosis is that tip-floor friction was too small, turning the stroke into a light caress that thins the droplet instead of lifting it, and the image-difference evaluator cannot see a smeared film, so the measured removal rate overstates cleanliness. A lifting leading edge on a lamella-backed blade is the fix the source asks for.

Scale: organism 0 to 0 mm; proposed brick 30 to 70 mm.

References:
- Two Links Arm Type Toilet Floor Cleaning Robot (2018), doi:10.1299/jsmermd.2018.2a1-h10

Notes. Application paper, no biological model: bio_scale_mm is [0,0] by convention and print_scale_mm [30,70] is the blade contact width a fingertip brick can carry, extending the library's 8-30 mm tip family so one stroke spans a wiping pass. Overlaps pad_tread (knurled TPU friction face) and adds application-side evidence that a low-friction wipe skin fails; overlaps tip_nail_scoop for the leading lip. No FDM print reported (SOLIDWORKS model sent out for fabrication, process unstated), so both evidence fields are empty. Full text read.
