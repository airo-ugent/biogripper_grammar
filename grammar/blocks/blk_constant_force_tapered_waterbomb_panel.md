---
id: blk_constant_force_tapered_waterbomb_panel
name: Constant-force tapered waterbomb panel
organism: none (waterbomb crease pattern; thin-shell post-buckling)
structure: A trapezoidal tapered panel carrying sixfold waterbomb inlays, printed
  as a solid shell with 1.5 mm facets and thinner 0.43-1.08 mm crease regions; four
  such panels sit in a circular array between two rigid disks (62 and 65 mm) at 20
  mm radial offset to form one finger/module.
function: No organism - this is an engineered compliance. Its job is to press with
  the same force however far it is pushed, so a gripper can hold fragile or wildly
  different shapes at a set force with no sensing, no feedback and no precise control;
  the source demonstrates it crushing a paper cup that a rigid gripper flattens.
mechanism: Under axial compression the panel snaps into a stable post-buckled folding
  mode whose reaction force is nearly flat over large strain, because each new fold
  recruited absorbs roughly the energy the previous one released. Reliable constant
  force needs the protrusion distance above about 2 mm (below that the panel bends
  to one side asymmetrically and the plateau collapses), and the plateau level is
  then tuned by taper angle (0 deg stiffest, larger angles softer), by the crease-to-facet
  thickness ratio, and linearly by a geometric scaling ratio n. Two identical modules
  at different protrusion/taper settings gave 15 N and 20 N plateaus over strain 0.1-0.6
  within a 5% band, versus 1.1 N for the compliant silicone version - a 20x force
  ceiling set purely by geometry. Force rises steeply only after the stack is fully
  folded, so the same part self-limits at both ends of travel.
bio_scale_mm:
- 33.0
- 65.0
print_scale_mm:
- 30.0
- 70.0
fdm_evidence:
- Tapered waterbomb panels in TPU 95A HF printed on a Bambu Lab X1 filament printer
  (types Ma, Mb), with rigid end/base disks printed in PLA (Ni 2025)
other_print_evidence:
- Panels cast/injection moulded in Smooth-Sil 950 silicone, moulds not described as
  printed (type Mc, Ni 2025)
actuation:
- passive
- host_jaw
parameters:
- name: protrusion distance dist
  min: 2
  max: 4.5
  unit: mm
  note: target folding mode only above ~2 mm; larger dist lowers the output force.
    Tested 2.25 / 3.00 / 4.50 mm
- name: taper angle
  min: 0
  max: 16
  unit: deg
  note: 0 deg = cylinder and highest reaction force; force falls off sharply as the
    angle grows. Test trio used 3, 4, 6 deg
- name: facet thickness
  min: 1.5
  max: 1.5
  unit: mm
  note: held constant in both simulation and prints
- name: crease thickness
  min: 0.43
  max: 1.08
  unit: mm
  note: ratio to the 1.5 mm facet programs crease bending stiffness, i.e. the compliance
    of the brick; 0.54 mm used for all experiments
- name: module height
  min: 32.5
  max: 43
  unit: mm
  note: printed module 32.5 mm, simulated 43 mm; folding stops near 60% of this height
- name: lower base length
  min: 37.5
  max: 50
  unit: mm
  note: upper base 33.75-45 mm; paired with the taper angle to set the panel's conicality
- name: scaling ratio n
  min: 0.43
  max: 1
  unit: '-'
  note: output force scales linearly with n, so one printed geometry can be shrunk
    to a fingertip pad or grown to a finger and keep the same force law
- name: plateau force
  min: 1.1
  max: 20
  unit: N
  note: 15 N (TPU, dist 2.25/taper 3), 20 N (TPU, dist 3.00/taper 4), 1.1 N (silicone,
    dist 4.50/taper 6); stable over strain 0.1-0.6 within +/-5%; measured at 2.5 mm/min
references:
- doi: null
  arxiv: '2503.01481'
  title: Origami-Inspired Soft Gripper with Tunable Constant Force Output
  year: 2025
  resolved: true
- doi: null
  arxiv: '2511.00516'
  title: Adaptive and Multi-object Grasping via Deformable Origami Modules
  year: 2025
  resolved: true
