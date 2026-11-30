---
id: blk_tri_symmetric_muscle_bands_on_offset
name: Tri-symmetric muscle bands on offset frames
organism: 'Serpentes (snake body wall: three muscle-band groups arranged around the
  vertebral column, epaxial above and hypaxial below, with a free central neural canal);
  the source''s version is three McKibben-type pneumatic muscles per bending section'
structure: Three extension-mode bands set at equal angular spacing on a circle around
  a hollow central axis, held by a printed frame at each end of the section, with
  thick laser-cut plates between them holding the band clearance. Consecutive sections
  are joined with an angular offset between their frames.
function: Three bands per section buy omnidirectional bending with an unobstructed
  bore down the middle for supply lines, cables or cleaning media, and the inter-section
  index lets one section's lines pass beside another's bands without being pinched.
mechanism: A pressurised band extends axially, up to half its rest length, so the
  pressure difference across the triad creates a torque imbalance between the two
  end frames and the section bends toward the weaker side; the bend direction is the
  vector sum of three equal-angle channels. The constrainer plates are what make this
  work, holding each band clear of the central axis and of its neighbours so the bands
  cannot buckle or twist out of plane under load. The unactuated compliance of the
  bands plus those plates sets the section's resting bending stiffness, and the hollow
  symmetrical section is what allows the whole routing bundle inside the body.
bio_scale_mm:
- 15.0
- 60.0
print_scale_mm:
- 50.0
- 130.0
fdm_evidence: []
other_print_evidence:
- unstated-process 3D-printed mounting frames holding three muscles per bending section,
  Arachchige et al. 2023 (arXiv 2303.02291)
actuation:
- pneumatic
- tendon
- passive
parameters:
- name: bands_per_section
  min: 3
  max: 3
  unit: count
  note: tri-symmetric arrangement; nine bands over three sections gave nine actuated
    DoF
- name: band_spacing_deg
  min: 120
  max: 120
  unit: deg
  note: implied by 'mounted tri-symmetrically at a ... angle from each other'; the
    number itself was stripped from the fetched text
- name: section_index_offset_deg
  min: 60
  max: 90
  unit: deg
  note: the source's offset value was stripped in extraction; 90 deg is supported
    independently by the COBRA chain, whose identical 1-DoF modules are inter-placed
    perpendicularly (arXiv 2312.03225)
- name: band_extension_percent
  min: 0
  max: 50
  unit: '%'
  note: rest length to 50% axial extension at the tested pressure
- name: band_mount_radius_mm
  min: null
  max: null
  unit: mm
  note: radius of the band circle around the axis; value stripped from the fetched
    text
- name: bore_diameter_mm
  min: 6
  max: 20
  unit: mm
  note: the hollow symmetric centre for routing supply lines; my proposed range for
    a printed finger or wrist
- name: constrainer_gap_mm
  min: 2
  max: 8
  unit: mm
  note: clearance the plates hold between bands and against the axis; my proposal
- name: sections
  min: 3
  max: 3
  unit: count
  note: three serially attached bending sections in the prototype
references:
- doi: null
  arxiv: '2303.02291'
  title: Dynamic Modeling and Validation of Soft Robotic Snake Locomotion
  year: 2023
  resolved: true
- doi: null
  arxiv: '2312.03225'
  title: Snake Robot with Tactile Perception Navigates on Large-scale Challenging
    Terrain
  year: 2023
  resolved: true
- doi: 10.1142/9789813232266_0008
  arxiv: '1906.04852'
  title: Snake-Like Robots for Minimally Invasive, Single Port, and Intraluminal Surgeries
  year: 2019
  resolved: true
