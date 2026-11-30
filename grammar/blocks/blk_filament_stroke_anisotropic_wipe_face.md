---
id: blk_filament_stroke_anisotropic_wipe_face
name: Filament-stroke anisotropic wipe face
organism: none (FFF-printed textured surface of a wiping or scraping face, geometry
  set by the filament stroke arrangement)
structure: A printed face whose grooves come from the arrangement of the extruded
  filament strokes themselves, so water and ethylene glycol bead differently along
  the strokes than across them; the same face can be given a thin fluorine-containing
  surface treatment that changes its wetting balance without changing its shape.
function: Controls whether a wipe face takes up and drains liquid or sheds it, and
  in which direction - hydrophilic along one axis and hydrophobic along the other
  at the same time. The combination of printed texture and surface treatment also
  lowered the straining friction coefficient of the part.
mechanism: 'Grooves parallel to the contact line pin or release the triple line unevenly,
  which is what makes the measured edge angle swing from 76 to 116 degrees on the
  very same sample depending on direction. Gas-phase fluorination then adds a low-energy
  microscopic layer on the printed ridges, so wetting and friction are set by two
  independent knobs: stroke layout at print time and treatment duration afterwards.'
bio_scale_mm:
- 0.2
- 20.0
print_scale_mm:
- 15.0
- 45.0
fdm_evidence:
- ABS, TPU, PLA and PETG sample series printed by fused filament fabrication (FFF),
  surface texture set by the 3D filament stroke arrangement plus gas-phase fluorination,
  Doronin 2025
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: water_contact_angle_range
  min: 76
  max: 116
  unit: deg
  note: same sample measured in different directions relative to the filament stroke
    arrangement, i.e. anisotropic wetting from print geometry alone (Doronin 2025)
- name: filament_stroke_arrangement
  min: null
  max: null
  unit: orientation
  note: the design variable; pitch and raster angle values are not given in the abstract
    read (Doronin 2025)
- name: fluorination_duration
  min: null
  max: null
  unit: min
  note: treatment time shifts the hydrophilic/hydrophobic balance and the kinetics
    were measured empirically; not a printed parameter and not reproducible on a printer
    (Doronin 2025)
- name: printed_material
  min: null
  max: null
  unit: ABS|TPU|PLA|PETG
  note: four series; only TPU, PLA and PETG are relevant to this library (Doronin
    2025)
references:
- doi: 10.3390/polym17212824
  arxiv: null
  title: Design of Functional Fluorine-Containing Coatings for 3D-Printed Items
  year: 2025
  resolved: true
tags:
- wipe
- clean
- conform
confidence: 0.5
status: rejected
restricted: false
notes: 'OVERLAP: pad_tread blk_layer_ridge_directional_friction_face and blk_print_ridge_directional_friction_tread
  already use printed raster and ridge direction for directional friction; this card
  adds the wetting half of the same geometry (liquid transport on a wipe face), and
  the friction direction here is the opposite of the grip cards - it LOWERS the straining
  friction coefficient, which is what a squeegee or a滑 slide-in facing wants. Kept
  separate from card 1 because the lever is surface energy plus groove direction,
  not substrate stiffness. SCALES: bio_scale_mm is a placeholder for the printed feature
  (sub-millimetre stroke width up to the sample face) - no organism exists and the
  abstract states no pitch; print_scale_mm 15-45 mm is a fingertip or blade-landing
  footprint. Doubts: (1) the headline property needs a chemical fluorination step
  that a printed brick cannot reproduce, so only the print-geometry part of the anisotropy
  is carded here; (2) contact angles are reported, no friction coefficient value is
  given in the abstract read, so the friction claim is directional only; (3) TPU is
  the softest of the four series and the abstract does not say the anisotropy survives
  elastomer deformation under grip load.'
provenance:
  query: TPU friction coefficient 3D printed
  seed: rg031a
  source: openalex
  worker: rg031a
  batch: 4
---

# Filament-stroke anisotropic wipe face

Organism: none (FFF-printed textured surface of a wiping or scraping face, geometry set by the filament stroke arrangement).

Structure. A printed face whose grooves come from the arrangement of the extruded filament strokes themselves, so water and ethylene glycol bead differently along the strokes than across them; the same face can be given a thin fluorine-containing surface treatment that changes its wetting balance without changing its shape.

Function. Controls whether a wipe face takes up and drains liquid or sheds it, and in which direction - hydrophilic along one axis and hydrophobic along the other at the same time. The combination of printed texture and surface treatment also lowered the straining friction coefficient of the part.

Mechanism. Grooves parallel to the contact line pin or release the triple line unevenly, which is what makes the measured edge angle swing from 76 to 116 degrees on the very same sample depending on direction. Gas-phase fluorination then adds a low-energy microscopic layer on the printed ridges, so wetting and friction are set by two independent knobs: stroke layout at print time and treatment duration afterwards.

Scale: organism 0.2 to 20 mm; proposed brick 15 to 45 mm.

FDM evidence:
- ABS, TPU, PLA and PETG sample series printed by fused filament fabrication (FFF), surface texture set by the 3D filament stroke arrangement plus gas-phase fluorination, Doronin 2025

References:
- Design of Functional Fluorine-Containing Coatings for 3D-Printed Items (2025), doi:10.3390/polym17212824

Notes. OVERLAP: pad_tread blk_layer_ridge_directional_friction_face and blk_print_ridge_directional_friction_tread already use printed raster and ridge direction for directional friction; this card adds the wetting half of the same geometry (liquid transport on a wipe face), and the friction direction here is the opposite of the grip cards - it LOWERS the straining friction coefficient, which is what a squeegee or a滑 slide-in facing wants. Kept separate from card 1 because the lever is surface energy plus groove direction, not substrate stiffness. SCALES: bio_scale_mm is a placeholder for the printed feature (sub-millimetre stroke width up to the sample face) - no organism exists and the abstract states no pitch; print_scale_mm 15-45 mm is a fingertip or blade-landing footprint. Doubts: (1) the headline property needs a chemical fluorination step that a printed brick cannot reproduce, so only the print-geometry part of the anisotropy is carded here; (2) contact angles are reported, no friction coefficient value is given in the abstract read, so the friction claim is directional only; (3) TPU is the softest of the four series and the abstract does not say the anisotropy survives elastomer deformation under grip load.
