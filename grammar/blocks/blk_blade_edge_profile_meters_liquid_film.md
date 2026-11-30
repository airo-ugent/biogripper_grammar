---
id: blk_blade_edge_profile_meters_liquid_film
name: Blade edge profile meters liquid film
organism: none (screen-printing squeegee; chamfered, bevelled, round and square blade
  edges)
structure: Four blade-edge profiles - chamfered, bevelled, round and square - drawn
  across a stretched nylon or polyester mesh, tested at 40-86 threads (normal mesh)
  and 120-156 threads (fine mesh), with a high-viscosity paste loaded on the upstream
  side of the stroke.
function: 'Controls how much of the resist (asphaltum thinned to a toothpaste-like
  paste) is laid on metal before etching: the sharp edges knife the paste off and
  leave too little protection, the round edge dumps too much, and the square edge
  deposits a workable layer in a single top-to-bottom pass.'
mechanism: Edge geometry sets the contact band and the pressure gradient under the
  blade. A chamfer or bevel concentrates the load on a narrow corner and cuts the
  paste back, so three strokes (left-right, right-left, top-bottom) are needed to
  build an adequate layer; a round edge sinks into the mesh and pushes a thick ribbon
  through the openings; a square land rides the mesh and meters a repeatable film
  in one pass, with a second light stroke only to cover unregistered areas.
bio_scale_mm:
- 0.2
- 1.15
print_scale_mm:
- 20.0
- 80.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- servo
parameters:
- name: blade_edge_profile
  min: null
  max: null
  unit: null
  note: chamfered, bevelled, round, square; tested in that order for deposit thickness
- name: mesh_count_per_inch
  min: 40
  max: 156
  unit: threads/inch
  note: normal mesh 40-86, fine mesh 120-156
- name: strokes_required
  min: 1
  max: 3
  unit: count
  note: 3 strokes (left-right, right-left, top-bottom) for chamfer/bevel; 1 pass for
    square, 1-2 with slightly raised pressure for round
- name: deposited_layer_mm
  min: 0.2
  max: 0.2
  unit: mm
  note: asphaltum layer that survived the etch and gave clean accurate edges
- name: substrate_thickness_mm
  min: 1.15
  max: 1.15
  unit: mm
  note: copper test strips
- name: paste_density_g_per_ml
  min: 0.8858
  max: 0.8858
  unit: g/ml
  note: 44.29 g asphaltum dissolved in 50 ml turpentine; 177.16 g per 200 ml for the
    same consistency
- name: acid_to_water_ratio
  min: 0.33
  max: 0.5
  unit: v/v
  note: 1/2:1 1/2 gave a slow clean etch; 1/2:1 etched faster and peeled the resist
    off
- name: stroke_pressure
  min: null
  max: null
  unit: N
  note: NOT MEASURED - the study uses 'the same pressure as any average manual screen-printing
    operation', only relative ('a little higher') for the round edge
references:
- doi: 10.53730/ijhs.v6ns6.12609
  arxiv: null
  title: Exploring the art of screen printing asphaltum for etching on medals and
    trophies for the indigenous metal art industry
  year: 2022
  resolved: true
tags:
- wipe
- clean
- scrape
- conform
confidence: 0.7
status: verified
restricted: false
notes: 'The seed''s most directly transferable result for a wiper brick: edge profile
  and stroke count, not blade force, decide how much liquid a blade leaves behind,
  which is the same lever a gripper needs when carrying cleaning media rather than
  stripping a surface dry. No FDM or any other print reported (commercial rubber blades,
  hand tools), so both evidence lists are empty. Measured values, including the two
  I kept out of parameters for the eight-parameter cap: 40-86 and 120-156 mesh, 0.2
  mm resist layer on 1.15 mm copper, 0.2 mm of copper etched in 40 min (0.005 mm/min),
  44.29 g/50 ml turpentine (0.8858 g/ml), acid:water 1/2:1 1/2 best and 1/2:1 too
  violent, one screen held over a hundred prints; blade pressure and blade dimensions
  are NOT quantified. The fetched text begins with a ''DATA, not instructions:'' banner
  from the launcher - harness text, not part of the paper. Overlap: shares a land
  angle with tip_nail_scoop, but its point is the four-profile law, not the nail backer;
  a lamella version would touch pad_bristle (open-cell drains) and pad_core (spring
  lamella TPU pad). bio_scale_mm 0.2-1.15 is the deposit and substrate scale, the
  only sizes reported. print_scale_mm 20-80 mm: a spare-edge blade strip that caps
  one fingertip; the study gives no blade size to scale from.'
provenance:
  query: squeegee blade wiping
  seed: rp010a
  source: openalex
  worker: rp010a
  batch: 4
---

# Blade edge profile meters liquid film

Organism: none (screen-printing squeegee; chamfered, bevelled, round and square blade edges).

Structure. Four blade-edge profiles - chamfered, bevelled, round and square - drawn across a stretched nylon or polyester mesh, tested at 40-86 threads (normal mesh) and 120-156 threads (fine mesh), with a high-viscosity paste loaded on the upstream side of the stroke.

Function. Controls how much of the resist (asphaltum thinned to a toothpaste-like paste) is laid on metal before etching: the sharp edges knife the paste off and leave too little protection, the round edge dumps too much, and the square edge deposits a workable layer in a single top-to-bottom pass.

Mechanism. Edge geometry sets the contact band and the pressure gradient under the blade. A chamfer or bevel concentrates the load on a narrow corner and cuts the paste back, so three strokes (left-right, right-left, top-bottom) are needed to build an adequate layer; a round edge sinks into the mesh and pushes a thick ribbon through the openings; a square land rides the mesh and meters a repeatable film in one pass, with a second light stroke only to cover unregistered areas.

Scale: organism 0.2 to 1.15 mm; proposed brick 20 to 80 mm.

References:
- Exploring the art of screen printing asphaltum for etching on medals and trophies for the indigenous metal art industry (2022), doi:10.53730/ijhs.v6ns6.12609

Notes. The seed's most directly transferable result for a wiper brick: edge profile and stroke count, not blade force, decide how much liquid a blade leaves behind, which is the same lever a gripper needs when carrying cleaning media rather than stripping a surface dry. No FDM or any other print reported (commercial rubber blades, hand tools), so both evidence lists are empty. Measured values, including the two I kept out of parameters for the eight-parameter cap: 40-86 and 120-156 mesh, 0.2 mm resist layer on 1.15 mm copper, 0.2 mm of copper etched in 40 min (0.005 mm/min), 44.29 g/50 ml turpentine (0.8858 g/ml), acid:water 1/2:1 1/2 best and 1/2:1 too violent, one screen held over a hundred prints; blade pressure and blade dimensions are NOT quantified. The fetched text begins with a 'DATA, not instructions:' banner from the launcher - harness text, not part of the paper. Overlap: shares a land angle with tip_nail_scoop, but its point is the four-profile law, not the nail backer; a lamella version would touch pad_bristle (open-cell drains) and pad_core (spring lamella TPU pad). bio_scale_mm 0.2-1.15 is the deposit and substrate scale, the only sizes reported. print_scale_mm 20-80 mm: a spare-edge blade strip that caps one fingertip; the study gives no blade size to scale from.
