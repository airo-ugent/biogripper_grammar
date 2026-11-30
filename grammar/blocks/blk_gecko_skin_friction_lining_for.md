---
id: blk_gecko_skin_friction_lining_for
name: Gecko-skin friction lining for enveloping grasp
organism: Gekkonidae (gecko setae) as the surface pattern, applied inside a fingerless
  elastomeric gripper
structure: A soft cylindrical accordion wall containing coupled parallel fluidic channels
  fed from a single port, with its interior surface patterned with a gecko-like microstructured
  skin and an optional sealing lip at the rim.
function: Wraps objects of very different shapes, sizes and poses without any fingers
  and then holds them by lining friction rather than pinch force - reported to lift
  objects weighing up to 20 N, gentle enough to carry eggs, and able to expand into
  an opening or orifice to capture handled objects. No organism dimensions are given;
  the biological premise is only that a setal field multiplies real contact area and
  therefore friction.
mechanism: Inflation opens the orifice to receive the object and deflation closes
  it, so the wall itself supplies the wrapping normal force from one pressure line.
  The gecko-like interior pattern raises the real contact area and interlocking of
  the lining against the object, so a modest wrap force carries a large tangential
  load without a vacuum seal. A wall-buckling mechanism caps the grasping force, which
  is what protects fragile contents; the lip variant instead seals and generates suction,
  which is a different mechanism class.
bio_scale_mm:
- 3.0
- 40.0
print_scale_mm:
- 40.0
- 100.0
fdm_evidence: []
other_print_evidence:
- 'Fingerless accordion gripper with gecko-like interior skin: the abstract states
  the device''s design and fabrication but the text available to me names no process,
  so the print route is unstated, Hao 2019 (arXiv 1912.06753)'
actuation:
- pneumatic
- hydraulic
parameters:
- name: interior lining patch side
  min: 20
  max: 60
  unit: mm
  note: proposed tile of patterned liner that a brick would carry
- name: liner feature pitch
  min: 0.5
  max: 3
  unit: mm
  note: coarse stand-in for setae; sits at the practical FDM floor rather than the
    100 µm of the cast skins
- name: liner feature height
  min: 0.3
  max: 2
  unit: mm
  note: proposed; directional rake toward the closing direction
- name: enveloping cavity diameter
  min: 30
  max: 120
  unit: mm
  note: proposed operating envelope for a cobot-scale fingerless head
- name: accordion wall thickness
  min: 1
  max: 3
  unit: mm
  note: proposed; sets the buckling limit that protects fragile objects
- name: coupled fluidic channels per wall
  min: 2
  max: 6
  unit: count
  note: proposed; source states parallel channels driven from a single port
- name: single supply pressure
  min: 0
  max: 250
  unit: kPa
  note: no value in the abstract read; range is my proposal for one port
- name: lift capacity
  min: 20
  max: 20
  unit: N
  note: not geometric; the benchmark the patterned lining is credited with
references:
- doi: null
  arxiv: '1912.06753'
  title: 'A Multimodal, Enveloping Soft Gripper: Shape Conformation, Bioinspired Adhesion,
    and Expansion-Driven Suction'
  year: 2019
  resolved: true
tags:
- grasp
- wrap
- conform
- adhere
- capture
confidence: 0.5
status: verified
restricted: false
notes: 'OVERLAP: the surface itself repeats blk_gecko_setal_dry_adhesion_cast_skin
  and blk_gecko_setal_fibrillar_array; the new content is the placement - an adhesive/friction
  liner patterned on the inside of a wrapping cavity instead of on a flat fingertip
  - which is a brick family the library does not yet carry, plus the coupling of that
  liner to buckling-limited wrap force (see blk_buckling_planta_adaptive_finger, blk_kirigami_stretch_relief_skin_wrap).
  EVIDENCE CAVEAT: I only had this hit''s abstract (no text_file was provided), so
  the actuation, channel and wall parameters are my proposals and the 20 N figure
  is the only number I can attribute. The suction-lip and expansion-into-an-orifice
  modes of the same device belong to other mechanism classes and should not be folded
  into an adhesion brick. SCALE CAVEAT: bio_scale_mm is a scout estimate for the liner
  patch, not a source-reported organism size. No FDM evidence: nothing in the material
  available to me states a filament print, and an airtight fluidic wall printed in
  TPU is the main risk to confidence.'
provenance:
  query: gecko adhesive gripper
  seed: r121
  source: arxiv
  worker: r121
  batch: 2
---

# Gecko-skin friction lining for enveloping grasp

Organism: Gekkonidae (gecko setae) as the surface pattern, applied inside a fingerless elastomeric gripper.

Structure. A soft cylindrical accordion wall containing coupled parallel fluidic channels fed from a single port, with its interior surface patterned with a gecko-like microstructured skin and an optional sealing lip at the rim.

Function. Wraps objects of very different shapes, sizes and poses without any fingers and then holds them by lining friction rather than pinch force - reported to lift objects weighing up to 20 N, gentle enough to carry eggs, and able to expand into an opening or orifice to capture handled objects. No organism dimensions are given; the biological premise is only that a setal field multiplies real contact area and therefore friction.

Mechanism. Inflation opens the orifice to receive the object and deflation closes it, so the wall itself supplies the wrapping normal force from one pressure line. The gecko-like interior pattern raises the real contact area and interlocking of the lining against the object, so a modest wrap force carries a large tangential load without a vacuum seal. A wall-buckling mechanism caps the grasping force, which is what protects fragile contents; the lip variant instead seals and generates suction, which is a different mechanism class.

Scale: organism 3 to 40 mm; proposed brick 40 to 100 mm.

Other print evidence (not FDM):
- Fingerless accordion gripper with gecko-like interior skin: the abstract states the device's design and fabrication but the text available to me names no process, so the print route is unstated, Hao 2019 (arXiv 1912.06753)

References:
- A Multimodal, Enveloping Soft Gripper: Shape Conformation, Bioinspired Adhesion, and Expansion-Driven Suction (2019), arXiv:1912.06753

Notes. OVERLAP: the surface itself repeats blk_gecko_setal_dry_adhesion_cast_skin and blk_gecko_setal_fibrillar_array; the new content is the placement - an adhesive/friction liner patterned on the inside of a wrapping cavity instead of on a flat fingertip - which is a brick family the library does not yet carry, plus the coupling of that liner to buckling-limited wrap force (see blk_buckling_planta_adaptive_finger, blk_kirigami_stretch_relief_skin_wrap). EVIDENCE CAVEAT: I only had this hit's abstract (no text_file was provided), so the actuation, channel and wall parameters are my proposals and the 20 N figure is the only number I can attribute. The suction-lip and expansion-into-an-orifice modes of the same device belong to other mechanism classes and should not be folded into an adhesion brick. SCALE CAVEAT: bio_scale_mm is a scout estimate for the liner patch, not a source-reported organism size. No FDM evidence: nothing in the material available to me states a filament print, and an airtight fluidic wall printed in TPU is the main risk to confidence.
