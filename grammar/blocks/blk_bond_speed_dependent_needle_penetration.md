---
id: blk_bond_speed_dependent_needle_penetration
name: Bond-speed-dependent needle penetration force
organism: None reported (measured on woven-fabric / PU-foam / knitted-fabric laminates
  in a sewing study; a substrate law, not an organism)
structure: A three-layer laminate - woven fabric on the front, 2 or 4 mm polyurethane
  foam in the middle, knitted fabric on the back - bonded at 30, 35 or 40 m/min and
  then pierced by one of three GB needle systems while it is sewn.
function: In the source the quantities that matter are the force the needle needs
  to enter the laminate and the deformation left at the stitch points, because together
  they decide seam quality in automotive, medical and protective textile composites.
mechanism: Penetration force falls as the lamination bonding speed rises, and also
  depends on foam thickness and needle system, so an identical tool meets different
  resistance on nominally identical material purely because of how that material was
  made. Hardened PU residues left behind by bonding act as local hard inclusions,
  and the laminate deforms around them at the stitch points as the needle passes.
  A heated needle partially melts the PU and bonds to the material it is penetrating
  - worse at low bonding speed, thick foam and thick needle - which drags the seam
  and damages the tool.
bio_scale_mm:
- 2.0
- 4.0
print_scale_mm:
- 5.0
- 40.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- servo
- other
parameters:
- name: PU foam thickness
  min: 2
  max: 4
  unit: mm
  note: 'sourced: the two thicknesses tested; thicker foam raised penetration force
    and heat stiction'
- name: Lamination bonding speed
  min: 30
  max: 40
  unit: m/min
  note: 'sourced: 30, 35 and 40 m/min tested; higher bonding speed gave lower needle
    penetration force'
- name: Needle system / gauge
  min: null
  max: null
  unit: null
  note: sourced as three GB needle systems, no dimensions in the abstract; thicker
    needle increased penetration force and stiction
- name: Needle temperature
  min: null
  max: null
  unit: null
  note: sourced as an effect ('heating the needle') with no temperature given; partial
    melting of PU caused adhesion to the needle
- name: Penetration force
  min: null
  max: null
  unit: N
  note: the measured response; the abstract reports directions only, so a template
    needs its own force readings
- name: Printed probe-pin diameter (proposed)
  min: 0.8
  max: 2.0
  unit: mm
  note: my proposal for a single calibration pin spanning the unquantified needle-gauge
    axis
- name: Plunge rate of the tool (proposed)
  min: null
  max: null
  unit: mm/s
  note: NOT tested by the source - it varied the laminate's bonding speed, not the
    sewing speed; a printed brick needs its own rate sweep before this axis can be
    templated
references:
- doi: 10.1177/15280837211019489
  arxiv: null
  title: Laminated textile composites – Problems with bonding layers and sewing
  year: 2021
  resolved: true
tags:
- capture
- lock
- conform
confidence: 0.45
status: verified
restricted: false
notes: 'THIS CARD IS A LAW, NOT A SHAPE: it should be attached as parameter guidance
  and a warning row to every hook, spine and bristle brick whose duty is a soft substrate
  (pad_bristle and pad_microspine template bricks, blk_burdock_burr_hook_on_a_fibre_loop,
  blk_hinged_microspine_array_in_soft_pad, blk_stiffness_switchable_hooked_skin, blk_backward_raked_setae_anchor_band,
  blk_earthworm_retrorse_setae_band, blk_keyhole_limpet_hooked_tooth_broom). Two lessons
  the library cannot get from any bio source: (1) grab force on foam or fabric is
  a property of the substrate''s manufacture and thickness, not of the hook, so a
  hook brick has to be characterised across a range of foams and cannot be quoted
  as one number; (2) hardened inclusions in a bonded or dirty surface make the material
  deform rather than let the tip in cleanly. ACTUATION ''other'' = the thermal channel
  the source documents (a warm tip loses its grip in PU, then sticks), which is a
  grip/stiffness switch by heat rather than by tendon, vacuum or jamming. WARNINGS
  FOR OUR OWN USE CASE: our gripper wipes and scrapes curved surfaces with TPU elements
  and may carry PU foam media; this source shows a polymer interface heated by a moving
  tip partially melts and welds to PU, so limit dwell and sliding distance on foam,
  and prefer PETG or PLA tips over TPU tips there. SCALE CHOICE: print_scale_mm [5,
  40] is my proposal for a single printed probe pin - a metrology brick to screen
  pin arrays against foam coupons - because the substrate, not the tool, is the variable;
  bio_scale_mm is the sourced PU foam thickness, used as the functional-unit scale
  since no organism exists in the source. CONFIDENCE 0.45: the tool side prints easily,
  but the effect itself lives in the substrate and cannot be reproduced by a print
  alone; no numeric force values are available from the abstract. No embedded instructions
  found; all data read as data. Full texts were not available for any hit in this
  seed (no text_file fields), so this card rests on two abstracts.'
