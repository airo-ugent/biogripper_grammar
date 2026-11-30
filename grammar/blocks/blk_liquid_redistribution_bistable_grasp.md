---
id: blk_liquid_redistribution_bistable_grasp
name: Liquid-redistribution bistable grasp chambers
organism: None reported (three interconnected snap-through fluidic chambers; the prey
  analogue is a fish-oil bottle in the photographs)
structure: One contact chamber and two gripping chambers of the same truncated snap-through
  geometry with 2 mm walls, joined by an internal closed liquid circuit and pinched
  between two rigid printed clamping fixtures that fix the standoff between them.
  The chambers are filled with liquid only; there is no pump, reservoir or tether
  after filling.
function: Deforming the sensing chamber on first contact displaces its liquid into
  the two gripping chambers until they pop through to their expanded state and clamp
  the object, then hold it with no further energy input. Because the fixtures set
  a fixed gap, only objects within a size window can bridge them, so the gripper is
  size-selective; objects of different compliance load the sensing chamber differently
  and so get different gripping pressures.
mechanism: 'Each chamber is a bistable membrane: its pressure-volume curve must contain
  negative pressures (a strain-energy valley, hence a second stable state) and must
  enclose a finite area between the equilibrium path and the snap-through path, the
  enclosed area being the extra mechanical energy a contact must supply to fire the
  pop. Both criteria appear only above a critical wall tilt angle, so tilt is the
  one swept design variable, and a stiffer elastomer leaves the qualitative response
  intact but raises the pressure needed to trigger. Continued deformation after the
  pop pressurises the closed circuit, and the hydraulic feedback adapts force to object
  stiffness passively.'
bio_scale_mm:
- 7.5
- 35.0
print_scale_mm:
- 30.0
- 80.0
fdm_evidence:
- rigid clamping fixtures of the three-chamber gripping module, filament printed on
  a Bambu Lab X1C (filament not stated), Qin 2025
other_print_evidence:
- three silicone snap-through chambers produced by mould casting (Ecoflex 00-30, Dragon
  Skin 00-30 or Sil950; mould process not stated and not a print), Qin 2025
actuation:
- hydraulic
- passive
parameters:
- name: chamber wall thickness
  min: 2
  max: 2
  unit: mm
  note: held fixed for both chamber types; the FE mesh uses at least four elements
    through the thinnest wall.
- name: contact chamber principal dimensions
  min: 12
  max: 35
  unit: mm
  note: three constant design dimensions reported as 35, 20 and 12 mm (the symbol-to-name
    mapping was lost in the text extraction).
- name: gripping chamber principal dimensions
  min: 7.5
  max: 30
  unit: mm
  note: five constant design dimensions reported as 30, 13, 8.5, 8 and 7.5 mm, with
    upper and lower inclined surfaces kept parallel.
- name: membrane tilt angle
  min: null
  max: null
  unit: deg
  note: 'the controlling bistability parameter: the enclosed equilibrium/snap-through
    area appears only above a threshold angle and negative pressures only at one value,
    and the chosen optimum avoids over-deforming the target. Both numerals were dropped
    by the extraction, so use it as a swept parameter, not a lookup.'
- name: fixture standoff / size gate
  min: 4
  max: 10
  unit: mm
  note: preset distance between the clamping fixtures; 4 mm gives a narrow acceptance
    window, 10 mm a wider one. Objects outside the window are filtered out.
- name: chamber silicone modulus family
  min: null
  max: null
  unit: MPa
  note: Ecoflex 00-30, Dragon Skin 00-30 and Sil950 were modelled neo-Hookean from
    datasheet values; elastic modulus does not change the response shape, only the
    trigger pressure. Dragon Skin 00-30 chosen so the trigger threshold is neither
    too sensitive nor damaging.
- name: test feed tube bore
  min: 2
  max: 3
  unit: mm
  note: 3 mm OD / 2 mm ID silicone tube used for the quasi-static single-chamber characterisation
    - a bound on printed fluidic port size if this becomes a printed brick.
references:
- doi: null
  arxiv: '2511.03691'
  title: Source-Free Bistable Fluidic Gripper for Size-Selective and Stiffness-Adaptive
    Grasping
  year: 2025
  resolved: true
