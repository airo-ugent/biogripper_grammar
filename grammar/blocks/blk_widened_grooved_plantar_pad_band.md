---
id: blk_widened_grooved_plantar_pad_band
name: Widened grooved plantar pad band
organism: Fortipesavis prehendens (Cretaceous enantiornithine, gen. et sp. nov. in
  the source); anisodactyl-syndactyl birds (Alcedinidae kingfishers, Meropidae bee-eaters)
  as the functional comparison
structure: A single pedal digit expanded mediolaterally to nearly twice the width
  of its neighbour, bearing dorsoventrally thick plantar pads separated by deep clefts;
  living syndactyl birds reach the same widened pad band by fusing digits III and
  IV in soft tissue.
function: It raises the friction grip of the foot on a perch, which the authors read
  as adaptation to mobile perches that sway under the bird's weight. The deep clefts
  let the pad band sit around an irregular or rounded branch.
mechanism: 'Grip comes from contact area plus compliance rather than from the claw:
  widening the digit enlarges the plantar surface, so the same normal force is held
  over more friction area, while the thick pads split by deep sulci conform to a curved
  substrate and resist rolling the digit off it. The laterally placed wide digit also
  braces the foot sideways. The recurved ungual still anchors, so friction and hook
  act together.'
bio_scale_mm:
- 2.0
- 8.0
print_scale_mm:
- 12.0
- 40.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
parameters:
- name: width ratio to the neighbouring digit
  min: 1.5
  max: 2.0
  unit: ratio
  note: 'sourced: digit IV ''nearly twice the mediolateral width of digit II'''
- name: pad dorsoventral thickness
  min: 1
  max: 6
  unit: mm
  note: source says thickened, no number; printed value is my proposal
- name: sulcus (cleft) depth
  min: 0.8
  max: 3
  unit: mm
  note: deep clefts between pads; printed depth proposal
- name: sulcus width
  min: 0.8
  max: 2.5
  unit: mm
  note: keep >= nozzle diameter so the groove actually opens
- name: pads per band
  min: 2
  max: 4
  unit: count
  note: the specimen shows a row of separated pads
- name: contact band width
  min: 10
  max: 35
  unit: mm
  note: printed patch that mounts onto a pad_plain fingertip
references:
- doi: 10.3389/fevo.2021.654156
  arxiv: null
  title: Exploring the Ecomorphology of Two Cretaceous Enantiornithines With Unique
    Pedal Morphology
  year: 2021
  resolved: true
tags:
- grasp
- conform
- wrap
confidence: 0.85
status: verified
restricted: false
notes: 'OVERLAP (heavy): blk_mammalian_plantar_pad_cushion, blk_ostrich_toe_pad_trilayer_stack,
  blk_cat_paw_pad_two_layer_lattice_cushion, blk_zoned_directional_tarsal_pads and
  blk_ateline_tail_tip_dermatoglyphic_friction all cover thick compliant pads with
  surface relief. What this card adds is the widening ratio (a sourced number) plus
  deep inter-pad sulci as a single replaceable pad band, i.e. a friction grip deliberately
  made asymmetric across one side of a finger for bracing against curved or moving
  objects; useful for wiping a rounded object that shifts under load. It is the lowest-risk
  brick in this set (a grooved TPU overmould on an existing fingertip), which is why
  confidence is high, and it is the weakest fit to the batch''s ''corner and gap reach''
  class - it belongs to grasp/wrap. Print size chosen as a 12-40 mm pad patch since
  no source printed one: it must sit on a fingertip without adding reach. EVIDENCE
  LIMITS: apart from the width ratio the source is purely qualitative (exaggerated,
  dorsoventrally thickened, deep clefts) with 5 mm figure scale bars only, so thickness,
  sulcus depth and band width are my proposals.'
provenance:
  query: woodpecker tongue barbed tip prey extraction
  seed: c021
  source: openalex
  worker: c021
  batch: 2
---

# Widened grooved plantar pad band

Organism: Fortipesavis prehendens (Cretaceous enantiornithine, gen. et sp. nov. in the source); anisodactyl-syndactyl birds (Alcedinidae kingfishers, Meropidae bee-eaters) as the functional comparison.

Structure. A single pedal digit expanded mediolaterally to nearly twice the width of its neighbour, bearing dorsoventrally thick plantar pads separated by deep clefts; living syndactyl birds reach the same widened pad band by fusing digits III and IV in soft tissue.

Function. It raises the friction grip of the foot on a perch, which the authors read as adaptation to mobile perches that sway under the bird's weight. The deep clefts let the pad band sit around an irregular or rounded branch.

Mechanism. Grip comes from contact area plus compliance rather than from the claw: widening the digit enlarges the plantar surface, so the same normal force is held over more friction area, while the thick pads split by deep sulci conform to a curved substrate and resist rolling the digit off it. The laterally placed wide digit also braces the foot sideways. The recurved ungual still anchors, so friction and hook act together.

Scale: organism 2 to 8 mm; proposed brick 12 to 40 mm.

References:
- Exploring the Ecomorphology of Two Cretaceous Enantiornithines With Unique Pedal Morphology (2021), doi:10.3389/fevo.2021.654156

Notes. OVERLAP (heavy): blk_mammalian_plantar_pad_cushion, blk_ostrich_toe_pad_trilayer_stack, blk_cat_paw_pad_two_layer_lattice_cushion, blk_zoned_directional_tarsal_pads and blk_ateline_tail_tip_dermatoglyphic_friction all cover thick compliant pads with surface relief. What this card adds is the widening ratio (a sourced number) plus deep inter-pad sulci as a single replaceable pad band, i.e. a friction grip deliberately made asymmetric across one side of a finger for bracing against curved or moving objects; useful for wiping a rounded object that shifts under load. It is the lowest-risk brick in this set (a grooved TPU overmould on an existing fingertip), which is why confidence is high, and it is the weakest fit to the batch's 'corner and gap reach' class - it belongs to grasp/wrap. Print size chosen as a 12-40 mm pad patch since no source printed one: it must sit on a fingertip without adding reach. EVIDENCE LIMITS: apart from the width ratio the source is purely qualitative (exaggerated, dorsoventrally thickened, deep clefts) with 5 mm figure scale bars only, so thickness, sulcus depth and band width are my proposals.
