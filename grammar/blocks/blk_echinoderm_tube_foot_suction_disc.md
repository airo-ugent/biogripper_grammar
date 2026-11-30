---
id: blk_echinoderm_tube_foot_suction_disc
name: Echinoderm tube-foot suction disc
organism: Asterias rubens (sea star) and Paracentrotus lividus (sea urchin)
structure: 'A podium: a fluid-filled extensible stem capped by a flattened, very soft
  terminal disc, pumped by a thin-walled internal ampulla. The disc epidermis is a
  duo-gland field of adhesive and de-adhesive secretory cells opening through individual
  pores.'
function: It grips wet rock temporarily for locomotion, anchoring and prying, then
  releases voluntarily within seconds. Many feet working together hold the animal
  against wave-generated loads.
mechanism: Ampulla pressure extends the stem and the disc, whose elastic modulus is
  only 6.0 kPa (sea star) and 8.1 kPa (sea urchin), so the pad flows into the substrate
  profile and the geometric contact area grows with roughness. Tenacity per projected
  area rises from 0.18 to 0.21 MPa (sea star) and 0.34 to 0.47 MPa (sea urchin) going
  from smooth to rough PMMA, while tenacity corrected for the 3-D profile barely changes,
  i.e. the soft body does the conforming and the glue only fills nanometre-scale texture.
  Detachment pulls a vacuum in the disc cavity, assisted by a de-adhesive secretion,
  measured as a normal pull-off at 15 mm/min after a 10 s dwell.
bio_scale_mm:
- 0.9
- 15.0
print_scale_mm:
- 12.0
- 45.0
fdm_evidence: []
other_print_evidence:
- 'Artificial tube foot: swelling hydrogel cup serially bonded to a rigid stem, used
  for underwater manipulation of rocks (fabricated; process not stated), Lee et al.
  2025'
- Soft starfish robot with sequentially deployable bistable dome tube feet on flexible
  arms (fabricated; process not stated), Bell et al. 2021
actuation:
- hydraulic
- pneumatic
- tendon
- passive
parameters:
- name: pad face diameter
  min: 0.9
  max: 15
  unit: mm
  note: measured urchin disc 0.895±0.106 mm; upper value is the printed fingertip-pad
    scale, not a biological size
- name: pad effective modulus
  min: 6.0
  max: 8.1
  unit: kPa
  note: sea star and sea urchin tube-foot discs (Santos 2005); match with a thin TPU
    skin or soft infill, not a solid block
- name: stem diameter
  min: 0.31
  max: 1.02
  unit: mm
  note: Paracentrotus vs Marthasterias stems (Santos 2005)
- name: conforming deflection
  min: 50
  max: 100
  unit: µm
  note: disc compression used to measure stiffness; a printed skin should reach the
    same strain under a few newtons of jaw force
- name: contact dwell before pull-off
  min: 10
  max: 10
  unit: s
  note: rest time the disc was held against the surface before the force fell by relaxation
- name: normal pull-off speed
  min: 15
  max: 15
  unit: mm/min
  note: speed used to record maximum adhesive force
- name: tenacity on projected area
  min: 0.18
  max: 0.47
  unit: MPa
  note: smooth-to-rough PMMA, sea star then sea urchin
- name: cavity depth behind the pad
  min: 0.5
  max: 3.0
  unit: mm
  note: no source value; chosen so a printed cup can trap a vacuum as the podium lumen
    does
references:
- doi: 10.1242/jeb.01683
  arxiv: null
  title: Adhesion of echinoderm tube feet to rough surfaces
  year: 2005
  resolved: true
- doi: 10.1126/sciadv.adx3539
  arxiv: null
  title: Starfish-inspired tube feet for temporary and switchable underwater adhesion
    and transportation
  year: 2025
  resolved: true
- doi: 10.1089/soro.2021.0053
  arxiv: null
  title: An Ambidextrous STarfish-Inspired Exploration and Reconnaissance Robot (The
    ASTER-bot)
  year: 2021
  resolved: true
