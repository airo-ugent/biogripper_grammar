---
id: blk_cribellate_silk_combing_rake
name: Cribellate silk combing rake
organism: Cribellate spiders (Hickmania troglodytes, Jamberoo johnnoblei, Amaurobius
  similis, Uloborus plumipes)
structure: 'The calamistrum itself: a pectinate row of stout modified setae on the
  metatarsus of the hindmost leg, raked through the silk wool as it is extracted from
  the cribellum spinning plate. In the published SEMs the comb fills about the field
  of an 0.8 mm scale bar on species of 6-20 mm body length.'
function: 'It cards the silk: it draws the nanofiber wool off the spinning plate and
  backlofts it around one or two axial dragline fibers to build the puffy capture
  thread, in a repeated stereotyped stroke performed with both hind legs. For a gripper
  the transferable job is dressing a fibrous medium - keeping a brush tuft or nonwoven
  pad lofted and drawing it under tension onto a core cord.'
mechanism: Stiff, widely spaced teeth travel through the fiber mass in the fiber's
  own plane, catching, transporting and re-spreading fibers instead of pressing them
  flat, so tooth pitch relative to the media's fiber spacing sets how much the medium
  is lofted. Because the shaft skin is non-stick (see the nanoripple card), each stroke
  releases its load at the end of the stroke instead of accumulating it, which is
  what makes the tool reusable stroke after stroke. Feeding the axial cords through
  the same stroke binds a loose fiber mass onto a core under payout tension, so one
  element both lofts and fixes the medium.
bio_scale_mm:
- 0.8
- 10.0
print_scale_mm:
- 25.0
- 80.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: comb_span
  min: 0.8
  max: 10
  unit: mm
  note: bracketed from the 0.8 mm SEM scale bar and 6-20 mm body sizes, Lifka 2022;
    no direct measurement
- name: tooth_pitch
  min: 2
  max: 6
  unit: mm
  note: our proposal; the source gives no setal spacing. Keep pitch well above the
    media's fiber spacing so teeth pass through instead of pushing the mat aside
- name: tooth_height
  min: 3
  max: 8
  unit: mm
  note: our proposal; tall enough to clear a lofted pad and to survive as a self-supporting
    FDM tooth
- name: rake_angle
  min: 30
  max: 60
  unit: deg
  note: our proposal, not in source; rake of the teeth against the draw-through stroke
- name: axial_cords_per_thread
  min: 1
  max: 2
  unit: count
  note: the capture thread the comb builds has one or two axial fibers, Lifka 2022
- name: fibers_per_thread
  min: 5000
  max: 30000
  unit: count
  note: nanofibers carded into one thread (10-30 nm each), Lifka 2022; the volume
    of medium one stroke must move
- name: payout_speed
  min: 10
  max: 90
  unit: mm/s
  note: 0.01 m/s for forcibly reeled dragline and 0.04-0.09 m/s for a spider's own
    drop line, Boutry 2011; a rate at which combing and metering are biologically
    routine
references:
- doi: 10.3762/bjnano.13.105
  arxiv: null
  title: Laser-processed antiadhesive bionic combs for handling nanofibers inspired
    by nanostructures on the legs of cribellate spiders
  year: 2022
  resolved: true
- doi: 10.1371/journal.pone.0022467
  arxiv: null
  title: Plasticity in Major Ampullate Silk Production in Relation to Spider Phylogeny
    and Ecology
  year: 2011
  resolved: true
tags:
- brush
- clean
- capture
confidence: 0.78
status: verified
restricted: false
notes: 'No printed version exists in either source, hence empty evidence lists. Overlaps
  the existing pad_bristle brick (insect grooming setae and combs, family tip) most
  closely, and sits in the batch''s bristle-and-comb-array class: the difference is
  function - a grooming comb cleans the animal with a stiff backwards stroke, while
  the calamistrum is a carding rake that lofts and binds a fiber medium being paid
  out, which is the media-handling use the brick is for; tooth pitch as the lofting
  variable and the non-stick shaft requirement are the two things this card adds over
  pad_bristle. A related paper in this seed, Lopardo and Ramirez 2007, ''The combing
  of cribellar silk by the prithine Misionella mendensis, with notes on other filistatid
  spiders'' (American Museum novitates 3563), documents a stereotyped type I combing
  stroke and a split cribellar-strand attachment made with both tarsi IV simultaneously
  - useful primary behaviour evidence - but the hit record carries no DOI and no arXiv
  id, so it cannot be entered as a reference and is flagged here for the curator to
  add by hand. The comb is driven by a leg joint in the animal, hence host_jaw as
  the cheapest robotic drive; tendon-driven flap options are our extension, not in
  the sources.'
provenance:
  query: spider silk handling leg combs
  seed: s186
  source: openalex
  worker: s186
  batch: 1
---

# Cribellate silk combing rake

Organism: Cribellate spiders (Hickmania troglodytes, Jamberoo johnnoblei, Amaurobius similis, Uloborus plumipes).

Structure. The calamistrum itself: a pectinate row of stout modified setae on the metatarsus of the hindmost leg, raked through the silk wool as it is extracted from the cribellum spinning plate. In the published SEMs the comb fills about the field of an 0.8 mm scale bar on species of 6-20 mm body length.

Function. It cards the silk: it draws the nanofiber wool off the spinning plate and backlofts it around one or two axial dragline fibers to build the puffy capture thread, in a repeated stereotyped stroke performed with both hind legs. For a gripper the transferable job is dressing a fibrous medium - keeping a brush tuft or nonwoven pad lofted and drawing it under tension onto a core cord.

Mechanism. Stiff, widely spaced teeth travel through the fiber mass in the fiber's own plane, catching, transporting and re-spreading fibers instead of pressing them flat, so tooth pitch relative to the media's fiber spacing sets how much the medium is lofted. Because the shaft skin is non-stick (see the nanoripple card), each stroke releases its load at the end of the stroke instead of accumulating it, which is what makes the tool reusable stroke after stroke. Feeding the axial cords through the same stroke binds a loose fiber mass onto a core under payout tension, so one element both lofts and fixes the medium.

Scale: organism 0.8 to 10 mm; proposed brick 25 to 80 mm.

References:
- Laser-processed antiadhesive bionic combs for handling nanofibers inspired by nanostructures on the legs of cribellate spiders (2022), doi:10.3762/bjnano.13.105
- Plasticity in Major Ampullate Silk Production in Relation to Spider Phylogeny and Ecology (2011), doi:10.1371/journal.pone.0022467

Notes. No printed version exists in either source, hence empty evidence lists. Overlaps the existing pad_bristle brick (insect grooming setae and combs, family tip) most closely, and sits in the batch's bristle-and-comb-array class: the difference is function - a grooming comb cleans the animal with a stiff backwards stroke, while the calamistrum is a carding rake that lofts and binds a fiber medium being paid out, which is the media-handling use the brick is for; tooth pitch as the lofting variable and the non-stick shaft requirement are the two things this card adds over pad_bristle. A related paper in this seed, Lopardo and Ramirez 2007, 'The combing of cribellar silk by the prithine Misionella mendensis, with notes on other filistatid spiders' (American Museum novitates 3563), documents a stereotyped type I combing stroke and a split cribellar-strand attachment made with both tarsi IV simultaneously - useful primary behaviour evidence - but the hit record carries no DOI and no arXiv id, so it cannot be entered as a reference and is flagged here for the curator to add by hand. The comb is driven by a leg joint in the animal, hence host_jaw as the cheapest robotic drive; tendon-driven flap options are our extension, not in the sources.
