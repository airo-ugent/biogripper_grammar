---
id: blk_pre_stretched_bilayer_self_coiling
name: Pre-stretched bilayer self-coiling tendril
organism: climbing-plant tendrils (Lagenaria siceraria bottle gourd, cucumber), mimicked
  as a device
structure: A strip about 5 mm wide and 120 mm long made of two bonded elastomer layers,
  one bonded while uniaxially stretched and one relaxed, with a 2 x 2 mm square thermoplastic
  spine embedded along it and a 40 um resistance wire wound around that spine; elastomer
  coats are 0.5-1 mm thick.
function: In the plant, the tendril wraps a support while soft and then lignifies
  to lock the grip. In the device, the straight strip is pressed around a support,
  released into a helix that grips it, and then stiffens so the attachment carries
  high gripping force with no pump or motor.
mechanism: Bonding a stretched layer to a relaxed one programs a helix as the strip's
  equilibrium state, so coiling force scales with pre-stretch. A stiffer solid spine
  overrides that equilibrium and holds the strip straight; when the spine melts (about
  60 C for polycaprolactone) the stored elastic energy snaps the strip into the coil,
  and on cooling the re-solidified spine locks it, which is the lignification analogue.
  Merging the two layers off-axis changes the helix angle and turn count, and a 90
  degree merge destroys coiling altogether, while turn count grows with strip length
  independent of pre-stretch.
bio_scale_mm:
- 1.0
- 120.0
print_scale_mm:
- 5.0
- 130.0
fdm_evidence:
- PCL phase-transition spine core, 2 x 2 x 120 mm at 30% infill, Facilan PCL filament
  on a Prusa MK3 filament printer (Meder 2022)
other_print_evidence:
- Silicone elastomer bilayer (Ecoflex 0030) built by casting/curing on PMMA sheets
  and bonding a stretched layer to a relaxed layer (Meder 2022)
- Rectangular prism mould 4 x 4 x 120 mm described only as 3D-printed, process unstated,
  used to cast the 1 mm elastomer coating around the core (Meder 2022)
- Three-point bending test rig (support pillars and indenter) described as 3D printed,
  process unstated (Meder 2022)
actuation:
- passive
- other
parameters:
- name: pre_stretch_of_active_layer
  min: 100
  max: 200
  unit: '%'
  note: 200% used in the paper's coil-count tests; sets coiling force, not turn count.
- name: merging_angle_of_layers
  min: 0
  max: 45
  unit: deg
  note: 0 deg is uniaxial; coiling is lost at 90 deg. Span proposed inside the working
    region.
- name: strip_length
  min: 40
  max: 120
  unit: mm
  note: 120 mm used; turn count rises with length.
- name: layer_or_coating_thickness
  min: 0.5
  max: 1.0
  unit: mm
  note: Cast sheet about 0.5 mm; coating around the core 1 mm.
- name: spine_cross_section
  min: 2
  max: 4
  unit: mm
  note: 2 x 2 mm printed core, 4 x 4 mm mould cavity.
- name: spine_infill
  min: 20
  max: 40
  unit: '%'
  note: 30% infill used for the PCL core; tune straight-holding stiffness.
- name: switch_temperature
  min: 55
  max: 65
  unit: degC
  note: PCL solid-to-liquid transition reported at about 60 C.
- name: heating_drive_voltage
  min: 12
  max: 30
  unit: V
  note: 30 V at 0.27 A for 15 s heated homogeneously at the highest winding density
    (76 deg winding angle); 5 V and 10 V for 20 s produced no measurable stiffness
    change.
references:
- doi: 10.1109/lra.2022.3153713
  arxiv: null
  title: A Plant Tendril-Like Soft Robot That Grasps and Anchors by Exploiting its
    Material Arrangement
  year: 2022
  resolved: true
- doi: 10.1038/srep03102
  arxiv: null
  title: Hierarchical chirality transfer in the growth of Towel Gourd tendrils
  year: 2013
  resolved: true
- doi: 10.3390/s18092973
  arxiv: null
  title: Helical Structures Mimicking Chiral Seedpod Opening and Tendril Coiling
  year: 2018
  resolved: true