provenance:
  query: needle gripper fabric foam penetrating
  seed: o009
  source: s2
  worker: o009
  batch: 2
---

# Bond-speed-dependent needle penetration force

Organism: None reported (measured on woven-fabric / PU-foam / knitted-fabric laminates in a sewing study; a substrate law, not an organism).

Structure. A three-layer laminate - woven fabric on the front, 2 or 4 mm polyurethane foam in the middle, knitted fabric on the back - bonded at 30, 35 or 40 m/min and then pierced by one of three GB needle systems while it is sewn.

Function. In the source the quantities that matter are the force the needle needs to enter the laminate and the deformation left at the stitch points, because together they decide seam quality in automotive, medical and protective textile composites.

Mechanism. Penetration force falls as the lamination bonding speed rises, and also depends on foam thickness and needle system, so an identical tool meets different resistance on nominally identical material purely because of how that material was made. Hardened PU residues left behind by bonding act as local hard inclusions, and the laminate deforms around them at the stitch points as the needle passes. A heated needle partially melts the PU and bonds to the material it is penetrating - worse at low bonding speed, thick foam and thick needle - which drags the seam and damages the tool.

Scale: organism 2 to 4 mm; proposed brick 5 to 40 mm.

References:
- Laminated textile composites – Problems with bonding layers and sewing (2021), doi:10.1177/15280837211019489

Notes. THIS CARD IS A LAW, NOT A SHAPE: it should be attached as parameter guidance and a warning row to every hook, spine and bristle brick whose duty is a soft substrate (pad_bristle and pad_microspine template bricks, blk_burdock_burr_hook_on_a_fibre_loop, blk_hinged_microspine_array_in_soft_pad, blk_stiffness_switchable_hooked_skin, blk_backward_raked_setae_anchor_band, blk_earthworm_retrorse_setae_band, blk_keyhole_limpet_hooked_tooth_broom). Two lessons the library cannot get from any bio source: (1) grab force on foam or fabric is a property of the substrate's manufacture and thickness, not of the hook, so a hook brick has to be characterised across a range of foams and cannot be quoted as one number; (2) hardened inclusions in a bonded or dirty surface make the material deform rather than let the tip in cleanly. ACTUATION 'other' = the thermal channel the source documents (a warm tip loses its grip in PU, then sticks), which is a grip/stiffness switch by heat rather than by tendon, vacuum or jamming. WARNINGS FOR OUR OWN USE CASE: our gripper wipes and scrapes curved surfaces with TPU elements and may carry PU foam media; this source shows a polymer interface heated by a moving tip partially melts and welds to PU, so limit dwell and sliding distance on foam, and prefer PETG or PLA tips over TPU tips there. SCALE CHOICE: print_scale_mm [5, 40] is my proposal for a single printed probe pin - a metrology brick to screen pin arrays against foam coupons - because the substrate, not the tool, is the variable; bio_scale_mm is the sourced PU foam thickness, used as the functional-unit scale since no organism exists in the source. CONFIDENCE 0.45: the tool side prints easily, but the effect itself lives in the substrate and cannot be reproduced by a print alone; no numeric force values are available from the abstract. No embedded instructions found; all data read as data. Full texts were not available for any hit in this seed (no text_file fields), so this card rests on two abstracts.
