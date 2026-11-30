---
id: blk_ingressive_pin_face_for_porous_fabric
name: Ingressive pin face for porous fabric
organism: none - gripper-jaw ingressive face (rigid pin/hackle plate rooted in a soft
  pad, on a cobot fingertip)
structure: A replaceable jaw-face insert carrying a coarse array of stiff, slightly
  inclined pins or barbed teeth 1.5-6 mm tall on a 2-8 mm pitch, rooted in a thinner
  compliant TPU backing. The pins are printed hard (PETG or PLA) and the backing soft,
  so the pull-out load reaches the fibre mat through the pins alone while the backing
  conforms to the wild curvatures of the part.
function: Holds stiff, porous non-woven parts that a suction cup cannot seal and a
  smooth rubber jaw cannot friction-lock. Each pin parts the loose surface fibres
  and the array carries the withdrawal load as geometric engagement instead of interfacial
  friction.
mechanism: Normal force drives the conical pin tips through the fibre mat; on withdrawal
  the inclined or barbed shank bears on yarns and fibre bundles, so holding force
  scales with the transverse shear stiffness of the fabric and with the number of
  loaded pins rather than with grip force. A compliant backing keeps several pins
  loaded across a curved part instead of only the crown. Release comes from reversing
  to the low-shear direction (lift parallel to the face, or peel), so rake angle and
  barb direction set both the grip and the surface damage the literature warns about.
bio_scale_mm:
- 1.0
- 10.0
print_scale_mm:
- 18.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: pin_tip_radius_mm
  min: 0.2
  max: 0.8
  unit: mm
  note: proposed, no source value; sharper tip lowers penetration force and raises
    surface damage
- name: pin_height_mm
  min: 1.5
  max: 6.0
  unit: mm
  note: proposed; must exceed the loose-fibre depth of the target non-woven
- name: pitch_mm
  min: 2.0
  max: 8.0
  unit: mm
  note: proposed; coarse enough for a 0.4 mm FDM nozzle to keep the inter-pin skin
    intact
- name: rake_deg
  min: 20
  max: 60
  unit: deg
  note: inclination from surface normal; matches the 30-60 deg rake band of pad_microspine
- name: penetration_depth_mm
  min: 0.5
  max: 3.0
  unit: mm
  note: stroke past the fibre surface; the damage-limited variable
- name: backing_skin_mm
  min: 0.8
  max: 2.0
  unit: mm
  note: TPU skin the pins grow out of; sets conformability on curved pads
- name: engaged_pin_count
  min: 6
  max: 60
  unit: count
  note: pins per face insert; holding force is roughly additive until the mat shears
    as a plug
references:
- doi: 10.1016/j.heliyon.2024.e40387
  arxiv: null
  title: A systematic review of developments in gripper technologies for rigid fabric
    parts
  year: 2024
  resolved: true
- doi: 10.3390/machines12120887
  arxiv: null
  title: 'Soft Grippers in Robotics: Progress of Last 10 Years'
  year: 2024
  resolved: true
- doi: 10.2140/jomms.2010.5.529
  arxiv: null
  title: Mechanical behavior of silica nanoparticle-impregnated kevlar fabrics
  year: 2010
  resolved: true
- doi: 10.1177/02783649211027233
  arxiv: null
  title: Cable manipulation with a tactile-reactive gripper
  year: 2021
  resolved: true
tags:
- grasp
- capture
- lock
confidence: 0.45
status: verified
restricted: false
notes: 'Evidence quality: no source in this seed printed anything by FDM, so fdm_evidence
  is empty and the mechanism class (FDM evidence decides) is NOT settled by h012.
  What the sources do give: (a) machines12120887 restates Zhou''s classification of
  gripping methods as impactive / ingressive (pins, hooks, hackles) / astrictive /
  contigutive and says the taxonomy is about contact quality and surface penetration
  - the definitional backing for this card; (b) heliyon.e40387 says the target is
  compressed non-woven polymer fibre, stiff, porous, with an extremely rough surface
  carrying many loose fibres, that vacuum dominates despite that porosity, that intrusive
  needles are used even though they damage the surface, and that hybrid grippers are
  the recommended mitigation - the paper''s own review of prior work (Wang et al.)
  groups needles and brushes as intrusive mechanisms. No measured force is reported
  anywhere in the cached text: no penetration force, no hook peel or shear force on
  fabric or foam, no adhesion pressure in kPa, no friction coefficient. The cached
  full text stops at section 3.2 (search strategy), so the needle/Velcro result tables
  of heliyon.e40387 were not readable - depth, diameter and load values for real pin
  grippers stay unsourced, which is why every parameter is flagged as proposed. Secondary
  quantitative anchors: jomms.2010.5.529 reports that plain woven Kevlar impregnated
  with 4, 8, 16 and 24 wt% silica nanoparticles gains significant shear stiffness
  and only slight tensile stiffness along the yarns, plus five weave styles differing
  in fibre type, yarn count, denier and weave tightness - i.e. the transverse shear
  stiffness a pin bears on is itself a strong free variable of the target fabric,
  so any pin-face template must be tested across a stiff and a soft cloth, not one.
  10.1177/02783649211027233 is the control precedent for limiting penetration: a PD
  controller with a leaky integrator holds the frictional sliding force at a setpoint
  while an LQR keeps the cable centred, and the robot follows 1 m of dangling cable
  in 2-3 regrasps - the same shear-setpoint loop can cap pin load to stop the surface
  damage the review complains of. Overlap: pad_microspine is the same hard-hook-in-soft-pad
  geometry (hinged microspine array, squirrel claw asperity hook lock, independently
  sprung hook cassette); this card adds only the fibre-mat counter-surface and the
  ingressive taxonomy citation, so it should be merged into pad_microspine as a ''fabric
  counter-surface'' variant rather than a new brick. pad_bristle would host the same
  array if the pins are brushed rather than pressed (needles and brushes are one intrusive
  family in the review). pad_tread and pad_plain cover the non-penetrating friction
  answer to the same porous fabric. Confidence is capped by the total absence of a
  printed build and by the fact that a stiff PETG/PLA pin fine enough to pierce a
  fibre mat without plugging it is near the FDM feature floor. print_scale_mm 18-45
  mm is the jaw-face insert footprint that fits a cobot fingertip pad, chosen from
  the library''s own pad envelopes (pad_bristle length 8-30 mm, pad_pocket 15-30 mm),
  not from any source.'
