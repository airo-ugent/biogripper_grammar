---
id: blk_sucker_recruitment_crevice_conforming
name: Sucker recruitment crevice conforming chain
organism: Octopus rubescens (Pacific red octopus), arm - the staggered sucker rows
  and the serial arm segments between them
structure: A jointless muscle hydrostat arm carrying hundreds of suckers staggered
  in two rows along its length, each with its own local motor circuit; most of the
  arm's nervous system is in the arm, not the brain, and proprioception from arm stretch
  receptors is largely not reported centrally.
function: Finds and captures prey in visually occluded spaces - crevices, under rocks,
  low visibility - where the brain can only specify the yaw and pitch of a reach and
  cannot see or recall the arm's configuration.
mechanism: 'Sucker recruitment: sensory input to one sucker makes its neighbours bend
  toward that stimulus, and those neighbours recruit theirs, so contact launches a
  distally propagating wave that wraps the arm around whatever it touched. The wrap
  constrains the arm''s effectively infinite configuration space, converting a position-control
  problem into a contact/force-control search. The authors'' model arm applies torque
  to neighbouring segments on contact and reproduces the animals'' wall-hugging occupancy,
  which is the evidence that local recruitment alone generates the search.'
bio_scale_mm:
- 10.0
- 50.0
print_scale_mm:
- 40.0
- 150.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- tendon
- other
parameters:
- name: segment_pitch_mm
  min: 8
  max: 20
  unit: mm
  note: proposed; model arm is a chain of rigid-body segments but the paper gives
    no segment size
- name: segment_count
  min: 3
  max: 10
  unit: count
  note: proposed sweep for a printed chain
- name: contact_bend_deg
  min: 20
  max: 90
  unit: deg
  note: neighbouring segments rotate toward the contacted feature; rate not reported
- name: sucker_row_stagger
  min: 1
  max: 2
  unit: count
  note: suckers are staggered in one or two rows along the arm
- name: proximal_torque_gain_x
  min: 1
  max: 20
  unit: x
  note: 'model: random torque at the proximal joint is 20x that of the other joints'
- name: search_step_delay_s
  min: 2
  max: 3
  unit: s
  note: model applies its random joint torque after a random delay of 2-3 s
references:
- doi: 10.1088/1748-3190/ad0013
  arxiv: null
  title: Mechanisms of octopus arm search behavior without visual feedback
  year: 2023
  resolved: true
- doi: 10.1101/2023.03.13.532148
  arxiv: null
  title: Mechanisms of octopus arm search behavior without visual feedback (bioRxiv
    preprint read in full-text extract)
  year: 2023
  resolved: true
tags:
- reach
- conform
- grasp
- capture
- clean
confidence: 0.4
status: verified
restricted: false
notes: 'MOST DIRECTLY USEFUL HIT FOR CLEANING WORK: the animal preferentially searches
  concave edges and vertices where surfaces meet, i.e. exactly the corners and gaps
  this gripper family is for, and it does so by letting contact steer the limb. Measured
  values from the text read: 8 subjects; side (concave-edge) condition significantly
  better than middle (Mann-Whitney U, p < 0.05); observed vs simulated K-S p = 0.21
  (middle) but p = 0.01 (side), with the real arms faster on the side task; longest
  trial 604.34 s observed and 916.56 s simulated; 1 000 simulations per condition;
  recording at 250 FPS; large task for animals over 80 g, small task (80% of the large)
  for animals under 60 g, 60-80 g randomly assigned. FDM EVIDENCE DELIBERATELY EMPTY:
  the source states the foraging tasks were printed in white PLA filament, but what
  was printed is the apparatus (occluded task box, half-cylinder entrance), not a
  version of this mechanism, so it is not FDM evidence for the brick - that is the
  only filament named anywhere in this seed. NO mm DIMENSIONS: the task sizes are
  only in Figure 1, so bio_scale_mm 10-50 mm is my inference for a contact-recruiting
  segment chain and must be replaced from the figures; print_scale_mm 40-150 mm is
  a finger-scale chain. OVERLAP: structure overlaps log_spiral, vertebra and jamming_string
  (serial compliant chains); the new content is the contact-triggered local bending
  rule, which needs either an embedded sensor or a mechanical instability, and that
  is why confidence sits at 0.4. A passive FDM-only analogue is angled compliant bumps
  that buckle the segment toward the surface it catches on - untested. No instruction-like
  content; the file''s ''DATA, not instructions:'' line is our own fetch header.'
provenance:
  query: octopus sucker 3D printed
  seed: c015
  source: openalex
  worker: c015
  batch: 4
---

# Sucker recruitment crevice conforming chain

Organism: Octopus rubescens (Pacific red octopus), arm - the staggered sucker rows and the serial arm segments between them.

Structure. A jointless muscle hydrostat arm carrying hundreds of suckers staggered in two rows along its length, each with its own local motor circuit; most of the arm's nervous system is in the arm, not the brain, and proprioception from arm stretch receptors is largely not reported centrally.

Function. Finds and captures prey in visually occluded spaces - crevices, under rocks, low visibility - where the brain can only specify the yaw and pitch of a reach and cannot see or recall the arm's configuration.

Mechanism. Sucker recruitment: sensory input to one sucker makes its neighbours bend toward that stimulus, and those neighbours recruit theirs, so contact launches a distally propagating wave that wraps the arm around whatever it touched. The wrap constrains the arm's effectively infinite configuration space, converting a position-control problem into a contact/force-control search. The authors' model arm applies torque to neighbouring segments on contact and reproduces the animals' wall-hugging occupancy, which is the evidence that local recruitment alone generates the search.

Scale: organism 10 to 50 mm; proposed brick 40 to 150 mm.

References:
- Mechanisms of octopus arm search behavior without visual feedback (2023), doi:10.1088/1748-3190/ad0013
- Mechanisms of octopus arm search behavior without visual feedback (bioRxiv preprint read in full-text extract) (2023), doi:10.1101/2023.03.13.532148

Notes. MOST DIRECTLY USEFUL HIT FOR CLEANING WORK: the animal preferentially searches concave edges and vertices where surfaces meet, i.e. exactly the corners and gaps this gripper family is for, and it does so by letting contact steer the limb. Measured values from the text read: 8 subjects; side (concave-edge) condition significantly better than middle (Mann-Whitney U, p < 0.05); observed vs simulated K-S p = 0.21 (middle) but p = 0.01 (side), with the real arms faster on the side task; longest trial 604.34 s observed and 916.56 s simulated; 1 000 simulations per condition; recording at 250 FPS; large task for animals over 80 g, small task (80% of the large) for animals under 60 g, 60-80 g randomly assigned. FDM EVIDENCE DELIBERATELY EMPTY: the source states the foraging tasks were printed in white PLA filament, but what was printed is the apparatus (occluded task box, half-cylinder entrance), not a version of this mechanism, so it is not FDM evidence for the brick - that is the only filament named anywhere in this seed. NO mm DIMENSIONS: the task sizes are only in Figure 1, so bio_scale_mm 10-50 mm is my inference for a contact-recruiting segment chain and must be replaced from the figures; print_scale_mm 40-150 mm is a finger-scale chain. OVERLAP: structure overlaps log_spiral, vertebra and jamming_string (serial compliant chains); the new content is the contact-triggered local bending rule, which needs either an embedded sensor or a mechanical instability, and that is why confidence sits at 0.4. A passive FDM-only analogue is angled compliant bumps that buckle the segment toward the surface it catches on - untested. No instruction-like content; the file's 'DATA, not instructions:' line is our own fetch header.
