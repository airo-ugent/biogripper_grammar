---
id: blk_calamistrum_antiadhesive_nanoripple_skin
name: Calamistrum antiadhesive nanoripple skin
organism: Cribellate spiders (Uloboridae, Filistatidae, Huttonidae, Amaurobiidae),
  especially Uloborus plumipes
structure: 'The outer cuticle of the calamistrum, the comb of modified setae on the
  metatarsus of leg IV, is not smooth: it carries fingerprint-like ripples across
  each shaft, an approximately sinusoidal cross-section with a 200-300 nm period and
  a height of about 200 nm. Four distantly related cribellate species with body lengths
  from 6 to 20 mm all carry ripples of the same size.'
function: It lets the spider pull 10-30 nm silk nanofibers repeatedly over its own
  comb to card them into a puffy wool without the fibers gluing themselves to the
  tool by van der Waals forces. Without it, the spider's only implement for processing
  its capture thread would be fouled by its own product.
mechanism: 'A fiber lying on a corrugated face either bridges the crests (anti-adhesive
  state A) or bends down into the valleys (adhesive state C), whichever minimises
  the sum of bending energy and van der Waals energy; a mixed state exists only in
  a very narrow parameter window. Bending cost scales with fiber radius to the fourth
  power while the van der Waals gain scales only with the square root of radius, so
  thin fibers collapse onto the surface and stiffer ones stand off the crests - which
  is why ripple amplitude and period must be tuned to the media, not to the size of
  the animal. Crossing the ridges obliquely does not break this: the section stays
  a cosine with the same amplitude and a longer characteristic length, so ridge direction
  is a free design variable on a printed face.'
bio_scale_mm:
- 0.8
- 10.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
parameters:
- name: ripple_period
  min: 0.2
  max: 0.3
  unit: mm
  note: source value is 200-300 nm (0.2-0.3 micron) on Uloborus plumipes calamistrum,
    Lifka 2022
- name: ripple_amplitude
  min: 0.2
  max: 0.2
  unit: mm
  note: approx. 200 nm (0.2 micron) as reported, Lifka 2022; amplitude is comparable
    to period, not a shallow wrinkle
- name: amplitude_to_period_ratio
  min: 0.67
  max: 1.0
  unit: '-'
  note: derived from the two reported values; this ratio is the shape to carry over
    when scaling up
- name: printed_ripple_period
  min: 0.3
  max: 1.5
  unit: mm
  note: 'our scale-up, not in source: same ratio applied to the coarser media a gripper
    actually carries; 0.3 mm is two or three nozzle widths, printable directly in
    the toolpath'
- name: media_fiber_diameter
  min: 0.01
  max: 0.8
  unit: mm
  note: spider nanofibers 10-30 nm and technical electrospun nanofibers 10-800 nm
    (i.e. 0.01-0.8 micron), Lifka 2022; the ripple scale must be chosen against this
- name: media_fiber_modulus
  min: 80
  max: 80
  unit: MPa
  note: Young's modulus assumed for spider silk in the energy model; only stiffness
    relative to adhesion energy matters
- name: ridge_crossing_angle
  min: 0
  max: 90
  unit: deg
  note: any angle stays valid per the model, so ribs can follow the print direction
    instead of the media path
references:
- doi: 10.3762/bjnano.13.105
  arxiv: null
  title: Laser-processed antiadhesive bionic combs for handling nanofibers inspired
    by nanostructures on the legs of cribellate spiders
  year: 2022
  resolved: true
