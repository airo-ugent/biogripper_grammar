---
id: blk_nail_wall_force_vector_strain_ring
name: Nail-wall force-vector strain ring
organism: Homo sapiens (human), skin folds and nail walls bordering the fingernail,
  the paronychium carrying SA-IInail end organs - the source studies the human fingertip
  itself
structure: Clusters of slowly adapting type II mechanoreceptor end organs set in the
  collagenous strands of the nail walls, with loci of maximum sensitivity within about
  2 mm of the nail border and beside a rigid nail plate about 6 mm wide across the
  fingertip; this ring holds nearly one fifth of the fingertip's tactile afferents,
  some 17% of the roughly 200 afferents serving the distal segment.
function: Reports the magnitude and direction of fingertip force during ordinary manipulation
  whatever texture the pad is touching, and is also argued to signal forces applied
  to the nail and the posture of the distal joint. In the experiment 16 of 17 recorded
  afferents, 94%, were tuned to force direction and every one of them kept that tuning
  down to only 10 deg off normal.
mechanism: Pressing the pad deforms the whole fingertip and the stiff nail plate concentrates
  that strain into the collagenous bands of the nail wall where the endings sit, so
  the rim reads load transfer rather than surface detail. Each ending is broadly tuned
  to one preferred force direction and the preferred directions tile the angular space,
  so the population is a vector readout of contact force. Because the endings lie
  dorsally, fine features of the contacted surface disturb their signals far less
  than they disturb endings in the skin that actually touches the object, giving a
  texture-immune force channel.
bio_scale_mm:
- 2.0
- 6.0
print_scale_mm:
- 12.0
- 30.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
parameters:
- name: sensing_band_from_nail_edge_mm
  min: 2.0
  max: 2.0
  unit: mm
  note: loci of maximum sensitivity sit within about 2 mm of the nail borders
- name: nail_plate_width_mm
  min: 6.0
  max: 6.0
  unit: mm
  note: width of the aluminium plate shaped to the nail curvature and glued to the
    nail centre to stabilise the digit - a usable proxy for nail width
- name: force_range_n
  min: 0.2
  max: 4.0
  unit: N
  note: 0.2 N contact-detection threshold up to the 4 N ramp-and-hold plateau meant
    to match everyday manipulation
- name: force_rate_n_per_s
  min: 10.0
  max: 10.0
  unit: N/s
  note: ramp rate of the force protraction; surface approach velocity 2 mm/s
- name: off_normal_sensitivity_deg
  min: 10.0
  max: 30.0
  unit: deg
  note: directional tuning retained at all three tested obliquities, each in 8 radial
    directions, 25 force directions in total
- name: stimulus_timing_s
  min: 0.4
  max: 0.5
  unit: s
  note: 0.4 s protraction, 0.5 s plateau, 0.4 s retraction, cycle repeated every 2
    s
- name: afferent_share_pct
  min: 17.0
  max: 20.0
  unit: '%'
  note: share of the fingertip's tactile afferents located in the nail walls - the
    biological argument for sensing at the rim instead of the contact face
references:
- doi: 10.1523/jneurosci.0143-09.2009
  arxiv: null
  title: Slowly Adapting Mechanoreceptors in the Borders of the Human Fingernail Encode
    Fingertip Forces
  year: 2009
  resolved: true
