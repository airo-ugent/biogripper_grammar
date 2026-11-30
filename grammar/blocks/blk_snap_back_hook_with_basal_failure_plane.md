---
id: blk_snap_back_hook_with_basal_failure_plane
name: Snap-back hook with basal failure plane
organism: Phaseolus vulgaris hooked trichomes, with Rosa prickles and Asparagus spines
  as the comparative defensive design
structure: A tapered hair or prickle with a large-cell, low-stress core ringed by
  small thick-walled cells at the high-stress periphery, seated through a distinct
  basal layer (a cork layer at the prickle-stem junction) that separates it from the
  living organ body.
function: 'The hook keeps working after being loaded: bean trichomes have a large
  breaking strain, bending flat under a struggling insect and returning elastically
  to upright without breaking. When a prickle is finally overloaded, it snaps at several
  designed weakness points near its base and the stem it protects stays intact.'
mechanism: Taper plus a thick-walled outer ring put the bending strain where the section
  is strongest and let the whole shaft store elastic energy, so unloading restores
  the upright capture geometry rather than a permanently deformed one. The weak basal
  layer localises fracture at the root of the appendage, so the load path never reaches
  the organ and a stub remains for replacement. The same geometry also fixes where
  a snag breaks, which is what makes the hook damage-tolerant against the material
  it grabs.
bio_scale_mm:
- 1.0
- 15.0
print_scale_mm:
- 15.0
- 45.0
fdm_evidence: []
other_print_evidence:
- Synthetic trichome fields reproducing the geometry and cell-wall-like stiffness
  were made by microfabrication from bean-leaf templates and were less effective than
  real leaves although they also bent and returned, Szyndler 2013
actuation:
- passive
- host_jaw
parameters:
- name: recovery bending strain
  min: null
  max: null
  unit: ratio
  note: reported qualitatively as a large breaking strain with elastic return to upright;
    no number in the texts read
- name: hook height
  min: 1.4
  max: 4
  unit: mm
  note: taken from the engineered engagement hook dimensions (1.4 mm reach under a
    hair, 4 mm vertical) that reliably caught single trichomes
- name: shaft taper ratio, base to tip
  min: null
  max: null
  unit: ratio
  note: prickles, spines and defensive hairs share a tapered section with thick-walled
    cells at the periphery; no numeric ratio given
- name: basal sacrificial layer position
  min: null
  max: null
  unit: mm from surface
  note: failure occurred at weakness points in the appendage, always leaving the stem
    intact; put the neck just above the pad face
- name: load angle to failure
  min: null
  max: null
  unit: deg
  note: the angle of applied load changed where structural failure occurred, depending
    on appendage size and curvature
references:
- doi: 10.1139/cjb-2019-0144
  arxiv: null
  title: Plant trichomes and the biomechanics of defense in various systems, with
    Solanaceae as a model
  year: 2019
  resolved: true
- doi: 10.1098/rsif.2013.0174
  arxiv: null
  title: Entrapment of bed bugs by leaf trichomes inspires microfabrication of biomimetic
    surfaces
  year: 2013
  resolved: true
tags:
- capture
- lock
- grasp
- clean
confidence: 0.68
status: verified
restricted: false
notes: 'Overlap: closest to blk_tapered_rooted_hair_bristle_array, blk_resilin_graded_bristle_socket,
  blk_hinged_microspine_carrier_array and blk_sliding_spine_carrier_on_printed_spring,
  all of which treat the bristle root; this card''s distinct content is the two-part
  design rule that a snagging hook must both spring back and break at a chosen basal
  neck. Brick use: a cheap replaceable hook row on a monolithic TPU pad, so a snag
  on a curtain or foam edge opens the neck and spares the pad, and the arms that survive
  recovery keep grabbing; the printed version is a hook on a thin necked flexure,
  in one print, no assembly. This is the most FDM-friendly card here (0.68) because
  it is a single compliant hook with a designed neck, at a scale where filament resolution
  is not the limit, and TPU''s own elastic return does the work. Szyndler''s warning
  is load-bearing: geometry plus cell-wall-like stiffness still underperformed the
  real hook, so match stiffness as well as shape and expect to iterate. No FDM print
  in any source and no printed robotic version, so print_scale_mm is my own choice,
  anchored on the 4 mm / 1.4 mm hook dimensions rather than on a published print.'
provenance:
  query: plant trichome hooks insect attachment
  seed: o012
  source: openalex
  worker: o012
  batch: 2
---

# Snap-back hook with basal failure plane

Organism: Phaseolus vulgaris hooked trichomes, with Rosa prickles and Asparagus spines as the comparative defensive design.

Structure. A tapered hair or prickle with a large-cell, low-stress core ringed by small thick-walled cells at the high-stress periphery, seated through a distinct basal layer (a cork layer at the prickle-stem junction) that separates it from the living organ body.

Function. The hook keeps working after being loaded: bean trichomes have a large breaking strain, bending flat under a struggling insect and returning elastically to upright without breaking. When a prickle is finally overloaded, it snaps at several designed weakness points near its base and the stem it protects stays intact.

Mechanism. Taper plus a thick-walled outer ring put the bending strain where the section is strongest and let the whole shaft store elastic energy, so unloading restores the upright capture geometry rather than a permanently deformed one. The weak basal layer localises fracture at the root of the appendage, so the load path never reaches the organ and a stub remains for replacement. The same geometry also fixes where a snag breaks, which is what makes the hook damage-tolerant against the material it grabs.

Scale: organism 1 to 15 mm; proposed brick 15 to 45 mm.

Other print evidence (not FDM):
- Synthetic trichome fields reproducing the geometry and cell-wall-like stiffness were made by microfabrication from bean-leaf templates and were less effective than real leaves although they also bent and returned, Szyndler 2013

References:
- Plant trichomes and the biomechanics of defense in various systems, with Solanaceae as a model (2019), doi:10.1139/cjb-2019-0144
- Entrapment of bed bugs by leaf trichomes inspires microfabrication of biomimetic surfaces (2013), doi:10.1098/rsif.2013.0174

Notes. Overlap: closest to blk_tapered_rooted_hair_bristle_array, blk_resilin_graded_bristle_socket, blk_hinged_microspine_carrier_array and blk_sliding_spine_carrier_on_printed_spring, all of which treat the bristle root; this card's distinct content is the two-part design rule that a snagging hook must both spring back and break at a chosen basal neck. Brick use: a cheap replaceable hook row on a monolithic TPU pad, so a snag on a curtain or foam edge opens the neck and spares the pad, and the arms that survive recovery keep grabbing; the printed version is a hook on a thin necked flexure, in one print, no assembly. This is the most FDM-friendly card here (0.68) because it is a single compliant hook with a designed neck, at a scale where filament resolution is not the limit, and TPU's own elastic return does the work. Szyndler's warning is load-bearing: geometry plus cell-wall-like stiffness still underperformed the real hook, so match stiffness as well as shape and expect to iterate. No FDM print in any source and no printed robotic version, so print_scale_mm is my own choice, anchored on the 4 mm / 1.4 mm hook dimensions rather than on a published print.
