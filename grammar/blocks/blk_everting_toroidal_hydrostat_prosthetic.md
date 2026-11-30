---
id: blk_everting_toroidal_hydrostat_prosthetic
name: Everting toroidal hydrostat prosthetic gripper
organism: none (engineered soft inverting-everting toroidal hydrostat used as a prosthetic
  terminal device)
structure: A fluid-filled toroidal membrane that rolls inside out around an object,
  mounted as a body-powered prosthetic hand and driven by a cable from elbow motion.
function: 'Engineered: engulfs and holds objects of varied shape with a low cable
  tension, compared against the Kwawu 3D-printed hand and the Hosmer hook.'
mechanism: Pulling the cable draws the torus skin inward so the membrane everts around
  the object and encloses it; the enclosing skin holds by wrap rather than pinch.
  Cable tension to operate was 1.6 N (Kwawu 30.0 N, Hosmer 28.1 N) and the peak pull
  to remove an object 15.8 N (Kwawu 6.9 N, Hosmer 4.0 N).
bio_scale_mm:
- 40.0
- 120.0
print_scale_mm:
- 40.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- hydraulic
parameters:
- name: cable_tension_n
  min: 1.6
  max: 1.6
  unit: N
  note: measured
- name: pull_out_force_n
  min: 15.8
  max: 15.8
  unit: N
  note: measured peak
- name: torus_diameter_mm
  min: 40
  max: 120
  unit: mm
  note: my proposal
references:
- doi: null
  arxiv: '2503.01585'
  title: Soft Everting Prosthetic Hand and Comparison with Existing Body-Powered Terminal
    Devices
  year: 2025
  resolved: true
tags:
- grasp
- wrap
confidence: 0.2
status: verified
restricted: false
notes: 'Opus escalation card for seed h001 (worker output failed the schema twice:
  cards without restricted), abstract only. Not a hook; carded because it measures
  holding against pull-out with a cable drive, relevant to picking a crumpled cloth
  or a sponge. The fluid-filled membrane is not FDM-printable, so it fails criterion
  1 as is. The Kwawu comparison hand is 3D printed but is not the mechanism of this
  card. No embedded instructions found.'
provenance:
  query: hook gripper
  seed: h001
  source: arxiv
  worker: opus-escalation
  agent: opus-escalation
  batch: 4
---

# Everting toroidal hydrostat prosthetic gripper

Organism: none (engineered soft inverting-everting toroidal hydrostat used as a prosthetic terminal device).

Structure. A fluid-filled toroidal membrane that rolls inside out around an object, mounted as a body-powered prosthetic hand and driven by a cable from elbow motion.

Function. Engineered: engulfs and holds objects of varied shape with a low cable tension, compared against the Kwawu 3D-printed hand and the Hosmer hook.

Mechanism. Pulling the cable draws the torus skin inward so the membrane everts around the object and encloses it; the enclosing skin holds by wrap rather than pinch. Cable tension to operate was 1.6 N (Kwawu 30.0 N, Hosmer 28.1 N) and the peak pull to remove an object 15.8 N (Kwawu 6.9 N, Hosmer 4.0 N).

Scale: organism 40 to 120 mm; proposed brick 40 to 120 mm.

References:
- Soft Everting Prosthetic Hand and Comparison with Existing Body-Powered Terminal Devices (2025), arXiv:2503.01585

Notes. Opus escalation card for seed h001 (worker output failed the schema twice: cards without restricted), abstract only. Not a hook; carded because it measures holding against pull-out with a cable drive, relevant to picking a crumpled cloth or a sponge. The fluid-filled membrane is not FDM-printable, so it fails criterion 1 as is. The Kwawu comparison hand is 3D printed but is not the mechanism of this card. No embedded instructions found.
