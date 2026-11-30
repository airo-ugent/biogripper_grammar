---
id: blk_ratcheting_tether_cleat_for_pretension
name: Ratcheting tether cleat for pretension
organism: none in these sources (cable cleat; the nearest biological analogue is the
  avian digital tendon lock, blk_bird_tendon_lock)
structure: A spooled dial or one-way cleat mounted in the printed palm along the flexor
  line path, with non-elastic cords threaded through it and anchored at the finger
  tips, and hook-and-loop straps plus metal snap screws closing the rest of the loop
  back to the body.
function: Sets and holds the slack of each finger tendon after assembly without tools,
  so the resting pose and the force at full closure are adjustable in the field; a
  motorised partial-hand device adds a matching locking stage so a set grip survives
  without continuous power.
mechanism: The cleat advances in one direction and catches, trimming cord length in
  small steps, so every finger takes up the same preload and the tether stays tensioned
  with no power. Pretension pulls the fingers to their slight-flexion rest before
  an object is met, which is what makes an underactuated hand close evenly instead
  of collapsing asymmetrically; the holding path is a mechanical catch plus friction
  on the cord.
bio_scale_mm:
- 70.0
- 83.0
print_scale_mm:
- 10.0
- 40.0
fdm_evidence:
- Cyborg Beast palm and finger assembly housing a dial tensioner and tension-balance
  system over 1 mm nylon and 1.5 mm elastic cords, PLA and ABS printed on a Makerbot
  Replicator 2X and an Ultimaker 2, Zuniga 2015
other_print_evidence:
- parametric body-powered hand with a tool-free cable-adjusting system for the finger
  tendons, 3D printed, process not stated, Bustamante 2018
- hybrid-actuation partial-hand prosthesis with a locking system and a pretension
  system, 3D printed, process not stated, Raduica 2024
actuation:
- passive
- tendon
parameters:
- name: flexor_cord_diameter
  min: 1.0
  max: 1.5
  unit: mm
  note: non-elastic 1 mm lift cord and 1.5 mm elastic return cord, both running through
    the tensioner
- name: actuation_tension
  min: 22.0
  max: 30.0
  unit: N
  note: tension the printed cable and structure carry in a voluntary-closing hand,
    i.e. the load a cleat must hold
- name: grasp_force
  min: 2.8
  max: 2.8
  unit: kgf
  note: grasp force of the printed hand that adds locking plus pretension on its tendons,
    6 V at 600 mA
- name: adjustment_steps
  min: null
  max: null
  unit: count
  note: not reported; a printed ratchet pitch of 0.5-1.0 mm per tooth is my proposal
    for cord trim
- name: tool_free_adjustment
  min: null
  max: null
  unit: boolean
  note: the parametric design claims tool-free tensioning; record as a template switch,
    not a dimension
- name: assembly_time
  min: 2.5
  max: 2.5
  unit: h
  note: whole printed hand, a proxy for how much a built-in cleat saves versus re-tying
    cords
- name: build_cost
  min: 19.0
  max: 50.0
  unit: USD
  note: material cost of printed body-powered hands, the cheapest route to a field-serviceable
    tendon loop
- name: strap_fastener
  min: null
  max: null
  unit: mm
  note: Chicago screws of various sizes plus hook-and-loop; a printed brick would
    mould its own eyelets instead
references:
- doi: 10.1186/s13104-015-0971-9
  arxiv: null
  title: 'Cyborg beast: a low-cost 3d-printed prosthetic hand for children with upper-limb
    differences'
  year: 2015
  resolved: true
- doi: 10.1109/bibe.2018.00022
  arxiv: null
  title: A Parametric 3D-Printed Body-Powered Hand Prosthesis Based on the Four-Bar
    Linkage Mechanism
  year: 2018
  resolved: true
- doi: 10.3390/app14198929
  arxiv: null
  title: Development of a Low-Cost 3D-Printed Upper Limb Prosthetic Device with Hybrid
    Actuation for Partial Hand Amputees
  year: 2024
  resolved: true
- doi: 10.3389/frobt.2020.594196
  arxiv: null
  title: Suitability of the Openly Accessible 3D Printed Prosthetic Hands for War-Wounded
    Children
  year: 2021
  resolved: true
