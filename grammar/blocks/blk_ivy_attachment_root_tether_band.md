---
id: blk_ivy_attachment_root_tether_band
name: Ivy attachment-root tether band
organism: Hedera helix (English ivy) - adventitious attachment roots and their clusters,
  ventral stem
structure: A band of stout non-woody roots arising de novo within the stem cortex
  and pressing against the wall; each root has relatively stiff outer tissue wrapped
  around a tough, very extensible central cylinder, and its face carries the adhesive
  hairs.
function: Carries the plant's weight and wind loading into the substrate for years
  while the stem itself stays flexible, and grips smooth plaster, rough stone and
  bark alike.
mechanism: At 109.2 MPa the root tissue is soft enough to conform, yet the central
  cylinder takes 38 MPa in tension while stretching 34 per cent, so each root is a
  compliant tether with a tough sacrificial core. Loads normalised by root count for
  whole clusters match individually tested roots, so the plant scales grip by growing
  more tethers rather than stronger ones; these roots differ distinctly from subterranean
  roots and resemble those of Galium aparine in being unusually extensible.
bio_scale_mm:
- 1.0
- 10.0
print_scale_mm:
- 10.0
- 80.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- tendon
parameters:
- name: root tissue Young's modulus
  min: 109.2
  max: 109.2
  unit: MPa
  note: measured on attachment roots; already inside the TPU/TPE range
- name: central cylinder tensile strength
  min: 38.0
  max: 38.0
  unit: MPa
  note: the tough core of the root
- name: central cylinder extensibility
  min: 34.0
  max: 34.0
  unit: '%'
  note: strain to failure of the core
- name: load-sharing ratio per root
  min: 1.0
  max: 1.0
  unit: '-'
  note: cluster maximum load divided by root count matches a single root
- name: printed tether stud diameter
  min: 4
  max: 12
  unit: mm
  note: my proposal for one upscaled root
- name: printed tether core neck diameter
  min: 1.5
  max: 4
  unit: mm
  note: 'my proposal: the internal tough core, e.g. a PETG or continuous-filament
    neck inside a TPU stud'
- name: tethers per pad
  min: 6
  max: 30
  unit: count
  note: my proposal; the biology says grip scales with count, not size
- name: pad band length along the finger
  min: 25
  max: 80
  unit: mm
  note: my proposal, mimicking the ventral root band of a stem
references:
- doi: 10.1093/jxb/err260
  arxiv: null
  title: Structure, attachment properties, and ecological importance of the attachment
    system of English ivy (Hedera helix)
  year: 2011
  resolved: true
- doi: 10.3390/ijpb13040050
  arxiv: null
  title: A Coupled Transport-Adhesion Mechanism Responsible for the Attachment of
    Adventitious Root Hairs of Climbing Plants to the Surrounding Surface
  year: 2022
  resolved: true
- doi: 10.21273/jashs.113.4.630
  arxiv: null
  title: Adventitious Root Initiation in De-bladed Petioles from the Juvenile and
    Mature Phases of English Ivy
  year: 1988
  resolved: true
tags:
- adhere
- conform
- lock
- grasp
confidence: 0.6
status: verified
restricted: false
notes: 'Overlap: the tether idea sits with pad_plain members blk_dermis_to_bone_tethered_piston_columns
  and blk_cat_paw_pad_tendon_tethered_compartments, and with the root-band friction
  bricks (blk_backward_raked_setae_anchor_band); it is distinct because the tether
  is the load-bearing element and grip scales with its count. Highest-confidence card
  of this seed: the three numbers are measured, the modulus is right in the TPU band,
  and a stud band is one monolithic TPU print with an optional printed-in or inserted
  stiff core. Only the abstract of Melzer et al. was available in this seed (no text_file),
  so the mechanical values are quoted from it and the cluster footprint is not reported
  - bio_scale_mm 1-10 mm therefore uses the millimetre root size stated by Liu & Gao,
  not a measured cluster. The Galium aparine comparison (both plants non-self-supporting,
  both unusually extensible) is a hint that soft extensible tethers beat stiff ones
  where the finger itself is compliant. Geneve 1988 is cited for the origin of the
  roots inside the cortical parenchyma (induction 1-6 d, meristem organisation 6-9
  d, elongation 9-18 d), which argues for a co-printed internally anchored stud rather
  than a bristle glued onto a face. No FDM or other print of an ivy attachment root
  exists in these hits.'
provenance:
  query: ivy adventitious root attachment
  seed: b024
  source: s2
  worker: b024
  batch: 3
---

# Ivy attachment-root tether band

Organism: Hedera helix (English ivy) - adventitious attachment roots and their clusters, ventral stem.

Structure. A band of stout non-woody roots arising de novo within the stem cortex and pressing against the wall; each root has relatively stiff outer tissue wrapped around a tough, very extensible central cylinder, and its face carries the adhesive hairs.

Function. Carries the plant's weight and wind loading into the substrate for years while the stem itself stays flexible, and grips smooth plaster, rough stone and bark alike.

Mechanism. At 109.2 MPa the root tissue is soft enough to conform, yet the central cylinder takes 38 MPa in tension while stretching 34 per cent, so each root is a compliant tether with a tough sacrificial core. Loads normalised by root count for whole clusters match individually tested roots, so the plant scales grip by growing more tethers rather than stronger ones; these roots differ distinctly from subterranean roots and resemble those of Galium aparine in being unusually extensible.

Scale: organism 1 to 10 mm; proposed brick 10 to 80 mm.

References:
- Structure, attachment properties, and ecological importance of the attachment system of English ivy (Hedera helix) (2011), doi:10.1093/jxb/err260
- A Coupled Transport-Adhesion Mechanism Responsible for the Attachment of Adventitious Root Hairs of Climbing Plants to the Surrounding Surface (2022), doi:10.3390/ijpb13040050
- Adventitious Root Initiation in De-bladed Petioles from the Juvenile and Mature Phases of English Ivy (1988), doi:10.21273/jashs.113.4.630

Notes. Overlap: the tether idea sits with pad_plain members blk_dermis_to_bone_tethered_piston_columns and blk_cat_paw_pad_tendon_tethered_compartments, and with the root-band friction bricks (blk_backward_raked_setae_anchor_band); it is distinct because the tether is the load-bearing element and grip scales with its count. Highest-confidence card of this seed: the three numbers are measured, the modulus is right in the TPU band, and a stud band is one monolithic TPU print with an optional printed-in or inserted stiff core. Only the abstract of Melzer et al. was available in this seed (no text_file), so the mechanical values are quoted from it and the cluster footprint is not reported - bio_scale_mm 1-10 mm therefore uses the millimetre root size stated by Liu & Gao, not a measured cluster. The Galium aparine comparison (both plants non-self-supporting, both unusually extensible) is a hint that soft extensible tethers beat stiff ones where the finger itself is compliant. Geneve 1988 is cited for the origin of the roots inside the cortical parenchyma (induction 1-6 d, meristem organisation 6-9 d, elongation 9-18 d), which argues for a co-printed internally anchored stud rather than a bristle glued onto a face. No FDM or other print of an ivy attachment root exists in these hits.
