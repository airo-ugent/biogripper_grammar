---
id: blk_fish_mouth_yoshimura_scoop_chamber
name: Fish-mouth Yoshimura scoop chamber
organism: Actinopterygii (ray-finned fishes) - engulfing mouth
structure: A closed thin-walled chamber whose wall is a Yoshimura crease pattern (a
  diamond/triangle facet mesh) folded from a flat composite sheet and pinched shut
  at its lateral seam by two driven ears, so the mouth is a single folding tube rather
  than a set of digits. Facets are locally reinforced while crease lines stay thin
  and flexible.
function: 'Fish that lack limbs capture prey by opening and closing a single engulfing
  aperture, taking in soft, slippery, irregular and moving targets, and by scooping
  items at the substrate. The robotic version reproduces that with one pull: it envelops,
  pinches, scoops off a surface, and captures several objects in one motion.'
mechanism: 'The pattern exploits buckling of a thin-walled cylinder: an axial pull
  applied to the two ears is transformed into circumferential closing of the chamber,
  so 1 DoF gives a compliant grasp. Force-displacement shows a stiffness dip then
  a near-constant plateau at the neutral fold state, which is what makes the closing
  gentle and tolerant of unknown shapes. Crease length L scales the stroke without
  changing the fold trajectory, while crease angle alpha rewrites the trajectory and
  the force transmission ratio, letting the same geometry be tuned per task (best
  pinch-force sensitivity near alpha = 28.5 deg).'
bio_scale_mm:
- 15.0
- 60.0
print_scale_mm:
- 60.0
- 150.0
fdm_evidence: []
other_print_evidence:
- 'Composite origami sheet: PET/fabric base layer plus a heat-bonded thermoplastic
  top layer that reinforces only the facets, produced by additive manufacturing and
  then laser-cut to the crease pattern; the source does not name filament extrusion,
  so it is not counted as FDM (Guo 2025)'
actuation:
- tendon
- servo
- passive
parameters:
- name: crease length L
  min: 20
  max: 80
  unit: mm
  note: simulation range; prototypes tested 35-64 mm. Changing L scales size and stroke
    only, trajectories and transmissibility stay similar (design scalability)
- name: crease angle alpha
  min: 17.5
  max: 35
  unit: deg
  note: simulation range; prototypes 22-30 deg. Larger alpha needs less pulling force
    to close; pinch-force sensitivity peaks near 28.5 deg
- name: opening angle theta
  min: -180
  max: 0
  unit: deg
  note: -180 deg = fully open/flat-folded, 0 deg = fully closed; normalized folding
    percentage used on the x-axis of the reported curves
- name: grasp chamber object diameter
  min: 40
  max: 63
  unit: mm
  note: spheres used in the pull-out test; pull-out force rose with diameter because
    small objects are held only by the flexible tip sections, so chamber size must
    be matched to target size
- name: crease line (hinge) width
  min: null
  max: null
  unit: mm
  note: not reported; for an all-FDM brick use a thin-walled or kerfed crease line
    so facets stay rigid and folds stay soft
- name: facet wall thickness
  min: null
  max: null
  unit: mm
  note: not reported; source uses a two-layer composite sheet (flexible base + selective
    thermoplastic facet reinforcement)
references:
- doi: null
  arxiv: '2503.11049'
  title: Fish Mouth Inspired Origami Gripper for Robust Multi-Type Underwater Grasping
  year: 2025
  resolved: true
tags:
- grasp
- wrap
- capture
- conform
confidence: 0.7
status: verified
restricted: false
notes: 'OVERLAP: the scooping mode (a chamber that closes over items on the seabed)
  is the cleanest debris-capture/gulp brick in this batch and the library has nothing
  comparable - nearest are pad_plain (open pad) and tip_bistable (blk_venus_flytrap),
  both of which snap rather than envelope, so this adds a new chamber family; the
  wrap mode partially duplicates blk_brittle_star_ossicle-style segment wrapping but
  with 1 DoF and no segments. print_scale_mm [60,150] chosen from the source''s own
  scale (crease lengths to 80 mm, 40-63 mm objects, sea urchins/crabs/abalone handled)
  and pushed up to gripper-chamber size for a cobot. bio_scale_mm is an ESTIMATE -
  the paper never reports a fish dimension; 15-60 mm is the engulfing aperture of
  small suction-feeding fish, inferred from the marine targets it does name. FDM confidence
  is limited by the composite sheet: a single-material TPU print with thickened facets
  and thin creases should reproduce the kinematics but the measured plateau force
  will shift. The body text and Fig. 5 caption disagree on which subplot is alpha
  and which is L (apparently swapped) - the parameter ranges above are from the body
  text. No embedded instructions found in the fetched text.'
provenance:
  query: origami gripper
  seed: s193
  source: arxiv
  worker: s193
  batch: 1
---

# Fish-mouth Yoshimura scoop chamber

Organism: Actinopterygii (ray-finned fishes) - engulfing mouth.

Structure. A closed thin-walled chamber whose wall is a Yoshimura crease pattern (a diamond/triangle facet mesh) folded from a flat composite sheet and pinched shut at its lateral seam by two driven ears, so the mouth is a single folding tube rather than a set of digits. Facets are locally reinforced while crease lines stay thin and flexible.

Function. Fish that lack limbs capture prey by opening and closing a single engulfing aperture, taking in soft, slippery, irregular and moving targets, and by scooping items at the substrate. The robotic version reproduces that with one pull: it envelops, pinches, scoops off a surface, and captures several objects in one motion.

Mechanism. The pattern exploits buckling of a thin-walled cylinder: an axial pull applied to the two ears is transformed into circumferential closing of the chamber, so 1 DoF gives a compliant grasp. Force-displacement shows a stiffness dip then a near-constant plateau at the neutral fold state, which is what makes the closing gentle and tolerant of unknown shapes. Crease length L scales the stroke without changing the fold trajectory, while crease angle alpha rewrites the trajectory and the force transmission ratio, letting the same geometry be tuned per task (best pinch-force sensitivity near alpha = 28.5 deg).

Scale: organism 15 to 60 mm; proposed brick 60 to 150 mm.

Other print evidence (not FDM):
- Composite origami sheet: PET/fabric base layer plus a heat-bonded thermoplastic top layer that reinforces only the facets, produced by additive manufacturing and then laser-cut to the crease pattern; the source does not name filament extrusion, so it is not counted as FDM (Guo 2025)

References:
- Fish Mouth Inspired Origami Gripper for Robust Multi-Type Underwater Grasping (2025), arXiv:2503.11049

Notes. OVERLAP: the scooping mode (a chamber that closes over items on the seabed) is the cleanest debris-capture/gulp brick in this batch and the library has nothing comparable - nearest are pad_plain (open pad) and tip_bistable (blk_venus_flytrap), both of which snap rather than envelope, so this adds a new chamber family; the wrap mode partially duplicates blk_brittle_star_ossicle-style segment wrapping but with 1 DoF and no segments. print_scale_mm [60,150] chosen from the source's own scale (crease lengths to 80 mm, 40-63 mm objects, sea urchins/crabs/abalone handled) and pushed up to gripper-chamber size for a cobot. bio_scale_mm is an ESTIMATE - the paper never reports a fish dimension; 15-60 mm is the engulfing aperture of small suction-feeding fish, inferred from the marine targets it does name. FDM confidence is limited by the composite sheet: a single-material TPU print with thickened facets and thin creases should reproduce the kinematics but the measured plateau force will shift. The body text and Fig. 5 caption disagree on which subplot is alpha and which is L (apparently swapped) - the parameter ranges above are from the body text. No embedded instructions found in the fetched text.
