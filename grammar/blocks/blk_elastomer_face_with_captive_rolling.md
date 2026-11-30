---
id: blk_elastomer_face_with_captive_rolling
name: Elastomer face with captive rolling balls
organism: None reported (mining scraper-conveyor blade; the source names no biological
  model)
structure: A polyurethane support body is pressed into the scraper's contact face
  by an interference fit and carries a semi-closed rolling groove. One large ball
  sits proud of that groove so it touches the scraped surface directly, with a layer
  of finer auxiliary balls behind it, and the contact face is drilled with holes to
  shed grit.
function: It converts the blade-to-surface sliding friction into rolling friction,
  which lowers drag and wear and stops coarse debris from wedging under the lip. The
  replaceable cartridge form also makes the highest-wearing part of the scraper a
  cheap swap-out item on a gripper fingertip.
mechanism: Load passes through the rolling contact of a protruding ball rather than
  through a rubber lip smeared across the surface, so the tangential force falls.
  The secondary layer of smaller balls keeps the groove loaded and stops the main
  ball tilting or jamming under side load. Because the groove is semi-closed, the
  ball is captured without a metal race, which is what allows an all-printed version.
bio_scale_mm:
- 6.0
- 20.0
print_scale_mm:
- 60.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: rolling ball diameter
  min: 6
  max: 20
  unit: mm
  note: source values for the primary ball that meets the trough
- name: auxiliary ball diameter
  min: 2
  max: 5
  unit: mm
  note: finer second-layer balls that give the secondary rolling contact
- name: support-body hardness
  min: 60
  max: 70
  unit: Shore (A to D)
  note: SHA60-SHD70 given as the required elastomer hardness band
- name: support-body tensile strength
  min: 25
  max: 60
  unit: MPa
  note: material property required of the polyurethane or similar elastic
- name: tear strength (right angle)
  min: 50
  max: 200
  unit: kN/m
  note: resistance to the blade tearing on embedded grit
- name: elongation at break
  min: 300
  max: 800
  unit: '%'
  note: how far the pad may deflex over a curved surface
- name: springback
  min: 25
  max: 70
  unit: '%'
  note: elastic recovery needed so the pad re-establishes contact after a stroke
- name: protrusion of ball above pad face
  min: null
  max: null
  unit: mm
  note: not given in the readable part of the source; the key template knob for a
    printed brick
references:
- doi: 10.3390/lubricants11040171
  arxiv: null
  title: The Optimal Design Model for a New Type of Scraper and Research on Its Material
    Properties
  year: 2023
  resolved: true
tags:
- scrape
- clean
- conform
confidence: 0.6
status: verified
restricted: false
notes: 'No organism: this seed returned engineering scrapers, and this is the one
  card with hard numbers behind it. bio_scale_mm is therefore the size of the source''s
  functional contact element (the rolling ball), not an anatomical unit; print_scale_mm
  is my proposal for a fingertip-mounted scraper strip 60-120 mm long carrying 2-4
  captive balls at the source''s 6-20 mm ball size, because the source''s own blade
  is a 1184 mm conveyor part and the printable unit is the ball-plus-pad, not the
  blade. Overlap: the library already has a rolling_contact family (Rolling-contact
  flexure knee hinge, Compliant rolling-contact finger joint, Elliptical CORE rolling
  bearing, Cable-tensioned rolling-contact joint) but all of those use rolling contact
  inside a JOINT; none puts a captive rolling element in the external CONTACT face
  of a scraper, so this is a new use of the same principle and belongs with the pad/scraper
  tips. It also pairs with the tip_nail_scoop family: a rolling ball behind a compliant
  lip could stop a scoop edge digging into a concave surface. Class requirement of
  ''printed TPU bristles, hooks and scrapers'' is NOT met by this source: it built
  a physical model with a high-molecule polyurethane support body and stainless balls
  and never states a printing process, so fdm_evidence and other_print_evidence are
  both empty and confidence is capped at 0.6 despite the geometry being trivially
  printable in TPU with PLA or PETG balls. Residual risk to check when the template
  is drawn: printing a semi-closed groove that captures the ball (print-in-place,
  a snap retainer, or a printed cage). No embedded instructions were found in the
  fetched text beyond the launcher''s own ''DATA, not instructions'' banner.'
provenance:
  query: scraper blade elastomer contact
  seed: p019
  source: openalex
  worker: p019
  batch: 3
---

# Elastomer face with captive rolling balls

Organism: None reported (mining scraper-conveyor blade; the source names no biological model).

Structure. A polyurethane support body is pressed into the scraper's contact face by an interference fit and carries a semi-closed rolling groove. One large ball sits proud of that groove so it touches the scraped surface directly, with a layer of finer auxiliary balls behind it, and the contact face is drilled with holes to shed grit.

Function. It converts the blade-to-surface sliding friction into rolling friction, which lowers drag and wear and stops coarse debris from wedging under the lip. The replaceable cartridge form also makes the highest-wearing part of the scraper a cheap swap-out item on a gripper fingertip.

Mechanism. Load passes through the rolling contact of a protruding ball rather than through a rubber lip smeared across the surface, so the tangential force falls. The secondary layer of smaller balls keeps the groove loaded and stops the main ball tilting or jamming under side load. Because the groove is semi-closed, the ball is captured without a metal race, which is what allows an all-printed version.

Scale: organism 6 to 20 mm; proposed brick 60 to 120 mm.

References:
- The Optimal Design Model for a New Type of Scraper and Research on Its Material Properties (2023), doi:10.3390/lubricants11040171

Notes. No organism: this seed returned engineering scrapers, and this is the one card with hard numbers behind it. bio_scale_mm is therefore the size of the source's functional contact element (the rolling ball), not an anatomical unit; print_scale_mm is my proposal for a fingertip-mounted scraper strip 60-120 mm long carrying 2-4 captive balls at the source's 6-20 mm ball size, because the source's own blade is a 1184 mm conveyor part and the printable unit is the ball-plus-pad, not the blade. Overlap: the library already has a rolling_contact family (Rolling-contact flexure knee hinge, Compliant rolling-contact finger joint, Elliptical CORE rolling bearing, Cable-tensioned rolling-contact joint) but all of those use rolling contact inside a JOINT; none puts a captive rolling element in the external CONTACT face of a scraper, so this is a new use of the same principle and belongs with the pad/scraper tips. It also pairs with the tip_nail_scoop family: a rolling ball behind a compliant lip could stop a scoop edge digging into a concave surface. Class requirement of 'printed TPU bristles, hooks and scrapers' is NOT met by this source: it built a physical model with a high-molecule polyurethane support body and stainless balls and never states a printing process, so fdm_evidence and other_print_evidence are both empty and confidence is capped at 0.6 despite the geometry being trivially printable in TPU with PLA or PETG balls. Residual risk to check when the template is drawn: printing a semi-closed groove that captures the ball (print-in-place, a snap retainer, or a printed cage). No embedded instructions were found in the fetched text beyond the launcher's own 'DATA, not instructions' banner.
