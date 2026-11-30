---
id: blk_tendril_chirality_transfer_twisted
name: Tendril chirality-transfer twisted filament
organism: Luffa cylindrica (towel gourd) tendrils; cucumber tendrils
structure: 'A tendril filament with a near-circular cross-section of 0.6-1.5 mm: a
  protective skin, an inner layer of tightly packed long tubular cells whose walls
  are wound with left-handed cellulose-fibril helices, and a soft core of large hollow
  cells. At the macro scale the filament is a helix, or two opposite-handed helices
  joined by a straight segment.'
function: The wound wall gives the filament an intrinsic torsion, so a free tendril
  grows into a one-handed helix that twines a support and a hooked one forms the two-handed
  spring that carries the plant. The same winding lets the coil re-shape reversibly
  as the tendril swells with water or dries out.
mechanism: Packed fibril helices make the cell wall an orthotropic layer, so a change
  of fibril helical angle applies a torque to the wall cross-section; the torques
  of the bundled cells add up into an intrinsic twist of the filament, and twist plus
  the differential-growth curvature resolves into a space-curve helix whose handedness
  follows the microstructural handedness. Removing the skin leaves the shape change
  intact, which puts the effect in the inner layer's cells and not in the outer tube.
  Continuum models reproduce the coil by assigning each cross-section a rest curvature
  and rest torsion (a growth metric) and letting the strip find the shape that best
  matches them, which is how a printed strip could be programmed to self-form a given
  helix.
bio_scale_mm:
- 0.6
- 1.5
print_scale_mm:
- 10.0
- 100.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- other
parameters:
- name: filament_cross_section
  min: 0.6
  max: 1.5
  unit: mm
  note: Measured tendril filament size (Wang 2013); the printed strand must be an
    order of magnitude larger.
- name: ply_helix_angle
  min: 10
  max: 80
  unit: deg
  note: Wang 2013 describe a minimal angle in the fully swelled state and a maximal
    angle when deswelled but give no numbers; for a print, the helical perimeter/winding
    angle of the outer shell.
- name: coil_radius_change
  min: 0
  max: 32
  unit: '%'
  note: Average 31.6% increase of helical radius on swelling (Wang 2013).
- name: coil_pitch_change
  min: 0
  max: 13
  unit: '%'
  note: Average 12.1% increase of helical pitch on swelling (Wang 2013).
- name: cross_section_area_change
  min: 0
  max: 7
  unit: '%'
  note: 6.1% increase on swelling (Wang 2013).
- name: turn_count
  min: 6
  max: 9
  unit: count
  note: Left-handed part went from 8 coils dry to 7 swelled (Wang 2013).
- name: straight_link_length_change
  min: 0
  max: 12
  unit: '%'
  note: 11.7% increase of the segment joining the two hands (Wang 2013).
- name: rest_curvature_gradient
  min: null
  max: null
  unit: 1/m
  note: Ono 2021 and Zhao 2021 both model the coil as the outcome of an inhomogeneous
    evolution of curvature and torsion (internal/rest curvature in a Riemannian-geometry
    rod); neither abstract gives usable magnitudes.
references:
- doi: 10.1038/srep03102
  arxiv: null
  title: Hierarchical chirality transfer in the growth of Towel Gourd tendrils
  year: 2013
  resolved: true
- doi: 10.1299/jsmemm.2021.os1007
  arxiv: null
  title: Mechanics of cucumber tendril (formation of the inverted helical structure)
  year: 2021
  resolved: true
- doi: 10.1209/0295-5075/136/48004
  arxiv: null
  title: Effects of chirality and inhomogeneous growth on the morphology of plant
    tendril
  year: 2021
  resolved: true
- doi: 10.3390/s18092973
  arxiv: null
  title: Helical Structures Mimicking Chiral Seedpod Opening and Tendril Coiling
  year: 2018
  resolved: true
