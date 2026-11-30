---
id: blk_major_ampullate_spinning_duct_brake
name: Major ampullate spinning duct brake
organism: Orbiculariae (Larinioides cornutus, Latrodectus hesperus, Achaearanea tepidariorum)
  and other entelegyne spiders
structure: Liquid silk dope stored in the ampulla passes a constriction - a brake
  or valve - in the spinning duct before exiting through the spigot as solid fiber;
  orbicularian spiders have a more complex duct valve than RTA-clade or haplogyne
  spiders, which is why they are less dependent on external spinning conditions. Boutry
  et al. treat the valve qualitatively and give no dimensions for duct, valve or spigot.
function: 'The valve sets the friction force and speed on the emerging fiber: spiders
  apply high friction when the dragline is pulled off forcibly and little when they
  walk or drop, and the silk from those three modes differs measurably in yield stress,
  yield strain, extensibility and toughness. It is how one animal pays out a tensioned
  filament whose properties it can retune stroke by stroke.'
mechanism: Friction on the still-plastic fiber near the exit orients the molecules,
  so a faster draw or a tighter brake gives a stiffer, stronger, less extensible thread;
  a falling spider modulates the same brake continuously as its speed rises, which
  is how one line is spun soft at the start of a drop and hard at the end. The transferable
  function for a gripper is a passive pinch that tensions a cord, ribbon or nonwoven
  strip as it is paid out, with drag rising automatically with pull speed and pinch
  tightness as the one tuning knob. Geometrically that is a compliant slit, so the
  same block can act as a media brake on the payout stroke and a hold-down on the
  wipe stroke without a controller.
bio_scale_mm:
- 0.05
- 2.0
print_scale_mm:
- 25.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
parameters:
- name: payout_speed
  min: 10
  max: 90
  unit: mm/s
  note: 0.01 m/s forcible reeling and 0.04-0.09 m/s for dropping lines (P. viridans
    about 0.05 m/s steady, L. cornutus 0.09 falling to under 0.04 m/s), Boutry 2011
- name: brake_constriction_ratio
  min: 0.6
  max: 0.9
  unit: '-'
  note: 'our proposal, not in source: slit width over media diameter, the knob that
    plays the role of the duct valve'
- name: slit_taper_angle
  min: 5
  max: 15
  unit: deg
  note: 'our proposal, not in source: taper that makes the pinch self-tighten with
    pull'
- name: media_diameter
  min: 0.5
  max: 5
  unit: mm
  note: our working range for cleaning cord and ribbon media; the paper measured silk
    diameters but the values lie outside the fetched text window
references:
- doi: 10.1371/journal.pone.0022467
  arxiv: null
  title: Plasticity in Major Ampullate Silk Production in Relation to Spider Phylogeny
    and Ecology
  year: 2011
  resolved: true
tags:
- wipe
- clean
confidence: 0.45
status: verified
restricted: false
notes: 'Weakest biological transfer in the set: part of the animal''s mechanism is
  friction-induced orientation of a solidifying dope, which no printed brick can reproduce,
  so only the tension-and-meter half of the function transfers and confidence is set
  accordingly. bio_scale_mm is our estimate, not a source figure - Boutry et al. report
  no dimensions for the duct, valve or spigot, so the value is offered only to mark
  the microscopic scale of the functional unit and should be treated as unverified.
  The self-tightening tapered slit, the constriction ratio and the taper angle are
  our design, not from the source; the only source-side numbers are the payout speeds.
  Overlaps two non-biological library bricks: spool (media payout, family actuator)
  and route (tendon routing, family tendon) - a media brake is the missing tensioning
  element next to spool, and the geometry is the same cord-through-a-friction-slit
  as route, so the curator may prefer to attach this reference to spool rather than
  promote a new brick. Only qualitative direction of the property changes is quoted
  because Table 1''s numbers fall outside the 20000-character full-text window.'
provenance:
  query: spider silk handling leg combs
  seed: s186
  source: openalex
  worker: s186
  batch: 1
---

# Major ampullate spinning duct brake

Organism: Orbiculariae (Larinioides cornutus, Latrodectus hesperus, Achaearanea tepidariorum) and other entelegyne spiders.

Structure. Liquid silk dope stored in the ampulla passes a constriction - a brake or valve - in the spinning duct before exiting through the spigot as solid fiber; orbicularian spiders have a more complex duct valve than RTA-clade or haplogyne spiders, which is why they are less dependent on external spinning conditions. Boutry et al. treat the valve qualitatively and give no dimensions for duct, valve or spigot.

Function. The valve sets the friction force and speed on the emerging fiber: spiders apply high friction when the dragline is pulled off forcibly and little when they walk or drop, and the silk from those three modes differs measurably in yield stress, yield strain, extensibility and toughness. It is how one animal pays out a tensioned filament whose properties it can retune stroke by stroke.

Mechanism. Friction on the still-plastic fiber near the exit orients the molecules, so a faster draw or a tighter brake gives a stiffer, stronger, less extensible thread; a falling spider modulates the same brake continuously as its speed rises, which is how one line is spun soft at the start of a drop and hard at the end. The transferable function for a gripper is a passive pinch that tensions a cord, ribbon or nonwoven strip as it is paid out, with drag rising automatically with pull speed and pinch tightness as the one tuning knob. Geometrically that is a compliant slit, so the same block can act as a media brake on the payout stroke and a hold-down on the wipe stroke without a controller.

Scale: organism 0.05 to 2 mm; proposed brick 25 to 60 mm.

References:
- Plasticity in Major Ampullate Silk Production in Relation to Spider Phylogeny and Ecology (2011), doi:10.1371/journal.pone.0022467

Notes. Weakest biological transfer in the set: part of the animal's mechanism is friction-induced orientation of a solidifying dope, which no printed brick can reproduce, so only the tension-and-meter half of the function transfers and confidence is set accordingly. bio_scale_mm is our estimate, not a source figure - Boutry et al. report no dimensions for the duct, valve or spigot, so the value is offered only to mark the microscopic scale of the functional unit and should be treated as unverified. The self-tightening tapered slit, the constriction ratio and the taper angle are our design, not from the source; the only source-side numbers are the payout speeds. Overlaps two non-biological library bricks: spool (media payout, family actuator) and route (tendon routing, family tendon) - a media brake is the missing tensioning element next to spool, and the geometry is the same cord-through-a-friction-slit as route, so the curator may prefer to attach this reference to spool rather than promote a new brick. Only qualitative direction of the property changes is quoted because Table 1's numbers fall outside the 20000-character full-text window.
