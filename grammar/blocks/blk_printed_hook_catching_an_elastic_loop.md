---
id: blk_printed_hook_catching_an_elastic_loop
name: Printed hook catching an elastic loop
organism: None reported (engineered material-extrusion printed strap whose end hooks
  capture an elastic loop; the library's biological archetype for this is the burdock
  hook on a fibre loop)
structure: A flat printed strap whose web is 0.4 to 4.0 mm thick, terminating in rigid
  open hooks over which a looped elastic cord is hung; seven commercial hook layouts
  compared side by side.
function: It takes the retaining load off the wearer's ears by moving it to a head
  band, and still lets the loop be attached and detached by hand repeatedly. Read
  as a brick, it is a printed hook patch that captures a loop, cord or cloth edge
  and holds it under tension.
mechanism: 'Retention is form closure: the loop can only escape by riding over the
  hook throat, so hook size sets the slip load, and the study found thin-web bands
  did not break easily but shed the ear loops more often while thick webs were stronger
  and pressed harder on the face. Behind that, the hook is a short PLA cantilever
  loaded axially in use (10 N in the model) and tested to failure at 100 mm/min after
  a 0.1 kgf pretension. The designable trade is hook fracture versus loop shed, tuned
  by web thickness and hook depth rather than by material.'
bio_scale_mm:
- 10.0
- 60.0
print_scale_mm:
- 15.0
- 50.0
fdm_evidence:
- Seven mask tension release bands with end hooks, printed in 3.0 mm PLA on a Creatbot
  C52 material-extrusion printer at 0.2 mm layers, 100 percent fill, 40 mm/s, 220
  C nozzle and 45 C bed, ten copies each, Su 2022
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: web thickness
  min: 0.4
  max: 4.0
  unit: mm
  note: range across the seven bands; thin webs shed loops, thick webs break later
    and press more
- name: hook throat opening
  min: null
  max: null
  unit: mm
  note: the paper reports that hook size affected the magnitude of the external force,
    without a number
- name: hook depth behind the throat
  min: null
  max: null
  unit: mm
  note: not stated; the variable that sets escape load for a given loop cord
- name: layer height
  min: 0.2
  max: 0.2
  unit: mm
  note: with 100 percent fill, i.e. a solid hook rather than a lattice
- name: fill density
  min: 100
  max: 100
  unit: '%'
  note: solid infill chosen so hook strength is geometry-limited
- name: print speed
  min: 40
  max: 40
  unit: mm/s
  note: nozzle 220 C, bed 45 C, PLA E = 3149 MPa and Poisson 0.36 used in the model
- name: axial service load
  min: 10
  max: 10
  unit: N
  note: load applied by the elastic lanyard in the finite element model
- name: hook array pitch
  min: null
  max: null
  unit: mm
  note: not in this source; the step the library's density-governed hook-array brick
    can supply
references:
- doi: 10.3390/s22155897
  arxiv: null
  title: Evaluations of 3D-Printed Surgical Mask Tension Release Bands for Common
    COVID-19 Use with Biomechanics, Sensor Array System, and Finite Element Analysis
  year: 2022
  resolved: true
tags:
- lock
- capture
- grasp
- clean
confidence: 0.9
status: verified
restricted: false
notes: 'Deliberate repeat: overlaps blk_printed_hook_tab_catching_a_loop (printed
  PLA straps with end hooks capturing an elastic loop) and sits near blk_printed_hook_posts_tensioning_elastic
  and blk_density_governed_hook_array_engagement. It adds an FDM reference with the
  print recipe, the slip-versus-fracture trade and the 0.4-4.0 mm web thickness span.
  No organism, so bio_scale_mm is the strap-and-hook part scale (web thickness carried
  in parameters) and print_scale_mm is my proposal for a fingertip hook strip. The
  extracted full text is a garbled two-column PDF that stops in the finite-element
  methods section, so the hook-dimension table and breaking loads could not be read;
  only the abstract''s findings are used.'
provenance:
  query: 3D printed hook array fabric attachment
  seed: p009
  source: s2
  worker: p009
  batch: 3
---

# Printed hook catching an elastic loop

Organism: None reported (engineered material-extrusion printed strap whose end hooks capture an elastic loop; the library's biological archetype for this is the burdock hook on a fibre loop).

Structure. A flat printed strap whose web is 0.4 to 4.0 mm thick, terminating in rigid open hooks over which a looped elastic cord is hung; seven commercial hook layouts compared side by side.

Function. It takes the retaining load off the wearer's ears by moving it to a head band, and still lets the loop be attached and detached by hand repeatedly. Read as a brick, it is a printed hook patch that captures a loop, cord or cloth edge and holds it under tension.

Mechanism. Retention is form closure: the loop can only escape by riding over the hook throat, so hook size sets the slip load, and the study found thin-web bands did not break easily but shed the ear loops more often while thick webs were stronger and pressed harder on the face. Behind that, the hook is a short PLA cantilever loaded axially in use (10 N in the model) and tested to failure at 100 mm/min after a 0.1 kgf pretension. The designable trade is hook fracture versus loop shed, tuned by web thickness and hook depth rather than by material.

Scale: organism 10 to 60 mm; proposed brick 15 to 50 mm.

FDM evidence:
- Seven mask tension release bands with end hooks, printed in 3.0 mm PLA on a Creatbot C52 material-extrusion printer at 0.2 mm layers, 100 percent fill, 40 mm/s, 220 C nozzle and 45 C bed, ten copies each, Su 2022

References:
- Evaluations of 3D-Printed Surgical Mask Tension Release Bands for Common COVID-19 Use with Biomechanics, Sensor Array System, and Finite Element Analysis (2022), doi:10.3390/s22155897

Notes. Deliberate repeat: overlaps blk_printed_hook_tab_catching_a_loop (printed PLA straps with end hooks capturing an elastic loop) and sits near blk_printed_hook_posts_tensioning_elastic and blk_density_governed_hook_array_engagement. It adds an FDM reference with the print recipe, the slip-versus-fracture trade and the 0.4-4.0 mm web thickness span. No organism, so bio_scale_mm is the strap-and-hook part scale (web thickness carried in parameters) and print_scale_mm is my proposal for a fingertip hook strip. The extracted full text is a garbled two-column PDF that stops in the finite-element methods section, so the hook-dimension table and breaking loads could not be read; only the abstract's findings are used.