tags:
- grasp
- wrap
- lock
- stiffen
confidence: 0.6
status: verified
restricted: false
notes: 'Only source in this seed with a built device and with true FDM evidence, but
  the FDM part is the PCL core: the coiling element itself was cast silicone, so a
  TPU/PETG/PLA-only version is unproven and confidence is capped. print_scale_mm copies
  the printed strip (5 mm wide to 130 mm long) because the authors already showed
  the geometry at that scale. IMPORTANT for promotion: the stiffness switch is Joule-heated
  melting, which is neither tendon, servo, host jaw, nor passive, and it needs a winding
  wire; criterion 2 of the batch brief would likely reject it as-is. A print-only
  re-statement is worth trying: print the coil in TPU with an integral PLA spine that
  the host jaw breaks away or pulls out, so the two-state behaviour becomes mechanical
  (a snap or tear-out lock) rather than thermal; alternatively a printed low-melt
  insert. Overlap: same two-state wrap-soft-then-lock-stiff logic as blk_beaded_string
  / jamming_string and tip_bistable, but the switch is a rest-shape change instead
  of jamming or snap-through; the coiled grip competes with blk_log_spiral in the
  wrap family. Actuation field records other for the thermal trigger and passive for
  the pre-stretch release that actually does the work.'
provenance:
  query: plant tendril coiling mechanics
  seed: s008
  source: openalex
  worker: s008
  batch: 1
---

# Pre-stretched bilayer self-coiling tendril

Organism: climbing-plant tendrils (Lagenaria siceraria bottle gourd, cucumber), mimicked as a device.

Structure. A strip about 5 mm wide and 120 mm long made of two bonded elastomer layers, one bonded while uniaxially stretched and one relaxed, with a 2 x 2 mm square thermoplastic spine embedded along it and a 40 um resistance wire wound around that spine; elastomer coats are 0.5-1 mm thick.

Function. In the plant, the tendril wraps a support while soft and then lignifies to lock the grip. In the device, the straight strip is pressed around a support, released into a helix that grips it, and then stiffens so the attachment carries high gripping force with no pump or motor.

Mechanism. Bonding a stretched layer to a relaxed one programs a helix as the strip's equilibrium state, so coiling force scales with pre-stretch. A stiffer solid spine overrides that equilibrium and holds the strip straight; when the spine melts (about 60 C for polycaprolactone) the stored elastic energy snaps the strip into the coil, and on cooling the re-solidified spine locks it, which is the lignification analogue. Merging the two layers off-axis changes the helix angle and turn count, and a 90 degree merge destroys coiling altogether, while turn count grows with strip length independent of pre-stretch.

Scale: organism 1 to 120 mm; proposed brick 5 to 130 mm.

FDM evidence:
- PCL phase-transition spine core, 2 x 2 x 120 mm at 30% infill, Facilan PCL filament on a Prusa MK3 filament printer (Meder 2022)

Other print evidence (not FDM):
- Silicone elastomer bilayer (Ecoflex 0030) built by casting/curing on PMMA sheets and bonding a stretched layer to a relaxed layer (Meder 2022)
- Rectangular prism mould 4 x 4 x 120 mm described only as 3D-printed, process unstated, used to cast the 1 mm elastomer coating around the core (Meder 2022)
- Three-point bending test rig (support pillars and indenter) described as 3D printed, process unstated (Meder 2022)

References:
- A Plant Tendril-Like Soft Robot That Grasps and Anchors by Exploiting its Material Arrangement (2022), doi:10.1109/lra.2022.3153713
- Hierarchical chirality transfer in the growth of Towel Gourd tendrils (2013), doi:10.1038/srep03102
- Helical Structures Mimicking Chiral Seedpod Opening and Tendril Coiling (2018), doi:10.3390/s18092973

Notes. Only source in this seed with a built device and with true FDM evidence, but the FDM part is the PCL core: the coiling element itself was cast silicone, so a TPU/PETG/PLA-only version is unproven and confidence is capped. print_scale_mm copies the printed strip (5 mm wide to 130 mm long) because the authors already showed the geometry at that scale. IMPORTANT for promotion: the stiffness switch is Joule-heated melting, which is neither tendon, servo, host jaw, nor passive, and it needs a winding wire; criterion 2 of the batch brief would likely reject it as-is. A print-only re-statement is worth trying: print the coil in TPU with an integral PLA spine that the host jaw breaks away or pulls out, so the two-state behaviour becomes mechanical (a snap or tear-out lock) rather than thermal; alternatively a printed low-melt insert. Overlap: same two-state wrap-soft-then-lock-stiff logic as blk_beaded_string / jamming_string and tip_bistable, but the switch is a rest-shape change instead of jamming or snap-through; the coiled grip competes with blk_log_spiral in the wrap family. Actuation field records other for the thermal trigger and passive for the pre-stretch release that actually does the work.
