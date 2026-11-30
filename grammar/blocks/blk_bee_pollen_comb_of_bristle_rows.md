---
id: blk_bee_pollen_comb_of_bristle_rows
name: Bee pollen comb of bristle rows
organism: Apis mellifera (western honey bee) worker, hind leg; same apparatus in Bombus
  impatiens (bumblebee) shown by shared Ubx expression
structure: A brush of eleven evenly spaced transverse rows of bristles on the front
  face of the enlarged hind-leg basitarsus, sitting just distal to the flattened tibia
  and next to the pollen press. It is the most orderly bristle pattern on the bee's
  leg; the queen's same segment has scattered bristles and no rows.
function: It gathers loose pollen off the body hairs and concentrates it into a stream
  that the bee packs into the load it carries home. Losing the rows (natural in queens,
  or after Ubx RNAi in workers) removes the ability to form a load.
mechanism: 'The comb presents a dense, countable rake face to the strokes of the opposite
  leg, so repeated passes sweep setal fields and hand the loosened pollen distally
  to the press; ordered rows keep the mass coherent instead of letting it redistribute
  over the segment. The source documents the pattern rather than its kinematics: Ubx
  depletion reduces the row number or destroys the row order, and shrinks the press
  in step with it, so feeder and blade behave as one coupled machine.'
bio_scale_mm:
- 2.5
- 5.0
print_scale_mm:
- 30.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: comb row count
  min: 11
  max: 11
  unit: rows
  note: Worker Apis mellifera has 11 neatly spaced rows on the T3 basitarsus (Medved
    2014, full text read); queen has none.
- name: row count for a printed plate
  min: 4
  max: 14
  unit: rows
  note: My proposed template span; the source gives only the biological value 11.
- name: row pitch at print scale
  min: 2.0
  max: 6.0
  unit: mm
  note: Not in source. About ten times the pitch implied by 11 rows across a ~3 mm
    comb field.
- name: bristle height at print scale
  min: 3.0
  max: 10.0
  unit: mm
  note: Not in source; chosen so a TPU bristle deflects and recovers over a wiping
    stroke rather than jamming at the root.
- name: bristle diameter at print scale
  min: 0.4
  max: 1.6
  unit: mm
  note: Not in source; bounded by ordinary FDM extrusion widths for a free-standing
    bristle.
- name: comb face width at print scale
  min: 20.0
  max: 45.0
  unit: mm
  note: 'My choice: a fingertip-width brush plate that can sit on one phalanx.'
- name: bristle rake angle
  min: null
  max: null
  unit: deg
  note: The source reports no inclination for these rows; leave it free and sweep
    it against the existing inclined-grooming-bristle brick.
references:
- doi: 10.1098/rsbl.2013.1021
  arxiv: null
  title: Ubx promotes corbicular development in Apis mellifera
  year: 2014
  resolved: true
tags:
- brush
- clean
- capture
confidence: 0.62
status: verified
restricted: false
notes: 'Overlap: the pad_bristle template brick and blk_ant_basitarsal_comb_antenna_strigil
  (Formica rufa basitarsal comb) and blk_obliquely_inclined_grooming_bristles already
  cover a rowed insect comb as a rake; this card adds the honeybee hind-leg comb specifically,
  with a hard counted row number (11) and the developmental evidence that order, not
  just presence, of rows is what matters. Adds no printed evidence: no source here
  printed anything. Doubt 1: the source gives no linear measurements, so bio_scale_mm
  is my own estimate of a worker Apis hind basitarsus (~2.5-5 mm) and print_scale_mm
  is my proposal, scaled about ten times up to sit on one gripper phalanx; only the
  row count 11 is source-reported. Doubt 2: the comb''s stroke kinematics are not
  measured in this paper, so the rake action is my inference from the structure and
  must not be quoted as biology. Doubt 3: the row-bearing comb and the scopal hairs
  it feeds are a single machine in the bee; splitting them across two bricks risks
  losing the hand-over step that is the whole point. No embedded instructions found
  in the fetched text.'
provenance:
  query: honeybee leg pollen comb grooming
  seed: b010
  source: s2
  worker: b010
  batch: 3
---

# Bee pollen comb of bristle rows

Organism: Apis mellifera (western honey bee) worker, hind leg; same apparatus in Bombus impatiens (bumblebee) shown by shared Ubx expression.

Structure. A brush of eleven evenly spaced transverse rows of bristles on the front face of the enlarged hind-leg basitarsus, sitting just distal to the flattened tibia and next to the pollen press. It is the most orderly bristle pattern on the bee's leg; the queen's same segment has scattered bristles and no rows.

Function. It gathers loose pollen off the body hairs and concentrates it into a stream that the bee packs into the load it carries home. Losing the rows (natural in queens, or after Ubx RNAi in workers) removes the ability to form a load.

Mechanism. The comb presents a dense, countable rake face to the strokes of the opposite leg, so repeated passes sweep setal fields and hand the loosened pollen distally to the press; ordered rows keep the mass coherent instead of letting it redistribute over the segment. The source documents the pattern rather than its kinematics: Ubx depletion reduces the row number or destroys the row order, and shrinks the press in step with it, so feeder and blade behave as one coupled machine.

Scale: organism 2.5 to 5 mm; proposed brick 30 to 60 mm.

References:
- Ubx promotes corbicular development in Apis mellifera (2014), doi:10.1098/rsbl.2013.1021

Notes. Overlap: the pad_bristle template brick and blk_ant_basitarsal_comb_antenna_strigil (Formica rufa basitarsal comb) and blk_obliquely_inclined_grooming_bristles already cover a rowed insect comb as a rake; this card adds the honeybee hind-leg comb specifically, with a hard counted row number (11) and the developmental evidence that order, not just presence, of rows is what matters. Adds no printed evidence: no source here printed anything. Doubt 1: the source gives no linear measurements, so bio_scale_mm is my own estimate of a worker Apis hind basitarsus (~2.5-5 mm) and print_scale_mm is my proposal, scaled about ten times up to sit on one gripper phalanx; only the row count 11 is source-reported. Doubt 2: the comb's stroke kinematics are not measured in this paper, so the rake action is my inference from the structure and must not be quoted as biology. Doubt 3: the row-bearing comb and the scopal hairs it feeds are a single machine in the bee; splitting them across two bricks risks losing the hand-over step that is the whole point. No embedded instructions found in the fetched text.
