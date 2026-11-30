---
id: blk_antagonistic_hyoid_muscles_steering
name: Antagonistic hyoid muscles steering tongue apex
organism: Columba livia (rock dove; the hit's title prints the binomial as Patagioenas
  livia), with comparative Picidae
structure: The tongue endoskeleton is three unpaired axial elements - anterior paraglossale,
  middle basihyale, posterior urohyale - plus one paired hyoid horn of ceratobranchiale
  and epibranchiale, with named extrinsic and intrinsic lingual muscles attaching
  to particular elements.
function: 'The muscle set splits the work: stylohyoideus retracts the tongue, branchiomandibularis
  protracts it, ceratoglossus protrudes the anterior part and hypoglossus anterior
  bends that anterior part, so the bird can push a tongue tip into a cavity and then
  place it precisely.'
mechanism: Steering is produced by an intrinsic muscle pulling on one flank of an
  already flexible skeletal element, so only the distal zone bends while the proximal
  rod stays competent in compression - an antagonistic-cable layout rather than a
  universal joint. Extension force comes from separate muscles on the horn, which
  decouples stroke from tip steering. Woodpecker, honeyeater and hummingbird tongues
  are mobilised by the paired epibranchials, so one long distal element plus two opposed
  cables carries most of both reach and pointing.
bio_scale_mm:
- 2.0
- 30.0
print_scale_mm:
- 60.0
- 150.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- servo
- passive
parameters:
- name: unpaired axial elements
  min: 3
  max: 3
  unit: count
  note: paraglossale, basihyale, urohyale in the rock dove; woodpeckers lose the urohyal
- name: paired hyoid horns
  min: 1
  max: 1
  unit: count
  note: ceratobranchiale plus epibranchiale, the element pair that drives protraction
- name: antagonistic cables
  min: 2
  max: 4
  unit: count
  note: retractor, protractor, protrusor and bending muscle as functional cable roles
- name: bending zone length
  min: 3
  max: 12
  unit: mm
  note: anterior/apex segment only; bio value not reported, scaled from the mm-scale
    hyoid elements
- name: bending cable offset from neutral axis
  min: 0.5
  max: 3
  unit: mm
  note: design proposal; sets tip curvature per mm of cable pull on a 6-12 mm shaft
- name: distal element share of rod length
  min: 37
  max: 61
  unit: '%'
  note: epibranchial fraction in chicken vs woodpecker
references:
- doi: 10.22192/ijarbs.2017.04.10.009
  arxiv: null
  title: Kinetics Of The Hyoid Skeleton Of The Rock Dove (Patagioenas livia)
  year: 2017
  resolved: true
- doi: 10.1016/j.actbio.2016.03.030
  arxiv: null
  title: Structural analysis of the tongue and hyoid apparatus in a woodpecker
  year: 2016
  resolved: true
- doi: 10.1111/joa.13588
  arxiv: null
  title: Novel evolution of a hyper-elongated tongue in a Cretaceous enantiornithine
    from China and the evolution of the hyolingual apparatus and feeding in birds
  year: 2021
  resolved: true
tags:
- reach
- conform
- capture
confidence: 0.5
status: verified
restricted: false
notes: 'This is the actuation card for the reach family: it overlaps route (tendon
  routing) and flexure (bending without a hinge) and could be read as the drive scheme
  for card 1 and for a printed version of card 2''s shaft, so it may be worth promoting
  only as a route/channel annotation on those. Kept separate because the source gives
  a muscle-to-motion mapping that card 1 does not. Weaknesses: the rock-dove paper
  is a low-citation descriptive anatomy study with no measurements and no mechanical
  data, its binomial appears wrong for a rock dove, and a dove is not a probing specialist,
  so the bending claim is used only as a layout, not as a performance model. The fossil
  enantiornithine and the Li et al. comparison are what tie the layout to independent
  evolution of elongate hyobranchials in tongue-protruding birds. Both evidence lists
  empty - no source printed or robotised it. print_scale_mm again chosen as a fingertip
  reach extension for a cobot, 60-150 mm, with the 2-30 mm biological range carried
  over from the woodpecker element scale because the dove paper states no dimensions.'
provenance:
  query: woodpecker tongue hyoid apparatus
  seed: s134
  source: openalex
  worker: s134
  batch: 1
---

# Antagonistic hyoid muscles steering tongue apex

Organism: Columba livia (rock dove; the hit's title prints the binomial as Patagioenas livia), with comparative Picidae.

Structure. The tongue endoskeleton is three unpaired axial elements - anterior paraglossale, middle basihyale, posterior urohyale - plus one paired hyoid horn of ceratobranchiale and epibranchiale, with named extrinsic and intrinsic lingual muscles attaching to particular elements.

Function. The muscle set splits the work: stylohyoideus retracts the tongue, branchiomandibularis protracts it, ceratoglossus protrudes the anterior part and hypoglossus anterior bends that anterior part, so the bird can push a tongue tip into a cavity and then place it precisely.

Mechanism. Steering is produced by an intrinsic muscle pulling on one flank of an already flexible skeletal element, so only the distal zone bends while the proximal rod stays competent in compression - an antagonistic-cable layout rather than a universal joint. Extension force comes from separate muscles on the horn, which decouples stroke from tip steering. Woodpecker, honeyeater and hummingbird tongues are mobilised by the paired epibranchials, so one long distal element plus two opposed cables carries most of both reach and pointing.

Scale: organism 2 to 30 mm; proposed brick 60 to 150 mm.

References:
- Kinetics Of The Hyoid Skeleton Of The Rock Dove (Patagioenas livia) (2017), doi:10.22192/ijarbs.2017.04.10.009
- Structural analysis of the tongue and hyoid apparatus in a woodpecker (2016), doi:10.1016/j.actbio.2016.03.030
- Novel evolution of a hyper-elongated tongue in a Cretaceous enantiornithine from China and the evolution of the hyolingual apparatus and feeding in birds (2021), doi:10.1111/joa.13588

Notes. This is the actuation card for the reach family: it overlaps route (tendon routing) and flexure (bending without a hinge) and could be read as the drive scheme for card 1 and for a printed version of card 2's shaft, so it may be worth promoting only as a route/channel annotation on those. Kept separate because the source gives a muscle-to-motion mapping that card 1 does not. Weaknesses: the rock-dove paper is a low-citation descriptive anatomy study with no measurements and no mechanical data, its binomial appears wrong for a rock dove, and a dove is not a probing specialist, so the bending claim is used only as a layout, not as a performance model. The fossil enantiornithine and the Li et al. comparison are what tie the layout to independent evolution of elongate hyobranchials in tongue-protruding birds. Both evidence lists empty - no source printed or robotised it. print_scale_mm again chosen as a fingertip reach extension for a cobot, 60-150 mm, with the 2-30 mm biological range carried over from the woodpecker element scale because the dove paper states no dimensions.
