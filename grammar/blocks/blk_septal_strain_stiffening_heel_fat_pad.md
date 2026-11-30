---
id: blk_septal_strain_stiffening_heel_fat_pad
name: Septal strain-stiffening heel fat pad
organism: Homo sapiens (human heel fat pad)
structure: A fibroadipose cushion under the calcaneus whose load-bearing part is not
  the fat but the collagen-and-elastin septa that envelope the adipocytes and confine
  their movement. The septa attach to the skin on one side and the periosteum on the
  other, so the fat is held inside a wall network rather than lying free. Histology
  reports the septa as thickening ('incrassation') and becoming disorganised when
  their collagen bundles and elastin strands break.
function: It dissipates the stress of weight-bearing - walking, running, jumping,
  landing - so that peak plantar pressure is spread and the calcaneus and skin are
  protected. Reduced septal damping is linked to tissue damage and to heel pain, and
  in symptomatic heels the elastic properties were unaltered while energy loss within
  the tissue was reduced.
mechanism: 'At small compression the septa are slack and the fat moves, so the pad
  is soft; as the septal network is taken up it goes into tension and the same deflection
  costs far more force, so stiffness rises with strain. In vivo the initial stiffness
  was 32 N/mm and the final stiffness 212 N/mm under a transient gait loading whose
  deformation rate changed rapidly through the step, producing an irregular, non-quasi-static
  load-deformation curve. The hysteretic wall material (not geometry alone) does the
  dissipating: energy-dissipation ratio 0.66, so roughly a third of the energy comes
  back.'
bio_scale_mm:
- 10.0
- 20.5
print_scale_mm:
- 20.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: initial_stiffness
  min: 32
  max: 32
  unit: N/mm
  note: heel pad at the start of the loading half-cycle during walking; digital fluoroscope
    synced to a pressure platform (Wearing 2011)
- name: final_stiffness
  min: 212
  max: 296
  unit: N/mm
  note: in vivo final stiffness 212 N/mm = 6.6x initial; cadaveric heels impacted
    at 1.45 J gave 296 N/mm. The 6.6x soft-to-hard ratio is the design target, not
    the absolute force
- name: working_travel
  min: 10.3
  max: 10.7
  unit: mm
  note: in vivo peak pad deformation 10.3 mm, against 10.7 mm cited as the limit of
    pain tolerance, i.e. the pad works near its full travel; scale the print's travel
    to the same fraction of its free height
- name: energy_dissipation_ratio
  min: 0.54
  max: 0.78
  unit: '-'
  note: '0.66 +/- 0.12 (mean +/- SD). A TPU print should be measured for the same
    number: hysteresis loop area over input energy'
- name: unloaded_thickness
  min: 7.2
  max: 20.5
  unit: mm
  note: 'method-dependent: ultrasound gave 10.36 mm healthy / 7.23 mm with heel fat
    pad syndrome, radiographs gave 19.55-20.45 mm unloaded on the same kind of pad.
    Kumar 2022 is a review of exactly this disagreement'
