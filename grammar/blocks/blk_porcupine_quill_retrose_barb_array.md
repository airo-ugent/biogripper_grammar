---
id: blk_porcupine_quill_retrose_barb_array
name: Porcupine quill retrose barb array
organism: Erethizon dorsatum and Hystricidae (porcupines); barbed spine of a penetrating
  appendage
structure: The distal part of a dorsal quill carries rows of backward-facing barbs
  cut out of the shaft wall, each a thin flake whose free edge points back toward
  the base. The shaft itself is a tapering, hollow, stiff tube ending in a sharp point.
function: The barbs let the quill enter soft tissue with little resistance and then
  resist being pulled out, so it stays in the attacker and detaches from the animal
  at its weak base. A dense field of such spines also entangles loose fibrous material
  that is dragged across it.
mechanism: 'On withdrawal each barb edge is loaded in bending against the medium and
  cannot fold back, so pull-out force scales with barb count, projected barb area
  and the shear stiffness of the medium; on insertion the barbs lie flat and the tip
  does the cutting. Needle punching is the same geometry working on fibre: a barbed
  needle pierces a loose fibre web and drags tangles of fibre down through it, and
  the entangled fibres left behind lock the web into a felt or non-woven, which is
  how recycled polyester and cotton are bound without additives. A printed brick copies
  the layout: a field of reverse-barbed pins that plunges into a pile of cloth, lint
  or fuzz and holds it by entanglement on withdrawal.'
bio_scale_mm:
- 30.0
- 90.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: needle_diameter_mm
  min: 1.5
  max: 3.5
  unit: mm
  note: proposed; no gauge in the sources. A steel felting needle is 1-2 mm; the printed
    one must be thicker to survive buckling on plunge
- name: needle_length_mm
  min: 20
  max: 45
  unit: mm
  note: proposed for a fingertip pin field
- name: barb_depth_mm
  min: 0.4
  max: 1.2
  unit: mm
  note: projected height of the reverse barb; below about 0.4 mm it will not resolve
    on a 0.4 mm nozzle
- name: barb_pitch_mm
  min: 1.5
  max: 4.0
  unit: mm
  note: spacing of barbs along one needle
- name: pin_field_pitch_mm
  min: 4
  max: 10
  unit: mm
  note: needle-to-needle spacing across the 20-60 mm insert
- name: engagement_depth_mm
  min: 5
  max: 20
  unit: mm
  note: how far the field enters the cloth or lint pile
- name: barb_angle_deg
  min: 20
  max: 60
  unit: deg
  note: barb face angle to the shaft axis; higher holds better and drags harder on
    withdrawal
- name: recycled_to_virgin_fibre_blend_pct
  min: 50
  max: 100
  unit: '%'
  note: 'Badara 2024: 50/50 recycled polyester-cotton with virgin polyester matched
    100% virgin non-woven in tensile strength and air permeability; a process parameter
    of the entangled mat, not of the print'
references:
- doi: 10.1177/00405175241302482
  arxiv: null
  title: 'Mechanically recycled textile fibers in carded and needle-punched non-wovens:
    Implications on processability, structure, and performance'
  year: 2024
  resolved: true
tags:
- capture
- lock
- clean
- brush
confidence: 0.45
status: verified
restricted: false
notes: 'New mechanism, no registry overlap: pad_bristle is a straight-setae comb and
  has no source card yet. Seeds s111 (hooked hairs burr capture) and s119 (burdock
  hook velcro) will return hook arrays; a reverse-barbed pin is different in that
  it holds by fibre entanglement rather than by snagging a pre-existing loop. HONESTY
  FLAG: the porcupine/hedgehog barb biology is my own general knowledge and is NOT
  evidenced by any hit in this seed; the only resolvable reference here is the engineered
  needle-punch analogue (Badara 2024, abstract only, no barb geometry given), so the
  curator must resolve a retrose-barb mechanics paper before promotion. No source
  printed a barbed needle. Material argument: barbs must be PETG or PLA - a TPU 95A
  barb of 0.4-1.2 mm will fold aside instead of opening a cloth pile - so this is
  a rigid-needle insert on a compliant mount, and it conflicts with the no-pneumatics
  rule only in that the sources'' needles are metal. Main risk is the mirror of the
  cone-snail card: barbs that hold well are hard to withdraw, so a printed brick needs
  a stripper plate, a peel-off withdrawal, or a rotating release. print_scale 20-60
  mm chosen as a fingertip insert carrying 9-25 pins on a cobot jaw.'
provenance:
  query: needle gripper textile
  seed: s191
  source: s2
  worker: s191
  batch: 1
---

# Porcupine quill retrose barb array

Organism: Erethizon dorsatum and Hystricidae (porcupines); barbed spine of a penetrating appendage.

Structure. The distal part of a dorsal quill carries rows of backward-facing barbs cut out of the shaft wall, each a thin flake whose free edge points back toward the base. The shaft itself is a tapering, hollow, stiff tube ending in a sharp point.

Function. The barbs let the quill enter soft tissue with little resistance and then resist being pulled out, so it stays in the attacker and detaches from the animal at its weak base. A dense field of such spines also entangles loose fibrous material that is dragged across it.

Mechanism. On withdrawal each barb edge is loaded in bending against the medium and cannot fold back, so pull-out force scales with barb count, projected barb area and the shear stiffness of the medium; on insertion the barbs lie flat and the tip does the cutting. Needle punching is the same geometry working on fibre: a barbed needle pierces a loose fibre web and drags tangles of fibre down through it, and the entangled fibres left behind lock the web into a felt or non-woven, which is how recycled polyester and cotton are bound without additives. A printed brick copies the layout: a field of reverse-barbed pins that plunges into a pile of cloth, lint or fuzz and holds it by entanglement on withdrawal.

Scale: organism 30 to 90 mm; proposed brick 20 to 60 mm.

References:
- Mechanically recycled textile fibers in carded and needle-punched non-wovens: Implications on processability, structure, and performance (2024), doi:10.1177/00405175241302482

Notes. New mechanism, no registry overlap: pad_bristle is a straight-setae comb and has no source card yet. Seeds s111 (hooked hairs burr capture) and s119 (burdock hook velcro) will return hook arrays; a reverse-barbed pin is different in that it holds by fibre entanglement rather than by snagging a pre-existing loop. HONESTY FLAG: the porcupine/hedgehog barb biology is my own general knowledge and is NOT evidenced by any hit in this seed; the only resolvable reference here is the engineered needle-punch analogue (Badara 2024, abstract only, no barb geometry given), so the curator must resolve a retrose-barb mechanics paper before promotion. No source printed a barbed needle. Material argument: barbs must be PETG or PLA - a TPU 95A barb of 0.4-1.2 mm will fold aside instead of opening a cloth pile - so this is a rigid-needle insert on a compliant mount, and it conflicts with the no-pneumatics rule only in that the sources' needles are metal. Main risk is the mirror of the cone-snail card: barbs that hold well are hard to withdraw, so a printed brick needs a stripper plate, a peel-off withdrawal, or a rotating release. print_scale 20-60 mm chosen as a fingertip insert carrying 9-25 pins on a cobot jaw.
