---
id: blk_echinoderm_joint_catch_ligament
name: Echinoderm joint catch ligament
organism: Echinoidea, Crinoidea and Ophiuroidea joint ligaments (sea urchin spine,
  featherstar stalk and cirrus, brittlestar arm)
structure: 'A collagenous ligament cuff or bundle spanning a stereom joint: the capsular
  and central ligaments of a sea-urchin spine joint, the symplexal, synostosal, synathrial
  and diarthrial ligaments of a featherstar stalk, cirrus and arm, the intervertebral
  and arm-spine ligaments of a brittlestar. Each is mostly parallel or stacked crossed-fibre
  sheets of collagen bundles with sparse juxtaligamental cell processes and neuropil-like
  nodes running through it.'
function: 'It is where the animal parks a limb: a spine, cirrus or arm is held at
  whatever angle it was last set to and braces against current or a predator without
  further muscle work. Featherstars use the stalk ligaments to hold the whole animal
  erect in flowing water at almost no cost.'
mechanism: The ligament is mutable collagenous tissue, so its tensile properties change
  in under a second to a few minutes under nervous control, flipping the joint from
  compliant to load-bearing at the angle the muscles happened to leave it. Table 1
  of the 2025 review codes these ligaments R (reversible stiffening and destiffening),
  which is what makes the held angle re-settable rather than one-shot. Because the
  effector acts directly on the extracellular fibrils - tensilin still works on detergent-disrupted,
  freeze-thawed dermis and on isolated fibrils - the lock lives in the matrix, not
  in the cells.
bio_scale_mm:
- 1.0
- 10.0
print_scale_mm:
- 12.0
- 35.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- servo
- tendon
parameters:
- name: cuff radial thickness
  min: 1
  max: 4
  unit: mm
  note: proposal; no ligament thickness in mm is reported (micrograph scalebars are
    20-50 um LM, 0.1 mm for the starfish interambulacral ligament)
- name: cuff wrap angle
  min: 30
  max: 180
  unit: deg
  note: proposal for a collar that spans part or all of a knuckle circumference
- name: fibre plies per ligament
  min: 2
  max: 6
  unit: count
  note: 'source: some ligaments are simple parallel-fibre arrays, the amphiurid genital-bar-lateral-arm-plate
    ligament is stacked parallel-fibre sheets of varying orientation, starfish dorsolateral
    dermis and urchin peristomial membrane have three orthogonal-fibre layers'
- name: ply fibre angle
  min: 0
  max: 90
  unit: deg
  note: source describes parallel, crossed-fibre and orthogonal layer sets; it gives
    no angles
- name: stiffness switch time
  min: 1
  max: 300
  unit: s
  note: 'source: ''less than one second to a few minutes'' (review abstract); a printed
    passive lock need not match it but should not be slower'
- name: held joint deflection
  min: null
  max: null
  unit: deg
  note: not reported in the fetched text; measure per joint before fixing a template
    range
- name: number of ligament bundles per joint
  min: 1
  max: 3
  unit: count
  note: proposal based on capsular + central ligaments and distal/proximal arm-plate
    ligaments listed as separate mutable structures in Table 1
references:
- doi: 10.3390/encyclopedia5040185
  arxiv: null
  title: 'Strength in Weakness: The Mutable Collagenous Tissue of Echinoderms'
  year: 2025
  resolved: true
- doi: 10.3390/md21030140
  arxiv: null
  title: Possible Mechanisms of Stiffness Changes Induced by Stiffeners and Softeners
    in Catch Connective Tissue of Echinoderms
  year: 2023
  resolved: true
- doi: 10.3390/biology12101349
  arxiv: null
  title: Morphology and Chemical Messenger Regulation of Echinoderm Muscles
  year: 2023
  resolved: true
