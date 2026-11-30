---
id: blk_scorpion_telotarsal_spinule_and_setae
name: Scorpion telotarsal spinule and setae comb
organism: Vaejovidae (vaejovid scorpions), third leg
structure: The ventral telotarsus is a narrow median field of short cuticular spinules
  bordered by fixed rows of longer setae, with the retroinferior and proinferior rows
  ending in terminal setae at the tarsal tip; the basitarsus carries its own setae.
function: 'The source treats these elements as taxonomic characters rather than as
  a mechanical organ: counts and arrangement separate genera, species groups and species,
  and the distal spinules of the ventromedian surface are among the most consistent
  traits. No grooming or attachment role is stated in the abstract I read.'
mechanism: 'Read as geometry only, the structure is a two-part comb: a field of stubby
  denticles that raises the friction of the ventral tarsal surface, and rows of longer,
  more compliant setae standing proud of that field, which would sweep or sense anything
  the leg draws through. What varies between species is the number of elements in
  each row and the relative length of the two sets of parts, which is exactly the
  parameter set a printed template can copy.'
bio_scale_mm:
- 1.0
- 4.0
print_scale_mm:
- 15.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: spinule_pitch_mm
  min: 0.8
  max: 3.0
  unit: mm
  note: print-side proposal; spacing of the median denticle field
- name: spinule_height_mm
  min: 0.5
  max: 2.5
  unit: mm
  note: print-side proposal; short denticles, near the FDM floor
- name: setae_row_count
  min: 2
  max: 8
  unit: count
  note: source names retroinferior, proinferior and their terminal rows and counts
    them, but gives no numbers in the abstract
- name: setae_length_mm
  min: 2.0
  max: 8.0
  unit: mm
  note: print-side proposal; longer setae stand proud of the denticle field
- name: setae_lean_deg
  min: 10.0
  max: 45.0
  unit: deg
  note: print-side proposal; lean is what would make the comb directional
- name: comb_strip_length_mm
  min: 15.0
  max: 45.0
  unit: mm
  note: print-side proposal; a strip that mounts on a finger's inner face
- name: comb_strip_width_mm
  min: 6.0
  max: 18.0
  unit: mm
  note: print-side proposal; median field plus flanking rows
references:
- doi: 10.11646/zootaxa.2001.1.1
  arxiv: null
  title: 'Tarsal spinules and setae of vaejovid scorpions (Scorpiones: Vaejovidae)'
  year: 2009
  resolved: true
tags:
- brush
- capture
- clean
confidence: 0.55
status: verified
restricted: false
notes: 'Second candidate source card for pad_bristle (bricks.json:89), and the better
  geometric template of the two: it names the parts of a tarsal comb (median spinule
  field, flanking setal rows, terminal setae) in the order a builder would lay them
  out. Overlaps pad_scales and blk_snake_scale, which already own direction-dependent
  friction from tilted protrusions on a pad; this card differs in being a two-tier
  comb (short denticles plus proud setae) rather than one scale field, so the natural
  disposition is a merge into pad_bristle rather than a new brick. Main weakness,
  stated plainly: the only reference I could cite is a morphometric study of over
  400 specimens, so the biological function of the comb is not evidenced anywhere
  in what I read, and the mechanism paragraph above is my geometry reading of it,
  not a measured mechanism. Recommend that verify or the curator pair it with a functional
  grooming or particle-removal reference before promotion; this seed returned none
  (its other setal hits are beetle adhesion and crustacean homology), and the brief
  puts antenna cleaners and leg-grooming particle removal in seeds s081, s082 and
  s086. Sizes: the abstract gives no measurement, so bio_scale_mm is my estimate for
  the telotarsus of a 30 to 60 mm scorpion, and print_scale_mm is a proposed fingertip
  or finger insert, not a published print; both fdm_evidence and other_print_evidence
  are empty because no source here printed anything. Printability argument, since
  the library needs one: a two-tier comb at 0.8 to 3 mm pitch prints in TPU 95A pad-down
  with supported bristles, and directionality comes from lean, which needs a drag-test
  coupon in both directions before any claim of anisotropy. No fetched text, so no
  embedded instruction was encountered.'
provenance:
  query: insect grooming tarsal comb setae
  seed: s083
  source: crossref
  worker: s083
  batch: 1
---

# Scorpion telotarsal spinule and setae comb

Organism: Vaejovidae (vaejovid scorpions), third leg.

Structure. The ventral telotarsus is a narrow median field of short cuticular spinules bordered by fixed rows of longer setae, with the retroinferior and proinferior rows ending in terminal setae at the tarsal tip; the basitarsus carries its own setae.

Function. The source treats these elements as taxonomic characters rather than as a mechanical organ: counts and arrangement separate genera, species groups and species, and the distal spinules of the ventromedian surface are among the most consistent traits. No grooming or attachment role is stated in the abstract I read.

Mechanism. Read as geometry only, the structure is a two-part comb: a field of stubby denticles that raises the friction of the ventral tarsal surface, and rows of longer, more compliant setae standing proud of that field, which would sweep or sense anything the leg draws through. What varies between species is the number of elements in each row and the relative length of the two sets of parts, which is exactly the parameter set a printed template can copy.

Scale: organism 1 to 4 mm; proposed brick 15 to 45 mm.

References:
- Tarsal spinules and setae of vaejovid scorpions (Scorpiones: Vaejovidae) (2009), doi:10.11646/zootaxa.2001.1.1

Notes. Second candidate source card for pad_bristle (bricks.json:89), and the better geometric template of the two: it names the parts of a tarsal comb (median spinule field, flanking setal rows, terminal setae) in the order a builder would lay them out. Overlaps pad_scales and blk_snake_scale, which already own direction-dependent friction from tilted protrusions on a pad; this card differs in being a two-tier comb (short denticles plus proud setae) rather than one scale field, so the natural disposition is a merge into pad_bristle rather than a new brick. Main weakness, stated plainly: the only reference I could cite is a morphometric study of over 400 specimens, so the biological function of the comb is not evidenced anywhere in what I read, and the mechanism paragraph above is my geometry reading of it, not a measured mechanism. Recommend that verify or the curator pair it with a functional grooming or particle-removal reference before promotion; this seed returned none (its other setal hits are beetle adhesion and crustacean homology), and the brief puts antenna cleaners and leg-grooming particle removal in seeds s081, s082 and s086. Sizes: the abstract gives no measurement, so bio_scale_mm is my estimate for the telotarsus of a 30 to 60 mm scorpion, and print_scale_mm is a proposed fingertip or finger insert, not a published print; both fdm_evidence and other_print_evidence are empty because no source here printed anything. Printability argument, since the library needs one: a two-tier comb at 0.8 to 3 mm pitch prints in TPU 95A pad-down with supported bristles, and directionality comes from lean, which needs a drag-test coupon in both directions before any claim of anisotropy. No fetched text, so no embedded instruction was encountered.