tags:
- grasp
- lock
- capture
- conform
- stiffen
confidence: 0.45
status: verified
restricted: false
notes: 'Overlap: nearest existing bricks are blk_anemone_sphincter_volume_trap_lock
  (volume-trapped fluid lock), blk_armadillo_osteoderm_layer_jamming / blk_beaded_string
  for the stiffness-adaptation idea, and blk_impact_latched_bistable_arch_gripper
  for contact-triggered latching. New here, and the reason to keep it: a fully closed
  liquid loop that does size-selective gating from one printed standoff number and
  stiffness-adaptive force with no sensing, which maps onto targeted sampling of media
  or debris of one size class. Only the rigid fixtures are FDM (Bambu Lab X1C); the
  bistable chambers themselves are mould-cast silicone, which is why confidence is
  capped at 0.45 - a monolithic TPU printed chamber must hold liquid pressure through
  anisotropic bonding lines and still show a negative-pressure valley, which is a
  different tolerance problem from silicone casting. print_scale_mm 30-80 mm keeps
  one chamber in the size band the source actually used (7.5-35 mm) while allowing
  a three-chamber module to span a cobot palm; bio_scale_mm carries the reported device
  size since there is no organism.'
provenance:
  query: bistable gripper
  seed: t004
  source: arxiv
  worker: t004
  batch: 2
---

# Liquid-redistribution bistable grasp chambers

Organism: None reported (three interconnected snap-through fluidic chambers; the prey analogue is a fish-oil bottle in the photographs).

Structure. One contact chamber and two gripping chambers of the same truncated snap-through geometry with 2 mm walls, joined by an internal closed liquid circuit and pinched between two rigid printed clamping fixtures that fix the standoff between them. The chambers are filled with liquid only; there is no pump, reservoir or tether after filling.

Function. Deforming the sensing chamber on first contact displaces its liquid into the two gripping chambers until they pop through to their expanded state and clamp the object, then hold it with no further energy input. Because the fixtures set a fixed gap, only objects within a size window can bridge them, so the gripper is size-selective; objects of different compliance load the sensing chamber differently and so get different gripping pressures.

Mechanism. Each chamber is a bistable membrane: its pressure-volume curve must contain negative pressures (a strain-energy valley, hence a second stable state) and must enclose a finite area between the equilibrium path and the snap-through path, the enclosed area being the extra mechanical energy a contact must supply to fire the pop. Both criteria appear only above a critical wall tilt angle, so tilt is the one swept design variable, and a stiffer elastomer leaves the qualitative response intact but raises the pressure needed to trigger. Continued deformation after the pop pressurises the closed circuit, and the hydraulic feedback adapts force to object stiffness passively.

Scale: organism 7.5 to 35 mm; proposed brick 30 to 80 mm.

FDM evidence:
- rigid clamping fixtures of the three-chamber gripping module, filament printed on a Bambu Lab X1C (filament not stated), Qin 2025

Other print evidence (not FDM):
- three silicone snap-through chambers produced by mould casting (Ecoflex 00-30, Dragon Skin 00-30 or Sil950; mould process not stated and not a print), Qin 2025

References:
- Source-Free Bistable Fluidic Gripper for Size-Selective and Stiffness-Adaptive Grasping (2025), arXiv:2511.03691

Notes. Overlap: nearest existing bricks are blk_anemone_sphincter_volume_trap_lock (volume-trapped fluid lock), blk_armadillo_osteoderm_layer_jamming / blk_beaded_string for the stiffness-adaptation idea, and blk_impact_latched_bistable_arch_gripper for contact-triggered latching. New here, and the reason to keep it: a fully closed liquid loop that does size-selective gating from one printed standoff number and stiffness-adaptive force with no sensing, which maps onto targeted sampling of media or debris of one size class. Only the rigid fixtures are FDM (Bambu Lab X1C); the bistable chambers themselves are mould-cast silicone, which is why confidence is capped at 0.45 - a monolithic TPU printed chamber must hold liquid pressure through anisotropic bonding lines and still show a negative-pressure valley, which is a different tolerance problem from silicone casting. print_scale_mm 30-80 mm keeps one chamber in the size band the source actually used (7.5-35 mm) while allowing a three-chamber module to span a cobot palm; bio_scale_mm carries the reported device size since there is no organism.
