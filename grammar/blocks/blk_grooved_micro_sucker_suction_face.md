---
id: blk_grooved_micro_sucker_suction_face
name: Grooved micro-sucker suction face
organism: Sinogastromyzon szechuanensis (Chinese hillstream loach), groove pattern
  on the fin surface the abdomen presses onto rocks
structure: The rock-facing fin surface carries regularly distributed stripe-like grooves
  instead of a smooth seal. The copied device puts grooves of set length, width and
  number on the working face of a conventional 55 mm suction cup and chamfers the
  internal groove edges at half the groove width.
function: Lets the fish hold on to rocks in fast-flowing streams. In the bionic cup
  it raises the pull-off adsorption force and slows the leak-down of the sealed cavity,
  so the part stays stuck longer.
mechanism: A groove edge seals against the substrate as a separate small sucker, so
  one macro seal is backed by many micro cavities that all have to be re-formed while
  lifting, and holding force tracks negative-pressure holding time. Wider or longer
  grooves deform too easily and stop forming micro-suckers so force falls, while adding
  grooves adds cavities and raises force.
bio_scale_mm:
- 5.0
- 25.0
print_scale_mm:
- 30.0
- 55.0
fdm_evidence: []
other_print_evidence:
- silicone rubber suckers cast from moulds prepared by 3D printing, printing process
  not stated, Cong 2024
actuation:
- passive
- vacuum
parameters:
- name: cup_diam_mm
  min: 30
  max: 55
  unit: mm
  note: source uses a standard 55 mm engineering cup
- name: groove_length_mm
  min: 2
  max: 10
  unit: mm
  note: test levels 2, 6, 10 mm; longer grooves reduce force
- name: groove_width_mm
  min: 0.5
  max: 1.5
  unit: mm
  note: test levels 0.5, 1.0, 1.5 mm; optimum shifts with length
- name: groove_number
  min: 30
  max: 50
  unit: count
  note: test levels 30, 40, 50; more grooves raise force
- name: groove_chamfer_mm
  min: 0.25
  max: 0.75
  unit: mm
  note: set to half the groove width to keep sharp internal edges off the seal
- name: groove_layout
  min: null
  max: null
  unit: null
  note: source uses cylindrical stripe pits; per-sample layout not recoverable from
    the text
- name: face_skin_mm
  min: 0.8
  max: 2.0
  unit: mm
  note: 'proposed: thin face so grooves can seal; thicker section near the cup centre
    raises stored elastic energy'
references:
- doi: 10.1016/j.eml.2024.102273
  arxiv: null
  title: Design the bionic sucker with high adsorption performance based on Sinogastromyzon
    szechuanensis
  year: 2024
  resolved: true
- doi: 10.1002/admt.202301387
  arxiv: null
  title: 'Bionic Adhesion Systems: From Natural Design to Artificial Application'
  year: 2023
  resolved: true
tags:
- adhere
- conform
- grasp
- reach
confidence: 0.75
status: verified
restricted: false
notes: 'Measured values (Cong 2024, on PMMA): standard sucker adsorption force 33.20
  N; best sample 3# +71.22 percent over standard (about 56.8 N, my arithmetic from
  the reported percentage); worst sample 19# 29.02 N, -12.61 percent; 4#, 20# and
  26# similar to standard; 10#, 19#, 22# and 25# below standard. Sealing time for
  the cavity vacuum to fall from 50 percent to 0 percent: standard 11341.5 s, 3# 39353.18
  s, 19# 4274.59 s (-62.31 percent). Adsorption force and holding time follow the
  same law. Design of experiments was 3 factors x 3 levels on 27 cups, pull force
  averaged over 20 repeats. FDM evidence: none - the paper says only that the moulds
  were prepared by 3D printing and the suckers were silicone cast from them, so by
  the batch rule the parts belong in other_print_evidence; printing the grooved face
  directly in TPU is the obvious untested step. bio_scale_mm is my estimate: the source
  reports no dimension for the fish or its grooved fin field (only the 55 mm cup and
  the groove levels), so treat 5-25 mm as unverified and confirm before scaling. Class
  mismatch worth flagging: a fish (loach), not an insect, plant, reptile or mollusc,
  kept because the seed is sucker morphology and this is the only hit with measured
  forces. No overlap with an existing sucker brick (the library has none); conceptually
  adjacent to pad_tread, whose ridge and channel faces shear rather than seal.'
provenance:
  query: octopus sucker teeth gripper
  seed: c020
  source: openalex
  worker: c020
  batch: 4
---

# Grooved micro-sucker suction face

Organism: Sinogastromyzon szechuanensis (Chinese hillstream loach), groove pattern on the fin surface the abdomen presses onto rocks.

Structure. The rock-facing fin surface carries regularly distributed stripe-like grooves instead of a smooth seal. The copied device puts grooves of set length, width and number on the working face of a conventional 55 mm suction cup and chamfers the internal groove edges at half the groove width.

Function. Lets the fish hold on to rocks in fast-flowing streams. In the bionic cup it raises the pull-off adsorption force and slows the leak-down of the sealed cavity, so the part stays stuck longer.

Mechanism. A groove edge seals against the substrate as a separate small sucker, so one macro seal is backed by many micro cavities that all have to be re-formed while lifting, and holding force tracks negative-pressure holding time. Wider or longer grooves deform too easily and stop forming micro-suckers so force falls, while adding grooves adds cavities and raises force.

Scale: organism 5 to 25 mm; proposed brick 30 to 55 mm.

Other print evidence (not FDM):
- silicone rubber suckers cast from moulds prepared by 3D printing, printing process not stated, Cong 2024

References:
- Design the bionic sucker with high adsorption performance based on Sinogastromyzon szechuanensis (2024), doi:10.1016/j.eml.2024.102273
- Bionic Adhesion Systems: From Natural Design to Artificial Application (2023), doi:10.1002/admt.202301387

Notes. Measured values (Cong 2024, on PMMA): standard sucker adsorption force 33.20 N; best sample 3# +71.22 percent over standard (about 56.8 N, my arithmetic from the reported percentage); worst sample 19# 29.02 N, -12.61 percent; 4#, 20# and 26# similar to standard; 10#, 19#, 22# and 25# below standard. Sealing time for the cavity vacuum to fall from 50 percent to 0 percent: standard 11341.5 s, 3# 39353.18 s, 19# 4274.59 s (-62.31 percent). Adsorption force and holding time follow the same law. Design of experiments was 3 factors x 3 levels on 27 cups, pull force averaged over 20 repeats. FDM evidence: none - the paper says only that the moulds were prepared by 3D printing and the suckers were silicone cast from them, so by the batch rule the parts belong in other_print_evidence; printing the grooved face directly in TPU is the obvious untested step. bio_scale_mm is my estimate: the source reports no dimension for the fish or its grooved fin field (only the 55 mm cup and the groove levels), so treat 5-25 mm as unverified and confirm before scaling. Class mismatch worth flagging: a fish (loach), not an insect, plant, reptile or mollusc, kept because the seed is sucker morphology and this is the only hit with measured forces. No overlap with an existing sucker brick (the library has none); conceptually adjacent to pad_tread, whose ridge and channel faces shear rather than seal.
