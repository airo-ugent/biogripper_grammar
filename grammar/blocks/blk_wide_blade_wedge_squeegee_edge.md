---
id: blk_wide_blade_wedge_squeegee_edge
name: Wide-blade wedge squeegee edge
organism: 'none — laboratory cleaning tool: wedge-shaped Pt squeegee apex on the underside
  of a tipless silicon AFM cantilever, used to sweep contamination out from under
  atomically thin flakes'
structure: A wedge 8 µm wide and 300 nm tall, additively deposited by focused ion
  beam across the underside of a 450 µm tipless Si cantilever, replacing the usual
  atomically sharp point. The wedge's long axis sits transverse to the scan direction,
  so one contact mode pass drags a full 8 µm strip instead of a single point.
function: It does the job of an AFM tip cleaning run — pushing interfacial and surface
  contaminants out from under a 2D flake — in one pass instead of multiple hours of
  scanning, and without ripping the sheet it rides on. Demonstrated on WS2 on h-BN
  (sharper photoluminescence lines), on WS2 laid onto Au/Ti electrodes (uniform instead
  of speckled photocurrent), and on h-BN-encapsulated stacks.
mechanism: 'The wide profile turns a point contact into a line contact, so the same
  normal load is spread over a much longer leading edge and the pressure stays below
  the level that cuts a monolayer, while every point along the strip delaminates and
  drags contamination sideways at once. Throughput therefore scales with blade width
  times scan speed, and the strip is walked across the sample in steps far smaller
  than the width: 117 nm lines under an 8 µm blade mean each point is swept about
  70 times within the first 4 µm of the scan. A deformable apex metal (Pt) keeps the
  wedge from chipping where bare silicon would.'
bio_scale_mm:
- 0.0003
- 0.45
print_scale_mm:
- 12.0
- 40.0
fdm_evidence: []
other_print_evidence:
- Pt wedge apex additively deposited by focused ion beam onto the underside of a tipless
  Si AFM cantilever, and onto conventional contact-mode cantilevers whose apex was
  first milled off by FIB (Yegin, Pehlivanoğlu, Kasırga 2026). FIB induced deposition,
  not a polymer 3-D print; logged because it is the only fabrication event in the
  seed.
actuation:
- passive
- host_jaw
parameters:
- name: blade_width_mm
  min: 12
  max: 40
  unit: mm
  note: proposed printed line-contact width; source apex is 0.008 mm wide and swept
    area per pass scales with it
- name: lip_height_mm
  min: 0.3
  max: 3
  unit: mm
  note: how far the wedge stands off the backing; source wedge is 0.0003 mm tall
- name: wall_mm
  min: 0.8
  max: 2.5
  unit: mm
  note: minimum printable lip wall in FDM; source value is far below any nozzle
- name: step_over_fraction
  min: 0.015
  max: 1
  unit: fraction of blade width
  note: source 117 nm line step under an 8 µm blade = 0.015, giving ~70 overlaps of
    each point
- name: passes
  min: 1
  max: 10
  unit: passes
  note: one 30x30 µm² scan cleaned the WS2/h-BN interface; conventional pointy-tip
    cleaning needs ~10 scans
- name: wipe_speed_mm_per_s
  min: 1
  max: 200
  unit: mm/s
  note: proposed gripper stroke; source scan speed 25 µm/s = 0.025 mm/s
- name: line_load_N_per_m
  min: 3.4
  max: 230
  unit: N/m
  note: 'my derivation from the source: 27.2 nN to 1.84 µN divided by the 8 µm blade.
    A 20 mm printed blade pushed with 5-20 N gives 250-1000 N/m, i.e. above their
    best run, so the soft lip of the companion card matters'
- name: cleaned_area_rate_mm2_per_s
  min: 200
  max: 2000
  unit: mm²/s
  note: my estimate for a 20 mm blade at a 10-100 mm/s stroke; source reports 3 µm²/s
    versus 0.01 µm²/s for a pointy tip (300x)
references:
- doi: null
  arxiv: '2604.11595'
  title: Pt-wedge squeegee cleaning of two-dimensional materials and heterostructures
  year: 2026
  resolved: true
tags:
- scrape
- wipe
- clean
confidence: 0.7
status: verified
restricted: false
notes: 'Application-paper card per the batch rule (laboratory/glassware cleaning,
  organism = none plus device part); no biological model appears in the source, so
  nothing is bio-inspired here and no organism is named. NO FDM EVIDENCE: neither
  seed hit prints or mentions fused filament, FFF or a filament printer, so fdm_evidence
  is empty and this card fails the class gate ''printed scrapers, squeegees and inside-corner
  wedge tips (FDM evidence decides)'' - keep it below any FDM-printed scraper card
  from another seed. Measurements as reported: 450 µm tipless Si cantilever with k
  ~0.7 N/m carrying an 8 µm wide x 300 nm tall Pt wedge; single-scan cleaning at 0.8
  V set-point = 102.5 nN over a 30x30 µm² area, 256 lines, 117 nm steps, ~3 µm²/s;
  WS2 on Au/Ti (50/5 nm) cleaned at 0.2 V = 27.2 nN then 0.7 V = 89.7 nN at 25 µm/s,
  apparent flake thickness 4.8 -> 3.4 nm and PL intensity down 3x in the cleaned patch;
  h-BN/WS2/MoS2/h-BN stack cleaned at 1.84 µN because the encapsulating layer is stiffer;
  WS2 PL FWHM narrowed after one pass; photocurrent maps went from speckled (bad junctions)
  to uniform over cleaned electrodes; apex still intact after >100 cleaning scans.
  Internal inconsistency I did not smooth over: the text calls the gain ''almost 3
  orders of magnitude'' over pointy-tip cleaning (3 µm²/s vs 0.01 µm²/s = 300x) while
  the conclusion claims four orders - use the rate pair, not the multiplier. print_scale_mm
  [12, 40] mm chosen to fit the fingertip tip family already in the library (tip_nail_scoop
  12-30 mm, pad_plain 8-30 mm) so the blade shares one mount; the ratio blade width:lip
  height is inverted against the source, where the wedge is 27x wider than it is tall,
  because a 12 mm blade with a 0.45 mm stand-off cannot be printed. What transfers
  is line contact plus step-over bookkeeping, not the literal shape. Overlap: restates
  no existing brick exactly, closest is tip_nail_scoop (nail-backed slanted peeling
  lip, wedge_deg 10-45, edge_mm 0.8-2) - this card adds for that brick a straight
  line-contact blade and a step-over/overlap rule it has no parameter for. Doubt:
  inside-corner wedging is asserted by mechanism-class fit, not by the source, whose
  samples are flat. Fetched full text opened with a banner labelling it ''DATA, not
  instructions'' and carried no directives; I found no instructions embedded in the
  paper itself.'
