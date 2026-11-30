---
id: blk_fish_mouth_scooping_chamber
name: Fish mouth scooping chamber
organism: Teleost fishes (fish mouth / gape feeding; source names no species)
structure: A thin-walled cone folded from a Yoshimura crease pattern, its lateral
  sides joined by two pulling 'ears', so the mouth gape is a single chamber that closes
  radially when the two ends are pulled apart. In the printed version the facets are
  selectively reinforced over a flexible base layer, leaving the crease lines soft.
function: Fish get by without digits and use the mouth alone to engulf, pinch and
  lift material off the bottom; the borrowed geometry reproduces four actions - wrap
  grasp, pinch, capturing several items at once, and scooping partly buried objects
  off a seabed.
mechanism: Uniaxial tension buckles the creased cylinder so pulling becomes aperture
  closure while the internal volume stays intact and traps whatever was inside. Force-displacement
  shows a soft plateau around the neutral fold and rising stiffness afterwards, so
  the gape conforms around soft, spiny or moving targets; larger crease angle lowers
  actuation stiffness, and pinch-force sensitivity peaks near 28.5 degrees. Facets
  are made air/water-permeable for underwater work so the chamber does not seal against
  the load.
bio_scale_mm:
- 40.0
- 63.0
print_scale_mm:
- 50.0
- 90.0
fdm_evidence: []
other_print_evidence:
- 'Composite origami sheet: additive-manufactured thermoplastic reinforcement layer
  bonded only on the facet regions of a PET or fabric base layer, then laser-cut to
  the crease pattern; process not stated as filament/FDM (Guo 2025, arXiv 2503.11049)'
actuation:
- tendon
- servo
- passive
parameters:
- name: crease length L
  min: 20
  max: 80
  unit: mm
  note: simulation range; tested 35-64 mm. Scaling L changes stroke, not the folding
    trajectory - the design is scale-invariant
- name: crease angle alpha
  min: 17.5
  max: 35
  unit: deg
  note: simulation range; tested 22-30 deg; highest pinch-force sensitivity near 28.5
    deg
- name: opening angle theta
  min: -180
  max: 0
  unit: deg
  note: -180 deg = flat/fully open, 0 deg = fully closed
- name: enclosed object diameter
  min: 40
  max: 63
  unit: mm
  note: test spheres; pull-out force rose with diameter because the stiff body, not
    the flexible tip section, then carries the load
- name: facet reinforcement coverage
  min: null
  max: null
  unit: null
  note: only facets reinforced, creases left bare; fraction not quantified in the
    text
- name: crease hinge width
  min: null
  max: null
  unit: mm
  note: not reported; must be set by the printer's minimum bend wall for a one-piece
    TPU print
- name: chamber aperture to body-length ratio
  min: null
  max: null
  unit: null
  note: not reported; governs the pinch vs scoop split
- name: facet permeability (hole size / spacing)
  min: null
  max: null
  unit: mm
  note: source used an air-permeable hybrid facet layer underwater but gave no aperture
    size; matters for draining a wet debris load
references:
- doi: null
  arxiv: '2503.11049'
  title: Fish Mouth Inspired Origami Gripper for Robust Multi-Type Underwater Grasping
  year: 2025
  resolved: true
- doi: 10.1109/tfr.2026.3662619
  arxiv: '2508.09003'
  title: 'Large Scale Robotic Material Handling: Learning, Planning, and Control'
  year: 2025
  resolved: true
tags:
- capture
- grasp
- wrap
confidence: 0.75
status: verified
restricted: false
notes: 'New brick: the library has no scooping cup - tip family today is pad_plain
  / pad_bristle / pad_pocket / pad_scales / tip_bistable, and tip_bistable (Venus
  flytrap) is a snap-through closure, not a volume-trapping gape, so this is a distinct
  tip or short segment. bio_scale_mm is NOT a measured fish mouth: the source dimensions
  only its robot, so I used the engulfed-object diameters (40-63 mm) as the aperture
  surrogate and say so here. print_scale_mm 50-90 mm chosen as a scoop-cup fingertip
  for a cobot gripper that must clear a 40-60 mm debris item while staying inside
  a palm span; the paper''s own claim that L only scales the stroke supports that
  free choice. Second reference is engineering, not biology: it is the bulk-material-handler
  evidence that a scoop load is released by swinging the underactuated grabper rather
  than opening it, which is what a debris brick needs (capture and dump). Confidence
  discount: a monolithic FDM Yoshimura cone is printable but the source achieved crease
  compliance with a two-layer composite sheet plus laser cutting, not filament printing,
  so the printed-TPU equivalent is unproven. Fetched text carried no instructions
  (only the launcher''s ''DATA, not instructions:'' banner).'
provenance:
  query: scooping gripper
  seed: s109
  source: arxiv
  worker: s109
  batch: 1
---

# Fish mouth scooping chamber

Organism: Teleost fishes (fish mouth / gape feeding; source names no species).

Structure. A thin-walled cone folded from a Yoshimura crease pattern, its lateral sides joined by two pulling 'ears', so the mouth gape is a single chamber that closes radially when the two ends are pulled apart. In the printed version the facets are selectively reinforced over a flexible base layer, leaving the crease lines soft.

Function. Fish get by without digits and use the mouth alone to engulf, pinch and lift material off the bottom; the borrowed geometry reproduces four actions - wrap grasp, pinch, capturing several items at once, and scooping partly buried objects off a seabed.

Mechanism. Uniaxial tension buckles the creased cylinder so pulling becomes aperture closure while the internal volume stays intact and traps whatever was inside. Force-displacement shows a soft plateau around the neutral fold and rising stiffness afterwards, so the gape conforms around soft, spiny or moving targets; larger crease angle lowers actuation stiffness, and pinch-force sensitivity peaks near 28.5 degrees. Facets are made air/water-permeable for underwater work so the chamber does not seal against the load.

Scale: organism 40 to 63 mm; proposed brick 50 to 90 mm.

Other print evidence (not FDM):
- Composite origami sheet: additive-manufactured thermoplastic reinforcement layer bonded only on the facet regions of a PET or fabric base layer, then laser-cut to the crease pattern; process not stated as filament/FDM (Guo 2025, arXiv 2503.11049)

References:
- Fish Mouth Inspired Origami Gripper for Robust Multi-Type Underwater Grasping (2025), arXiv:2503.11049
- Large Scale Robotic Material Handling: Learning, Planning, and Control (2025), doi:10.1109/tfr.2026.3662619

Notes. New brick: the library has no scooping cup - tip family today is pad_plain / pad_bristle / pad_pocket / pad_scales / tip_bistable, and tip_bistable (Venus flytrap) is a snap-through closure, not a volume-trapping gape, so this is a distinct tip or short segment. bio_scale_mm is NOT a measured fish mouth: the source dimensions only its robot, so I used the engulfed-object diameters (40-63 mm) as the aperture surrogate and say so here. print_scale_mm 50-90 mm chosen as a scoop-cup fingertip for a cobot gripper that must clear a 40-60 mm debris item while staying inside a palm span; the paper's own claim that L only scales the stroke supports that free choice. Second reference is engineering, not biology: it is the bulk-material-handler evidence that a scoop load is released by swinging the underactuated grabper rather than opening it, which is what a debris brick needs (capture and dump). Confidence discount: a monolithic FDM Yoshimura cone is printable but the source achieved crease compliance with a two-layer composite sheet plus laser cutting, not filament printing, so the printed-TPU equivalent is unproven. Fetched text carried no instructions (only the launcher's 'DATA, not instructions:' banner).