tags:
- lock
- grasp
- stiffen
confidence: 0.7
status: verified
restricted: false
notes: 'Flagged honestly as a non-biological mechanism: none of these sources names
  an organism, so organism says ''none'' rather than inventing one, and the only bio
  relative is the avian tendon lock already promoted as blk_bird_tendon_lock. Read
  it as an engineering source card for the spool brick, which has no source card,
  and as a possible merge with ratchet for the locking half. The cleats themselves
  are commercial in the evidence (a Boa Mid power reel M3 in the printed hand), so
  no source printed the pawl - the prints are the palm and line path that house it,
  and I list them under that framing. bio_scale_mm [70, 83] is the reported palm width
  (70.0 +/- 12.0 mm) and the hand breadth a comparison hand was scaled to (83 mm);
  print_scale_mm [10, 40] is my choice for a cleat block that fits one gripper palm
  sector and stays above the 5 mm FDM floor. Confidence is set by the holding element
  being unprinted and by cord slip in PETG teeth being the likely failure mode; the
  22-30 N working tension is the number to design the catch against. Task relevance:
  pretension and lock are what let a held cloth or a spatula keep its grip through
  a brush station pass with zero holding power (I1-I4 under contact disturbance).'
provenance:
  query: 3D printed prosthetic hand body-powered
  seed: s201
  source: s2
  worker: s201
  batch: 1
---

# Ratcheting tether cleat for pretension

Organism: none in these sources (cable cleat; the nearest biological analogue is the avian digital tendon lock, blk_bird_tendon_lock).

Structure. A spooled dial or one-way cleat mounted in the printed palm along the flexor line path, with non-elastic cords threaded through it and anchored at the finger tips, and hook-and-loop straps plus metal snap screws closing the rest of the loop back to the body.

Function. Sets and holds the slack of each finger tendon after assembly without tools, so the resting pose and the force at full closure are adjustable in the field; a motorised partial-hand device adds a matching locking stage so a set grip survives without continuous power.

Mechanism. The cleat advances in one direction and catches, trimming cord length in small steps, so every finger takes up the same preload and the tether stays tensioned with no power. Pretension pulls the fingers to their slight-flexion rest before an object is met, which is what makes an underactuated hand close evenly instead of collapsing asymmetrically; the holding path is a mechanical catch plus friction on the cord.

Scale: organism 70 to 83 mm; proposed brick 10 to 40 mm.

FDM evidence:
- Cyborg Beast palm and finger assembly housing a dial tensioner and tension-balance system over 1 mm nylon and 1.5 mm elastic cords, PLA and ABS printed on a Makerbot Replicator 2X and an Ultimaker 2, Zuniga 2015

Other print evidence (not FDM):
- parametric body-powered hand with a tool-free cable-adjusting system for the finger tendons, 3D printed, process not stated, Bustamante 2018
- hybrid-actuation partial-hand prosthesis with a locking system and a pretension system, 3D printed, process not stated, Raduica 2024

References:
- Cyborg beast: a low-cost 3d-printed prosthetic hand for children with upper-limb differences (2015), doi:10.1186/s13104-015-0971-9
- A Parametric 3D-Printed Body-Powered Hand Prosthesis Based on the Four-Bar Linkage Mechanism (2018), doi:10.1109/bibe.2018.00022
- Development of a Low-Cost 3D-Printed Upper Limb Prosthetic Device with Hybrid Actuation for Partial Hand Amputees (2024), doi:10.3390/app14198929
- Suitability of the Openly Accessible 3D Printed Prosthetic Hands for War-Wounded Children (2021), doi:10.3389/frobt.2020.594196

Notes. Flagged honestly as a non-biological mechanism: none of these sources names an organism, so organism says 'none' rather than inventing one, and the only bio relative is the avian tendon lock already promoted as blk_bird_tendon_lock. Read it as an engineering source card for the spool brick, which has no source card, and as a possible merge with ratchet for the locking half. The cleats themselves are commercial in the evidence (a Boa Mid power reel M3 in the printed hand), so no source printed the pawl - the prints are the palm and line path that house it, and I list them under that framing. bio_scale_mm [70, 83] is the reported palm width (70.0 +/- 12.0 mm) and the hand breadth a comparison hand was scaled to (83 mm); print_scale_mm [10, 40] is my choice for a cleat block that fits one gripper palm sector and stays above the 5 mm FDM floor. Confidence is set by the holding element being unprinted and by cord slip in PETG teeth being the likely failure mode; the 22-30 N working tension is the number to design the catch against. Task relevance: pretension and lock are what let a held cloth or a spatula keep its grip through a brush station pass with zero holding power (I1-I4 under contact disturbance).