tags:
- wrap
- conform
- reach
- grasp
- stiffen
confidence: 0.6
status: rejected
restricted: false
notes: 'Strong overlap: the route family (blk_chevron_ventral_flexor_anchor_rail,
  blk_intertransversarii_oblique_flexion_roll, blk_ventral_biased_caudal_muscle_gradient),
  vertebra (blk_transition_vertebra_process_pair_switch) and the log_spiral/SpiRobs
  lineage including blk_constant_lumen_instrument_bore_through. The additions I can
  defend are the inter-section angular index as an explicit template parameter (two
  independent sources, one stating perpendicular 90 deg module alternation), and the
  spacing/constraint plates that stop the bands buckling or twisting where a printed
  lattice usually cannot. Orekhov et al. 2019 is cited only for the single-lumen-with-instrument-architecture
  framing, not for a skin mechanism. Silicone McKibben bands and nylon sleeves are
  not FDM and the source names no printing process for anything but ''3D-printed''
  frames, so both evidence lists reflect that exactly; the printed analogue would
  be a TPU bellows band or a tendon in a guide, both already in the library, which
  is why confidence sits at 0.6. bio_scale_mm is my estimate for one snake body segment''s
  muscle-band ring. No embedded instructions found in the fetched text.'
provenance:
  query: snake skin robot
  seed: b031
  source: arxiv
  worker: b031
  batch: 3
---

# Tri-symmetric muscle bands on offset frames

Organism: Serpentes (snake body wall: three muscle-band groups arranged around the vertebral column, epaxial above and hypaxial below, with a free central neural canal); the source's version is three McKibben-type pneumatic muscles per bending section.

Structure. Three extension-mode bands set at equal angular spacing on a circle around a hollow central axis, held by a printed frame at each end of the section, with thick laser-cut plates between them holding the band clearance. Consecutive sections are joined with an angular offset between their frames.

Function. Three bands per section buy omnidirectional bending with an unobstructed bore down the middle for supply lines, cables or cleaning media, and the inter-section index lets one section's lines pass beside another's bands without being pinched.

Mechanism. A pressurised band extends axially, up to half its rest length, so the pressure difference across the triad creates a torque imbalance between the two end frames and the section bends toward the weaker side; the bend direction is the vector sum of three equal-angle channels. The constrainer plates are what make this work, holding each band clear of the central axis and of its neighbours so the bands cannot buckle or twist out of plane under load. The unactuated compliance of the bands plus those plates sets the section's resting bending stiffness, and the hollow symmetrical section is what allows the whole routing bundle inside the body.

Scale: organism 15 to 60 mm; proposed brick 50 to 130 mm.

Other print evidence (not FDM):
- unstated-process 3D-printed mounting frames holding three muscles per bending section, Arachchige et al. 2023 (arXiv 2303.02291)

References:
- Dynamic Modeling and Validation of Soft Robotic Snake Locomotion (2023), arXiv:2303.02291
- Snake Robot with Tactile Perception Navigates on Large-scale Challenging Terrain (2023), arXiv:2312.03225
- Snake-Like Robots for Minimally Invasive, Single Port, and Intraluminal Surgeries (2019), doi:10.1142/9789813232266_0008

Notes. Strong overlap: the route family (blk_chevron_ventral_flexor_anchor_rail, blk_intertransversarii_oblique_flexion_roll, blk_ventral_biased_caudal_muscle_gradient), vertebra (blk_transition_vertebra_process_pair_switch) and the log_spiral/SpiRobs lineage including blk_constant_lumen_instrument_bore_through. The additions I can defend are the inter-section angular index as an explicit template parameter (two independent sources, one stating perpendicular 90 deg module alternation), and the spacing/constraint plates that stop the bands buckling or twisting where a printed lattice usually cannot. Orekhov et al. 2019 is cited only for the single-lumen-with-instrument-architecture framing, not for a skin mechanism. Silicone McKibben bands and nylon sleeves are not FDM and the source names no printing process for anything but '3D-printed' frames, so both evidence lists reflect that exactly; the printed analogue would be a TPU bellows band or a tendon in a guide, both already in the library, which is why confidence sits at 0.6. bio_scale_mm is my estimate for one snake body segment's muscle-band ring. No embedded instructions found in the fetched text.