- doi: 10.1242/jcs.s3-100.52.539
  arxiv: null
  title: The Histology and Activities of the Tube-feet of Echinocyamus pusillus
  year: 1959
  resolved: true
tags:
- conform
- adhere
- grasp
confidence: 0.7
status: verified
restricted: false
notes: 'Overlap: pad_plain (plain elastomeric fingertip pad, biology: none) and pad_pocket
  - this card supplies the numbers a template needs: a 6-8 kPa effective skin, a cavity
  that pulls a vacuum on separation, and the finding that a ROUGH substrate is better
  than a smooth one once true contact area is counted, which suits scraped and etched
  bathroom surfaces. Print scale chosen from the measured 0.9 mm urchin disc up to
  a cobot fingertip pad; 45 mm keeps the pad on one finger rather than a palm. No
  source in this seed reports an FDM/filament print, so fdm_evidence is empty and
  the two built robotic versions are listed with the process unstated. Fetched texts
  carried no embedded instructions beyond the Elsevier author-copy licence boilerplate
  at the head of the Hennebert PDF.'
provenance:
  query: starfish tube feet attachment
  seed: s061
  source: openalex
  worker: s061
  batch: 1
---

# Echinoderm tube-foot suction disc

Organism: Asterias rubens (sea star) and Paracentrotus lividus (sea urchin).

Structure. A podium: a fluid-filled extensible stem capped by a flattened, very soft terminal disc, pumped by a thin-walled internal ampulla. The disc epidermis is a duo-gland field of adhesive and de-adhesive secretory cells opening through individual pores.

Function. It grips wet rock temporarily for locomotion, anchoring and prying, then releases voluntarily within seconds. Many feet working together hold the animal against wave-generated loads.

Mechanism. Ampulla pressure extends the stem and the disc, whose elastic modulus is only 6.0 kPa (sea star) and 8.1 kPa (sea urchin), so the pad flows into the substrate profile and the geometric contact area grows with roughness. Tenacity per projected area rises from 0.18 to 0.21 MPa (sea star) and 0.34 to 0.47 MPa (sea urchin) going from smooth to rough PMMA, while tenacity corrected for the 3-D profile barely changes, i.e. the soft body does the conforming and the glue only fills nanometre-scale texture. Detachment pulls a vacuum in the disc cavity, assisted by a de-adhesive secretion, measured as a normal pull-off at 15 mm/min after a 10 s dwell.

Scale: organism 0.9 to 15 mm; proposed brick 12 to 45 mm.

Other print evidence (not FDM):
- Artificial tube foot: swelling hydrogel cup serially bonded to a rigid stem, used for underwater manipulation of rocks (fabricated; process not stated), Lee et al. 2025
- Soft starfish robot with sequentially deployable bistable dome tube feet on flexible arms (fabricated; process not stated), Bell et al. 2021

References:
- Adhesion of echinoderm tube feet to rough surfaces (2005), doi:10.1242/jeb.01683
- Starfish-inspired tube feet for temporary and switchable underwater adhesion and transportation (2025), doi:10.1126/sciadv.adx3539
- An Ambidextrous STarfish-Inspired Exploration and Reconnaissance Robot (The ASTER-bot) (2021), doi:10.1089/soro.2021.0053
- The Histology and Activities of the Tube-feet of Echinocyamus pusillus (1959), doi:10.1242/jcs.s3-100.52.539

Notes. Overlap: pad_plain (plain elastomeric fingertip pad, biology: none) and pad_pocket - this card supplies the numbers a template needs: a 6-8 kPa effective skin, a cavity that pulls a vacuum on separation, and the finding that a ROUGH substrate is better than a smooth one once true contact area is counted, which suits scraped and etched bathroom surfaces. Print scale chosen from the measured 0.9 mm urchin disc up to a cobot fingertip pad; 45 mm keeps the pad on one finger rather than a palm. No source in this seed reports an FDM/filament print, so fdm_evidence is empty and the two built robotic versions are listed with the process unstated. Fetched texts carried no embedded instructions beyond the Elsevier author-copy licence boilerplate at the head of the Hennebert PDF.