tags:
- lock
- stiffen
confidence: 0.5
status: verified
restricted: false
notes: 'The engineering payoff is a knuckle or wrist that holds its pose with the
  DXL de-energised, so the servo stops drawing stall current while a curved surface
  is being wiped. The biological switch is chemical and cannot be printed; a passive
  printed analogue is a preloaded compliant collar whose geometry resists rotation
  once the joint is set - hence 0.5, not higher. Species caution straight from the
  review: mutability is NOT universal, the central spine ligament of Diadema setosum
  is mutable while that of Eucidaris tribuloides is not, and the compass-rotular ligament
  and the urchin central ligament and brittlestar non-autotomy intervertebral muscle
  tendon failed to show mutability at all (Table 2). Overlaps: ''intervertebral''
  (brittle-star boss-and-recess) locks the same joint geometrically and this brick
  adds a compliant, re-settable variant; ''jamming_string'' and ''ratchet'' also hold
  a set state at zero power; the collar family sits with ''dxl_wrist'' and ''wrist''.
  Muscles review cited only for the division of labour (muscle sets the angle, matrix
  holds it). print_scale_mm 12-35 mm chosen as a knuckle/wrist collar for a DXL finger;
  bio_scale 1-10 mm is my estimate of the joint-level unit - no source reports mm
  dimensions for these ligaments.'
provenance:
  query: echinoderm catch connective tissue mechanics
  seed: s017
  source: openalex
  worker: s017
  batch: 1
---

# Echinoderm joint catch ligament

Organism: Echinoidea, Crinoidea and Ophiuroidea joint ligaments (sea urchin spine, featherstar stalk and cirrus, brittlestar arm).

Structure. A collagenous ligament cuff or bundle spanning a stereom joint: the capsular and central ligaments of a sea-urchin spine joint, the symplexal, synostosal, synathrial and diarthrial ligaments of a featherstar stalk, cirrus and arm, the intervertebral and arm-spine ligaments of a brittlestar. Each is mostly parallel or stacked crossed-fibre sheets of collagen bundles with sparse juxtaligamental cell processes and neuropil-like nodes running through it.

Function. It is where the animal parks a limb: a spine, cirrus or arm is held at whatever angle it was last set to and braces against current or a predator without further muscle work. Featherstars use the stalk ligaments to hold the whole animal erect in flowing water at almost no cost.

Mechanism. The ligament is mutable collagenous tissue, so its tensile properties change in under a second to a few minutes under nervous control, flipping the joint from compliant to load-bearing at the angle the muscles happened to leave it. Table 1 of the 2025 review codes these ligaments R (reversible stiffening and destiffening), which is what makes the held angle re-settable rather than one-shot. Because the effector acts directly on the extracellular fibrils - tensilin still works on detergent-disrupted, freeze-thawed dermis and on isolated fibrils - the lock lives in the matrix, not in the cells.

Scale: organism 1 to 10 mm; proposed brick 12 to 35 mm.

References:
- Strength in Weakness: The Mutable Collagenous Tissue of Echinoderms (2025), doi:10.3390/encyclopedia5040185
- Possible Mechanisms of Stiffness Changes Induced by Stiffeners and Softeners in Catch Connective Tissue of Echinoderms (2023), doi:10.3390/md21030140
- Morphology and Chemical Messenger Regulation of Echinoderm Muscles (2023), doi:10.3390/biology12101349

Notes. The engineering payoff is a knuckle or wrist that holds its pose with the DXL de-energised, so the servo stops drawing stall current while a curved surface is being wiped. The biological switch is chemical and cannot be printed; a passive printed analogue is a preloaded compliant collar whose geometry resists rotation once the joint is set - hence 0.5, not higher. Species caution straight from the review: mutability is NOT universal, the central spine ligament of Diadema setosum is mutable while that of Eucidaris tribuloides is not, and the compass-rotular ligament and the urchin central ligament and brittlestar non-autotomy intervertebral muscle tendon failed to show mutability at all (Table 2). Overlaps: 'intervertebral' (brittle-star boss-and-recess) locks the same joint geometrically and this brick adds a compliant, re-settable variant; 'jamming_string' and 'ratchet' also hold a set state at zero power; the collar family sits with 'dxl_wrist' and 'wrist'. Muscles review cited only for the division of labour (muscle sets the angle, matrix holds it). print_scale_mm 12-35 mm chosen as a knuckle/wrist collar for a DXL finger; bio_scale 1-10 mm is my estimate of the joint-level unit - no source reports mm dimensions for these ligaments.
