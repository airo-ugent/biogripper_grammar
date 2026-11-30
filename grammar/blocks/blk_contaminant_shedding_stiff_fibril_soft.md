---
id: blk_contaminant_shedding_stiff_fibril_soft
name: Contaminant-shedding stiff-fibril soft-backing tread
organism: Gekko gecko (tokay gecko) and, from the review literature, insect and tree-frog
  pads that achieve the same duty with different structures
structure: A brush of comparatively stiff fibrils standing on a very soft, layered
  backing, spaced so far apart relative to their height that a particle landing on
  the surface touches only a small share of the tips rather than being embedded.
function: 'Lets the same pad stick again and again on dirty ground: picked-up contaminant
  cuts adhesion at first, but on gecko setae the particles are gone after an average
  of eight attach-detach cycles and the adhesion comes back. For a gripper that wipes
  corners, sills and grout lines this is the difference between a tread that survives
  a duty cycle and one that is spent after a handful of passes.'
mechanism: Stiff, widely spaced fibrils make it energetically unfavourable for a particle
  to be contacted by many tips at once, while the soft backing keeps the clean tips
  loaded against the substrate; particles are rolled off during the shear-dominated
  stroke rather than pressed in. Fouling resistance is therefore a spacing-and-stiffness-ratio
  problem more than a chemistry problem - the dry-adhesive reviews report the same
  coin from the other side, that particulate fouling is what confines most artificial
  adhesives to very clean adherends, and that a moulded surface full of misalignment,
  contamination and moulding errors underperforms by wide margins.
bio_scale_mm:
- 14.7
- 15.4
print_scale_mm:
- 15.0
- 50.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: fibril modulus
  min: 1600
  max: 1600
  unit: MPa
  note: beta-keratin setae, Wang 2021; explicitly credited with self-cleaning and
    anti-entanglement
- name: backing modulus
  min: 80
  max: 90
  unit: kPa
  note: equivalent modulus of the layered setal stack, Wang 2021
- name: fibril to backing stiffness ratio
  min: 17000
  max: 20000
  unit: dimensionless
  note: derived from the two moduli above; a TPU-on-PETG print will not approach this
    ratio - measure your own filaments rather than trusting this pair
- name: cycles to shed picked-up particles
  min: 8
  max: 8
  unit: attach-detach cycles
  note: Wang 2021, silica-alumina ceramic microspheres as the contaminant
- name: fibril areal density
  min: 14000
  max: 14000
  unit: per mm2
  note: Wang 2021; spacing is the lever that keeps a particle on few tips
- name: work of adhesion, van der Waals contact
  min: 0.05
  max: 0.05
  unit: N/m
  note: typical 2-gamma for vdW-dominated dry adhesion, Eisenhaure and Kim 2017; covalent
    or ionic bonding is about 2 N/m, which is the ceiling you pay to get reusability
- name: printable fibril surrogate diameter
  min: 0.4
  max: 1.5
  unit: mm
  note: 'PROPOSED: no source in this seed prints fibrils; this is the coarse limit
    where a shed-able bristle tread is still plausible, and it overlaps the pad_bristle
    family'
- name: service condition
  min: null
  max: null
  unit: null
  note: Eisenhaure and Kim 2017 state that fouling restricts most current artificial
    dry adhesives to very clean adherends - the gap this tread has to close for a
    cleaning gripper
references:
- doi: 10.1007/s42235-021-00088-7
  arxiv: null
  title: 'Gecko-Like Dry Adhesive Surfaces and Their Applications: A Review'
  year: 2021
  resolved: true
- doi: 10.3390/mi8040125
  arxiv: null
  title: 'A Review of the State of Dry Adhesives: Biomimetic Structures and the Alternative
    Designs They Inspire'
  year: 2017
  resolved: true
- doi: 10.1098/rsif.2018.0551
  arxiv: null
  title: Understanding the influence of silicone elastomer properties on wedge-shaped
    microstructured dry adhesives loaded in shear
  year: 2018
  resolved: true
