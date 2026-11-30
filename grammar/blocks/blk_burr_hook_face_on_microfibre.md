---
id: blk_burr_hook_face_on_microfibre
name: Burr hook face on microfibre
organism: Arctium spp. (burdock), dried burr head bracts
structure: A burr head carries many stiff, inward-curving bract tips, each a tapered
  shaft ending in a closed hooked beak that springs back after being pushed aside.
  The seed sources give no burr anatomy; this is the generic hook-and-loop form that
  the Heliyon review lists as a fabric-gripping technology alongside needles.
function: 'The burr is carried off in fur or wool: each hook holds only a few fibre
  loops, so load is shared across hundreds of them, and the burr detaches by peeling
  rather than by a straight pull. For a gripper this is a one-way, vacuum-free grip
  on a fibrous counter-surface.'
mechanism: A free fibre end or yarn loop slides over the compliant back of the hook
  and drops into the beak, where the closed tip blocks normal withdrawal; pull-out
  then requires shear or a peel that rolls the loop off the tip. The compressed non-woven
  parts the review targets have 'an extremely rough surface with many loose fibers',
  i.e. an abundant supply of free fibre ends for hooks to catch, and the dry plies
  handled in the composite papers are only 0.11 to 0.20 mm thick, so the hook must
  be sized against loop height rather than against ply area.
bio_scale_mm:
- 8.0
- 15.0
print_scale_mm:
- 25.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- host_jaw
- passive
parameters:
- name: hook_height_mm
  min: 0.4
  max: 1.5
  unit: mm
  note: proposed, not measured; must stand clear of the loop field, which sits on
    a 0.11-0.20 mm ply (Alebooyeh 2026 Table 1)
- name: hook_pitch_mm
  min: 0.8
  max: 2.5
  unit: mm
  note: proposed; roughly two nozzle diameters apart so single-extrusion TPU hooks
    survive the peel
- name: tip_opening_mm
  min: 0.2
  max: 0.8
  unit: mm
  note: proposed gap between beak and shaft; smaller catches finer filament loops
    but clogs with loose fibres
- name: beak_curvature_radius_mm
  min: 0.3
  max: 0.9
  unit: mm
  note: proposed
- name: base_wall_mm
  min: 0.8
  max: 1.6
  unit: mm
  note: proposed TPU skin the hooks are printed off
- name: patch_side_mm
  min: 25
  max: 60
  unit: mm
  note: proposed fingertip hook patch; 60 mm square matches the ~38 cm2 contact face
    of the printed fabric gripper in Alebooyeh 2026
- name: release_peel_angle_deg
  min: 90
  max: 180
  unit: deg
  note: proposed release stroke; a straight pull-off instead of a peel is what overloads
    individual hooks
- name: counterface_loop_thickness_mm
  min: 0.11
  max: 0.2
  unit: mm
  note: 'measured ply thicknesses from Alebooyeh 2026 Table 1: microfiber 0.11, polyester
    0.14, cotton 0.18, carbon fabric 0.20 mm'
references:
- doi: 10.1016/j.heliyon.2024.e40387
  arxiv: null
  title: A systematic review of developments in gripper technologies for rigid fabric
    parts
  year: 2024
  resolved: true
- doi: 10.1007/978-3-032-16889-4_80
  arxiv: null
  title: A Prototype System Integration Solution for Limp Fabric Handling Utilizing
    Reconfigurable and Scalable Grippers
  year: 2026
  resolved: true
