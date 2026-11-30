---
id: blk_load_blocked_concave_flexion_line
name: Load-blocked concave flexion line
organism: Forficula auricularia (European earwig) hindwing
structure: A concave, out-of-plane curved flexion line running in the folding-structure
  zone of the hindwing, beside the main folding lines, in a wing split into two regions
  whose veins follow different stiffness trends.
function: 'Passively holds the wing unfolded while the animal is at rest and stops
  the fold collapsing under aerodynamic pressure in flight, with no muscle in the
  wing: the harder the air loads it, the more fold lines it locks.'
mechanism: 'Curved as it stands, the line physically blocks an adjacent folding line
  so that crease cannot rotate; under flight load the line extends, and in the extended
  position it blocks a second critical folding line. The lock is therefore geometry-mediated
  and load-adaptive - paying out the lock costs straightening an arch against its
  own bending stiffness. Printed version: a thin arched wall beside a crease that
  must flatten before that crease can fold, giving a compliant finger that swings
  freely at light contact and locks once it presses.'
bio_scale_mm:
- 4.0
- 15.0
print_scale_mm:
- 30.0
- 80.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: flexion_line_camber
  min: null
  max: null
  unit: mm
  note: concave in the static unfolded state, extends during flight (Deiters 2016);
    no dimension published
- name: blocked_fold_lines_at_rest
  min: 1
  max: 1
  unit: count
  note: the static concave line blocks one folding line so the wing stays unfolded
- name: blocked_fold_lines_under_load
  min: 2
  max: 2
  unit: count
  note: the extended line blocks a second critical folding line and prevents collapse
- name: arch_rise_to_span
  min: 0.02
  max: 0.1
  unit: '-'
  note: PROPOSED sweep; not from the source
- name: arch_wall_thickness_to_span
  min: 0.01
  max: 0.05
  unit: '-'
  note: 'PROPOSED: sets the contact load at which the arch straightens and the crease
    releases'
- name: vein_stiffness_trend
  min: null
  max: null
  unit: '-'
  note: two structurally different wing areas differing in vein stiffness trend (Deiters
    2016); no moduli given
references:
- doi: 10.1242/bio.016527
  arxiv: null
  title: Simultaneous optimisation of earwig hindwings for flight and folding
  year: 2016
  resolved: true
- doi: 10.1073/pnas.2005769117
  arxiv: null
  title: 'Earwig fan designing: Biomimetic and evolutionary biology applications'
  year: 2020
  resolved: true
tags:
- stiffen
- lock
- scrape
- wipe
confidence: 0.45
status: verified
restricted: false
notes: 'Weakest-parameterised card of the seed: Deiters 2016 is known to me only from
  its abstract (that hit has no text_file), and it gives no mm, no forces, no print.
  Overlap: same job as jamming_string (stiffness rises with load) and ratchet (motion
  stopped by geometry), but the threshold element here is an arch that must straighten,
  so it is muscle-free, resets on unloading and self-tunes with pressing force - which
  is what makes it worth a template for a scraping finger that stiffens as it digs
  into a concave surface. Saito 2020 independently list in-flight reinforcement among
  the earwig wing''s engineering assets, supporting the direction. bio_scale_mm estimated
  from a 12-20 mm earwig; confidence 0.45 reflects that no printed or model version
  of this specific line exists.'
provenance:
  query: earwig wing folding
  seed: s198
  source: openalex
  worker: s198
  batch: 1
---

# Load-blocked concave flexion line

Organism: Forficula auricularia (European earwig) hindwing.

Structure. A concave, out-of-plane curved flexion line running in the folding-structure zone of the hindwing, beside the main folding lines, in a wing split into two regions whose veins follow different stiffness trends.

Function. Passively holds the wing unfolded while the animal is at rest and stops the fold collapsing under aerodynamic pressure in flight, with no muscle in the wing: the harder the air loads it, the more fold lines it locks.

Mechanism. Curved as it stands, the line physically blocks an adjacent folding line so that crease cannot rotate; under flight load the line extends, and in the extended position it blocks a second critical folding line. The lock is therefore geometry-mediated and load-adaptive - paying out the lock costs straightening an arch against its own bending stiffness. Printed version: a thin arched wall beside a crease that must flatten before that crease can fold, giving a compliant finger that swings freely at light contact and locks once it presses.

Scale: organism 4 to 15 mm; proposed brick 30 to 80 mm.

References:
- Simultaneous optimisation of earwig hindwings for flight and folding (2016), doi:10.1242/bio.016527
- Earwig fan designing: Biomimetic and evolutionary biology applications (2020), doi:10.1073/pnas.2005769117

Notes. Weakest-parameterised card of the seed: Deiters 2016 is known to me only from its abstract (that hit has no text_file), and it gives no mm, no forces, no print. Overlap: same job as jamming_string (stiffness rises with load) and ratchet (motion stopped by geometry), but the threshold element here is an arch that must straighten, so it is muscle-free, resets on unloading and self-tunes with pressing force - which is what makes it worth a template for a scraping finger that stiffens as it digs into a concave surface. Saito 2020 independently list in-flight reinforcement among the earwig wing's engineering assets, supporting the direction. bio_scale_mm estimated from a 12-20 mm earwig; confidence 0.45 reflects that no printed or model version of this specific line exists.
