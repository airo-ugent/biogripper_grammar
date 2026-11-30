---
id: blk_chiton_eight_overlapping_shell_plates
name: Chiton eight overlapping shell plates
organism: 'Chitons (Mollusca: Polyplacophora, Chitonidae), the eight dorsal shell
  plates (valves) and their overlapping edges'
structure: Eight bilaterally symmetrical mineralized plates run along the anterior-posterior
  axis, each lapping over its neighbour so the dorsum stays one continuous curvature
  at nearly constant armor thickness, with the scaled girdle skirting the whole perimeter.
  The 2019 paper treats the arrangement as functionally analogous to the segmented
  plate-like exoskeleton of crustaceans.
function: 'The plate stack gives shell-grade protection while accommodating a wide
  range of motion, so the animal conforms to uneven substrata and can roll defensively
  into a ball to cover its soft ventral side. Rolling is also the failure mode: in
  the defensive posture plate-to-plate overlap decreases and vulnerable gaps open
  between the plates.'
mechanism: Adjacent plates rotate and slide about their overlapping tongues and the
  compliant tissue between them, so joints open on the outer side of a bend and close
  on the inner side with no hinge part anywhere. Because plate shape and imbrication
  keep overall armor thickness constant as curvature changes, bending spreads along
  the whole arc instead of localizing in one flexure. The same overlap-versus-flexibility
  knob governs osteoderm armors, where maximum bending between adjacent shell plates
  is ca. 1 degree in the red-eared slider against ca. 15 degrees in the leatherback,
  set by how deeply the neighbouring structures interdigitate.
bio_scale_mm:
- 2.0
- 20.0
print_scale_mm:
- 40.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: plate_count
  min: 8
  max: 8
  unit: count
  note: eight overlapping valves along the longitudinal axis in typical Polyplacophora
- name: body_length_mm
  min: 20
  max: 20
  unit: mm
  note: model chiton R. canariensis is ca. 20 mm long, so one plate is roughly 2-4
    mm
- name: intersegment_bend_deg
  min: 1
  max: 15
  unit: deg
  note: maximum bending angle between adjacent shell plates, red-eared slider vs leatherback
    turtle, quoted in the chiton paper as a function of interdigitation complexity
- name: printed_plate_pitch_mm
  min: 12
  max: 20
  unit: mm
  note: no source value; proposed plate size for 4-8 plates along a 40-120 mm finger
    or wrist link
- name: plate_lap_mm
  min: 3
  max: 6
  unit: mm
  note: proposed overlap; biology warns that a lost lap becomes an open vulnerable
    gap, so keep the lap larger than the working gape
- name: lap_clearance_mm
  min: 1
  max: 2
  unit: mm
  note: proposed clearance so the tongues slide instead of fusing in a two-material
    print
- name: hinge_web_mm
  min: 0.8
  max: 2.5
  unit: mm
  note: TPU web tying plate to plate; tune against the 1-15 deg bend budget
references:
- doi: 10.1038/s41467-019-13215-0
  arxiv: null
  title: Bioinspired design of flexible armor based on chiton scales
  year: 2019
  resolved: true
tags:
- wrap
- conform
- stiffen
- lock
confidence: 0.85
status: verified
restricted: false
notes: 'bio_scale_mm [2, 20] spans a single plate (roughly 2-4 mm on a ca. 20 mm animal)
  up to the whole eight-plate column. No source printed this articulation - the multi-material
  prints in both chiton sources were girdle scales - so both evidence lists are empty
  and confidence rests on printability rather than on a reported build: a lap-joint
  plate chain in TPU, PETG or PLA at 40-120 mm is plain geometry. print_scale_mm [40,
  120] mm is my proposal for a plated finger sleeve or a two-to-three-segment wrist
  link. The 1 versus 15 degree comparison is turtle (reptile) osteoderm data quoted
  in the chiton paper''s introduction, kept here only to bound the bend parameter.
  Overlap: vertebra (brittle-star ossicle) and the log_spiral/taper chain bricks are
  all segmented chains - this card''s differentiators are the through-thickness lap
  that holds armor thickness constant while the chain curves, and the gape failure
  mode to design against; flexure is the alternative and this sliding-lap version
  tolerates grit that would jam or abrade a notch hinge.'
provenance:
  query: chiton girdle scales bioinspired armor printed
  seed: c019
  source: openalex
  worker: c019
  batch: 4
---

# Chiton eight overlapping shell plates

Organism: Chitons (Mollusca: Polyplacophora, Chitonidae), the eight dorsal shell plates (valves) and their overlapping edges.

Structure. Eight bilaterally symmetrical mineralized plates run along the anterior-posterior axis, each lapping over its neighbour so the dorsum stays one continuous curvature at nearly constant armor thickness, with the scaled girdle skirting the whole perimeter. The 2019 paper treats the arrangement as functionally analogous to the segmented plate-like exoskeleton of crustaceans.

Function. The plate stack gives shell-grade protection while accommodating a wide range of motion, so the animal conforms to uneven substrata and can roll defensively into a ball to cover its soft ventral side. Rolling is also the failure mode: in the defensive posture plate-to-plate overlap decreases and vulnerable gaps open between the plates.

Mechanism. Adjacent plates rotate and slide about their overlapping tongues and the compliant tissue between them, so joints open on the outer side of a bend and close on the inner side with no hinge part anywhere. Because plate shape and imbrication keep overall armor thickness constant as curvature changes, bending spreads along the whole arc instead of localizing in one flexure. The same overlap-versus-flexibility knob governs osteoderm armors, where maximum bending between adjacent shell plates is ca. 1 degree in the red-eared slider against ca. 15 degrees in the leatherback, set by how deeply the neighbouring structures interdigitate.

Scale: organism 2 to 20 mm; proposed brick 40 to 120 mm.

References:
- Bioinspired design of flexible armor based on chiton scales (2019), doi:10.1038/s41467-019-13215-0

Notes. bio_scale_mm [2, 20] spans a single plate (roughly 2-4 mm on a ca. 20 mm animal) up to the whole eight-plate column. No source printed this articulation - the multi-material prints in both chiton sources were girdle scales - so both evidence lists are empty and confidence rests on printability rather than on a reported build: a lap-joint plate chain in TPU, PETG or PLA at 40-120 mm is plain geometry. print_scale_mm [40, 120] mm is my proposal for a plated finger sleeve or a two-to-three-segment wrist link. The 1 versus 15 degree comparison is turtle (reptile) osteoderm data quoted in the chiton paper's introduction, kept here only to bound the bend parameter. Overlap: vertebra (brittle-star ossicle) and the log_spiral/taper chain bricks are all segmented chains - this card's differentiators are the through-thickness lap that holds armor thickness constant while the chain curves, and the gape failure mode to design against; flexure is the alternative and this sliding-lap version tolerates grit that would jam or abrade a notch hinge.
