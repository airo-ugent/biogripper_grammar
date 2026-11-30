---
id: blk_trailing_squeegee_lip_behind_brush
name: Trailing squeegee lip behind brush
organism: none (squeegee blade in the cleaning module of a 3-DOF high-rise facade-cleaning
  robot)
structure: A thin flexible lip held in a rigid holder, mounted downstream of a rotating
  brush and high-pressure water jets so its straight edge meets the wet surface on
  the recovery pass. The printable form is a blade strip much wider than it is thick,
  with a continuous edge on a stiffer spine.
function: It drags the water film and the soil the brush loosened off a vertical glass
  face in one pass, leaving the panel clear rather than streaked. In the source robot
  this finishing stage is what converts brushing plus rinsing into recovered optical
  transmission.
mechanism: Forward motion and the lip's own bending stiffness load the edge normal
  to the surface, so a contact line forms and the film is peeled ahead of it. The
  edge must stay globally straight while conforming locally, which is why a soft TPU
  lip on a PETG or PLA spine is the natural printed split. The blade does no cutting
  work; the upstream brush and jet do the removal and the squeegee only clears the
  slurry.
bio_scale_mm:
- 200.0
- 450.0
print_scale_mm:
- 40.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- servo
- other
parameters:
- name: blade_span_mm
  min: 40
  max: 120
  unit: mm
  note: proposed fingertip-brick span; source gives no blade dimensions
- name: lip_thickness_mm
  min: 1
  max: 3
  unit: mm
  note: proposed for a TPU 95A printed lip
- name: unsupported_lip_length_mm
  min: 3
  max: 15
  unit: mm
  note: proposed free length of lip below the holder
- name: edge_radius_mm
  min: 0.3
  max: 1.0
  unit: mm
  note: proposed; sharper clears the film, blunter resists wear
- name: rake_angle_deg
  min: 20
  max: 60
  unit: deg
  note: proposed pull angle of the lip to the surface
- name: spine_material
  min: null
  max: null
  unit: null
  note: PETG or PLA spine over TPU 95A lip; design choice, untested here
- name: transmittance_recovery_pct
  min: 0
  max: 72.4
  unit: '%'
  note: measured maximum glass transmittance enhancement reported by the source
- name: water_use_vs_manual_pct
  min: 21.8
  max: 21.8
  unit: '%'
  note: measured water-consumption reduction vs manual cleaning
references:
- doi: 10.3390/machines13040294
  arxiv: null
  title: Design and Implementation of a 3-DOF Modular High-Rise Façade-Cleaning Robot
    with an XYZ Motion Module
  year: 2025
  resolved: true
- doi: 10.36647/ijsem/12.01.a001
  arxiv: null
  title: Improving Navigation of a Semi-Autonomous Solar Panel Cleaning Robot through
    Advanced Localization and Edge Detection
  year: 2025
  resolved: true
tags:
- wipe
- clean
- scrape
- conform
confidence: 0.65
status: verified
restricted: false
notes: 'FDM evidence absent for this whole seed: the facade paper (abstract only in
  this batch, no text_file shipped) describes a synchronous-belt lifting module, an
  XYZ motion module and a cleaning module combining high-pressure water jets, rotating
  brushes and squeegees, and reports maximum glass transmittance enhancement of 72.4%
  and 21.8% lower water consumption than manual cleaning, but never mentions printing
  a part. Second reference read in full to the 20k-character cap and gives the closest
  wet/dry upstream stage: front mechanical roller brush plus pump-fed water, dry and
  wet modes, autonomous on panels tilted up to 20 deg, spans gaps up to 50 mm between
  adjacent panels, about 17 m2 cleaned per 30 min session, about 75 min per charge,
  ultrasonic edge threshold 180 mm (over 18 cm means array end, 18 cm or less means
  an inter-panel gap), edge-detection accuracy 98.90% ambient light / 97.23% sunny
  / 97.10% cloudy. bio_scale_mm is my estimate of the working width of the hand squeegee
  the module replaces because the source reports no blade dimensions; print_scale_mm
  chosen to span one fingertip pad on a cobot jaw. Overlap: restates the hard-backing-behind-soft-edge
  idea of tip_nail_scoop (its replaceable-nail-lip and duck lingual nail entries)
  but adds a wipe-direction squeegee geometry and an optical-recovery measurement;
  the brush stage overlaps pad_bristle. Not one of the four snap mechanisms already
  in the library.'
provenance:
  query: grout cleaning robot
  seed: k007
  source: s2
  worker: k007
  batch: 4
---

# Trailing squeegee lip behind brush

Organism: none (squeegee blade in the cleaning module of a 3-DOF high-rise facade-cleaning robot).

Structure. A thin flexible lip held in a rigid holder, mounted downstream of a rotating brush and high-pressure water jets so its straight edge meets the wet surface on the recovery pass. The printable form is a blade strip much wider than it is thick, with a continuous edge on a stiffer spine.

Function. It drags the water film and the soil the brush loosened off a vertical glass face in one pass, leaving the panel clear rather than streaked. In the source robot this finishing stage is what converts brushing plus rinsing into recovered optical transmission.

Mechanism. Forward motion and the lip's own bending stiffness load the edge normal to the surface, so a contact line forms and the film is peeled ahead of it. The edge must stay globally straight while conforming locally, which is why a soft TPU lip on a PETG or PLA spine is the natural printed split. The blade does no cutting work; the upstream brush and jet do the removal and the squeegee only clears the slurry.

Scale: organism 200 to 450 mm; proposed brick 40 to 120 mm.

References:
- Design and Implementation of a 3-DOF Modular High-Rise Façade-Cleaning Robot with an XYZ Motion Module (2025), doi:10.3390/machines13040294
- Improving Navigation of a Semi-Autonomous Solar Panel Cleaning Robot through Advanced Localization and Edge Detection (2025), doi:10.36647/ijsem/12.01.a001

Notes. FDM evidence absent for this whole seed: the facade paper (abstract only in this batch, no text_file shipped) describes a synchronous-belt lifting module, an XYZ motion module and a cleaning module combining high-pressure water jets, rotating brushes and squeegees, and reports maximum glass transmittance enhancement of 72.4% and 21.8% lower water consumption than manual cleaning, but never mentions printing a part. Second reference read in full to the 20k-character cap and gives the closest wet/dry upstream stage: front mechanical roller brush plus pump-fed water, dry and wet modes, autonomous on panels tilted up to 20 deg, spans gaps up to 50 mm between adjacent panels, about 17 m2 cleaned per 30 min session, about 75 min per charge, ultrasonic edge threshold 180 mm (over 18 cm means array end, 18 cm or less means an inter-panel gap), edge-detection accuracy 98.90% ambient light / 97.23% sunny / 97.10% cloudy. bio_scale_mm is my estimate of the working width of the hand squeegee the module replaces because the source reports no blade dimensions; print_scale_mm chosen to span one fingertip pad on a cobot jaw. Overlap: restates the hard-backing-behind-soft-edge idea of tip_nail_scoop (its replaceable-nail-lip and duck lingual nail entries) but adds a wipe-direction squeegee geometry and an optical-recovery measurement; the brush stage overlaps pad_bristle. Not one of the four snap mechanisms already in the library.
