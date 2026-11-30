---
id: blk_wavy_steep_set_hair_loop_substrate
name: Wavy steep-set hair loop substrate
organism: 'Mammalian pelage as the receptive half: Bos taurus (Galloway cattle), Ovis
  aries (sheep), Sus scrofa (wild boar) receptive; Capreolus capreolus (roe deer),
  Equus caballus (horse), Holstein cattle, Oryctolagus cuniculus (rabbit) poor'
structure: A mat of keratin fibres that varies between species in coat depth, individual
  hair length, surface roughness, undulation (wave), and the angle at which each follicle
  implants in the skin. Long, rough, undulated hairs set steeply make a deep mat with
  many unsupported spans; short, smooth, straight hairs lying nearly flat make a shallow
  one.
function: 'It decides which hooked diaspores are carried anywhere, and for how far:
  a receptive coat holds seeds long enough to move them between habitat fragments,
  while a poor one sheds them within minutes. The coat is also where the seed sits
  until grooming removes it or the animal dies.'
mechanism: 'A hook only holds a fibre it can lever beneath and trap, so deep wavy
  steep-set hair gives long bending spans that deflect into the hook span and a dense
  mat presenting many loops, whereas short straight flat-lying hair lets the hook
  slide off the surface. Measured as retention in the field, the same seeds had a
  half-life of about 13 h in long Galloway cattle fur against about 4 h in short Haflinger
  horse fur, with negligible effect from surrounding vegetation structure and from
  wet fur. At fibre level the hair is an alpha-keratin composite that converts to
  beta-keratin once pulled straight past its yield point, so a loaded fibre stretches
  and then stiffens, tightening the loop on the hook instead of slipping off. Couvreur
  also ranks the appendage types that this mat accepts: hooks, bristles, chaff needles
  and hairs aid attachment, while unspecialised appendages such as stalks and wings
  score below seeds with no appendage at all.'
bio_scale_mm:
- 0.1
- 0.3
print_scale_mm:
- 40.0
- 70.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- servo
parameters:
- name: coat depth
  min: null
  max: null
  unit: null
  note: ranked deep versus shallow by Couvreur 2005; no mm depth in the portion I
    could read
- name: hair length
  min: null
  max: null
  unit: null
  note: long versus short is the operative variable; qualitative in the source
- name: hair implant angle
  min: null
  max: null
  unit: deg
  note: large (near-vertical) implantation most receptive, small (horizontal) least;
    degrees not reported
- name: hair surface and wave
  min: null
  max: null
  unit: null
  note: rough and undulated versus smooth and straight; the pairing that separates
    good from poor coats
- name: seed retention half-life
  min: 4
  max: 13
  unit: h
  note: short horse fur versus long Galloway cattle fur, field measurement on marked
    seeds
- name: printed pile filament diameter
  min: 0.4
  max: 1.2
  unit: mm
  note: my proposal for a printed or printed-anchored loop pile that presents unsupported
    spans to a 2-3 mm gripper hook; no source value
- name: hook inner radius to fibre radius ratio
  min: null
  max: null
  unit: null
  note: raised by Saunders as a design indicator worth testing, with the finding that
    A. minus shows no critical ratio; unresolved
references:
- doi: 10.1186/s40638-015-0028-5
  arxiv: null
  title: A biomimetic study of natural attachment mechanisms - Arctium minus part
    1
  year: 2015
  resolved: true
tags:
- capture
- adhere
- clean
- conform
- wrap
- grasp
confidence: 0.5
status: verified
restricted: false
notes: 'Intentional complement, not a duplicate: the library has many hook-side bricks
  (blk_burdock_burr_hook_array, blk_burdock_burr_hook_on_a_fibre_loop, blk_stiffness_switchable_hooked_skin,
  blk_bean_leaf_hooked_trichome_capture_field) and no receptive-substrate brick, yet
  every hook brick in a cleaning gripper must engage a textile or foam pile, and a
  printed loop pile is also a brick in its own right for dragging a scrubber pad.
  Source caveat to record for the orchestrator: the fur-geometry and retention evidence
  comes from Couvreur M. 2005, Epizoochorous seed dispersal by large herbivores, PhD
  thesis, Ghent University (ISBN 90-5989-052-3, open URL biblio.ugent.be/publication/1221617),
  which I read in full-text excerpt form but which has no DOI or arXiv id in the hit
  record, so it cannot satisfy the schema''s identifier requirement and is named in
  these parameter notes instead of in references. The keratin alpha-to-beta stretch-stiffening
  and the fibre-diameter non-specificity do come from the cited Saunders paper. bio_scale_mm
  is the hair-fibre and hook-engagement scale, the only size the citable source reports
  (burdock hook span 0.25 mm, shaft 0.2 mm); coat depth and hair length are unquantified
  in my excerpts. Confidence is the lowest of this batch because a printed loop pile
  is hard to make with FDM alone (fine soft loops want a tufting or knit backing),
  so a template may have to combine a printed anchor plate with a commercial loop
  cloth.'