tags:
- grasp
- wrap
- conform
- stiffen
confidence: 0.55
status: verified
restricted: false
notes: 'Wang 2013 full text read; Ono 2021, Zhao 2021 and Wan 2018 are abstract-only.
  UNIT WARNING: the Wang 2013 text as delivered reports subcellular sizes in mm where
  um is clearly meant (hollow core cells 40-50, inner-layer cells about 10, cellulose
  fibrils 1-2, contrasted with woody-plant fibrils of 3-4 nm), so I used only the
  filament cross-section 0.6-1.5 mm as a real mm figure and did not turn the microstructure
  into a print parameter. The brick idea is a printed strip whose shell is laid as
  opposite-pitch helical perimeters so it self-forms a coil of chosen handedness and
  pitch with no mould or adhesive; print_scale_mm 10-100 mm because the bio filament
  (sub-mm) cannot be printed at 1:1 with FDM feature size, and a 10-20 mm wide, roughly
  100 mm long strip is the smallest coil that still wraps a pipe or tile edge on a
  gripper. No print evidence: Wan 2018 reviews ribbon-to-helix actuators in hydrogels,
  liquid-crystal networks, shape-memory polymers and MWCNT composites, but the abstract
  names no filament-extrusion build, so I left both evidence lists empty rather than
  infer. Humidity-driven shape change is slow and chemical-ish; the geometry transfer
  (handedness from lay-up angle) is the printable part. Overlaps with the card Pre-stretched
  bilayer self-coiling tendril (same target shape, different programming route) and
  with flexure/return_strip as a passive elastic element.'
provenance:
  query: plant tendril coiling mechanics
  seed: s008
  source: openalex
  worker: s008
  batch: 1
---

# Tendril chirality-transfer twisted filament

Organism: Luffa cylindrica (towel gourd) tendrils; cucumber tendrils.

Structure. A tendril filament with a near-circular cross-section of 0.6-1.5 mm: a protective skin, an inner layer of tightly packed long tubular cells whose walls are wound with left-handed cellulose-fibril helices, and a soft core of large hollow cells. At the macro scale the filament is a helix, or two opposite-handed helices joined by a straight segment.

Function. The wound wall gives the filament an intrinsic torsion, so a free tendril grows into a one-handed helix that twines a support and a hooked one forms the two-handed spring that carries the plant. The same winding lets the coil re-shape reversibly as the tendril swells with water or dries out.

Mechanism. Packed fibril helices make the cell wall an orthotropic layer, so a change of fibril helical angle applies a torque to the wall cross-section; the torques of the bundled cells add up into an intrinsic twist of the filament, and twist plus the differential-growth curvature resolves into a space-curve helix whose handedness follows the microstructural handedness. Removing the skin leaves the shape change intact, which puts the effect in the inner layer's cells and not in the outer tube. Continuum models reproduce the coil by assigning each cross-section a rest curvature and rest torsion (a growth metric) and letting the strip find the shape that best matches them, which is how a printed strip could be programmed to self-form a given helix.

Scale: organism 0.6 to 1.5 mm; proposed brick 10 to 100 mm.

References:
- Hierarchical chirality transfer in the growth of Towel Gourd tendrils (2013), doi:10.1038/srep03102
- Mechanics of cucumber tendril (formation of the inverted helical structure) (2021), doi:10.1299/jsmemm.2021.os1007
- Effects of chirality and inhomogeneous growth on the morphology of plant tendril (2021), doi:10.1209/0295-5075/136/48004
- Helical Structures Mimicking Chiral Seedpod Opening and Tendril Coiling (2018), doi:10.3390/s18092973

Notes. Wang 2013 full text read; Ono 2021, Zhao 2021 and Wan 2018 are abstract-only. UNIT WARNING: the Wang 2013 text as delivered reports subcellular sizes in mm where um is clearly meant (hollow core cells 40-50, inner-layer cells about 10, cellulose fibrils 1-2, contrasted with woody-plant fibrils of 3-4 nm), so I used only the filament cross-section 0.6-1.5 mm as a real mm figure and did not turn the microstructure into a print parameter. The brick idea is a printed strip whose shell is laid as opposite-pitch helical perimeters so it self-forms a coil of chosen handedness and pitch with no mould or adhesive; print_scale_mm 10-100 mm because the bio filament (sub-mm) cannot be printed at 1:1 with FDM feature size, and a 10-20 mm wide, roughly 100 mm long strip is the smallest coil that still wraps a pipe or tile edge on a gripper. No print evidence: Wan 2018 reviews ribbon-to-helix actuators in hydrogels, liquid-crystal networks, shape-memory polymers and MWCNT composites, but the abstract names no filament-extrusion build, so I left both evidence lists empty rather than infer. Humidity-driven shape change is slow and chemical-ish; the geometry transfer (handedness from lay-up angle) is the printable part. Overlaps with the card Pre-stretched bilayer self-coiling tendril (same target shape, different programming route) and with flexure/return_strip as a passive elastic element.
