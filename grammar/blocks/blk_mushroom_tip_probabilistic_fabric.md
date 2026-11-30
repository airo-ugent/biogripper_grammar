---
id: blk_mushroom_tip_probabilistic_fabric
name: Mushroom-tip probabilistic fabric fastener
organism: Mushroom (Basidiomycota), the cap silhouette borrowed as the tip shape of
  an engineered hookless fastener surface
structure: A surface patterned with soft micrometric features shaped like a mushroom
  - a stalk flaring into an overhanging cap - instead of barbed hooks, with the feature
  density varied from sparse to dense. The preparation route the authors publish is
  a scalable patterning of these features onto a soft substrate.
function: 'For the device, not the fungus: it attaches to fabrics by non-destructive
  mechanical interlocking, unlike hook-and-loop systems that need a matching counter-surface
  and damage textiles such as the cleaning cloths a gripper carries.'
mechanism: 'Attachment is probabilistic: each mushroom cap slips under a fibre loop
  and its overhang resists pull-out, so total holding force rises with feature density
  because more loops are found. Individual feature strength is however higher on a
  sparse surface, because a loaded feature shares its load across fewer neighbours
  - the authors read the trade-off as load sharing in the sense of fibre-bundle models,
  where dense arrays fail progressively and sparse arrays fail at once.'
bio_scale_mm:
- 20.0
- 80.0
print_scale_mm:
- 10.0
- 30.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: feature_density
  min: null
  max: null
  unit: features/mm2
  note: 'the paper''s controlling variable: denser gives higher total attachment force,
    sparser gives higher strength per feature; the abstract gives no numbers'
- name: feature_size_mm
  min: 0.4
  max: 2
  unit: mm
  note: proposed FDM scale-up; the source's features are micrometric, so any fused-filament
    copy is 100x or more coarser
- name: cap_overhang_ratio
  min: null
  max: null
  unit: '-'
  note: cap wider than stalk is the defining mushroom shape; ratio not reported in
    the abstract
- name: counter_surface
  min: null
  max: null
  unit: '-'
  note: fabrics, including textiles that barbed hooks damage
- name: feature_material_durometer
  min: null
  max: null
  unit: shore
  note: source says soft features but names no durometer in the abstract
references:
- doi: 10.1116/6.0000634
  arxiv: null
  title: 'Hooked on mushrooms: Preparation and mechanics of a bioinspired soft probabilistic
    fastener'
  year: 2021
  resolved: true
tags:
- capture
- adhere
- grasp
confidence: 0.3
status: verified
restricted: false
notes: 'Abstract only - this hit has no full text in the batch, so there is no peel
  force, shear force, feature pitch or durometer to record and no statement of the
  manufacturing route in the text I have; both evidence lists are therefore empty
  rather than guessed, and confidence is low because the mechanism depends on micrometric
  soft features that fused filament cannot reach. bio_scale 20-80 mm is the mushroom
  cap scale the tip geometry is copied from at organism size - the source reports
  no dimension, so treat it as an assumption. print_scale 10-30 mm = a hookless fastener
  patch on a fingertip pad. Overlaps pad_microspine (barbed hooks) and pad_bristle
  (soft arrays on a pad), and is the non-destructive alternative to both for grabbing
  limp garments, terry cloth and wiping cloths. The load-sharing rule (dense = stronger
  overall, sparse = stronger per feature) is worth carrying into any hook or spine
  brick in the library as a pitch-design constraint. Value for this library is the
  design principle plus one quantitative claim not yet in the library: attachment
  strength to textiles without damaging them.'
provenance:
  query: bioinspired seed hooks 3D printed
  seed: c004
  source: openalex
  worker: c004
  batch: 4
---

# Mushroom-tip probabilistic fabric fastener

Organism: Mushroom (Basidiomycota), the cap silhouette borrowed as the tip shape of an engineered hookless fastener surface.

Structure. A surface patterned with soft micrometric features shaped like a mushroom - a stalk flaring into an overhanging cap - instead of barbed hooks, with the feature density varied from sparse to dense. The preparation route the authors publish is a scalable patterning of these features onto a soft substrate.

Function. For the device, not the fungus: it attaches to fabrics by non-destructive mechanical interlocking, unlike hook-and-loop systems that need a matching counter-surface and damage textiles such as the cleaning cloths a gripper carries.

Mechanism. Attachment is probabilistic: each mushroom cap slips under a fibre loop and its overhang resists pull-out, so total holding force rises with feature density because more loops are found. Individual feature strength is however higher on a sparse surface, because a loaded feature shares its load across fewer neighbours - the authors read the trade-off as load sharing in the sense of fibre-bundle models, where dense arrays fail progressively and sparse arrays fail at once.

Scale: organism 20 to 80 mm; proposed brick 10 to 30 mm.

References:
- Hooked on mushrooms: Preparation and mechanics of a bioinspired soft probabilistic fastener (2021), doi:10.1116/6.0000634

Notes. Abstract only - this hit has no full text in the batch, so there is no peel force, shear force, feature pitch or durometer to record and no statement of the manufacturing route in the text I have; both evidence lists are therefore empty rather than guessed, and confidence is low because the mechanism depends on micrometric soft features that fused filament cannot reach. bio_scale 20-80 mm is the mushroom cap scale the tip geometry is copied from at organism size - the source reports no dimension, so treat it as an assumption. print_scale 10-30 mm = a hookless fastener patch on a fingertip pad. Overlaps pad_microspine (barbed hooks) and pad_bristle (soft arrays on a pad), and is the non-destructive alternative to both for grabbing limp garments, terry cloth and wiping cloths. The load-sharing rule (dense = stronger overall, sparse = stronger per feature) is worth carrying into any hook or spine brick in the library as a pitch-design constraint. Value for this library is the design principle plus one quantitative claim not yet in the library: attachment strength to textiles without damaging them.
