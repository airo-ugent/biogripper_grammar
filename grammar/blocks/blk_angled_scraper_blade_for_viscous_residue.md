---
id: blk_angled_scraper_blade_for_viscous_residue
name: Angled scraper blade for viscous residue
organism: none (squeegee/scraper blade lip dragged through a viscous residue strip
  on a flat surface)
structure: A straight, flat, solid blade that spans the full width of a viscous strip
  lying on a horizontal surface, so no residue escapes past its ends. It is presented
  to the strip at an orientation angle rather than square-on to the stroke, which
  slants the fluid contact line along the edge.
function: Clears a uniform-width bead or film of viscous residue off the surface in
  one pass, the working action of a window squeegee or wiper blade. The slant is there
  to lower the force needed along the direction of travel for a given clearing speed.
mechanism: The blade is drawn through the strip at a prescribed speed U and the fluid
  wedge raised ahead of the edge resists it, so the applied force splits into a component
  along the stroke and a lateral component. Jansons' extension of G. I. Taylor's scraper
  problem makes the scraper's orientation to the strip the design variable and asks
  what setting minimises the component of force in the direction of motion at fixed
  speed. The abstract reports no optimum angle, no force and no film thickness, so
  this card carries the design idea (slip the lip to the stroke, do not square it)
  rather than a number.
bio_scale_mm:
- 50.0
- 300.0
print_scale_mm:
- 20.0
- 80.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- servo
parameters:
- name: blade_slant_to_stroke_deg
  min: 0
  max: 60
  unit: deg
  note: the source's actual design variable (orientation of the scraper to the fluid
    strip); the abstract gives no value, 0-60 is my proposed print sweep
- name: edge_inclination_to_surface_deg
  min: 20
  max: 70
  unit: deg
  note: proposed for a printed lip; not stated in the source
- name: edge_radius_mm
  min: 0.2
  max: 1.5
  unit: mm
  note: proposed squeegee-lip sharpness; source models a flat solid edge with no radius
- name: span_width_mm
  min: 20
  max: 80
  unit: mm
  note: the source requires the scraper to span the full strip width, so the printed
    version must not leave end bypass; width set by a cobot jaw
- name: residue_strip_height_mm
  min: 0.1
  max: 3
  unit: mm
  note: source treats the strip as of uniform width and height but quotes no value
- name: stroke_speed_mm_s
  min: 20
  max: 200
  unit: mm/s
  note: speed U is the fixed input of the analysis; no value quoted in the abstract
- name: normal_load_n
  min: 1
  max: 10
  unit: N
  note: proposed; the analysis is of a blade shearing fluid, not of a loaded contact
- name: blade_thickness_mm
  min: 1.5
  max: 5
  unit: mm
  note: source assumes a rigid flat blade; printed PETG/TPU body thickness I would
    span
references:
- doi: 10.1063/1.866519
  arxiv: null
  title: A new angle on G. I. Taylor’s scraper
  year: 1987
  resolved: true
tags:
- scrape
- wipe
- clean
confidence: 0.6
status: verified
restricted: false
notes: 'OVERLAP: restates part of tip_nail_scoop (nail-backed slanted peeling lip,
  wedge_deg 10..45, edge_mm 0.8..2, soft edge on a hard backing). That brick tilts
  the lip against the surface; this card adds the other, orthogonal angle - the slant
  of the blade relative to the stroke direction, taken from the fluid-mechanics literature
  - and an analytic reference, so keep it as a parameter row on tip_nail_scoop rather
  than a new brick. It does not overlap pad_bristle or pad_tread (no discrete elements,
  no friction tread). MEASURED VALUES: none - the only readable source is a theory
  note whose abstract states the optimisation question and reports no angle, force,
  speed or film thickness in the text I could read; every numeric range above is my
  proposal, each flagged as such. SCALE: bio_scale_mm is not organism size and is
  not source-reported - the source is a continuum model with no physical specimen
  - so I put the scale of a real hand squeegee/scraper blade edge (order 50-300 mm)
  as the reference geometry the print is scaled down from. print_scale_mm 20-80 mm
  chosen as a blade that spans one gripper jaw across a curved panel (20 mm for an
  inside corner, 80 mm where two jaws carry the strip), consistent with the library''s
  existing tip widths. WHY CONFIDENCE IS NOT HIGHER: this mechanism class is decided
  by FDM evidence and there is none - no source in the seed printed or built anything,
  so fdm_evidence and other_print_evidence are both empty; 0.6 says only that a slanted
  rigid-backed lip with a 0.2-1.5 mm edge is straightforward to print in TPU or PETG,
  not that anyone measured it. ACTUATION: the source says nothing about driving; passive
  + host_jaw is the minimal reading (the blade only needs the robot''s drag stroke
  and normal load) and servo is listed solely for setting the slant angle. EMBEDDED
  INSTRUCTIONS: none found - no fetched text, only the hits list and the bricks file.'
