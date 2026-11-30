---
id: blk_venus_flytrap_bistable_snapping_lobe
name: Venus flytrap bistable snapping lobe
organism: Dionaea muscipula (Venus flytrap)
structure: Two bi-axially curved leaf lobes joined at a stiff midrib and held open
  in a prestressed concave shape, thicker near the midrib and thinning toward the
  lobe edge. The printed copies are single-material shells 0.9-1.3 mm thick, one traced
  from the simulated lobe curvature and one abstracted onto an ellipsoid surface with
  a stabilising rib along the lower edge.
function: After two trigger-hair deflections within about 20 s the lobes invert from
  concave to convex in 100-500 ms and catch prey, then hold it with no further energy
  input. Reopening after a failed capture is a separate, much slower growth process
  taking roughly half a day to days.
mechanism: Both open and closed curvatures are low-energy states of the doubly curved
  shell, so the trap sits ready-to-snap and only the last few percent of turgor-driven
  strain has to cross the buckling barrier. Stored prestress is then released as elastic
  energy, giving a millisecond snap that hydraulic cell expansion alone could never
  produce. Reopening follows a different strain path than closure, and only the more
  slender (long versus thick) traps snap in both directions.
bio_scale_mm:
- 30.0
- 45.0
print_scale_mm:
- 25.0
- 60.0
fdm_evidence:
- Bistable concave-convex lobe demonstrators (simplified-geometry and abstracted-trap-lobe
  designs, constant and tapered wall) in TPE filament Fiberflex 40D on a Prusa MK4
  FDM printer, Wermelink 2025
other_print_evidence: []
actuation:
- passive
- pneumatic
parameters:
- name: lobe_length_mm
  min: 30
  max: 45
  unit: mm
  note: biological trap lengths reported as up to 3 cm (smooth reopening) and up to
    4.5 cm (can snap open as well)
- name: wall_thickness_mm
  min: 0.9
  max: 1.3
  unit: mm
  note: 'printed bistable range: 0.93 mm constant, or 0.90 mm at the tip tapering
    to 1.30 mm at the base'
- name: thickness_taper_ratio_tip_to_base
  min: 0.69
  max: 1.0
  unit: ratio
  note: 1.0 is the constant-thickness control; 0.90/1.30 mimics the midrib-to-edge
    gradient of the lobe
- name: snap_closure_time_ms
  min: 100
  max: 500
  unit: ms
  note: biological closure; the printed lobes snap but the paper reports no printed
    closure time in the excerpt
- name: nozzle_diameter_mm
  min: 0.6
  max: 0.6
  unit: mm
  note: print setting used for the bistable TPE lobes
- name: layer_height_mm
  min: 0.2
  max: 0.2
  unit: mm
  note: print setting; achieved thickness varied by about 0.05 mm over the concave
    shell because of z-resolution
- name: perimeter_count
  min: 3
  max: 3
  unit: count
  note: wall built from 3 perimeters, printed concave side down with supports and
    ironing on
- name: prestress_set_print_state
  min: 1
  max: 1
  unit: binary
  note: lobes were printed in the snapped state and mechanically loaded into the ready-to-snap
    state; 1 = print in the closed/convex state
references:
- doi: 10.1007/978-3-032-07448-5_16
  arxiv: '2511.01350'
  title: 'Model to Model: Understanding the Venus Flytrap Snapping Mechanism and Transferring
    it to a 3D-printed Bistable Soft Robotic Demonstrator'
  year: 2025
  resolved: true
