---
id: blk_force_legible_flexure_scraper_neck
name: Force-legible flexure scraper neck
organism: none; compliant spatula neck between a rigid shank and a straight scraping
  edge
structure: A rigid mount, a neck of designed bending stiffness, then a straight thin
  band whose whole width is one uninterrupted contact line. Intentional compliance
  sits only in the neck.
function: Makes edge load inferable from the wrist wrench and contact state itself
  observable, so a robot can servo a tool it never modelled and keep contact while
  avoiding obstacles.
mechanism: 'Scraping interaction reduces to three usable features: a binary contact
  value, the line of contact, and the end-effector wrench (arXiv 2210.03836). Concentrating
  deflection in a designed neck makes tip deflection near-linear in tangential load,
  which fixes the complaint that measured wrist force does not equal tip force because
  commercial spatulas deform unpredictably. A straight band keeps contact one-dimensional,
  so contact loss is a clean signal rather than a pressure shift.'
bio_scale_mm:
- 60.0
- 120.0
print_scale_mm:
- 30.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- servo
parameters:
- name: neck_length
  min: 12
  max: 40
  unit: mm
  note: proposed; longer neck gives lower bending stiffness per wall
- name: neck_thickness
  min: 1
  max: 3
  unit: mm
  note: proposed; the variable you calibrate
- name: neck_width
  min: 4
  max: 12
  unit: mm
  note: proposed; keeps bending in the scrape plane, torsion out
- name: band_width
  min: 15
  max: 45
  unit: mm
  note: length of the contact line; proposed
- name: band_thickness
  min: 0.8
  max: 2.5
  unit: mm
  note: library wrist_cross_flexure blade_t band
- name: contact_line_deviation
  min: 0
  max: 0.3
  unit: mm
  note: proposed print tolerance for the contact line to stay a line
- name: tip_compliance
  min: null
  max: null
  unit: N/mm
  note: calibrate after printing; a known value is the point and no source states
    one
references:
- doi: null
  arxiv: '2210.03836'
  title: Learning the Dynamics of Compliant Tool-Environment Interaction for Visuo-Tactile
    Contact Servoing
  year: 2022
  resolved: true
- doi: null
  arxiv: '2603.10979'
  title: Learning Adaptive Force Control for Contact-Rich Sample Scraping with Heterogeneous
    Materials
  year: 2026
  resolved: true
tags:
- scrape
- wipe
- clean
- conform
confidence: 0.65
status: verified
restricted: false
notes: 'arXiv 2210.03836 is abstract-only for me (no text file in the hits); it supplies
  the three-feature contact representation and the frying-pan-with-spatula case. Neither
  source prints, measures or dimensions a neck, so nothing numeric here is measured
  and bio_scale_mm 60-120 mm is my estimate of a spatula. Confidence rests only on
  FDM flexures being routine in this library, not on printed proof. Overlap: flexure
  (hinge_mm 0.4-1.2) and wrist_cross_flexure (blade_t 0.8-2.5) already carry the geometry;
  this adds a flexure whose job is force legibility at a scraping edge rather than
  rotation at a joint, and a contact-line tolerance as a print spec. It is a tip-to-shank
  interface, not a new joint brick.'
provenance:
  query: robot scraping
  seed: k001
  source: arxiv
  worker: k001
  batch: 4
---

# Force-legible flexure scraper neck

Organism: none; compliant spatula neck between a rigid shank and a straight scraping edge.

Structure. A rigid mount, a neck of designed bending stiffness, then a straight thin band whose whole width is one uninterrupted contact line. Intentional compliance sits only in the neck.

Function. Makes edge load inferable from the wrist wrench and contact state itself observable, so a robot can servo a tool it never modelled and keep contact while avoiding obstacles.

Mechanism. Scraping interaction reduces to three usable features: a binary contact value, the line of contact, and the end-effector wrench (arXiv 2210.03836). Concentrating deflection in a designed neck makes tip deflection near-linear in tangential load, which fixes the complaint that measured wrist force does not equal tip force because commercial spatulas deform unpredictably. A straight band keeps contact one-dimensional, so contact loss is a clean signal rather than a pressure shift.

Scale: organism 60 to 120 mm; proposed brick 30 to 60 mm.

References:
- Learning the Dynamics of Compliant Tool-Environment Interaction for Visuo-Tactile Contact Servoing (2022), arXiv:2210.03836
- Learning Adaptive Force Control for Contact-Rich Sample Scraping with Heterogeneous Materials (2026), arXiv:2603.10979

Notes. arXiv 2210.03836 is abstract-only for me (no text file in the hits); it supplies the three-feature contact representation and the frying-pan-with-spatula case. Neither source prints, measures or dimensions a neck, so nothing numeric here is measured and bio_scale_mm 60-120 mm is my estimate of a spatula. Confidence rests only on FDM flexures being routine in this library, not on printed proof. Overlap: flexure (hinge_mm 0.4-1.2) and wrist_cross_flexure (blade_t 0.8-2.5) already carry the geometry; this adds a flexure whose job is force legibility at a scraping edge rather than rotation at a joint, and a contact-line tolerance as a print spec. It is a tip-to-shank interface, not a new joint brick.
