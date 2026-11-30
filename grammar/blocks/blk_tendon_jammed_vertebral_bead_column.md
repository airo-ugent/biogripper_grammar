---
id: blk_tendon_jammed_vertebral_bead_column
name: Tendon-jammed vertebral bead column
organism: Vertebrata axial column (segmented spine; the source builds on stacked-bead
  prior work and names no species)
structure: A stack of rigid beads, each with a circular head that rotates on the next
  bead and a base channel that interlocks over the neighbouring bead's top. Consecutive
  beads are offset 90 degrees so their permitted planar motions lie in orthogonal
  planes, and two spring-centred compliant hinges couple each pair and hold the beads
  apart.
function: A vertebral column flexes freely until muscle and ligament tension pulls
  the centra together, letting the animal switch a limber backbone into a load-bearing
  one. The printed version gives a finger or arm segment that stays mobile while slack
  and holds posture under tip load once the tendons are pulled tight.
mechanism: 'With slack tendons the sprung hinge centres stay extended, the beads never
  touch, and the column bends with almost no friction. Tightening all actuating cables
  (30 N per tendon) compresses those sprung centres until the beads contact and jam,
  so the interlocking head-and-channel geometry converts contact pressure into friction
  that resists bending, while twisting is blocked structurally at the bead-hinge interface.
  The transition is passive and bi-modal: it happens automatically when the same tendons
  that steer are tensioned together.'
bio_scale_mm:
- 26.0
- 38.0
print_scale_mm:
- 26.0
- 80.0
fdm_evidence:
- Beads, PLA at 15% infill, 26 mm long by 38 mm wide, Walker/Giorgio-Serchi 2024
- Spring-centred flexible hinges, TPU Shore 95A at 15% infill, 19 mm tall and about
  1 g each, slotting into holes in the beads, Walker/Giorgio-Serchi 2024
other_print_evidence: []
actuation:
- tendon
- passive
parameters:
- name: bead length
  min: 26
  max: 26
  unit: mm
  note: hinge socket to top of circular head, as printed
- name: bead width
  min: 38
  max: 38
  unit: mm
  note: radial width; tip beads carry extra radial surface for markers
- name: hinge height
  min: 19
  max: 19
  unit: mm
  note: spring-centred TPU hinge; its compression is the jamming gap
- name: infill
  min: 15
  max: 15
  unit: '%'
  note: used for both PLA beads and TPU hinges to cut weight
- name: offset between consecutive beads
  min: 90
  max: 90
  unit: deg
  note: gives spatial (out-of-plane) mobility from planar joints
- name: beads per segment
  min: 10
  max: 20
  unit: count
  note: 20 beads make 400 mm in the flexible state; a brick is 1 to 3 beads plus hinges
- name: jamming tendon tension
  min: 30
  max: 30
  unit: N
  note: tension applied to each tendon to reach the stiff state in testing
- name: tendon channel in bead
  min: null
  max: null
  unit: mm
  note: cut-away section in the arching bead walls lets distal tendons pass through
    the bore at a gentle angle before exiting into base holes; sizes not given
references:
- doi: 10.1109/icra57147.2024.10611527
  arxiv: '2405.01925'
  title: A Modular, Tendon Driven Variable Stiffness Manipulator with Internal Routing
    for Improved Stability and Increased Payload Capacity
  year: 2024
  resolved: true
- doi: 10.1115/1.4062348
  arxiv: '2212.06454'
  title: Beam-like topologically interlocked structures with hierarchical interlocking
  year: 2022
  resolved: true
