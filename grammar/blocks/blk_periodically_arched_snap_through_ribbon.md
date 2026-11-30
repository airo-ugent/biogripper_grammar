---
id: blk_periodically_arched_snap_through_ribbon
name: Periodically arched snap-through ribbon
organism: none - single-material periodically undulated (arched) beam/ribbon; proposed
  device part is a printed ribbon skin or finger spine with repeating shallow arches
structure: A strip whose centreline is a repeating shallow arch, so the ribbon is
  a line of identical bistable arch elements joined along its length in one material
  and one piece. The knobs are the arch amplitude, the period of the undulation and
  the strip thickness; no discrete parts or hinges are added.
function: Pushing the ribbon through its snap load switches it between two clearly
  different states, and in the source that switch turns the strip's vibration band
  gaps on, off or much wider or narrower. As a brick it gives a printed strip whose
  dynamic stiffness can be flipped by load rather than by a controller - for example
  a finger skin that transmits tool vibration in one state and isolates it in the
  other, or a spine that is soft until it pops and then carries load.
mechanism: Each arch is bistable, so a vertical load jumps the whole periodic geometry
  from a tall wavy state to a flatter stiffer state at a threshold rather than gradually.
  Wave speed and the effective bending stiffness of the repeating element depend on
  that geometry, so the dispersion curves move and the band gaps open, close or change
  width across the snap. Because the transition is an instability, one threshold load
  gives a large step change in transmission with nothing in between, which is what
  makes it usable as a switch.
bio_scale_mm:
- 40.0
- 100.0
print_scale_mm:
- 40.0
- 100.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: arch_period_mm
  min: 4
  max: 20
  unit: mm
  note: proposed print value; source varies the undulation period but reports no numbers
    in the abstract
- name: arch_amplitude_mm
  min: 1.5
  max: 8
  unit: mm
  note: 'rise of the undulation; sets the snap load and the stiffness contrast (source:
    geometry-controlled)'
- name: arch_count
  min: 3
  max: 15
  unit: count
  note: proposed for a 40-100 mm ribbon; the source's effect is periodic so several
    periods are needed
- name: ribbon_thickness_mm
  min: 0.8
  max: 2.5
  unit: mm
  note: proposed; source studies a single-material beam, thickness not quantified
    in the abstract
- name: vertical_preload_n
  min: null
  max: null
  unit: N
  note: the tuning input in the source (applied vertical load moves and switches the
    band gaps); no value reported
- name: band_gap_width
  min: null
  max: null
  unit: Hz
  note: outcome reported qualitatively as dramatically wider or switched on/off; no
    frequency values in the abstract
references:
- doi: 10.1063/1.4984607
  arxiv: null
  title: Tuning and switching of band gap of the periodically undulated beam by the
    snap through buckling
  year: 2017
  resolved: true
- doi: 10.18400/tekderg.565095
  arxiv: null
  title: Snap-through Buckling of Shallow Spherical Shells under Ring Loads
  year: 2021
  resolved: true
tags:
- stiffen
- lock
- conform
confidence: 0.5
status: verified
restricted: false
notes: 'EVIDENCE LEVEL: 10.1063/1.4984607 is a numerical (finite-element style) study
  of wave propagation in an undulated beam - nothing was printed in that source, so
  both evidence lists are empty and confidence is held at 0.5: the geometry is trivial
  to print in PETG/TPU but the claimed function (band-gap switching) is unverified
  in a printed part. MEASURED VALUES: no snap force (N), snap time (ms), energy barrier,
  load magnitude or frequency appears in the abstract; the only qualitative claim
  is that the band-gap width changes dramatically and can be switched on and off by
  the vertical load. SCALING: bio_scale_mm mirrors print_scale_mm because the source
  gives no dimensions; 40-100 mm is my proposal for a ribbon long enough to hold 3-15
  arch periods. OVERLAP: functionally adjacent to wrist_buckle_ring (buckling-gated
  bimodal stiffness) and to pad_core''s buckling_post / auxetic-rib options, but those
  are one-shot stiffness switches in compression, while this is a distributed ribbon
  whose state changes its dynamic transmission; it is not one of the four forbidden
  snap mechanisms. The shallow-shell reference (Karatas and Yukseler 2021) is cited
  here only as a supporting load-deflection map for a snap element - it shows how
  thickness, rise and edge condition (simply supported versus clamped) and a ring
  line-load change the snap path, which is exactly the boundary-stiffness tuning this
  ribbon needs - and it is deliberately NOT carded: it has no printed build and no
  measured snap force, so carding it would restate the library''s snap-through spherical
  rim gripper and sea-anemone bistable pin dome against the batch rule. No embedded
  instructions were found in any tool output.'
