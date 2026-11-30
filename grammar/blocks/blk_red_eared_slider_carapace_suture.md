---
id: blk_red_eared_slider_carapace_suture
name: Red-eared slider carapace suture
organism: Red-eared slider turtle (Trachemys scripta elegans), carapace sutures
structure: The shell is a mosaic of stiff bony elements whose edges are joined by
  seams of fibrous tissue, the suture line being a complex three-dimensional wavy
  interlocking boundary, well approximated by a sawtooth of single-wavelength triangular
  teeth set in a more compliant seam.
function: It holds the armour plates together as one load-bearing shell while permitting
  the small shape changes of locomotion and respiration and the slow change of shell
  growth, so the animal is strong without being a brittle rigid box.
mechanism: In bending the seam first opens and slides, which is the flexibility seen
  at small loads; once the interlocking teeth of neighbouring plates come fully into
  contact the same joint carries far more load, so its bending stiffness rises with
  the load it is asked to hold. The triangular sawtooth profile is the favourable
  one because the model predicts a homogeneous stress field through both the stiff
  blocks and the compliant seam, giving advantages in load transmission, weight, stiffness,
  strength, energy absorption and fatigue over a rectangular tooth of the same amplitude.
bio_scale_mm:
- 8.0
- 40.0
print_scale_mm:
- 12.0
- 30.0
fdm_evidence:
- Suture-joint beams in PLA printed by fused deposition modelling and loaded in three-point
  bending (beetle-inspired elliptical geometry, not turtle geometry), with digital
  image correlation and numerical simulation, Wickramasinghe 2022
other_print_evidence:
- Turtle-shell suture specimens tested in three-point bending, fabrication process
  not applicable (biological shell, not a print), as reported in Wu 2022
actuation:
- passive
- tendon
parameters:
- name: tooth pitch (wavelength A)
  min: 4
  max: 20
  unit: mm
  note: brick scale
- name: amplitude to pitch ratio
  min: 0.2
  max: 0.6
  unit: ratio
  note: single repeating wavelength of the triangular geometry of the 2011 model
- name: tooth flank angle
  min: 30
  max: 90
  unit: deg
  note: triangular (90 deg, sawtooth) preferred over rectangular for the homogeneous
    stress field; same span as wedge_deg in grammar/bricks/vertebra.yaml:12
- name: teeth per joint
  min: 2
  max: 8
  unit: count
  note: proposed for a 12-30 mm segment face
- name: interlock engagement strain
  min: 0.02
  max: 0.08
  unit: strain
  note: 'proposed transition band: below it the seam opens and the joint is compliant,
    above it the flanks contact and bending stiffness rises; debonding of a soft/stiff
    seam is modelled to begin at 0.0776 nominal'
- name: seam length across segment
  min: 12
  max: 30
  unit: mm
  note: one finger-segment joint in the 60-180 mm finger
references:
- doi: 10.1103/physreve.84.062904
  arxiv: null
  title: Stiffness and strength of suture joints in nature
  year: 2011
  resolved: true
- doi: 10.1007/s10483-022-2907-5
  arxiv: null
  title: Stiffness and toughness of soft/stiff suture joints in biological composites
  year: 2022
  resolved: true
- doi: 10.1103/physreve.85.031901
  arxiv: null
  title: Bioinspired, mechanical, deterministic fractal model for hierarchical suture
    joints
  year: 2012
  resolved: true
- doi: 10.18063/msam.v1i2.9
  arxiv: null
  title: Flexural behavior of 3D printed bio-inspired interlocking suture structures
  year: 2022
  resolved: true
tags:
- lock
- stiffen
- wrap
- conform
confidence: 0.8
status: verified
restricted: false
notes: 'This is the load-adaptive version of the seam: in a chain it behaves as a
  soft joint at light contact and a stiff beam when the finger presses into a concave
  bowl or an inside corner, so it sits at the boundary of the lock and hold and stiffness
  switching classes and overlaps blk_beaded_string / jamming_string (friction lock
  versus form-closure lock) as well as the intervertebral lock. The FDM entry above
  is deliberately the beetle-inspired PLA beams of the same loading mode, three-point
  bending, because no source I read prints a turtle sawtooth seam; the curator should
  read that entry as evidence the joint mode prints and tests, not as a print of this
  organism''s geometry. The 2011 and 2012 papers are models, and the biological bending
  claim reaches me second-hand inside the Wu 2022 introduction, which cites turtle
  three-point bending without giving me those numbers. bio_scale_mm [8, 40] is my
  estimate of one tooth field between two adjacent carapace elements; the fetched
  texts give no absolute turtle dimensions. No embedded instructions in the fetched
  text.'
provenance:
  query: interlocking suture joints biological
  seed: s029
  source: openalex
  worker: s029
  batch: 1
---

# Red-eared slider carapace suture

Organism: Red-eared slider turtle (Trachemys scripta elegans), carapace sutures.

Structure. The shell is a mosaic of stiff bony elements whose edges are joined by seams of fibrous tissue, the suture line being a complex three-dimensional wavy interlocking boundary, well approximated by a sawtooth of single-wavelength triangular teeth set in a more compliant seam.

Function. It holds the armour plates together as one load-bearing shell while permitting the small shape changes of locomotion and respiration and the slow change of shell growth, so the animal is strong without being a brittle rigid box.

Mechanism. In bending the seam first opens and slides, which is the flexibility seen at small loads; once the interlocking teeth of neighbouring plates come fully into contact the same joint carries far more load, so its bending stiffness rises with the load it is asked to hold. The triangular sawtooth profile is the favourable one because the model predicts a homogeneous stress field through both the stiff blocks and the compliant seam, giving advantages in load transmission, weight, stiffness, strength, energy absorption and fatigue over a rectangular tooth of the same amplitude.

Scale: organism 8 to 40 mm; proposed brick 12 to 30 mm.

FDM evidence:
- Suture-joint beams in PLA printed by fused deposition modelling and loaded in three-point bending (beetle-inspired elliptical geometry, not turtle geometry), with digital image correlation and numerical simulation, Wickramasinghe 2022

Other print evidence (not FDM):
- Turtle-shell suture specimens tested in three-point bending, fabrication process not applicable (biological shell, not a print), as reported in Wu 2022

References:
- Stiffness and strength of suture joints in nature (2011), doi:10.1103/physreve.84.062904
- Stiffness and toughness of soft/stiff suture joints in biological composites (2022), doi:10.1007/s10483-022-2907-5
- Bioinspired, mechanical, deterministic fractal model for hierarchical suture joints (2012), doi:10.1103/physreve.85.031901
- Flexural behavior of 3D printed bio-inspired interlocking suture structures (2022), doi:10.18063/msam.v1i2.9

Notes. This is the load-adaptive version of the seam: in a chain it behaves as a soft joint at light contact and a stiff beam when the finger presses into a concave bowl or an inside corner, so it sits at the boundary of the lock and hold and stiffness switching classes and overlaps blk_beaded_string / jamming_string (friction lock versus form-closure lock) as well as the intervertebral lock. The FDM entry above is deliberately the beetle-inspired PLA beams of the same loading mode, three-point bending, because no source I read prints a turtle sawtooth seam; the curator should read that entry as evidence the joint mode prints and tests, not as a print of this organism's geometry. The 2011 and 2012 papers are models, and the biological bending claim reaches me second-hand inside the Wu 2022 introduction, which cites turtle three-point bending without giving me those numbers. bio_scale_mm [8, 40] is my estimate of one tooth field between two adjacent carapace elements; the fetched texts give no absolute turtle dimensions. No embedded instructions in the fetched text.
