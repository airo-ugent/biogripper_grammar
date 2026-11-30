---
id: blk_conical_kresling_omnidirectional_bending
name: Conical Kresling omnidirectional bending column
organism: 'Homo sapiens (radiocarpal and midcarpal wrist: flexion, extension, radial
  and ulnar deviation, dart-throwing motion)'
structure: A tubular cuff of stacked origami units, each a loop of six quadrilateral
  cells closed between two rigid hexagonal faces. Cylindrical units are used where
  the limb circumference is constant and conical units, whose cells have one pair
  of equal opposite sides, where the circumference steps down, so the same column
  scales to a person; six tendons run diagonally across the cells.
function: The column delivers the four basic wrist movements plus the dart-throwing
  motion and circumduction from a semi-folded neutral state, as an assistive and rehabilitation
  cuff that can be re-sized per user. Measured workspace was 18.81 to 32.63 degrees
  per tendon and 14.92 (ulnar) to 31.66 degrees (dorsal) for tendon combinations.
mechanism: Pulling a tendon shortens the diagonal of a cell and closes that crease,
  tilting the two hexagonal faces toward each other while the faces stay rigid and
  the side facets only bend or stretch. The creases are made deliberately elastic,
  so energy stored in a closed crease returns the column to neutral the moment the
  tendon is released, which removes the need for a spring or an antagonist tendon.
  Adjacent strips are folded in opposite directions to cancel the Kresling pattern's
  natural twist, and each section must be tall enough to stay semi-folded or it cannot
  bend at all.
bio_scale_mm:
- 49.0
- 82.0
print_scale_mm:
- 40.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- servo
- passive
parameters:
- name: cells per unit
  min: 6
  max: 6
  unit: count
  note: six cells looped into a tube with two hexagonal end faces
- name: tendons per column
  min: 6
  max: 6
  unit: count
  note: one diagonal tendon per cell; the pull/loosen table maps six tendons onto
    six motion modes
- name: limb circumference spanned
  min: 154
  max: 258
  unit: mm
  note: Table II section circumferences for two hand-wrist models; 153.9-258.2 mm,
    i.e. about 49-82 mm equivalent diameter
- name: section height
  min: 18
  max: 29
  unit: mm
  note: per-section heights for the two models; a section must stay tall enough to
    remain semi-folded
- name: unit size (orthosis)
  min: 28
  max: 45.7
  unit: mm
  note: orthosis unit dimensions in Table II; the column headers were dropped in text
    extraction, so treat as the crease-pattern scale rather than a named edge length
- name: maximum bending angle
  min: 15
  max: 33
  unit: deg
  note: 18.81-32.63 deg single tendon; 14.92 deg ulnar to 31.66 deg dorsal for combined
    pulls
- name: facet membrane tensile strength
  min: 7.44
  max: 16.83
  unit: MPa
  note: 70D, 210D and 420D TPU-coated nylon measured on an Instron; the stiffest (16.83
    MPa) was chosen so facets stay rigid while creases stay elastic
- name: crease elasticity
  min: null
  max: null
  unit: null
  note: 'no number given: creases were dash-line cuts, and the restoring behaviour
    is the parameter a printed template must reproduce with thin hinge lines'
references:
- doi: null
  arxiv: '2501.18796'
  title: Designing Kresling Origami for Personalised Wrist Orthosis
  year: 2025
  resolved: true