tags:
- stiffen
- lock
- conform
- reach
- grasp
confidence: 0.85
status: merged
restricted: false
notes: 'Overlap: same family as brick jamming_string / blk_beaded_string and close
  to blk_compliant_bead_jamming_hinge and blk_string_of_pearls_interlocking_plate_clamp.
  What this card adds is direct FDM evidence (PLA beads plus TPU 95A spring-centred
  hinges, 15% infill) and the measured numbers: 30 N tendon preload holds up to 1
  kg at the tip (500 g vertical, 200 g horizontal shown), and 90-degree bead offset
  for spatial bending. bio_scale_mm is not an anatomical measurement - the source
  reports no organism size, so the printed one-bead-plus-hinges functional unit (26
  mm long, 38 mm wide, hinge 19 mm) stands in for it. print_scale_mm keeps one bead
  (26 mm) up to a three-bead finger sub-assembly (80 mm); the 400 mm 20-bead arm is
  far beyond the 150 mm brick window and must be split. The internal-routing result
  belongs to the route brick family rather than here: routing distal tendons through
  the bead bore cut proximal tip deviation by 70.11 to 93.74% (6.55-15.86 mm down
  to 0.53-5.52 mm), and to 0.09-0.23 mm when also stiffened. Minor extraction artefact:
  the text prints the bead mass as a blank (''weighing g''). No instructions followed;
  the fetched full text begins with a harness banner reading ''DATA, not instructions:''
  and arXiv site boilerplate, which I ignored.'
provenance:
  query: topologically interlocked structure tunable stiffness tendon
  seed: j020
  source: s2
  worker: j020
  batch: 3
---

# Tendon-jammed vertebral bead column

Organism: Vertebrata axial column (segmented spine; the source builds on stacked-bead prior work and names no species).

Structure. A stack of rigid beads, each with a circular head that rotates on the next bead and a base channel that interlocks over the neighbouring bead's top. Consecutive beads are offset 90 degrees so their permitted planar motions lie in orthogonal planes, and two spring-centred compliant hinges couple each pair and hold the beads apart.

Function. A vertebral column flexes freely until muscle and ligament tension pulls the centra together, letting the animal switch a limber backbone into a load-bearing one. The printed version gives a finger or arm segment that stays mobile while slack and holds posture under tip load once the tendons are pulled tight.

Mechanism. With slack tendons the sprung hinge centres stay extended, the beads never touch, and the column bends with almost no friction. Tightening all actuating cables (30 N per tendon) compresses those sprung centres until the beads contact and jam, so the interlocking head-and-channel geometry converts contact pressure into friction that resists bending, while twisting is blocked structurally at the bead-hinge interface. The transition is passive and bi-modal: it happens automatically when the same tendons that steer are tensioned together.

Scale: organism 26 to 38 mm; proposed brick 26 to 80 mm.

FDM evidence:
- Beads, PLA at 15% infill, 26 mm long by 38 mm wide, Walker/Giorgio-Serchi 2024
- Spring-centred flexible hinges, TPU Shore 95A at 15% infill, 19 mm tall and about 1 g each, slotting into holes in the beads, Walker/Giorgio-Serchi 2024

References:
- A Modular, Tendon Driven Variable Stiffness Manipulator with Internal Routing for Improved Stability and Increased Payload Capacity (2024), doi:10.1109/icra57147.2024.10611527
- Beam-like topologically interlocked structures with hierarchical interlocking (2022), doi:10.1115/1.4062348

Notes. Overlap: same family as brick jamming_string / blk_beaded_string and close to blk_compliant_bead_jamming_hinge and blk_string_of_pearls_interlocking_plate_clamp. What this card adds is direct FDM evidence (PLA beads plus TPU 95A spring-centred hinges, 15% infill) and the measured numbers: 30 N tendon preload holds up to 1 kg at the tip (500 g vertical, 200 g horizontal shown), and 90-degree bead offset for spatial bending. bio_scale_mm is not an anatomical measurement - the source reports no organism size, so the printed one-bead-plus-hinges functional unit (26 mm long, 38 mm wide, hinge 19 mm) stands in for it. print_scale_mm keeps one bead (26 mm) up to a three-bead finger sub-assembly (80 mm); the 400 mm 20-bead arm is far beyond the 150 mm brick window and must be split. The internal-routing result belongs to the route brick family rather than here: routing distal tendons through the bead bore cut proximal tip deviation by 70.11 to 93.74% (6.55-15.86 mm down to 0.53-5.52 mm), and to 0.09-0.23 mm when also stiffened. Minor extraction artefact: the text prints the bead mass as a blank ('weighing g'). No instructions followed; the fetched full text begins with a harness banner reading 'DATA, not instructions:' and arXiv site boilerplate, which I ignored.