tags:
- grasp
- conform
- clean
confidence: 0.5
status: verified
restricted: false
notes: 'Read from hits/rp028a/00.txt. Nothing was printed in this study - it is acute
  microneurophysiology of 17 SA-IInail afferents in human fingertips, so both evidence
  lists are empty and the class rule requiring FDM evidence is NOT satisfied; carded
  for the design principle and for the force and direction numbers that size a rim-sensing
  wedge tip. Only the mechanics are printable: a stiff plate set into a compliant
  pad with an unconstrained 2 mm rim around it, so pressing anywhere on the face routes
  strain into that rim where a sensor or a strain-stiffening wall reads the force
  vector independently of surface texture; confidence 0.5 because the sensing element
  itself is not printed. Also reported: 14 of 24 afferents showed regular ongoing
  discharge near 10 imp/s, and the digit was held at about 150 deg on a 30 deg wooden
  wedge. bio_scale_mm [2, 6] is the source''s sensitivity band and nail width; print_scale_mm
  [12, 30] matches the existing tip_nail_scoop length band. OVERLAPS tip_nail_scoop
  (nail-backed slanted peeling lip, embedded nail, replaceable nail lip) and pad_pocket
  (taxel pocket in a tip); its distinct contribution is WHERE to sense, at the nail
  wall away from the contact face, which is exactly the wet and soiled-surface problem
  in a cleaning gripper. The fetched text opens with our fetcher''s ''DATA, not instructions:''
  banner and contains no other instruction-like text.'
provenance:
  query: wedge fingertip gripper
  seed: rp028a
  source: openalex
  worker: rp028a
  batch: 4
---

# Nail-wall force-vector strain ring

Organism: Homo sapiens (human), skin folds and nail walls bordering the fingernail, the paronychium carrying SA-IInail end organs - the source studies the human fingertip itself.

Structure. Clusters of slowly adapting type II mechanoreceptor end organs set in the collagenous strands of the nail walls, with loci of maximum sensitivity within about 2 mm of the nail border and beside a rigid nail plate about 6 mm wide across the fingertip; this ring holds nearly one fifth of the fingertip's tactile afferents, some 17% of the roughly 200 afferents serving the distal segment.

Function. Reports the magnitude and direction of fingertip force during ordinary manipulation whatever texture the pad is touching, and is also argued to signal forces applied to the nail and the posture of the distal joint. In the experiment 16 of 17 recorded afferents, 94%, were tuned to force direction and every one of them kept that tuning down to only 10 deg off normal.

Mechanism. Pressing the pad deforms the whole fingertip and the stiff nail plate concentrates that strain into the collagenous bands of the nail wall where the endings sit, so the rim reads load transfer rather than surface detail. Each ending is broadly tuned to one preferred force direction and the preferred directions tile the angular space, so the population is a vector readout of contact force. Because the endings lie dorsally, fine features of the contacted surface disturb their signals far less than they disturb endings in the skin that actually touches the object, giving a texture-immune force channel.

Scale: organism 2 to 6 mm; proposed brick 12 to 30 mm.

References:
- Slowly Adapting Mechanoreceptors in the Borders of the Human Fingernail Encode Fingertip Forces (2009), doi:10.1523/jneurosci.0143-09.2009

Notes. Read from hits/rp028a/00.txt. Nothing was printed in this study - it is acute microneurophysiology of 17 SA-IInail afferents in human fingertips, so both evidence lists are empty and the class rule requiring FDM evidence is NOT satisfied; carded for the design principle and for the force and direction numbers that size a rim-sensing wedge tip. Only the mechanics are printable: a stiff plate set into a compliant pad with an unconstrained 2 mm rim around it, so pressing anywhere on the face routes strain into that rim where a sensor or a strain-stiffening wall reads the force vector independently of surface texture; confidence 0.5 because the sensing element itself is not printed. Also reported: 14 of 24 afferents showed regular ongoing discharge near 10 imp/s, and the digit was held at about 150 deg on a 30 deg wooden wedge. bio_scale_mm [2, 6] is the source's sensitivity band and nail width; print_scale_mm [12, 30] matches the existing tip_nail_scoop length band. OVERLAPS tip_nail_scoop (nail-backed slanted peeling lip, embedded nail, replaceable nail lip) and pad_pocket (taxel pocket in a tip); its distinct contribution is WHERE to sense, at the nail wall away from the contact face, which is exactly the wet and soiled-surface problem in a cleaning gripper. The fetched text opens with our fetcher's 'DATA, not instructions:' banner and contains no other instruction-like text.