tags:
- conform
- wipe
- grasp
confidence: 0.5
status: verified
restricted: false
notes: 'Nothing was printed in this source, so both evidence lists are empty: the
  cuff is laser-engraved, heat-sealable TPU-coated nylon 420D bonded with a 200 degC
  iron for one minute, with eyelets and braided fishing-line tendons. An FDM version
  would print TPU facets with thin hinge lines and rigid top/bottom rings plus eyelet
  bosses, which is why confidence is only 0.5 - fabric creases stretch and recover
  better than a printed hinge line. Overlaps: blk_kresling_contract_twist_telescoping
  (same crease pattern, contract-twist column; this card adds the conical variation
  that lets one column scale over a tapering part, the elastic-crease self-return,
  and a quantified six-tendon workspace, but adds no printed evidence), blk_constant_force_tapered_waterbomb_panel
  / brick wrist_waterbomb (other origami wrist panels; the taper idea here is the
  shared part), and blk_four_line_antagonist_wrist_gimbal plus blk_spring_return_single_tendon_wrist
  (both need an antagonist or spring where this returns from stored crease elasticity).
  The dart-throwing and circumduction mapping is a design target for a wiping wrist
  rather than a new biological claim; the library already holds blk_midcarpal_dominant_two_row_wrist
  and blk_roll_and_glide_carpal_wrist_axis for the anatomy. print_scale_mm 40-60 mm
  chosen as a gripper wrist joint rather than a cuff around an arm, keeping one unit
  about 15 mm tall so three or four units stack. Their bench model is a semi-spherical
  joint wrapped in an elastic membrane, i.e. a ball core inside a soft column, which
  is probably the easier FDM route to the same omnidirectional bending.'
provenance:
  query: wrist compliance
  seed: r145
  source: arxiv
  worker: r145
  batch: 2
---

# Conical Kresling omnidirectional bending column

Organism: Homo sapiens (radiocarpal and midcarpal wrist: flexion, extension, radial and ulnar deviation, dart-throwing motion).

Structure. A tubular cuff of stacked origami units, each a loop of six quadrilateral cells closed between two rigid hexagonal faces. Cylindrical units are used where the limb circumference is constant and conical units, whose cells have one pair of equal opposite sides, where the circumference steps down, so the same column scales to a person; six tendons run diagonally across the cells.

Function. The column delivers the four basic wrist movements plus the dart-throwing motion and circumduction from a semi-folded neutral state, as an assistive and rehabilitation cuff that can be re-sized per user. Measured workspace was 18.81 to 32.63 degrees per tendon and 14.92 (ulnar) to 31.66 degrees (dorsal) for tendon combinations.

Mechanism. Pulling a tendon shortens the diagonal of a cell and closes that crease, tilting the two hexagonal faces toward each other while the faces stay rigid and the side facets only bend or stretch. The creases are made deliberately elastic, so energy stored in a closed crease returns the column to neutral the moment the tendon is released, which removes the need for a spring or an antagonist tendon. Adjacent strips are folded in opposite directions to cancel the Kresling pattern's natural twist, and each section must be tall enough to stay semi-folded or it cannot bend at all.

Scale: organism 49 to 82 mm; proposed brick 40 to 60 mm.

References:
- Designing Kresling Origami for Personalised Wrist Orthosis (2025), arXiv:2501.18796

Notes. Nothing was printed in this source, so both evidence lists are empty: the cuff is laser-engraved, heat-sealable TPU-coated nylon 420D bonded with a 200 degC iron for one minute, with eyelets and braided fishing-line tendons. An FDM version would print TPU facets with thin hinge lines and rigid top/bottom rings plus eyelet bosses, which is why confidence is only 0.5 - fabric creases stretch and recover better than a printed hinge line. Overlaps: blk_kresling_contract_twist_telescoping (same crease pattern, contract-twist column; this card adds the conical variation that lets one column scale over a tapering part, the elastic-crease self-return, and a quantified six-tendon workspace, but adds no printed evidence), blk_constant_force_tapered_waterbomb_panel / brick wrist_waterbomb (other origami wrist panels; the taper idea here is the shared part), and blk_four_line_antagonist_wrist_gimbal plus blk_spring_return_single_tendon_wrist (both need an antagonist or spring where this returns from stored crease elasticity). The dart-throwing and circumduction mapping is a design target for a wiping wrist rather than a new biological claim; the library already holds blk_midcarpal_dominant_two_row_wrist and blk_roll_and_glide_carpal_wrist_axis for the anatomy. print_scale_mm 40-60 mm chosen as a gripper wrist joint rather than a cuff around an arm, keeping one unit about 15 mm tall so three or four units stack. Their bench model is a semi-spherical joint wrapped in an elastic membrane, i.e. a ball core inside a soft column, which is probably the easier FDM route to the same omnidirectional bending.