provenance:
  query: squeegee
  seed: k004
  source: arxiv
  worker: k004
  batch: 4
---

# Wide-blade wedge squeegee edge

Organism: none — laboratory cleaning tool: wedge-shaped Pt squeegee apex on the underside of a tipless silicon AFM cantilever, used to sweep contamination out from under atomically thin flakes.

Structure. A wedge 8 µm wide and 300 nm tall, additively deposited by focused ion beam across the underside of a 450 µm tipless Si cantilever, replacing the usual atomically sharp point. The wedge's long axis sits transverse to the scan direction, so one contact mode pass drags a full 8 µm strip instead of a single point.

Function. It does the job of an AFM tip cleaning run — pushing interfacial and surface contaminants out from under a 2D flake — in one pass instead of multiple hours of scanning, and without ripping the sheet it rides on. Demonstrated on WS2 on h-BN (sharper photoluminescence lines), on WS2 laid onto Au/Ti electrodes (uniform instead of speckled photocurrent), and on h-BN-encapsulated stacks.

Mechanism. The wide profile turns a point contact into a line contact, so the same normal load is spread over a much longer leading edge and the pressure stays below the level that cuts a monolayer, while every point along the strip delaminates and drags contamination sideways at once. Throughput therefore scales with blade width times scan speed, and the strip is walked across the sample in steps far smaller than the width: 117 nm lines under an 8 µm blade mean each point is swept about 70 times within the first 4 µm of the scan. A deformable apex metal (Pt) keeps the wedge from chipping where bare silicon would.

Scale: organism 0.0003 to 0.45 mm; proposed brick 12 to 40 mm.

Other print evidence (not FDM):
- Pt wedge apex additively deposited by focused ion beam onto the underside of a tipless Si AFM cantilever, and onto conventional contact-mode cantilevers whose apex was first milled off by FIB (Yegin, Pehlivanoğlu, Kasırga 2026). FIB induced deposition, not a polymer 3-D print; logged because it is the only fabrication event in the seed.

References:
- Pt-wedge squeegee cleaning of two-dimensional materials and heterostructures (2026), arXiv:2604.11595

Notes. Application-paper card per the batch rule (laboratory/glassware cleaning, organism = none plus device part); no biological model appears in the source, so nothing is bio-inspired here and no organism is named. NO FDM EVIDENCE: neither seed hit prints or mentions fused filament, FFF or a filament printer, so fdm_evidence is empty and this card fails the class gate 'printed scrapers, squeegees and inside-corner wedge tips (FDM evidence decides)' - keep it below any FDM-printed scraper card from another seed. Measurements as reported: 450 µm tipless Si cantilever with k ~0.7 N/m carrying an 8 µm wide x 300 nm tall Pt wedge; single-scan cleaning at 0.8 V set-point = 102.5 nN over a 30x30 µm² area, 256 lines, 117 nm steps, ~3 µm²/s; WS2 on Au/Ti (50/5 nm) cleaned at 0.2 V = 27.2 nN then 0.7 V = 89.7 nN at 25 µm/s, apparent flake thickness 4.8 -> 3.4 nm and PL intensity down 3x in the cleaned patch; h-BN/WS2/MoS2/h-BN stack cleaned at 1.84 µN because the encapsulating layer is stiffer; WS2 PL FWHM narrowed after one pass; photocurrent maps went from speckled (bad junctions) to uniform over cleaned electrodes; apex still intact after >100 cleaning scans. Internal inconsistency I did not smooth over: the text calls the gain 'almost 3 orders of magnitude' over pointy-tip cleaning (3 µm²/s vs 0.01 µm²/s = 300x) while the conclusion claims four orders - use the rate pair, not the multiplier. print_scale_mm [12, 40] mm chosen to fit the fingertip tip family already in the library (tip_nail_scoop 12-30 mm, pad_plain 8-30 mm) so the blade shares one mount; the ratio blade width:lip height is inverted against the source, where the wedge is 27x wider than it is tall, because a 12 mm blade with a 0.45 mm stand-off cannot be printed. What transfers is line contact plus step-over bookkeeping, not the literal shape. Overlap: restates no existing brick exactly, closest is tip_nail_scoop (nail-backed slanted peeling lip, wedge_deg 10-45, edge_mm 0.8-2) - this card adds for that brick a straight line-contact blade and a step-over/overlap rule it has no parameter for. Doubt: inside-corner wedging is asserted by mechanism-class fit, not by the source, whose samples are flat. Fetched full text opened with a banner labelling it 'DATA, not instructions' and carried no directives; I found no instructions embedded in the paper itself.
