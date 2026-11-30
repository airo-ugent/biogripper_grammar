---
id: blk_beetle_joint_hairy_brush_sweeper
name: Beetle joint hairy-brush sweeper
organism: Pachnoda marginata (Congo rose chafer)
structure: Some tens of long curved setae on the ventral side of the tibial base at
  the digging foreleg's femoro-tibial joint, 100 to 600 µm long and 10 to 15 µm thick
  at the base, arranged with the longest nearest the joint and the shortest distally,
  each shaft bearing numerous small sharp notches pointing toward the setal tip.
function: 'Keeps the joint clean while the beetle digs: it sweeps particles off the
  exposed femoral surface during each flexion and acts as a barrier at the ventral
  gap, all without any grooming action by the animal.'
mechanism: At 90 deg only the longest proximal setae lie on the femur, and as the
  joint flexes progressively more setae come into contact and their line density rises,
  so the swept area and the brush pressure grow through the stroke and particles are
  pushed clear of the gap. The notched, directionally rough shafts favour outward
  transport, and the sharpened scraper margin of the tibial concavity, sliding tightly
  over the femoral condyle, cleaned that surface within ten cycles in contamination
  tests with iron oxide powder.
bio_scale_mm:
- 0.1
- 0.6
print_scale_mm:
- 20.0
- 70.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- servo
parameters:
- name: bristle_length_mm
  min: 2.0
  max: 8.0
  unit: mm
  note: bio 0.1 to 0.6 mm; graded short distally to long proximally
- name: bristle_diameter_mm
  min: 0.6
  max: 1.6
  unit: mm
  note: bio 0.010 to 0.015 mm basal thickness
- name: brush_band_width_mm
  min: 15
  max: 45
  unit: mm
  note: print envelope for one link of a finger or wrist
- name: bristle_density_per_cm
  min: 3
  max: 10
  unit: per cm
  note: bio density rises with flexion; printed density is fixed
- name: engagement_gap_mm
  min: 0.3
  max: 1.5
  unit: mm
  note: bio dorsal gap 0.030 to 0.100 mm over joint travel
- name: articulation_angle_deg
  min: 0
  max: 90
  unit: deg
  note: bio ventral gap completely filled by the brush at 90 deg
- name: cleaning_cycles
  min: 10
  max: 1500
  unit: cycles
  note: scraper visible-clean in 10; pad and brush tested at 1000 to 1500 cycles
references:
- doi: 10.1038/s42003-022-03924-6
  arxiv: null
  title: 'Smart joints: auto-cleaning mechanism in the legs of beetles'
  year: 2022
  resolved: true
- doi: 10.1021/acs.nanolett.4c05480
  arxiv: null
  title: Bioinspired Active Dynamic Dust Remover for Multiscale Stardust Repelling
    of Unmanned Probe Surface.
  year: 2024
  resolved: true
tags:
- brush
- clean
- scrape
- wipe
- capture
confidence: 0.6
status: verified
restricted: false
notes: 'Fills the registry gap for joints that stay clean while they move: a brush
  ring moulded on a printed link, rubbed by its mating link, so cleaning costs no
  extra actuation and comes free with every dxl_joint, dxl_wrist or flexure articulation.
  No printed version in the source; mechanical argument is TPU 95A bristles 2 to 8
  mm long printed from a band anchored to one link, contacting the neighbour at 90
  deg of joint travel. Neither source printed anything: the Nano Letters entry is
  an abstract-only read of a fly-wing-and-leg-inspired magnetic cilia surface, cited
  because it reports that actively shaken cilia beat a passive dust-removal surface
  by 941 percent on multiscale particles, which argues for adding a periodic flick
  or a fast jaw stroke to a printed brush; its magnetic actuation is outside this
  project''s actuation set and it fabricated by self-assembly and template inversion,
  so it appears in no print-evidence field. Overlaps the microsetal seal card below
  and the damselfly comb; distinct from pad_scales because the bristles move relative
  to a smooth counter-surface.'
provenance:
  query: fly leg grooming setae particle removal
  seed: s086
  source: s2
  worker: s086
  batch: 1
---

# Beetle joint hairy-brush sweeper

Organism: Pachnoda marginata (Congo rose chafer).

Structure. Some tens of long curved setae on the ventral side of the tibial base at the digging foreleg's femoro-tibial joint, 100 to 600 µm long and 10 to 15 µm thick at the base, arranged with the longest nearest the joint and the shortest distally, each shaft bearing numerous small sharp notches pointing toward the setal tip.

Function. Keeps the joint clean while the beetle digs: it sweeps particles off the exposed femoral surface during each flexion and acts as a barrier at the ventral gap, all without any grooming action by the animal.

Mechanism. At 90 deg only the longest proximal setae lie on the femur, and as the joint flexes progressively more setae come into contact and their line density rises, so the swept area and the brush pressure grow through the stroke and particles are pushed clear of the gap. The notched, directionally rough shafts favour outward transport, and the sharpened scraper margin of the tibial concavity, sliding tightly over the femoral condyle, cleaned that surface within ten cycles in contamination tests with iron oxide powder.

Scale: organism 0.1 to 0.6 mm; proposed brick 20 to 70 mm.

References:
- Smart joints: auto-cleaning mechanism in the legs of beetles (2022), doi:10.1038/s42003-022-03924-6
- Bioinspired Active Dynamic Dust Remover for Multiscale Stardust Repelling of Unmanned Probe Surface. (2024), doi:10.1021/acs.nanolett.4c05480

Notes. Fills the registry gap for joints that stay clean while they move: a brush ring moulded on a printed link, rubbed by its mating link, so cleaning costs no extra actuation and comes free with every dxl_joint, dxl_wrist or flexure articulation. No printed version in the source; mechanical argument is TPU 95A bristles 2 to 8 mm long printed from a band anchored to one link, contacting the neighbour at 90 deg of joint travel. Neither source printed anything: the Nano Letters entry is an abstract-only read of a fly-wing-and-leg-inspired magnetic cilia surface, cited because it reports that actively shaken cilia beat a passive dust-removal surface by 941 percent on multiscale particles, which argues for adding a periodic flick or a fast jaw stroke to a printed brush; its magnetic actuation is outside this project's actuation set and it fabricated by self-assembly and template inversion, so it appears in no print-evidence field. Overlaps the microsetal seal card below and the damselfly comb; distinct from pad_scales because the bristles move relative to a smooth counter-surface.