- name: loaded_over_unloaded_thickness
  min: 0.6
  max: 0.69
  unit: '-'
  note: '''compressibility'' as defined in the studies (Chang 2022, radiographs, both
    groups): 26-40% total compression under body weight'
- name: peak_pressure_to_spread
  min: 28.4
  max: 31.7
  unit: N/cm2
  note: peak barefoot heel pressure during normal-speed walking on an embedded force
    platform (Chang 2022). Reference load for sizing a printed brick
- name: deformation_rate_regime
  min: null
  max: null
  unit: Hz
  note: sources state only that transient walking loading gives rapidly changing deformation
    rates and irregular load-deformation curves; no rate value is reported, so characterise
    a print quasi-statically AND at 0.5-2 Hz and report the gap
references:
- doi: 10.1186/1757-1146-4-s1-i14
  arxiv: null
  title: 'The heel fat pad: mechanical properties and clinical applications'
  year: 2011
  resolved: true
- doi: 10.5005/jp-journals-10040-1246
  arxiv: null
  title: 'Different Measurement Methods of Heel Pad Thickness and their Clinical Implications:
    A Narrative Review'
  year: 2022
  resolved: true
- doi: 10.1186/s13047-022-00568-x
  arxiv: null
  title: What do we actually know about a common cause of plantar heel pain? A scoping
    review of heel fat pad syndrome
  year: 2022
  resolved: true
- doi: 10.1080/03009740600905398
  arxiv: null
  title: Ultrasonography and magnetic resonance imaging of heel fat pad inflammatory‐oedematous
    lesions in rheumatoid arthritis
  year: 2006
  resolved: true
tags:
- conform
- stiffen
- grasp
- wipe
- scrape
confidence: 0.65
status: merged
restricted: false
notes: 'OVERLAP: same anatomy as blk_heel_pad_closed_cell_septal_mesh (verified) and
  blk_heel_pad_compartmented_lattice (merged), and the geometry is also in pad_plain''s
  source list. What this card adds is the force-deflection signature those two geometry
  cards do not carry: the 6.6x soft-to-hard ratio, the 0.66 dissipation ratio and
  the near-full-travel working point, which are the numbers a printed template should
  be tuned to hit rather than just a cell shape. Also related to blk_strain_stiffening_series_elastic_tendon
  and blk_tendon_slack_take_up_strain_stiffening, which are slack-take-up in a tendon;
  here the same principle is spread over a 3D wall network, so the stiffening is broadband
  and hysteretic, not a single engagement point. Related in spirit to blk_gear_shifted_stepped_stiffness_spring_seat
  (discrete steps) - this is the continuous version. PRINT SCALE: no source printed
  or robotised this pad, so 20-45 mm is my proposal: a monolithic TPU fingertip inlay
  about 30 mm long, 20 mm wide, 8-12 mm thick for a cobot gripper, holding the same
  30-40% compression as the bio pad. NOT FDM EVIDENCE, deliberately empty: Matteoli
  2010 ''On heel pad elasticity modeling'' built a 3D finite-element mesh of the pad
  from 0.7 mm isotropic MRI voxels - a computational model, not a print - and it has
  no DOI or arXiv id in the hit, so it cannot appear in references; it is the best
  available description of the septal geometry''s scale. Clinical viscoelastic heel
  cups are moulded commercial devices, process unstated, so also not listed as print
  evidence. Embedded-instruction scan: the fetched full texts opened with a wrapper
  line labelling them data; no persuasive or instruction-like text found in the three
  full texts I read.'
provenance:
  query: heel fat pad septa structure
  seed: z001
  source: openalex
  worker: z001
  batch: 2
---

# Septal strain-stiffening heel fat pad

Organism: Homo sapiens (human heel fat pad).

Structure. A fibroadipose cushion under the calcaneus whose load-bearing part is not the fat but the collagen-and-elastin septa that envelope the adipocytes and confine their movement. The septa attach to the skin on one side and the periosteum on the other, so the fat is held inside a wall network rather than lying free. Histology reports the septa as thickening ('incrassation') and becoming disorganised when their collagen bundles and elastin strands break.

Function. It dissipates the stress of weight-bearing - walking, running, jumping, landing - so that peak plantar pressure is spread and the calcaneus and skin are protected. Reduced septal damping is linked to tissue damage and to heel pain, and in symptomatic heels the elastic properties were unaltered while energy loss within the tissue was reduced.

Mechanism. At small compression the septa are slack and the fat moves, so the pad is soft; as the septal network is taken up it goes into tension and the same deflection costs far more force, so stiffness rises with strain. In vivo the initial stiffness was 32 N/mm and the final stiffness 212 N/mm under a transient gait loading whose deformation rate changed rapidly through the step, producing an irregular, non-quasi-static load-deformation curve. The hysteretic wall material (not geometry alone) does the dissipating: energy-dissipation ratio 0.66, so roughly a third of the energy comes back.

Scale: organism 10 to 20.5 mm; proposed brick 20 to 45 mm.

References:
- The heel fat pad: mechanical properties and clinical applications (2011), doi:10.1186/1757-1146-4-s1-i14
- Different Measurement Methods of Heel Pad Thickness and their Clinical Implications: A Narrative Review (2022), doi:10.5005/jp-journals-10040-1246
- What do we actually know about a common cause of plantar heel pain? A scoping review of heel fat pad syndrome (2022), doi:10.1186/s13047-022-00568-x
- Ultrasonography and magnetic resonance imaging of heel fat pad inflammatory‐oedematous lesions in rheumatoid arthritis (2006), doi:10.1080/03009740600905398

Notes. OVERLAP: same anatomy as blk_heel_pad_closed_cell_septal_mesh (verified) and blk_heel_pad_compartmented_lattice (merged), and the geometry is also in pad_plain's source list. What this card adds is the force-deflection signature those two geometry cards do not carry: the 6.6x soft-to-hard ratio, the 0.66 dissipation ratio and the near-full-travel working point, which are the numbers a printed template should be tuned to hit rather than just a cell shape. Also related to blk_strain_stiffening_series_elastic_tendon and blk_tendon_slack_take_up_strain_stiffening, which are slack-take-up in a tendon; here the same principle is spread over a 3D wall network, so the stiffening is broadband and hysteretic, not a single engagement point. Related in spirit to blk_gear_shifted_stepped_stiffness_spring_seat (discrete steps) - this is the continuous version. PRINT SCALE: no source printed or robotised this pad, so 20-45 mm is my proposal: a monolithic TPU fingertip inlay about 30 mm long, 20 mm wide, 8-12 mm thick for a cobot gripper, holding the same 30-40% compression as the bio pad. NOT FDM EVIDENCE, deliberately empty: Matteoli 2010 'On heel pad elasticity modeling' built a 3D finite-element mesh of the pad from 0.7 mm isotropic MRI voxels - a computational model, not a print - and it has no DOI or arXiv id in the hit, so it cannot appear in references; it is the best available description of the septal geometry's scale. Clinical viscoelastic heel cups are moulded commercial devices, process unstated, so also not listed as print evidence. Embedded-instruction scan: the fetched full texts opened with a wrapper line labelling them data; no persuasive or instruction-like text found in the three full texts I read.