provenance:
  query: scraper blade angle residue removal
  seed: k017
  source: crossref
  worker: k017
  batch: 4
---

# Angled scraper blade for viscous residue

Organism: none (squeegee/scraper blade lip dragged through a viscous residue strip on a flat surface).

Structure. A straight, flat, solid blade that spans the full width of a viscous strip lying on a horizontal surface, so no residue escapes past its ends. It is presented to the strip at an orientation angle rather than square-on to the stroke, which slants the fluid contact line along the edge.

Function. Clears a uniform-width bead or film of viscous residue off the surface in one pass, the working action of a window squeegee or wiper blade. The slant is there to lower the force needed along the direction of travel for a given clearing speed.

Mechanism. The blade is drawn through the strip at a prescribed speed U and the fluid wedge raised ahead of the edge resists it, so the applied force splits into a component along the stroke and a lateral component. Jansons' extension of G. I. Taylor's scraper problem makes the scraper's orientation to the strip the design variable and asks what setting minimises the component of force in the direction of motion at fixed speed. The abstract reports no optimum angle, no force and no film thickness, so this card carries the design idea (slip the lip to the stroke, do not square it) rather than a number.

Scale: organism 50 to 300 mm; proposed brick 20 to 80 mm.

References:
- A new angle on G. I. Taylor’s scraper (1987), doi:10.1063/1.866519

Notes. OVERLAP: restates part of tip_nail_scoop (nail-backed slanted peeling lip, wedge_deg 10..45, edge_mm 0.8..2, soft edge on a hard backing). That brick tilts the lip against the surface; this card adds the other, orthogonal angle - the slant of the blade relative to the stroke direction, taken from the fluid-mechanics literature - and an analytic reference, so keep it as a parameter row on tip_nail_scoop rather than a new brick. It does not overlap pad_bristle or pad_tread (no discrete elements, no friction tread). MEASURED VALUES: none - the only readable source is a theory note whose abstract states the optimisation question and reports no angle, force, speed or film thickness in the text I could read; every numeric range above is my proposal, each flagged as such. SCALE: bio_scale_mm is not organism size and is not source-reported - the source is a continuum model with no physical specimen - so I put the scale of a real hand squeegee/scraper blade edge (order 50-300 mm) as the reference geometry the print is scaled down from. print_scale_mm 20-80 mm chosen as a blade that spans one gripper jaw across a curved panel (20 mm for an inside corner, 80 mm where two jaws carry the strip), consistent with the library's existing tip widths. WHY CONFIDENCE IS NOT HIGHER: this mechanism class is decided by FDM evidence and there is none - no source in the seed printed or built anything, so fdm_evidence and other_print_evidence are both empty; 0.6 says only that a slanted rigid-backed lip with a 0.2-1.5 mm edge is straightforward to print in TPU or PETG, not that anyone measured it. ACTUATION: the source says nothing about driving; passive + host_jaw is the minimal reading (the blade only needs the robot's drag stroke and normal load) and servo is listed solely for setting the slant angle. EMBEDDED INSTRUCTIONS: none found - no fetched text, only the hits list and the bricks file.