tags:
- clean
- wipe
- brush
confidence: 0.5
status: verified
restricted: false
notes: 'Nothing was printed in the sources: the technical analogues are ultrashort-pulse-laser
  LIPSS on aluminium alloy, steel and titanium alloy plus randomly rough controls,
  tested by a peel-off test against electrospun polyamide nonwoven (Lifka 2022), and
  the earlier work they cite showed the same effect on structured polymer foils. All
  of that is surface structuring, not printing, so both evidence lists stay empty.
  bio_scale_mm is bracketed, not measured: the paper gives an 0.8 mm SEM scale bar
  across the calamistra insets and body sizes of 6-20 mm (leg span up to 180 mm for
  Hickmania troglodytes), no comb length. Overlap: shares the calamistrum with the
  combing-rake card but is a different mechanism - a skin texture on the tool rather
  than the tooth array - and it does not duplicate pad_bristle (insect grooming setae
  and combs), which is a bristle tip, not a non-stick face. Doubt: the effect is a
  van der Waals phenomenon confined to 0.01-0.8 micron fibers, so for mm-scale cord
  and bristle media a plain contact-area-reducing ridge or dimple skin probably captures
  most of the benefit; the printed brick is a low-adhesion carrier face for fine nonwoven
  cleaning media, and the useful transferable content is the design rule (tune ripple
  period and amplitude to the media''s bending stiffness, keep the amplitude/period
  ratio near 1) plus the scale-invariance finding - the animal''s size is irrelevant,
  the fiber''s is everything. Confidence is for a scaled ridge skin that keeps coarse
  media riding the crests, not for reproducing 200 nm ripples in FDM, which is impossible.'
provenance:
  query: spider silk handling leg combs
  seed: s186
  source: openalex
  worker: s186
  batch: 1
---

# Calamistrum antiadhesive nanoripple skin

Organism: Cribellate spiders (Uloboridae, Filistatidae, Huttonidae, Amaurobiidae), especially Uloborus plumipes.

Structure. The outer cuticle of the calamistrum, the comb of modified setae on the metatarsus of leg IV, is not smooth: it carries fingerprint-like ripples across each shaft, an approximately sinusoidal cross-section with a 200-300 nm period and a height of about 200 nm. Four distantly related cribellate species with body lengths from 6 to 20 mm all carry ripples of the same size.

Function. It lets the spider pull 10-30 nm silk nanofibers repeatedly over its own comb to card them into a puffy wool without the fibers gluing themselves to the tool by van der Waals forces. Without it, the spider's only implement for processing its capture thread would be fouled by its own product.

Mechanism. A fiber lying on a corrugated face either bridges the crests (anti-adhesive state A) or bends down into the valleys (adhesive state C), whichever minimises the sum of bending energy and van der Waals energy; a mixed state exists only in a very narrow parameter window. Bending cost scales with fiber radius to the fourth power while the van der Waals gain scales only with the square root of radius, so thin fibers collapse onto the surface and stiffer ones stand off the crests - which is why ripple amplitude and period must be tuned to the media, not to the size of the animal. Crossing the ridges obliquely does not break this: the section stays a cosine with the same amplitude and a longer characteristic length, so ridge direction is a free design variable on a printed face.

Scale: organism 0.8 to 10 mm; proposed brick 20 to 60 mm.

References:
- Laser-processed antiadhesive bionic combs for handling nanofibers inspired by nanostructures on the legs of cribellate spiders (2022), doi:10.3762/bjnano.13.105

Notes. Nothing was printed in the sources: the technical analogues are ultrashort-pulse-laser LIPSS on aluminium alloy, steel and titanium alloy plus randomly rough controls, tested by a peel-off test against electrospun polyamide nonwoven (Lifka 2022), and the earlier work they cite showed the same effect on structured polymer foils. All of that is surface structuring, not printing, so both evidence lists stay empty. bio_scale_mm is bracketed, not measured: the paper gives an 0.8 mm SEM scale bar across the calamistra insets and body sizes of 6-20 mm (leg span up to 180 mm for Hickmania troglodytes), no comb length. Overlap: shares the calamistrum with the combing-rake card but is a different mechanism - a skin texture on the tool rather than the tooth array - and it does not duplicate pad_bristle (insect grooming setae and combs), which is a bristle tip, not a non-stick face. Doubt: the effect is a van der Waals phenomenon confined to 0.01-0.8 micron fibers, so for mm-scale cord and bristle media a plain contact-area-reducing ridge or dimple skin probably captures most of the benefit; the printed brick is a low-adhesion carrier face for fine nonwoven cleaning media, and the useful transferable content is the design rule (tune ripple period and amplitude to the media's bending stiffness, keep the amplitude/period ratio near 1) plus the scale-invariance finding - the animal's size is irrelevant, the fiber's is everything. Confidence is for a scaled ridge skin that keeps coarse media riding the crests, not for reproducing 200 nm ripples in FDM, which is impossible.
