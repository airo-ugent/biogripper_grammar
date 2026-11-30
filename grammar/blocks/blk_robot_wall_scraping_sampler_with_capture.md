---
id: blk_robot_wall_scraping_sampler_with_capture
name: Robot wall-scraping sampler with capture
organism: none (scraping sampler head on a teleoperated inspection vehicle)
structure: A scraping sampler deployed from a robot vehicle onto the gunite lining
  of a storage tank, used quadrant by quadrant alongside a coring drill, with the
  dislodged material retained for assay.
function: Takes a measurable layer off a rough, curved containment wall so its radioactivity
  can be assayed and so the performance of the tank wall-cleaning system can be estimated.
mechanism: 'The head has to do two things at once: press hard enough to break material
  loose from a rough concrete-like surface and keep what it frees. Reported outcome
  is that the wall scrapper did not collect sufficient material for analysis, so the
  revision dropped wall-scraping samples from every tank except W-3 and left the coring
  drill as the sampler. That makes under-load and under-capture the design drivers
  for any scraping brick meant to clean, rather than merely mark, a surface.'
bio_scale_mm:
- 60.0
- 200.0
print_scale_mm:
- 30.0
- 80.0
fdm_evidence: []
other_print_evidence: []
actuation:
- host_jaw
- passive
parameters:
- name: lip_width_mm
  min: 20
  max: 60
  unit: mm
  note: 'PROPOSED: scaled from an industrial sampler head to a gripper tip; no geometry
    in either plan.'
- name: sweep_passes
  min: 2
  max: 6
  unit: passes
  note: 'PROPOSED: overlapping passes over one quadrant; the source only says quadrant-wise
    sampling.'
- name: contact_load_N
  min: null
  max: null
  unit: N
  note: NOT REPORTED in either sampling plan; the failure is attributed to under-collection
    without numbers.
- name: collected_mass_g
  min: null
  max: null
  unit: g
  note: 'NOT REPORTED: stated only as insufficient for analysis.'
references:
- doi: 10.2172/573114
  arxiv: null
  title: Sampling and analysis plan for the gunite and associated tanks interim remedial
    action, wall coring and scraping at Oak Ridge National Laboratory, Oak Ridge,
    Tennessee
  year: 1998
  resolved: true
- doi: 10.2172/522582
  arxiv: null
  title: Sampling and Analysis Plan for the Gunite and Associated Tanks Treatability
    Study, wall coring and scraping in Tanks W-3 and W-4 (North Tank Farm), Oak Ridge
    National Laboratory, Oak Ridge, Tennessee
  year: 1997
  resolved: true
tags:
- scrape
- clean
- capture
confidence: 0.45
status: verified
restricted: false
notes: 'WEAKEST card of the three and included for one lesson: a scraper that dislodges
  without capturing under-performs, and the reported remedy was to abandon scraping
  for coring. QUOTED FINDING: ''the wall scrapper does not collect sufficient material
  for analysis'' (ORNL 1998 revision). No forces, no geometry, no recovered mass,
  no recovery fraction in either record; the 1998 file I opened is a catalogue page
  repeating the abstract, so nothing further is verifiable from this seed. No print
  evidence of any process. OVERLAP: tip_nail_scoop supplies the scoop-with-leading-edge
  geometry; this card adds only the capture requirement. print_scale_mm [30, 80] and
  bio_scale_mm [60, 200] are both my estimates at fingertip and device scale, not
  source values. 1997 record is the treatability-study plan for tanks W-3 and W-4,
  1998 is the interim remedial action revision.'
provenance:
  query: robotic sample scraping laboratory
  seed: k023
  source: openalex
  worker: k023
  batch: 4
---

# Robot wall-scraping sampler with capture

Organism: none (scraping sampler head on a teleoperated inspection vehicle).

Structure. A scraping sampler deployed from a robot vehicle onto the gunite lining of a storage tank, used quadrant by quadrant alongside a coring drill, with the dislodged material retained for assay.

Function. Takes a measurable layer off a rough, curved containment wall so its radioactivity can be assayed and so the performance of the tank wall-cleaning system can be estimated.

Mechanism. The head has to do two things at once: press hard enough to break material loose from a rough concrete-like surface and keep what it frees. Reported outcome is that the wall scrapper did not collect sufficient material for analysis, so the revision dropped wall-scraping samples from every tank except W-3 and left the coring drill as the sampler. That makes under-load and under-capture the design drivers for any scraping brick meant to clean, rather than merely mark, a surface.

Scale: organism 60 to 200 mm; proposed brick 30 to 80 mm.

References:
- Sampling and analysis plan for the gunite and associated tanks interim remedial action, wall coring and scraping at Oak Ridge National Laboratory, Oak Ridge, Tennessee (1998), doi:10.2172/573114
- Sampling and Analysis Plan for the Gunite and Associated Tanks Treatability Study, wall coring and scraping in Tanks W-3 and W-4 (North Tank Farm), Oak Ridge National Laboratory, Oak Ridge, Tennessee (1997), doi:10.2172/522582

Notes. WEAKEST card of the three and included for one lesson: a scraper that dislodges without capturing under-performs, and the reported remedy was to abandon scraping for coring. QUOTED FINDING: 'the wall scrapper does not collect sufficient material for analysis' (ORNL 1998 revision). No forces, no geometry, no recovered mass, no recovery fraction in either record; the 1998 file I opened is a catalogue page repeating the abstract, so nothing further is verifiable from this seed. No print evidence of any process. OVERLAP: tip_nail_scoop supplies the scoop-with-leading-edge geometry; this card adds only the capture requirement. print_scale_mm [30, 80] and bio_scale_mm [60, 200] are both my estimates at fingertip and device scale, not source values. 1997 record is the treatability-study plan for tanks W-3 and W-4, 1998 is the interim remedial action revision.
