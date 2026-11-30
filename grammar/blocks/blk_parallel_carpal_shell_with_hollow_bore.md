---
id: blk_parallel_carpal_shell_with_hollow_bore
name: Parallel carpal shell with hollow bore
organism: Homo sapiens (human carpus), rebuilt as the Carpal Wrist device
structure: 'Eight short links in two staggered rings between the forearm and the palm,
  closed around a clear central passage - the carpal tunnel. Canfield''s machine copies
  that layout: a fixed base ring, a tilting top plate, and all drives carried on the
  base side.'
function: In the wrist it points the hand in three directions while the median nerve
  and long flexor tendons pass unharmed through the middle under load. In the machine
  the same passage is a protected conduit for hoses and cables.
mechanism: Every link load closes a loop through the shell instead of cantilevering
  off the tool, which is where the high rigidity and payload-to-weight capacity come
  from. The symmetric parallel layout also gives closed-form forward and inverse kinematics
  and a large pointing workspace with no interior singularity, so the plate reaches
  its full tilt without a lock-up pose. Because the loops are symmetric, the same
  frame is reported to accept a variety of actuation schemes.
bio_scale_mm:
- 25.0
- 45.0
print_scale_mm:
- 70.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- servo
- other
parameters:
- name: link_count
  min: 8
  max: 8
  unit: links
  note: one link per carpal bone in the Carpal Wrist scheme
- name: degrees_of_freedom
  min: 3
  max: 3
  unit: null
  note: three-DOF pointing device
- name: link_size_mm
  min: 12
  max: 19
  unit: mm
  note: equivalent diameter of one carpal, converted by me from the reported bone
    volumes of 570-3701 mm^3 (pisiform to capitate); sets printable link wall and
    boss size
- name: interior_bore_mm
  min: 10
  max: 30
  unit: mm
  note: the open central passage is asserted with no dimension; this range is my proposal
    to clear a tendon set plus a cable harness
- name: housing_od_mm
  min: 70
  max: 120
  unit: mm
  note: proposal at cobot-wrist scale, mating iso50/rm49 on one side to finger_root
    or palm on the other
- name: interior_singularities
  min: 0
  max: 0
  unit: count
  note: workspace reported free of interior singularities, so no pose needs a wrist
    flip to escape
references:
- doi: 10.1115/96-detc/mech-1156
  arxiv: null
  title: Singularity and Dexterity Analysis of the Carpal Wrist
  year: 1996
  resolved: true
- doi: 10.1016/j.compmedimag.2017.12.003
  arxiv: null
  title: 'WRIST: A WRist Image Segmentation Toolkit for carpal bone delineation from
    MRI'
  year: 2017
  resolved: true
- doi: 10.1002/jor.1100030107
  arxiv: null
  title: 'Kinematic behavior of the human wrist joint: A roentgen-stereophotogrammetric
    analysis'
  year: 1985
  resolved: true
tags:
- reach
- conform
- clean
confidence: 0.5
status: verified
restricted: false
notes: 'Primary source is Canfield''s 1997 Virginia Tech dissertation ''Development
  of the Carpal Wrist; a Symmetric, Parallel-Architecture Robotic Wrist'' - its OA
  record (this seed''s 05.txt) is a repository landing page with the abstract and
  a PDF file list, no figures, no dimensions, and NO DOI or arXiv id, so the schema
  cannot carry it as a reference; the handle is http://hdl.handle.net/10919/30363
  and the curator may want it for the drawings. The 1998 hit ''Development of the
  carpal robotic wrist'' (10.1007/bfb0112981) has an empty abstract and is not cited.
  I used Foster 2017 only for the carpal-volume numbers (08.txt line 229, itself quoting
  Crisco et al.), never as a mechanism source. Scale honesty: Canfield gives no dimensions,
  so bio_scale_mm is the eight-bone carpal block that my volume conversion implies
  (roughly 12-19 mm per link, 25-45 mm across the block) and print_scale_mm is my
  proposal, not a printed or built size from any source. Evidence: the papers describe
  a built laboratory device but never say printed, so both evidence lists are empty;
  the plain mechanical case for FDM is six to eight rigid PETG links plus a printed
  base ring and tilting plate with TPU 95A bushings at the ball ends, printed as open
  loops and snapped or laced shut. Confidence sits at 0.5 because of exactly that:
  three closed loops in series is an FDM tolerance problem (slop turns a singularity-free
  mechanism into a bind), which one 90 mm coupon would settle. Overlap: different
  mechanism from wrist and dxl_wrist (seahorse-tail base) and from flexure; the transferable
  parts are the hollow bore and base-side actuation, so this card also reads as a
  source card for route (tendon routing), which has none. The bore is the real gift
  for the task set - a wrist that carries its own harness inside itself has no external
  loop to snag on the concave bowl (S2) or in an inside corner (S4). de Lange 1985
  is cited as the biological warrant for treating the distal row as one plate in flexion.'