provenance:
  query: burr hook attachment animal fur dispersal mechanics
  seed: o003
  source: openalex
  worker: o003
  batch: 2
---

# Wavy steep-set hair loop substrate

Organism: Mammalian pelage as the receptive half: Bos taurus (Galloway cattle), Ovis aries (sheep), Sus scrofa (wild boar) receptive; Capreolus capreolus (roe deer), Equus caballus (horse), Holstein cattle, Oryctolagus cuniculus (rabbit) poor.

Structure. A mat of keratin fibres that varies between species in coat depth, individual hair length, surface roughness, undulation (wave), and the angle at which each follicle implants in the skin. Long, rough, undulated hairs set steeply make a deep mat with many unsupported spans; short, smooth, straight hairs lying nearly flat make a shallow one.

Function. It decides which hooked diaspores are carried anywhere, and for how far: a receptive coat holds seeds long enough to move them between habitat fragments, while a poor one sheds them within minutes. The coat is also where the seed sits until grooming removes it or the animal dies.

Mechanism. A hook only holds a fibre it can lever beneath and trap, so deep wavy steep-set hair gives long bending spans that deflect into the hook span and a dense mat presenting many loops, whereas short straight flat-lying hair lets the hook slide off the surface. Measured as retention in the field, the same seeds had a half-life of about 13 h in long Galloway cattle fur against about 4 h in short Haflinger horse fur, with negligible effect from surrounding vegetation structure and from wet fur. At fibre level the hair is an alpha-keratin composite that converts to beta-keratin once pulled straight past its yield point, so a loaded fibre stretches and then stiffens, tightening the loop on the hook instead of slipping off. Couvreur also ranks the appendage types that this mat accepts: hooks, bristles, chaff needles and hairs aid attachment, while unspecialised appendages such as stalks and wings score below seeds with no appendage at all.

Scale: organism 0.1 to 0.3 mm; proposed brick 40 to 70 mm.

References:
- A biomimetic study of natural attachment mechanisms - Arctium minus part 1 (2015), doi:10.1186/s40638-015-0028-5

Notes. Intentional complement, not a duplicate: the library has many hook-side bricks (blk_burdock_burr_hook_array, blk_burdock_burr_hook_on_a_fibre_loop, blk_stiffness_switchable_hooked_skin, blk_bean_leaf_hooked_trichome_capture_field) and no receptive-substrate brick, yet every hook brick in a cleaning gripper must engage a textile or foam pile, and a printed loop pile is also a brick in its own right for dragging a scrubber pad. Source caveat to record for the orchestrator: the fur-geometry and retention evidence comes from Couvreur M. 2005, Epizoochorous seed dispersal by large herbivores, PhD thesis, Ghent University (ISBN 90-5989-052-3, open URL biblio.ugent.be/publication/1221617), which I read in full-text excerpt form but which has no DOI or arXiv id in the hit record, so it cannot satisfy the schema's identifier requirement and is named in these parameter notes instead of in references. The keratin alpha-to-beta stretch-stiffening and the fibre-diameter non-specificity do come from the cited Saunders paper. bio_scale_mm is the hair-fibre and hook-engagement scale, the only size the citable source reports (burdock hook span 0.25 mm, shaft 0.2 mm); coat depth and hair length are unquantified in my excerpts. Confidence is the lowest of this batch because a printed loop pile is hard to make with FDM alone (fine soft loops want a tufting or knit backing), so a template may have to combine a printed anchor plate with a commercial loop cloth.
