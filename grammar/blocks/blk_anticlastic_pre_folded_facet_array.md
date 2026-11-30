---
id: blk_anticlastic_pre_folded_facet_array
name: Anticlastic pre-folded facet array
organism: Aldrovanda vesiculosa (waterwheel plant), trap lobes and mid-rib; abstracted
  as a tessellated curved-fold panel array
structure: A doubly curved surface is subdivided into quadrilateral patches of similar
  anticlastic curvature, and every patch becomes one curved-line-fold facet with its
  own fold radius. Each facet is left slightly pre-folded while the whole array is
  closed.
function: One actuation moves many independent panels, and each panel knows which
  way to fold. It lets the same trap geometry tile surfaces that are curved, concave
  or not symmetric.
mechanism: The built-in anticlastic pre-fold biases each facet so actuation cannot
  flip it the wrong way. The reflection-plane construction gives every fold line a
  radius, so the actuation force needed per patch can be evaluated before building.
  Distorted or asymmetric patch outlines barely change the folding path or the energy,
  which is why the array survives non-symmetric layouts.
bio_scale_mm:
- 4.0
- 12.0
print_scale_mm:
- 20.0
- 70.0
fdm_evidence: []
other_print_evidence: []
actuation:
- pneumatic
- hydraulic
- passive
parameters:
- name: facet_count
  min: 4
  max: 24
  unit: facets
  note: proposed for a gripper pad or wrist shell; source tessellates a whole facade
- name: facet_edge_mm
  min: 20
  max: 60
  unit: mm
  note: proposed, one quadrilateral patch per print resolution
- name: fold_radius_per_facet_mm
  min: 8
  max: 40
  unit: mm
  note: proposed scale-down of the 500/750/1000 mm radii the source simulated
- name: prefold_anticlastic_deg
  min: 3
  max: 25
  unit: deg
  note: proposed pre-fold angle in the fully closed configuration; source requires
    'a certain degree of anticlastic curvature' but gives no number
- name: patch_curvature_match_ratio
  min: 0.6
  max: 1.0
  unit: ratio
  note: 'proposed: how closely facet saddle curvature matches the target concave surface
    being wiped'
- name: out_of_plane_asymmetry
  min: 0
  max: 0.3
  unit: fraction
  note: source found distorted outlines only slightly change folding movement and
    actuation energy
references:
- doi: 10.52842/conf.acadia.2016.270
  arxiv: null
  title: Bio-Inspired Kinetic Curved-Line Folding for Architectural Applications
  year: 2016
  resolved: true
tags:
- conform
- wrap
- wipe
- reach
confidence: 0.4
status: verified
restricted: false
notes: 'The scaling insight of the paper, turned into a skin brick: a pad of curved-crease
  facets whose local saddle curvature is set to the target part, so a cleaning pad
  wraps pipes and concave walls instead of bridging them. Values carried over from
  the source are the 500/750/1000 mm fold radii and the 1.00 kN/m2 closed-state wind
  load; everything else the source reports qualitatively (quadrilateral subdivision
  of synclastic and anticlastic surfaces, radius chosen by adjusting bending curvature
  in step one of the construction). NO FDM or other print evidence. OVERLAP: nearest
  brick is wrist_waterbomb (crease-pattern panel) but that is a constant-force tapered
  post-buckled waterbomb, not a curvature-driven pre-folded facet; fold geometry itself
  is card 1 above. Lowest confidence of the set because the pre-fold must survive
  printing and a multi-facet array is only as good as its least cooperative facet.'
provenance:
  query: Aldrovanda inspired compliant mechanism
  seed: c002
  source: s2
  worker: c002
  batch: 4
---

# Anticlastic pre-folded facet array

Organism: Aldrovanda vesiculosa (waterwheel plant), trap lobes and mid-rib; abstracted as a tessellated curved-fold panel array.

Structure. A doubly curved surface is subdivided into quadrilateral patches of similar anticlastic curvature, and every patch becomes one curved-line-fold facet with its own fold radius. Each facet is left slightly pre-folded while the whole array is closed.

Function. One actuation moves many independent panels, and each panel knows which way to fold. It lets the same trap geometry tile surfaces that are curved, concave or not symmetric.

Mechanism. The built-in anticlastic pre-fold biases each facet so actuation cannot flip it the wrong way. The reflection-plane construction gives every fold line a radius, so the actuation force needed per patch can be evaluated before building. Distorted or asymmetric patch outlines barely change the folding path or the energy, which is why the array survives non-symmetric layouts.

Scale: organism 4 to 12 mm; proposed brick 20 to 70 mm.

References:
- Bio-Inspired Kinetic Curved-Line Folding for Architectural Applications (2016), doi:10.52842/conf.acadia.2016.270

Notes. The scaling insight of the paper, turned into a skin brick: a pad of curved-crease facets whose local saddle curvature is set to the target part, so a cleaning pad wraps pipes and concave walls instead of bridging them. Values carried over from the source are the 500/750/1000 mm fold radii and the 1.00 kN/m2 closed-state wind load; everything else the source reports qualitatively (quadrilateral subdivision of synclastic and anticlastic surfaces, radius chosen by adjusting bending curvature in step one of the construction). NO FDM or other print evidence. OVERLAP: nearest brick is wrist_waterbomb (crease-pattern panel) but that is a constant-force tapered post-buckled waterbomb, not a curvature-driven pre-folded facet; fold geometry itself is card 1 above. Lowest confidence of the set because the pre-fold must survive printing and a multi-facet array is only as good as its least cooperative facet.
