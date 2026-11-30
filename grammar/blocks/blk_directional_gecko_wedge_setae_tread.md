---
id: blk_directional_gecko_wedge_setae_tread
name: Directional gecko wedge-setae tread
organism: Gekkonidae (geckos); printed analogue is a single-level angled microstructure
  in RTV silicone/PDMS
structure: 'A gecko toe pad is layered lamellae carrying millions of high-aspect-ratio
  beta-keratin setae, roughly 0.1 mm long and 0.005 mm wide, each splitting into 100-1000
  spatulate nano-tips that lean in one direction. Hassan''s replica copies the leaning-tip
  idea at one length scale only: a mould-free directional microstructure cast from
  a commercial diffraction-grated sheet, with wedge-shaped/angled tips named as the
  next (resin-mould) step.'
function: The animal attaches to smooth vertical and inverted surfaces and releases
  almost instantly while running, the review reporting frictional forces of around
  20 N from the front two feet. The synthetic patch held up to 7.105 kg at a maximum
  shear stress of 19.10 kPa and released at under 1 N of 90-degree peel, recovering
  its performance after contamination and cleaning.
mechanism: Adhesion is the sum of many weak van der Waals contacts made by the distal
  tips, so real contact area matters more than material stickiness. Because the tips
  are inclined, loading them in shear engages them (high adhesion and friction) while
  peeling them backwards bends them up and drops both, which is why the pad has a
  non-adhesive default state and detaches passively; the total pull resistance follows
  F_parallel = mu*F_normal + A*ShearStrength.
bio_scale_mm:
- 0.005
- 0.1
print_scale_mm:
- 28.0
- 102.0
fdm_evidence: []
other_print_evidence:
- Directional micro-array cast in RTV silicone/PDMS onto a commercial diffraction-grated
  sheet, plus printed fixtures with the process left unstated, Hassan 2025
actuation:
- passive
- host_jaw
parameters:
- name: seta_length
  min: 0.1
  max: 0.1
  unit: mm
  note: 'Sikdar 2022 review: ''approximately 100 um in length''; ~200x above the FDM
    feature floor, so a filament print can only be a coarse stand-in'
- name: seta_diameter
  min: 0.005
  max: 0.005
  unit: mm
  note: Sikdar 2022 review; not printable in filament - a printed tip must be 0.2-0.5
    mm or a moulded feature
- name: spatulae_per_seta
  min: 100
  max: 1000
  unit: count
  note: Nanoscale branching that a print cannot copy; it is what multiplies contact
    area, so losing it pushes a printed brick toward friction-dominated grip
- name: pad_contact_area
  min: 8.06
  max: 103.23
  unit: cm^2
  note: Range tested by Hassan 2025 in shear and peel
- name: max_shear_stress
  min: 19.1
  max: 19.1
  unit: kPa
  note: Hassan 2025; supports up to 7.105 kg. Adhesion scales with area, so a gripper
    pad can be sized to the load
- name: peel_force_at_90deg
  min: 0
  max: 1
  unit: N
  note: 'Hassan 2025: peel forces below 1 N, i.e. release costs far less than the
    shear load it carries'
- name: hierarchy_levels
  min: 1
  max: 1
  unit: count
  note: 'Hassan''s own stated limitation: single-level microstructure, no nanoscale
    features, weaker on varied surface structures'
- name: printable_tip_height
  min: 0.4
  max: 2.0
  unit: mm
  note: 'My proposal, not the source''s: 2-10x the 0.2 mm nozzle floor used in this
    batch''s FDM papers, keeping the tip aspect ratio near 2:1 so an angled feature
    survives printing'
references:
- doi: 10.1002/eng2.70352
  arxiv: null
  title: 'Scalable Gecko-Inspired Adhesives via Diffraction-Grated Molds: A Low-Cost,
    Directional PDMS System'
  year: 2025
  resolved: true
- doi: 10.3390/robotics11060143
  arxiv: null
  title: Gecko-Inspired Adhesive Mechanisms and Adhesives for Robots - A Review
  year: 2022
  resolved: true
