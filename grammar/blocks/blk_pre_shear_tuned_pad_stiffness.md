---
id: blk_pre_shear_tuned_pad_stiffness
name: Pre-shear tuned pad stiffness
organism: None named in source - variable remote centre compliance device with shear-controlled
  elastomer pads
structure: A bonded elastomer pad whose lower face is fixed to the base plate while
  its upper anchor sits on a slider (a shear controller), so the anchor point can
  be displaced in the pad plane and the pad held at a chosen static shear strain.
function: Softens or hardens the wrist and moves its compliance centre on demand,
  letting one printed mount serve a light conforming wipe and then a firm scraping
  or pressing stroke without an elastic element being swapped.
mechanism: Sliding the top anchor strains every bonded ply, and because the plies
  are constrained by in-plane-rigid washers while the elastomer's tension and compression
  moduli differ, the secant axial and lateral stiffness both shift with the imposed
  shear level. That stiffness change is one of the parameters that sets the compliance-centre
  position, so driving the anchor slides the remote centre along the tool axis as
  a side effect. The 2007 prototype measured pad stiffness and compliance-centre position
  against imposed shear and reports behaviour the fixed-geometry pads do not show.
bio_scale_mm:
- 20.0
- 80.0
print_scale_mm:
- 60.0
- 100.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- servo
- other
parameters:
- name: top_anchor_slide
  min: 0
  max: 6
  unit: mm
  note: The control input; neither abstract states values, so 0-6 mm is proposed by
    borrowing the travel of the printed ARCC module in the same seed
- name: imposed_shear_strain
  min: null
  max: null
  unit: null
  note: The sources vary 'the amount of shear stress' without publishing numbers;
    a printed TPU pad can hold 20-60 percent shear strain before debonding, my estimate
- name: axial_stiffness_change
  min: null
  max: null
  unit: N/mm
  note: Measured versus shear level in both papers; magnitudes not in the abstracts
- name: lateral_stiffness_change
  min: null
  max: null
  unit: N/mm
  note: Same caveat; the sign of the change is the device's premise
- name: compliance_centre_shift
  min: null
  max: null
  unit: mm
  note: 'The intended output: the compliance centre follows the imposed shear'
- name: adjustment_mode
  min: null
  max: null
  unit: configuration
  note: The 1997/1998 projection-stiffness variable RCC is adjusted manually; the
    2007/2009 shear controller is an actuated version (servo listed for that reason)
references:
- doi: 10.1163/156855308x392753
  arxiv: null
  title: Shear Control of Elastomer Shear Pads for Variable Remote Center Compliance
  year: 2009
  resolved: true
- doi: 10.5302/j.icros.2007.13.9.910
  arxiv: null
  title: An experimental study on adjusting mechanism of Remote Center Compliance
    for assembly robots with shear stress control of Elastomer Shear Pads(ESP)
  year: 2007
  resolved: true
- doi: 10.1299/jsmec.41.867
  arxiv: null
  title: Development of Variable RCC Using Elastomer Shear Pads.
  year: 1998
  resolved: true
- doi: 10.1299/kikaic.63.3530
  arxiv: null
  title: New Design Method for RCC Device Using Elastomer Shear Pads.
  year: 1997
  resolved: true
tags:
- stiffen
- conform
- scrape
confidence: 0.5
status: verified
restricted: false
notes: 'OVERLAP: same pad family as blk_shear_loaded_elastomer_pad_rcc_mount, and
  the same goal as the stiffness-switching class - blk_stiffness_tunable_palpating_fingertip,
  blk_gear_shifted_stepped_stiffness_spring and blk_overlapping_laminate_layer_jamming
  all switch stiffness by jamming, stepping or co-contraction, whereas this one switches
  by holding a bonded laminate under static shear, which is a new route for the library.
  Doubts: only the abstracts of the two Lee papers were available (no OA full text
  in this batch), so no stiffness-vs-shear curve is in hand and three parameters are
  left null; the reported ''unique characteristics not shown by other ESP VRCCs''
  is unquantified here. Confidence is 0.5 because the mechanism is printable but needs
  a slider plus a preloaded anchor, and printed TPU will relax under sustained shear
  prestrain, so the tuned state will drift with dwell time. A Korean-language hit
  duplicating the 2007 study is in the seed file with DOI null and cannot satisfy
  the reference schema, so it is not listed. bio_scale_mm is the engineered device
  envelope (assumption, no organism); print_scale_mm 60-100 mm sized as a slider-equipped
  wrist mount that still clears an iso50 flange.'
provenance:
  query: remote center compliance device elastomer shear pad
  seed: t022
  source: openalex
  worker: t022
  batch: 2
---

# Pre-shear tuned pad stiffness

Organism: None named in source - variable remote centre compliance device with shear-controlled elastomer pads.

Structure. A bonded elastomer pad whose lower face is fixed to the base plate while its upper anchor sits on a slider (a shear controller), so the anchor point can be displaced in the pad plane and the pad held at a chosen static shear strain.

Function. Softens or hardens the wrist and moves its compliance centre on demand, letting one printed mount serve a light conforming wipe and then a firm scraping or pressing stroke without an elastic element being swapped.

Mechanism. Sliding the top anchor strains every bonded ply, and because the plies are constrained by in-plane-rigid washers while the elastomer's tension and compression moduli differ, the secant axial and lateral stiffness both shift with the imposed shear level. That stiffness change is one of the parameters that sets the compliance-centre position, so driving the anchor slides the remote centre along the tool axis as a side effect. The 2007 prototype measured pad stiffness and compliance-centre position against imposed shear and reports behaviour the fixed-geometry pads do not show.

Scale: organism 20 to 80 mm; proposed brick 60 to 100 mm.

References:
- Shear Control of Elastomer Shear Pads for Variable Remote Center Compliance (2009), doi:10.1163/156855308x392753
- An experimental study on adjusting mechanism of Remote Center Compliance for assembly robots with shear stress control of Elastomer Shear Pads(ESP) (2007), doi:10.5302/j.icros.2007.13.9.910
- Development of Variable RCC Using Elastomer Shear Pads. (1998), doi:10.1299/jsmec.41.867
- New Design Method for RCC Device Using Elastomer Shear Pads. (1997), doi:10.1299/kikaic.63.3530

Notes. OVERLAP: same pad family as blk_shear_loaded_elastomer_pad_rcc_mount, and the same goal as the stiffness-switching class - blk_stiffness_tunable_palpating_fingertip, blk_gear_shifted_stepped_stiffness_spring and blk_overlapping_laminate_layer_jamming all switch stiffness by jamming, stepping or co-contraction, whereas this one switches by holding a bonded laminate under static shear, which is a new route for the library. Doubts: only the abstracts of the two Lee papers were available (no OA full text in this batch), so no stiffness-vs-shear curve is in hand and three parameters are left null; the reported 'unique characteristics not shown by other ESP VRCCs' is unquantified here. Confidence is 0.5 because the mechanism is printable but needs a slider plus a preloaded anchor, and printed TPU will relax under sustained shear prestrain, so the tuned state will drift with dwell time. A Korean-language hit duplicating the 2007 study is in the seed file with DOI null and cannot satisfy the reference schema, so it is not listed. bio_scale_mm is the engineered device envelope (assumption, no organism); print_scale_mm 60-100 mm sized as a slider-equipped wrist mount that still clears an iso50 flange.
