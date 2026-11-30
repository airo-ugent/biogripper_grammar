---
id: blk_threshold_strain_softening_dermis_links
name: Threshold strain-softening dermis links
organism: Holothuroidea (sea cucumber body-wall dermis; Holothuria leucospilota soft/standard/stiff
  states)
structure: 'The same bridged fibril network, but read as a damage ladder: the weakest
  cross-bridges and the matrix bonds fail first, and the soft state is produced when
  calcium is withdrawn so those links are largely gone.'
function: 'It gives the animal a one-way way to become compliant: once the tissue
  has been stretched past a threshold it stays much softer and highly dissipative,
  absorbing rather than reflecting sudden loads.'
mechanism: In the soft state a strain above about 10% causes a large stiffness decrease,
  and the state is defined by that stress softening; the standard state shows no such
  drop and the stiff state has no toe region at all. Stiffness falls to about 1/20
  of standard and hysteresis rises to 51-68% of the work per cycle, so the tissue
  takes the energy instead of returning it. Strain history can also harden a collagenous
  organ irreversibly, as in Cuvierian tubules, which are easy to extend in the body
  cavity and tough after expulsion, so a strain threshold is a two-way design lever.
bio_scale_mm:
- 0.5
- 5.0
print_scale_mm:
- 40.0
- 85.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- servo
- passive
- host_jaw
parameters:
- name: activation strain of the first training pull
  min: 5.0
  max: 25.0
  unit: '%'
  note: about 10% strain triggers the large stiffness drop in the soft state
- name: sacrificial neck diameter
  min: 0.3
  max: 1.0
  unit: mm
  note: the thinned link sections that fail first
- name: sacrificial links per rod
  min: 1.0
  max: 4.0
  unit: count
  note: mirrors the 0.46 to 4 bridges per fibril, chosen so a fixed number break per
    pull
- name: neck spacing along rod
  min: 3.0
  max: 8.0
  unit: mm
  note: spaced so failed links stay local and the panel keeps shape
- name: rod diameter
  min: 1.5
  max: 4.0
  unit: mm
  note: surviving load-bearing members
- name: panel thickness
  min: 3.0
  max: 8.0
  unit: mm
  note: single mouldable layer
- name: stiffness drop after training
  min: 5.0
  max: 20.0
  unit: x
  note: measured 1/20 softening in one animal, 1/2 in another
- name: hysteresis after training
  min: 50.0
  max: 70.0
  unit: '%'
  note: 51.5-67.5% dissipation in the soft state versus 6.4-15.4% stiff
references:
- doi: 10.1371/journal.pone.0155673
  arxiv: null
  title: Ultrastructural Changes Associated with Reversible Stiffening in Catch Connective
    Tissue of Sea Cucumbers
  year: 2016
  resolved: true
- doi: 10.3390/md21030140
  arxiv: null
  title: Possible Mechanisms of Stiffness Changes Induced by Stiffeners and Softeners
    in Catch Connective Tissue of Echinoderms
  year: 2023
  resolved: true
- doi: 10.1242/jeb.145706
  arxiv: null
  title: Mechanical adaptability of sea cucumber Cuvierian tubules involves a mutable
    collagenous tissue
  year: 2017
  resolved: true
- doi: 10.1371/journal.pone.0044492
  arxiv: null
  title: The Protein Precursors of Peptides That Affect the Mechanics of Connective
    Tissue and/or Muscle in the Echinoderm Apostichopus japonicus
  year: 2012
  resolved: true
tags:
- conform
- wipe
- grasp
- stiffen
confidence: 0.6
status: verified
restricted: false
notes: 'Overlaps blk_sacrificial_printed_finger_link, blk_autotomy_plane_sacrificial_breakage_zones,
  blk_sea_cucumber_dermal_fibril_sliding and, as the opposite lever, blk_cuvierian_tubule_irreversible_stiffening
  (that brick already covers the expulsive-snare card, so no separate Cuvierian card
  here). New here: the switch is a strain threshold rather than a force or pressure
  threshold, so a printed pad can be trained once, by pulling it over a specific curved
  surface, into a permanent soft-and-dissipative state that matches that geometry,
  with a stated target (about 1/20 stiffness, 50-70% hysteresis). Chemical softening
  of the same links (softenin, holokinins, stichopin blocking acetylcholine stiffening)
  is the biological precedent but is not printable, so actuation is limited to the
  mechanical routes. print_scale_mm 40-85 mm is a fingertip pad; the animal''s specimen
  was 0.5 x 1 x 5 mm. No source printed it; both evidence lists empty.'
provenance:
  query: sea cucumber dermis stiffness change mechanics
  seed: j025
  source: openalex
  worker: j025
  batch: 3
---

# Threshold strain-softening dermis links

Organism: Holothuroidea (sea cucumber body-wall dermis; Holothuria leucospilota soft/standard/stiff states).

Structure. The same bridged fibril network, but read as a damage ladder: the weakest cross-bridges and the matrix bonds fail first, and the soft state is produced when calcium is withdrawn so those links are largely gone.

Function. It gives the animal a one-way way to become compliant: once the tissue has been stretched past a threshold it stays much softer and highly dissipative, absorbing rather than reflecting sudden loads.

Mechanism. In the soft state a strain above about 10% causes a large stiffness decrease, and the state is defined by that stress softening; the standard state shows no such drop and the stiff state has no toe region at all. Stiffness falls to about 1/20 of standard and hysteresis rises to 51-68% of the work per cycle, so the tissue takes the energy instead of returning it. Strain history can also harden a collagenous organ irreversibly, as in Cuvierian tubules, which are easy to extend in the body cavity and tough after expulsion, so a strain threshold is a two-way design lever.

Scale: organism 0.5 to 5 mm; proposed brick 40 to 85 mm.

References:
- Ultrastructural Changes Associated with Reversible Stiffening in Catch Connective Tissue of Sea Cucumbers (2016), doi:10.1371/journal.pone.0155673
- Possible Mechanisms of Stiffness Changes Induced by Stiffeners and Softeners in Catch Connective Tissue of Echinoderms (2023), doi:10.3390/md21030140
- Mechanical adaptability of sea cucumber Cuvierian tubules involves a mutable collagenous tissue (2017), doi:10.1242/jeb.145706
- The Protein Precursors of Peptides That Affect the Mechanics of Connective Tissue and/or Muscle in the Echinoderm Apostichopus japonicus (2012), doi:10.1371/journal.pone.0044492

Notes. Overlaps blk_sacrificial_printed_finger_link, blk_autotomy_plane_sacrificial_breakage_zones, blk_sea_cucumber_dermal_fibril_sliding and, as the opposite lever, blk_cuvierian_tubule_irreversible_stiffening (that brick already covers the expulsive-snare card, so no separate Cuvierian card here). New here: the switch is a strain threshold rather than a force or pressure threshold, so a printed pad can be trained once, by pulling it over a specific curved surface, into a permanent soft-and-dissipative state that matches that geometry, with a stated target (about 1/20 stiffness, 50-70% hysteresis). Chemical softening of the same links (softenin, holokinins, stichopin blocking acetylcholine stiffening) is the biological precedent but is not printable, so actuation is limited to the mechanical routes. print_scale_mm 40-85 mm is a fingertip pad; the animal's specimen was 0.5 x 1 x 5 mm. No source printed it; both evidence lists empty.