tags:
- grasp
- lock
- capture
- conform
confidence: 0.75
status: verified
restricted: false
notes: 'OVERLAP: same organism and same bistability as the promoted card blk_venus_flytrap
  and the available brick tip_bistable. What this card adds is the printed recipe
  and the failure mode: a single-material FDM lobe in 40D TPE is only bistable when
  the wall is made thicker than the biological proportion (their bio-proportional
  preliminary models were not bistable), so a template must decouple wall thickness
  from planform and taper 0.90->1.30 mm, print convex/snap-set with supports, and
  add an edge rib. print_scale_mm [25,60] is my proposal for one lobe acting as a
  fast fingertip (two lobes make a gripper), chosen to keep the biological 30-45 mm
  trap at roughly fingertip size while leaving thickness free to be tuned. actuation:
  passive because the printed lobe is preloaded and releases by snap-through; pneumatic
  is the conventional artificial-Venus-flytrap drive the source cites (with the drawback
  of a bulky permanent gas supply) rather than something they printed. DOUBT: 4-page
  conference paper, only two demonstrators, no grasp force or cycle count; planform
  dimensions of the printed lobes are inside Fig. 2 and are not in the text I could
  read. The trap-mechanics numbers I quote (20% inner-layer contraction, DIC strain
  maps) are attributed inside this paper to Sachse et al. and Durak et al., which
  I did not read, so cite those originals only after fetching them.'
provenance:
  query: bistable compliant mechanism gripper 3D printed
  seed: s030
  source: s2
  worker: s030
  batch: 1
---

# Venus flytrap bistable snapping lobe

Organism: Dionaea muscipula (Venus flytrap).

Structure. Two bi-axially curved leaf lobes joined at a stiff midrib and held open in a prestressed concave shape, thicker near the midrib and thinning toward the lobe edge. The printed copies are single-material shells 0.9-1.3 mm thick, one traced from the simulated lobe curvature and one abstracted onto an ellipsoid surface with a stabilising rib along the lower edge.

Function. After two trigger-hair deflections within about 20 s the lobes invert from concave to convex in 100-500 ms and catch prey, then hold it with no further energy input. Reopening after a failed capture is a separate, much slower growth process taking roughly half a day to days.

Mechanism. Both open and closed curvatures are low-energy states of the doubly curved shell, so the trap sits ready-to-snap and only the last few percent of turgor-driven strain has to cross the buckling barrier. Stored prestress is then released as elastic energy, giving a millisecond snap that hydraulic cell expansion alone could never produce. Reopening follows a different strain path than closure, and only the more slender (long versus thick) traps snap in both directions.

Scale: organism 30 to 45 mm; proposed brick 25 to 60 mm.

FDM evidence:
- Bistable concave-convex lobe demonstrators (simplified-geometry and abstracted-trap-lobe designs, constant and tapered wall) in TPE filament Fiberflex 40D on a Prusa MK4 FDM printer, Wermelink 2025

References:
- Model to Model: Understanding the Venus Flytrap Snapping Mechanism and Transferring it to a 3D-printed Bistable Soft Robotic Demonstrator (2025), doi:10.1007/978-3-032-07448-5_16

Notes. OVERLAP: same organism and same bistability as the promoted card blk_venus_flytrap and the available brick tip_bistable. What this card adds is the printed recipe and the failure mode: a single-material FDM lobe in 40D TPE is only bistable when the wall is made thicker than the biological proportion (their bio-proportional preliminary models were not bistable), so a template must decouple wall thickness from planform and taper 0.90->1.30 mm, print convex/snap-set with supports, and add an edge rib. print_scale_mm [25,60] is my proposal for one lobe acting as a fast fingertip (two lobes make a gripper), chosen to keep the biological 30-45 mm trap at roughly fingertip size while leaving thickness free to be tuned. actuation: passive because the printed lobe is preloaded and releases by snap-through; pneumatic is the conventional artificial-Venus-flytrap drive the source cites (with the drawback of a bulky permanent gas supply) rather than something they printed. DOUBT: 4-page conference paper, only two demonstrators, no grasp force or cycle count; planform dimensions of the printed lobes are inside Fig. 2 and are not in the text I could read. The trap-mechanics numbers I quote (20% inner-layer contraction, DIC strain maps) are attributed inside this paper to Sachse et al. and Durak et al., which I did not read, so cite those originals only after fetching them.