provenance:
  query: human wrist carpal kinematics
  seed: s147
  source: openalex
  worker: s147
  batch: 1
---

# Parallel carpal shell with hollow bore

Organism: Homo sapiens (human carpus), rebuilt as the Carpal Wrist device.

Structure. Eight short links in two staggered rings between the forearm and the palm, closed around a clear central passage - the carpal tunnel. Canfield's machine copies that layout: a fixed base ring, a tilting top plate, and all drives carried on the base side.

Function. In the wrist it points the hand in three directions while the median nerve and long flexor tendons pass unharmed through the middle under load. In the machine the same passage is a protected conduit for hoses and cables.

Mechanism. Every link load closes a loop through the shell instead of cantilevering off the tool, which is where the high rigidity and payload-to-weight capacity come from. The symmetric parallel layout also gives closed-form forward and inverse kinematics and a large pointing workspace with no interior singularity, so the plate reaches its full tilt without a lock-up pose. Because the loops are symmetric, the same frame is reported to accept a variety of actuation schemes.

Scale: organism 25 to 45 mm; proposed brick 70 to 120 mm.

References:
- Singularity and Dexterity Analysis of the Carpal Wrist (1996), doi:10.1115/96-detc/mech-1156
- WRIST: A WRist Image Segmentation Toolkit for carpal bone delineation from MRI (2017), doi:10.1016/j.compmedimag.2017.12.003
- Kinematic behavior of the human wrist joint: A roentgen-stereophotogrammetric analysis (1985), doi:10.1002/jor.1100030107

Notes. Primary source is Canfield's 1997 Virginia Tech dissertation 'Development of the Carpal Wrist; a Symmetric, Parallel-Architecture Robotic Wrist' - its OA record (this seed's 05.txt) is a repository landing page with the abstract and a PDF file list, no figures, no dimensions, and NO DOI or arXiv id, so the schema cannot carry it as a reference; the handle is http://hdl.handle.net/10919/30363 and the curator may want it for the drawings. The 1998 hit 'Development of the carpal robotic wrist' (10.1007/bfb0112981) has an empty abstract and is not cited. I used Foster 2017 only for the carpal-volume numbers (08.txt line 229, itself quoting Crisco et al.), never as a mechanism source. Scale honesty: Canfield gives no dimensions, so bio_scale_mm is the eight-bone carpal block that my volume conversion implies (roughly 12-19 mm per link, 25-45 mm across the block) and print_scale_mm is my proposal, not a printed or built size from any source. Evidence: the papers describe a built laboratory device but never say printed, so both evidence lists are empty; the plain mechanical case for FDM is six to eight rigid PETG links plus a printed base ring and tilting plate with TPU 95A bushings at the ball ends, printed as open loops and snapped or laced shut. Confidence sits at 0.5 because of exactly that: three closed loops in series is an FDM tolerance problem (slop turns a singularity-free mechanism into a bind), which one 90 mm coupon would settle. Overlap: different mechanism from wrist and dxl_wrist (seahorse-tail base) and from flexure; the transferable parts are the hollow bore and base-side actuation, so this card also reads as a source card for route (tendon routing), which has none. The bore is the real gift for the task set - a wrist that carries its own harness inside itself has no external loop to snag on the concave bowl (S2) or in an inside corner (S4). de Lange 1985 is cited as the biological warrant for treating the distal row as one plate in flexion.