provenance:
  query: pin gripper fabric penetration
  seed: h012
  source: openalex
  worker: h012
  batch: 4
---

# Ingressive pin face for porous fabric

Organism: none - gripper-jaw ingressive face (rigid pin/hackle plate rooted in a soft pad, on a cobot fingertip).

Structure. A replaceable jaw-face insert carrying a coarse array of stiff, slightly inclined pins or barbed teeth 1.5-6 mm tall on a 2-8 mm pitch, rooted in a thinner compliant TPU backing. The pins are printed hard (PETG or PLA) and the backing soft, so the pull-out load reaches the fibre mat through the pins alone while the backing conforms to the wild curvatures of the part.

Function. Holds stiff, porous non-woven parts that a suction cup cannot seal and a smooth rubber jaw cannot friction-lock. Each pin parts the loose surface fibres and the array carries the withdrawal load as geometric engagement instead of interfacial friction.

Mechanism. Normal force drives the conical pin tips through the fibre mat; on withdrawal the inclined or barbed shank bears on yarns and fibre bundles, so holding force scales with the transverse shear stiffness of the fabric and with the number of loaded pins rather than with grip force. A compliant backing keeps several pins loaded across a curved part instead of only the crown. Release comes from reversing to the low-shear direction (lift parallel to the face, or peel), so rake angle and barb direction set both the grip and the surface damage the literature warns about.

Scale: organism 1 to 10 mm; proposed brick 18 to 45 mm.

References:
- A systematic review of developments in gripper technologies for rigid fabric parts (2024), doi:10.1016/j.heliyon.2024.e40387
- Soft Grippers in Robotics: Progress of Last 10 Years (2024), doi:10.3390/machines12120887
- Mechanical behavior of silica nanoparticle-impregnated kevlar fabrics (2010), doi:10.2140/jomms.2010.5.529
- Cable manipulation with a tactile-reactive gripper (2021), doi:10.1177/02783649211027233

Notes. Evidence quality: no source in this seed printed anything by FDM, so fdm_evidence is empty and the mechanism class (FDM evidence decides) is NOT settled by h012. What the sources do give: (a) machines12120887 restates Zhou's classification of gripping methods as impactive / ingressive (pins, hooks, hackles) / astrictive / contigutive and says the taxonomy is about contact quality and surface penetration - the definitional backing for this card; (b) heliyon.e40387 says the target is compressed non-woven polymer fibre, stiff, porous, with an extremely rough surface carrying many loose fibres, that vacuum dominates despite that porosity, that intrusive needles are used even though they damage the surface, and that hybrid grippers are the recommended mitigation - the paper's own review of prior work (Wang et al.) groups needles and brushes as intrusive mechanisms. No measured force is reported anywhere in the cached text: no penetration force, no hook peel or shear force on fabric or foam, no adhesion pressure in kPa, no friction coefficient. The cached full text stops at section 3.2 (search strategy), so the needle/Velcro result tables of heliyon.e40387 were not readable - depth, diameter and load values for real pin grippers stay unsourced, which is why every parameter is flagged as proposed. Secondary quantitative anchors: jomms.2010.5.529 reports that plain woven Kevlar impregnated with 4, 8, 16 and 24 wt% silica nanoparticles gains significant shear stiffness and only slight tensile stiffness along the yarns, plus five weave styles differing in fibre type, yarn count, denier and weave tightness - i.e. the transverse shear stiffness a pin bears on is itself a strong free variable of the target fabric, so any pin-face template must be tested across a stiff and a soft cloth, not one. 10.1177/02783649211027233 is the control precedent for limiting penetration: a PD controller with a leaky integrator holds the frictional sliding force at a setpoint while an LQR keeps the cable centred, and the robot follows 1 m of dangling cable in 2-3 regrasps - the same shear-setpoint loop can cap pin load to stop the surface damage the review complains of. Overlap: pad_microspine is the same hard-hook-in-soft-pad geometry (hinged microspine array, squirrel claw asperity hook lock, independently sprung hook cassette); this card adds only the fibre-mat counter-surface and the ingressive taxonomy citation, so it should be merged into pad_microspine as a 'fabric counter-surface' variant rather than a new brick. pad_bristle would host the same array if the pins are brushed rather than pressed (needles and brushes are one intrusive family in the review). pad_tread and pad_plain cover the non-penetrating friction answer to the same porous fabric. Confidence is capped by the total absence of a printed build and by the fact that a stiff PETG/PLA pin fine enough to pierce a fibre mat without plugging it is near the FDM feature floor. print_scale_mm 18-45 mm is the jaw-face insert footprint that fits a cobot fingertip pad, chosen from the library's own pad envelopes (pad_bristle length 8-30 mm, pad_pocket 15-30 mm), not from any source.
