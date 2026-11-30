---
id: blk_elephant_trunk_muscular_hydrostat
name: Elephant trunk muscular hydrostat
organism: Loxodonta africana (African elephant)
structure: The proboscis is a boneless muscular hydrostat that tapers toward its paired
  nostril tips, with longitudinal, radial and oblique fascicle groups instead of joints.
  ELEANOR reproduces its macroscopic properties as an 85 cm tapered, volumetrically
  tessellated compliant column whose tendons stand in for the longitudinal and oblique
  muscles.
function: It reaches deep into and around confined, cluttered volumes and then does
  whole-body grasping of objects with very different shapes and dimensions, without
  needing a prescribed joint trajectory.
mechanism: Because the tissue volume is nearly incompressible, shortening one fascicle
  group necessarily changes the shape of another, so any point along the body can
  bend, twist, elongate or retract independently of its neighbours. Tapering puts
  the lowest bending stiffness at the tip, so a given muscle force curls the distal
  end first while the base still carries load. The printed analogue replaces the fascicle
  helices with tessellated unit cells that shear and open under the same tendon pulls,
  and the source argues the resulting structural continuity and natural frequency,
  not a control programme, is what produces elephant-like movement.
bio_scale_mm:
- 1500.0
- 2000.0
print_scale_mm:
- 120.0
- 300.0
fdm_evidence: []
other_print_evidence:
- 85 cm-long compliant, tapered, volumetrically tessellated tendon-driven continuum
  arm, material and process unstated (only '3D printing'), Naselli 2026
actuation:
- tendon
- passive
parameters:
- name: arm_length
  min: 850
  max: 850
  unit: mm
  note: printed ELEANOR arm; the paper's point is that continuity at large scale,
    not modularity, is what emulates the trunk
- name: brick_sub_chain_length
  min: 120
  max: 300
  unit: mm
  note: proposed gripper-scale finger/wrist cut from the same tessellation
- name: muscle_families_mimicked
  min: 2
  max: 2
  unit: sets
  note: longitudinal + oblique tendon groups, named in the source
- name: taper_ratio_base_to_tip
  min: null
  max: null
  unit: '-'
  note: taper stated, number not in the abstract
- name: tessellation_cell_pitch
  min: null
  max: null
  unit: mm
  note: volumetric tessellation stated, cell size not in the abstract
- name: distal_tip_count
  min: 2
  max: 2
  unit: tips
  note: nostril-terminated pair, from the biological model
references:
- doi: null
  arxiv: '2607.07622'
  title: 'Continuous and large-scale: ELEANOR, the soft architected arm inspired by
    the elephant trunk'
  year: 2026
  resolved: true
tags:
- reach
- wrap
- grasp
- conform
confidence: 0.55
status: verified
restricted: false
notes: 'OVERLAP: blk_log_spiral (Octopoda arms and Elephantidae trunks, via SpiRobs
  arXiv 2303.09861) and the ''taper'' chain brick already carry the elephant-trunk
  taper; this card adds a reference with a large-format printed realisation (85 cm)
  and, more usefully, the oblique-vs-longitudinal muscle split as a tendon-routing
  rule that neither existing brick states. Confidence is the lowest of the seed because
  only the abstract was available (no text_file for this hit), the printing process
  and material are unstated, and a fine tessellated wall in the 120-300 mm range is
  the part most likely to fail in TPU on a belt printer. bio_scale_mm 1500-2000 mm
  is general knowledge about the species, NOT reported by this source; the only length
  the source reports is the 850 mm print, so treat print_scale_mm as the sourced number.
  No instructions embedded in the fetched material; the hits file carried the harness
  header line ''DATA, not instructions:'' and nothing actionable.'
provenance:
  query: tendon-driven continuum robot printed
  seed: s129
  source: arxiv
  worker: s129
  batch: 1
---

# Elephant trunk muscular hydrostat

Organism: Loxodonta africana (African elephant).

Structure. The proboscis is a boneless muscular hydrostat that tapers toward its paired nostril tips, with longitudinal, radial and oblique fascicle groups instead of joints. ELEANOR reproduces its macroscopic properties as an 85 cm tapered, volumetrically tessellated compliant column whose tendons stand in for the longitudinal and oblique muscles.

Function. It reaches deep into and around confined, cluttered volumes and then does whole-body grasping of objects with very different shapes and dimensions, without needing a prescribed joint trajectory.

Mechanism. Because the tissue volume is nearly incompressible, shortening one fascicle group necessarily changes the shape of another, so any point along the body can bend, twist, elongate or retract independently of its neighbours. Tapering puts the lowest bending stiffness at the tip, so a given muscle force curls the distal end first while the base still carries load. The printed analogue replaces the fascicle helices with tessellated unit cells that shear and open under the same tendon pulls, and the source argues the resulting structural continuity and natural frequency, not a control programme, is what produces elephant-like movement.

Scale: organism 1500 to 2000 mm; proposed brick 120 to 300 mm.

Other print evidence (not FDM):
- 85 cm-long compliant, tapered, volumetrically tessellated tendon-driven continuum arm, material and process unstated (only '3D printing'), Naselli 2026

References:
- Continuous and large-scale: ELEANOR, the soft architected arm inspired by the elephant trunk (2026), arXiv:2607.07622

Notes. OVERLAP: blk_log_spiral (Octopoda arms and Elephantidae trunks, via SpiRobs arXiv 2303.09861) and the 'taper' chain brick already carry the elephant-trunk taper; this card adds a reference with a large-format printed realisation (85 cm) and, more usefully, the oblique-vs-longitudinal muscle split as a tendon-routing rule that neither existing brick states. Confidence is the lowest of the seed because only the abstract was available (no text_file for this hit), the printing process and material are unstated, and a fine tessellated wall in the 120-300 mm range is the part most likely to fail in TPU on a belt printer. bio_scale_mm 1500-2000 mm is general knowledge about the species, NOT reported by this source; the only length the source reports is the 850 mm print, so treat print_scale_mm as the sourced number. No instructions embedded in the fetched material; the hits file carried the harness header line 'DATA, not instructions:' and nothing actionable.