tags:
- grasp
- adhere
- lock
- capture
confidence: 0.55
status: verified
restricted: false
notes: 'No FDM evidence: nothing in this seed printed a hook face, so by the batch
  rule both evidence lists stay empty and this class verdict is ''hooks need their
  own search term''. Overlaps pad_microspine (hinged microspine array, squirrel claw
  asperity hook lock, independently sprung hook cassette); the difference is scale
  and compliance - pad_microspine is a 4-10 mm pitched hinged or steel-insert spine,
  this is a sub-millimetre unhinged TPU hook density on a loop field, and it would
  live as a face variant of pad_tread/pad_plain rather than a new spine brick. bio_scale_mm
  [8, 15] is the well-known burr head diameter, an estimate, not a value reported
  in these sources; every hook dimension above is a design proposal derived from the
  measured 0.11-0.20 mm ply thicknesses, not a measurement. The only support in the
  sources is categorical: the Heliyon review lists Velcro among technologies documented
  for fabrics and porous objects (citing Fantoni et al.) and states needles are used
  ''regardless of their tendency to do surface damage'', which is the argument for
  hooks that do not pierce. No hook peel or shear force in newtons is reported anywhere
  in this seed, and no cleaning/removal fraction either. FDM printability risk: a
  0.2-0.8 mm beak opening is at or below single-extrusion resolution, so expect printed
  hooks to be blunter than burr hooks and to need a softer counter-face (terry or
  microfibre sleeve) rather than bare carbon fabric. No embedded instructions found
  in the fetched texts.'
provenance:
  query: needle gripper composite fabric handling
  seed: h009
  source: openalex
  worker: h009
  batch: 4
---

# Burr hook face on microfibre

Organism: Arctium spp. (burdock), dried burr head bracts.

Structure. A burr head carries many stiff, inward-curving bract tips, each a tapered shaft ending in a closed hooked beak that springs back after being pushed aside. The seed sources give no burr anatomy; this is the generic hook-and-loop form that the Heliyon review lists as a fabric-gripping technology alongside needles.

Function. The burr is carried off in fur or wool: each hook holds only a few fibre loops, so load is shared across hundreds of them, and the burr detaches by peeling rather than by a straight pull. For a gripper this is a one-way, vacuum-free grip on a fibrous counter-surface.

Mechanism. A free fibre end or yarn loop slides over the compliant back of the hook and drops into the beak, where the closed tip blocks normal withdrawal; pull-out then requires shear or a peel that rolls the loop off the tip. The compressed non-woven parts the review targets have 'an extremely rough surface with many loose fibers', i.e. an abundant supply of free fibre ends for hooks to catch, and the dry plies handled in the composite papers are only 0.11 to 0.20 mm thick, so the hook must be sized against loop height rather than against ply area.

Scale: organism 8 to 15 mm; proposed brick 25 to 60 mm.

References:
- A systematic review of developments in gripper technologies for rigid fabric parts (2024), doi:10.1016/j.heliyon.2024.e40387
- A Prototype System Integration Solution for Limp Fabric Handling Utilizing Reconfigurable and Scalable Grippers (2026), doi:10.1007/978-3-032-16889-4_80

Notes. No FDM evidence: nothing in this seed printed a hook face, so by the batch rule both evidence lists stay empty and this class verdict is 'hooks need their own search term'. Overlaps pad_microspine (hinged microspine array, squirrel claw asperity hook lock, independently sprung hook cassette); the difference is scale and compliance - pad_microspine is a 4-10 mm pitched hinged or steel-insert spine, this is a sub-millimetre unhinged TPU hook density on a loop field, and it would live as a face variant of pad_tread/pad_plain rather than a new spine brick. bio_scale_mm [8, 15] is the well-known burr head diameter, an estimate, not a value reported in these sources; every hook dimension above is a design proposal derived from the measured 0.11-0.20 mm ply thicknesses, not a measurement. The only support in the sources is categorical: the Heliyon review lists Velcro among technologies documented for fabrics and porous objects (citing Fantoni et al.) and states needles are used 'regardless of their tendency to do surface damage', which is the argument for hooks that do not pierce. No hook peel or shear force in newtons is reported anywhere in this seed, and no cleaning/removal fraction either. FDM printability risk: a 0.2-0.8 mm beak opening is at or below single-extrusion resolution, so expect printed hooks to be blunter than burr hooks and to need a softer counter-face (terry or microfibre sleeve) rather than bare carbon fabric. No embedded instructions found in the fetched texts.
