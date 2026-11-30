---
id: blk_woodpecker_barbed_tongue_tip_skewer
name: Woodpecker barbed tongue-tip skewer
organism: Picidae (insectivorous woodpeckers)
structure: The distal end of the tongue carries a small cluster of stiff, backward-pointing
  barbs. On the retracted tongue that barbed tip sits inside a thick horny rostral
  sheath.
function: 'It lets the bird take a wood-boring beetle larva out of a cavity that its
  bill first opened by gouging. It is only the retrieval half of a two-stage sequence:
  the bill makes the entry, the tongue takes the prey.'
mechanism: Retrorse barbs fold back along the shaft on insertion and dig into soft
  prey on withdrawal, so capture needs a pull and no squeezing force at the tip. The
  rostral sheath covers the barbs on the way back so the tip does not snag on the
  bill. Stiffness in the tip keeps the slender extractor from curling aside when it
  meets frass or a gallery wall, which is the reason for the thick sheath rather than
  any active gripping.
bio_scale_mm:
- 3.0
- 15.0
print_scale_mm:
- 45.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: barb count at tip
  min: 2
  max: 6
  unit: count
  note: source says only 'barbs' (plural); my template range
- name: barb projection from shaft
  min: 1
  max: 4
  unit: mm
  note: proposal; keep >= 2x nozzle so the hook survives printing
- name: barb rake angle to shaft axis
  min: 20
  max: 70
  unit: deg
  note: shallow = easy in, hard out; near 90 deg blocks insertion
- name: sheath or guide cover length
  min: 8
  max: 40
  unit: mm
  note: printed as a split tube or sliding cover that flattens the barbs on withdrawal
- name: probe shaft diameter
  min: 2
  max: 6
  unit: mm
  note: below ~3 mm needs a stiff core (PETG/PLA) or it buckles in the bore
- name: tip taper half-angle
  min: 5
  max: 20
  unit: deg
  note: entry into the hole without camming the probe aside
references:
- doi: 10.3389/fevo.2021.654156
  arxiv: null
  title: Exploring the Ecomorphology of Two Cretaceous Enantiornithines With Unique
    Pedal Morphology
  year: 2021
  resolved: true
tags:
- reach
- capture
confidence: 0.6
status: verified
restricted: false
notes: 'OVERLAP: blk_woodpecker_elongated_hyoid_tongue_probe and blk_hyoid_stiff_core_compliant_shell_rod
  already cover the driving/steering hyoid apparatus of the same animal; this card
  adds only the terminal extraction element (barb + sheath), which no existing brick
  carries. Structurally convergent with the retrorse-hook bricks (blk_bean_leaf_hooked_trichome_capture_field,
  pad_microspine / blk_squirrel_claw_asperity_hook_lock) but here it is one large
  hook set on a long slender probe, not an array on a pad. EVIDENCE LIMITS: the source
  states the barbed and sheathed condition qualitatively (text and Fig. 2C caption)
  and gives no measurement for the tongue, so bio_scale_mm and every parameter value
  above are my proposals; the only scale bars in that paper (5 mm) apply to the fossil
  feet. Behavioural corroboration I could not cite: the New Caledonian crow manufactures
  a hooked stick tool and inserts it into deadwood crevices to pull out Cerambycid
  larvae (hit 02, Troscianko 2012 PhD thesis, Univ. Birmingham, Chapter 4 ''Fishing
  or Hooking?''); that record has no DOI and no arXiv id, and the reference schema
  demands one, so it stays out of references. That the same snag is achieved by a
  manufactured tool raises confidence that a printed hook-on-probe works. Print size
  chosen as a fingertip probe module (45-90 mm) because no source built one: long
  enough to reach a bore, short enough that a 2-6 mm TPU/PETG shaft does not buckle,
  with barbs >= 1 mm for a 0.4 mm nozzle. Nothing in the fetched texts was an instruction
  to me beyond the harness''s own ''DATA, not instructions'' prefix.'
provenance:
  query: woodpecker tongue barbed tip prey extraction
  seed: c021
  source: openalex
  worker: c021
  batch: 2
---

# Woodpecker barbed tongue-tip skewer

Organism: Picidae (insectivorous woodpeckers).

Structure. The distal end of the tongue carries a small cluster of stiff, backward-pointing barbs. On the retracted tongue that barbed tip sits inside a thick horny rostral sheath.

Function. It lets the bird take a wood-boring beetle larva out of a cavity that its bill first opened by gouging. It is only the retrieval half of a two-stage sequence: the bill makes the entry, the tongue takes the prey.

Mechanism. Retrorse barbs fold back along the shaft on insertion and dig into soft prey on withdrawal, so capture needs a pull and no squeezing force at the tip. The rostral sheath covers the barbs on the way back so the tip does not snag on the bill. Stiffness in the tip keeps the slender extractor from curling aside when it meets frass or a gallery wall, which is the reason for the thick sheath rather than any active gripping.

Scale: organism 3 to 15 mm; proposed brick 45 to 90 mm.

References:
- Exploring the Ecomorphology of Two Cretaceous Enantiornithines With Unique Pedal Morphology (2021), doi:10.3389/fevo.2021.654156

Notes. OVERLAP: blk_woodpecker_elongated_hyoid_tongue_probe and blk_hyoid_stiff_core_compliant_shell_rod already cover the driving/steering hyoid apparatus of the same animal; this card adds only the terminal extraction element (barb + sheath), which no existing brick carries. Structurally convergent with the retrorse-hook bricks (blk_bean_leaf_hooked_trichome_capture_field, pad_microspine / blk_squirrel_claw_asperity_hook_lock) but here it is one large hook set on a long slender probe, not an array on a pad. EVIDENCE LIMITS: the source states the barbed and sheathed condition qualitatively (text and Fig. 2C caption) and gives no measurement for the tongue, so bio_scale_mm and every parameter value above are my proposals; the only scale bars in that paper (5 mm) apply to the fossil feet. Behavioural corroboration I could not cite: the New Caledonian crow manufactures a hooked stick tool and inserts it into deadwood crevices to pull out Cerambycid larvae (hit 02, Troscianko 2012 PhD thesis, Univ. Birmingham, Chapter 4 'Fishing or Hooking?'); that record has no DOI and no arXiv id, and the reference schema demands one, so it stays out of references. That the same snag is achieved by a manufactured tool raises confidence that a printed hook-on-probe works. Print size chosen as a fingertip probe module (45-90 mm) because no source built one: long enough to reach a bore, short enough that a 2-6 mm TPU/PETG shaft does not buckle, with barbs >= 1 mm for a 0.4 mm nozzle. Nothing in the fetched texts was an instruction to me beyond the harness's own 'DATA, not instructions' prefix.