tags:
- adhere
- conform
- grasp
- reach
confidence: 0.35
status: verified
restricted: false
notes: 'OVERLAP: same principle as blk_gecko_directional_micro_wedge_traction, blk_gecko_setal_fibrillar_array,
  blk_gecko_setal_dry_adhesion_cast_skin and blk_gecko_toe_pad_self_peeling_release;
  what it adds is quantified directional performance (19.10 kPa shear, <1 N 90-degree
  peel, 8.06-103.23 cm^2, 7.105 kg), a clean-engaged/dirty-recoverable durability
  result and a mould-free route. FDM EVIDENCE GAP: this seed does not show the wedge
  array printed in filament - Hassan prints only fixtures (process unstated) and puts
  the wedge mould in future work in resin; Sikdar lists ''fused deposition modeling''
  among adhesive fabrication routes in its abstract but gives no material, geometry
  or result for it, so I put nothing in fdm_evidence rather than infer a process.
  The class needs FDM evidence, so this card is really a parameter donor for the wedge
  brick, not a new printable brick. print_scale_mm 28-102 mm is the square-equivalent
  side of Hassan''s own tested areas (8.06 -> 28.4 mm, 103.23 -> 101.6 mm), which
  I adopt because it is the only printed/robotic size in the seed; 28 mm is a workable
  fingertip pad face. bio_scale_mm caveat: the two sources report the setal scale
  (0.005-0.1 mm) and no whole-pad dimension, so I give the smallest complete adhesive
  unit rather than a lamella or pad. Sikdar''s per-seta shear forces printed as ''6.2
  N'' and ''194 N'' are unit-corrupted in the extracted text (micro-Newtons expected),
  so I deliberately excluded them. No embedded instructions in either fetched text.'
provenance:
  query: 3D printed gecko-inspired wedge adhesive fused deposition
  seed: g008
  source: s2
  worker: g008
  batch: 3
---

# Directional gecko wedge-setae tread

Organism: Gekkonidae (geckos); printed analogue is a single-level angled microstructure in RTV silicone/PDMS.

Structure. A gecko toe pad is layered lamellae carrying millions of high-aspect-ratio beta-keratin setae, roughly 0.1 mm long and 0.005 mm wide, each splitting into 100-1000 spatulate nano-tips that lean in one direction. Hassan's replica copies the leaning-tip idea at one length scale only: a mould-free directional microstructure cast from a commercial diffraction-grated sheet, with wedge-shaped/angled tips named as the next (resin-mould) step.

Function. The animal attaches to smooth vertical and inverted surfaces and releases almost instantly while running, the review reporting frictional forces of around 20 N from the front two feet. The synthetic patch held up to 7.105 kg at a maximum shear stress of 19.10 kPa and released at under 1 N of 90-degree peel, recovering its performance after contamination and cleaning.

Mechanism. Adhesion is the sum of many weak van der Waals contacts made by the distal tips, so real contact area matters more than material stickiness. Because the tips are inclined, loading them in shear engages them (high adhesion and friction) while peeling them backwards bends them up and drops both, which is why the pad has a non-adhesive default state and detaches passively; the total pull resistance follows F_parallel = mu*F_normal + A*ShearStrength.

Scale: organism 0.005 to 0.1 mm; proposed brick 28 to 102 mm.

Other print evidence (not FDM):
- Directional micro-array cast in RTV silicone/PDMS onto a commercial diffraction-grated sheet, plus printed fixtures with the process left unstated, Hassan 2025

References:
- Scalable Gecko-Inspired Adhesives via Diffraction-Grated Molds: A Low-Cost, Directional PDMS System (2025), doi:10.1002/eng2.70352
- Gecko-Inspired Adhesive Mechanisms and Adhesives for Robots - A Review (2022), doi:10.3390/robotics11060143

Notes. OVERLAP: same principle as blk_gecko_directional_micro_wedge_traction, blk_gecko_setal_fibrillar_array, blk_gecko_setal_dry_adhesion_cast_skin and blk_gecko_toe_pad_self_peeling_release; what it adds is quantified directional performance (19.10 kPa shear, <1 N 90-degree peel, 8.06-103.23 cm^2, 7.105 kg), a clean-engaged/dirty-recoverable durability result and a mould-free route. FDM EVIDENCE GAP: this seed does not show the wedge array printed in filament - Hassan prints only fixtures (process unstated) and puts the wedge mould in future work in resin; Sikdar lists 'fused deposition modeling' among adhesive fabrication routes in its abstract but gives no material, geometry or result for it, so I put nothing in fdm_evidence rather than infer a process. The class needs FDM evidence, so this card is really a parameter donor for the wedge brick, not a new printable brick. print_scale_mm 28-102 mm is the square-equivalent side of Hassan's own tested areas (8.06 -> 28.4 mm, 103.23 -> 101.6 mm), which I adopt because it is the only printed/robotic size in the seed; 28 mm is a workable fingertip pad face. bio_scale_mm caveat: the two sources report the setal scale (0.005-0.1 mm) and no whole-pad dimension, so I give the smallest complete adhesive unit rather than a lamella or pad. Sikdar's per-seta shear forces printed as '6.2 N' and '194 N' are unit-corrupted in the extracted text (micro-Newtons expected), so I deliberately excluded them. No embedded instructions in either fetched text.