provenance:
  query: snap-through buckling 3D printed beam experiment
  seed: s015
  source: crossref
  worker: s015
  batch: 4
---

# Periodically arched snap-through ribbon

Organism: none - single-material periodically undulated (arched) beam/ribbon; proposed device part is a printed ribbon skin or finger spine with repeating shallow arches.

Structure. A strip whose centreline is a repeating shallow arch, so the ribbon is a line of identical bistable arch elements joined along its length in one material and one piece. The knobs are the arch amplitude, the period of the undulation and the strip thickness; no discrete parts or hinges are added.

Function. Pushing the ribbon through its snap load switches it between two clearly different states, and in the source that switch turns the strip's vibration band gaps on, off or much wider or narrower. As a brick it gives a printed strip whose dynamic stiffness can be flipped by load rather than by a controller - for example a finger skin that transmits tool vibration in one state and isolates it in the other, or a spine that is soft until it pops and then carries load.

Mechanism. Each arch is bistable, so a vertical load jumps the whole periodic geometry from a tall wavy state to a flatter stiffer state at a threshold rather than gradually. Wave speed and the effective bending stiffness of the repeating element depend on that geometry, so the dispersion curves move and the band gaps open, close or change width across the snap. Because the transition is an instability, one threshold load gives a large step change in transmission with nothing in between, which is what makes it usable as a switch.

Scale: organism 40 to 100 mm; proposed brick 40 to 100 mm.

References:
- Tuning and switching of band gap of the periodically undulated beam by the snap through buckling (2017), doi:10.1063/1.4984607
- Snap-through Buckling of Shallow Spherical Shells under Ring Loads (2021), doi:10.18400/tekderg.565095

Notes. EVIDENCE LEVEL: 10.1063/1.4984607 is a numerical (finite-element style) study of wave propagation in an undulated beam - nothing was printed in that source, so both evidence lists are empty and confidence is held at 0.5: the geometry is trivial to print in PETG/TPU but the claimed function (band-gap switching) is unverified in a printed part. MEASURED VALUES: no snap force (N), snap time (ms), energy barrier, load magnitude or frequency appears in the abstract; the only qualitative claim is that the band-gap width changes dramatically and can be switched on and off by the vertical load. SCALING: bio_scale_mm mirrors print_scale_mm because the source gives no dimensions; 40-100 mm is my proposal for a ribbon long enough to hold 3-15 arch periods. OVERLAP: functionally adjacent to wrist_buckle_ring (buckling-gated bimodal stiffness) and to pad_core's buckling_post / auxetic-rib options, but those are one-shot stiffness switches in compression, while this is a distributed ribbon whose state changes its dynamic transmission; it is not one of the four forbidden snap mechanisms. The shallow-shell reference (Karatas and Yukseler 2021) is cited here only as a supporting load-deflection map for a snap element - it shows how thickness, rise and edge condition (simply supported versus clamped) and a ring line-load change the snap path, which is exactly the boundary-stiffness tuning this ribbon needs - and it is deliberately NOT carded: it has no printed build and no measured snap force, so carding it would restate the library's snap-through spherical rim gripper and sea-anemone bistable pin dome against the batch rule. No embedded instructions were found in any tool output.