tags:
- adhere
- clean
- conform
- wipe
- grasp
confidence: 0.4
status: verified
restricted: false
notes: 'OVERLAP: the self-cleaning property is also the subject of blk_self_cleaning_beetle_hairy_pad,
  blk_lotus_leaf_micro_hair_self_cleaning_skin, blk_air_entrapping_underwater_mushroom_array
  and (as a stiffness pair) blk_two_scale_hardness_graded_gecko_adhesion. The addition
  here is a measured durability figure - adhesion recovered after an average of eight
  cycles with ceramic microspheres on gecko setae (Wang 2021 section 2.3.4) - and
  the corollary from the reviews that fouling, not peak adhesion, is what disqualifies
  dry adhesives from dirty work, which is exactly our operating environment. Confidence
  0.4: a millified stiff-bristle-on-soft-pad tread is printable (and overlaps the
  printed-bristle class of this batch), but no source demonstrates that the shedding
  mechanism survives at 0.4-1.5 mm feature size in TPU or PETG, and Simaite 2018 shows
  how much sample imperfection and contamination already cost in moulded wedges. Note
  this card leans on the pad_bristle family for realisation, so it may be better merged
  into that class than promoted as an adhesion brick. FDM evidence absent again: neither
  source prints.'
provenance:
  query: microwedge dry adhesive manufacturing
  seed: g022
  source: openalex
  worker: g022
  batch: 3
---

# Contaminant-shedding stiff-fibril soft-backing tread

Organism: Gekko gecko (tokay gecko) and, from the review literature, insect and tree-frog pads that achieve the same duty with different structures.

Structure. A brush of comparatively stiff fibrils standing on a very soft, layered backing, spaced so far apart relative to their height that a particle landing on the surface touches only a small share of the tips rather than being embedded.

Function. Lets the same pad stick again and again on dirty ground: picked-up contaminant cuts adhesion at first, but on gecko setae the particles are gone after an average of eight attach-detach cycles and the adhesion comes back. For a gripper that wipes corners, sills and grout lines this is the difference between a tread that survives a duty cycle and one that is spent after a handful of passes.

Mechanism. Stiff, widely spaced fibrils make it energetically unfavourable for a particle to be contacted by many tips at once, while the soft backing keeps the clean tips loaded against the substrate; particles are rolled off during the shear-dominated stroke rather than pressed in. Fouling resistance is therefore a spacing-and-stiffness-ratio problem more than a chemistry problem - the dry-adhesive reviews report the same coin from the other side, that particulate fouling is what confines most artificial adhesives to very clean adherends, and that a moulded surface full of misalignment, contamination and moulding errors underperforms by wide margins.

Scale: organism 14.7 to 15.4 mm; proposed brick 15 to 50 mm.

References:
- Gecko-Like Dry Adhesive Surfaces and Their Applications: A Review (2021), doi:10.1007/s42235-021-00088-7
- A Review of the State of Dry Adhesives: Biomimetic Structures and the Alternative Designs They Inspire (2017), doi:10.3390/mi8040125
- Understanding the influence of silicone elastomer properties on wedge-shaped microstructured dry adhesives loaded in shear (2018), doi:10.1098/rsif.2018.0551

Notes. OVERLAP: the self-cleaning property is also the subject of blk_self_cleaning_beetle_hairy_pad, blk_lotus_leaf_micro_hair_self_cleaning_skin, blk_air_entrapping_underwater_mushroom_array and (as a stiffness pair) blk_two_scale_hardness_graded_gecko_adhesion. The addition here is a measured durability figure - adhesion recovered after an average of eight cycles with ceramic microspheres on gecko setae (Wang 2021 section 2.3.4) - and the corollary from the reviews that fouling, not peak adhesion, is what disqualifies dry adhesives from dirty work, which is exactly our operating environment. Confidence 0.4: a millified stiff-bristle-on-soft-pad tread is printable (and overlaps the printed-bristle class of this batch), but no source demonstrates that the shedding mechanism survives at 0.4-1.5 mm feature size in TPU or PETG, and Simaite 2018 shows how much sample imperfection and contamination already cost in moulded wedges. Note this card leans on the pad_bristle family for realisation, so it may be better merged into that class than promoted as an adhesion brick. FDM evidence absent again: neither source prints.