tags:
- grasp
- conform
- wipe
confidence: 0.85
status: promoted
restricted: false
notes: 'NEW FAMILY: nothing in the library passively limits force - flexure and return_strip
  store energy, jamming_string (blk_beaded_string) and ratchet (blk_bird_tendon_lock)
  stiffen but do not regulate, tip_bistable (blk_venus_flytrap) shares the snap-through
  idea but latches in two states instead of holding a plateau. The second reference
  (arXiv 2511.00516, abstract only, same group: Wang/Lefeuvre/Zou/Ni) is the parallel-module
  finger built on this panel: 1-DoF actuation, constant force AND constant torque
  per finger, and stacked multi-object pick/place - it is why this card claims multi-object
  use. The tag wipe is deliberate: a compliant pad that presses with a set normal
  force regardless of how far it travels is exactly what a wiping/scrapping head over
  a curved or concave surface needs, and the module also resists torsion (dedicated
  torsional-stiffness rig in the source). organism is honestly ''none'': the seed
  class is compliant mechanisms/origami, and this paper cites no biological model.
  bio_scale_mm = print_scale_mm = the source''s own panel/module sizes (32.5-43 mm
  tall, 62-65 mm disks) because there is no organism to measure. Both scales sit inside
  an FDM envelope and the material is named (TPU 95A HF, plus PLA disks), so this
  is the batch''s most reproducible mechanism. Note the sim used 30 mm radial offset
  and the print 20 mm.'
provenance:
  query: origami gripper
  seed: s193
  source: arxiv
  worker: s193
  batch: 1
---

# Constant-force tapered waterbomb panel

Organism: none (waterbomb crease pattern; thin-shell post-buckling).

Structure. A trapezoidal tapered panel carrying sixfold waterbomb inlays, printed as a solid shell with 1.5 mm facets and thinner 0.43-1.08 mm crease regions; four such panels sit in a circular array between two rigid disks (62 and 65 mm) at 20 mm radial offset to form one finger/module.

Function. No organism - this is an engineered compliance. Its job is to press with the same force however far it is pushed, so a gripper can hold fragile or wildly different shapes at a set force with no sensing, no feedback and no precise control; the source demonstrates it crushing a paper cup that a rigid gripper flattens.

Mechanism. Under axial compression the panel snaps into a stable post-buckled folding mode whose reaction force is nearly flat over large strain, because each new fold recruited absorbs roughly the energy the previous one released. Reliable constant force needs the protrusion distance above about 2 mm (below that the panel bends to one side asymmetrically and the plateau collapses), and the plateau level is then tuned by taper angle (0 deg stiffest, larger angles softer), by the crease-to-facet thickness ratio, and linearly by a geometric scaling ratio n. Two identical modules at different protrusion/taper settings gave 15 N and 20 N plateaus over strain 0.1-0.6 within a 5% band, versus 1.1 N for the compliant silicone version - a 20x force ceiling set purely by geometry. Force rises steeply only after the stack is fully folded, so the same part self-limits at both ends of travel.

Scale: organism 33 to 65 mm; proposed brick 30 to 70 mm.

FDM evidence:
- Tapered waterbomb panels in TPU 95A HF printed on a Bambu Lab X1 filament printer (types Ma, Mb), with rigid end/base disks printed in PLA (Ni 2025)

Other print evidence (not FDM):
- Panels cast/injection moulded in Smooth-Sil 950 silicone, moulds not described as printed (type Mc, Ni 2025)

References:
- Origami-Inspired Soft Gripper with Tunable Constant Force Output (2025), arXiv:2503.01481
- Adaptive and Multi-object Grasping via Deformable Origami Modules (2025), arXiv:2511.00516

Notes. NEW FAMILY: nothing in the library passively limits force - flexure and return_strip store energy, jamming_string (blk_beaded_string) and ratchet (blk_bird_tendon_lock) stiffen but do not regulate, tip_bistable (blk_venus_flytrap) shares the snap-through idea but latches in two states instead of holding a plateau. The second reference (arXiv 2511.00516, abstract only, same group: Wang/Lefeuvre/Zou/Ni) is the parallel-module finger built on this panel: 1-DoF actuation, constant force AND constant torque per finger, and stacked multi-object pick/place - it is why this card claims multi-object use. The tag wipe is deliberate: a compliant pad that presses with a set normal force regardless of how far it travels is exactly what a wiping/scrapping head over a curved or concave surface needs, and the module also resists torsion (dedicated torsional-stiffness rig in the source). organism is honestly 'none': the seed class is compliant mechanisms/origami, and this paper cites no biological model. bio_scale_mm = print_scale_mm = the source's own panel/module sizes (32.5-43 mm tall, 62-65 mm disks) because there is no organism to measure. Both scales sit inside an FDM envelope and the material is named (TPU 95A HF, plus PLA disks), so this is the batch's most reproducible mechanism. Note the sim used 30 mm radial offset and the print 20 mm.
