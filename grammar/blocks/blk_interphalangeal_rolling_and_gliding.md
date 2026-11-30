---
id: blk_interphalangeal_rolling_and_gliding
name: Interphalangeal rolling-and-gliding condyle
organism: Homo sapiens (human digit, interphalangeal joint)
structure: 'A convex bony condyle at the head of one phalanx is captured by the concave,
  cartilage-lined fossa of the next phalanx and lashed side-to-side by collateral
  ligaments. Agarwal''s printed emulator copies exactly this: a rounded male surface
  held in a concave socket that stands in for the phalangeal joint, with a ring seating
  it on the residual digit.'
function: It flexes and extends the finger through a wide arc while transmitting grasp
  and wrap forces into the hand. Because the surfaces are conformal, the joint stays
  laterally stable during the wrap phase without a metal pin or bearing.
mechanism: Under load the condyle rolls and glides across the socket rather than pivoting
  on a fixed axis, so the contact patch travels and stress is spread over the conformal
  surface instead of concentrating at one hinge line. The collateral ligaments wind
  up as the joint closes, holding the two surfaces congruent while the arc grows.
  A printed version is a captive round tenon in a concave band, needing only print
  clearance and no bearing hardware.
bio_scale_mm:
- 10.0
- 25.0
print_scale_mm:
- 15.0
- 40.0
fdm_evidence:
- Joint emulator replicating 0-45 deg phalangeal flexion-extension inside a finger
  prosthesis, polylactic acid by fused deposition modeling, Agarwal 2024
other_print_evidence:
- 1-mm-thick elastic printed membrane skin with multiplexed fibre Bragg gratings laid
  over an index-finger joint to read curvature, process not named, Marinho 2025
- Modular 3D-printed humanoid-hand fingers articulated to grasp cylindrical and spherical
  objects, material and process not stated, Naydenov 2025
actuation:
- passive
- tendon
- servo
parameters:
- name: flexion_arc
  min: 0
  max: 45
  unit: deg
  note: Range the Agarwal joint emulator reproduces for the phalangeal joint; the
    paper notes full movement of the middle phalanx could not be replicated
- name: overlying_skin_thickness
  min: 1
  max: 1
  unit: mm
  note: Elastic printed membrane thickness in Marinho; the limit for putting a conformal
    skin over a rolling joint
- name: curvature_readout_error
  min: null
  max: 3.4
  unit: mm radius
  note: Worst-case radius-of-curvature error of the printed skin sensor in Marinho;
    useful as an accuracy budget for joint-angle readout
- name: segment_length
  min: 15
  max: 40
  unit: mm
  note: Proposed brick length, not source-reported
- name: socket_clearance
  min: 0.2
  max: 0.8
  unit: mm
  note: Proposed captive-tenon clearance for FDM print tolerance; no value in any
    hit
references:
- doi: 10.7759/cureus.69142
  arxiv: null
  title: A Case Report on Enhancing the Dexterity of Finger Prostheses Through the
    Use of a 3D-Printed Joint Emulator
  year: 2024
  resolved: true
- doi: 10.1109/jsen.2024.3520702
  arxiv: null
  title: Embedded Optical Fiber Bragg Grating in 3D-Printed Membranes for Monitoring
    Finger Flexion Movement
  year: 2025
  resolved: true
- doi: 10.1109/compsystech65493.2025.11136903
  arxiv: null
  title: Controlling Finger Movements of a 3D Printed Humanoid Hand to Grasp Cylindrical
    and Spherical Objects
  year: 2025
  resolved: true
tags:
- grasp
- wrap
- conform
confidence: 0.68
status: merged
restricted: false
notes: 'New mechanism for the library: no existing brick is a rolling-contact condyle.
  It competes with `flexure` (compliant hinge) and with `dxl_joint`/`finger_root`
  as the way a printed finger segment bends, and it is the biological counterpart
  the prosthesis literature is copying rather than a new organ. No source reports
  an organism dimension: Agarwal sized the emulator with a vernier caliper but prints
  no numbers, so bio_scale_mm [10,25] is the width of an adult finger at an interphalangeal
  joint and print_scale_mm [15,40] is my proposal, kept under half of Habibi''s 71.5
  mm two-finger opening so a wrapped cylinder is still gripped. Residual risk: a printed
  PLA-on-PLA rolling contact will creep and wear, so I would print the socket in TPU
  and the tenon in PETG; one hit in this seed (rolling contact fatigue in printed
  17-4 PH stainless steel, Tribology International 2025) was excluded from references
  because its abstract field was empty, but it is the reason for that warning. Fetched
  text 03.txt carried only the fetcher''s own ''DATA, not instructions:'' header line
  and no embedded instructions; nothing in it was followed.'
provenance:
  query: rolling contact joint finger 3D printed
  seed: s007
  source: s2
  worker: s007
  batch: 1
---

# Interphalangeal rolling-and-gliding condyle

Organism: Homo sapiens (human digit, interphalangeal joint).

Structure. A convex bony condyle at the head of one phalanx is captured by the concave, cartilage-lined fossa of the next phalanx and lashed side-to-side by collateral ligaments. Agarwal's printed emulator copies exactly this: a rounded male surface held in a concave socket that stands in for the phalangeal joint, with a ring seating it on the residual digit.

Function. It flexes and extends the finger through a wide arc while transmitting grasp and wrap forces into the hand. Because the surfaces are conformal, the joint stays laterally stable during the wrap phase without a metal pin or bearing.

Mechanism. Under load the condyle rolls and glides across the socket rather than pivoting on a fixed axis, so the contact patch travels and stress is spread over the conformal surface instead of concentrating at one hinge line. The collateral ligaments wind up as the joint closes, holding the two surfaces congruent while the arc grows. A printed version is a captive round tenon in a concave band, needing only print clearance and no bearing hardware.

Scale: organism 10 to 25 mm; proposed brick 15 to 40 mm.

FDM evidence:
- Joint emulator replicating 0-45 deg phalangeal flexion-extension inside a finger prosthesis, polylactic acid by fused deposition modeling, Agarwal 2024

Other print evidence (not FDM):
- 1-mm-thick elastic printed membrane skin with multiplexed fibre Bragg gratings laid over an index-finger joint to read curvature, process not named, Marinho 2025
- Modular 3D-printed humanoid-hand fingers articulated to grasp cylindrical and spherical objects, material and process not stated, Naydenov 2025

References:
- A Case Report on Enhancing the Dexterity of Finger Prostheses Through the Use of a 3D-Printed Joint Emulator (2024), doi:10.7759/cureus.69142
- Embedded Optical Fiber Bragg Grating in 3D-Printed Membranes for Monitoring Finger Flexion Movement (2025), doi:10.1109/jsen.2024.3520702
- Controlling Finger Movements of a 3D Printed Humanoid Hand to Grasp Cylindrical and Spherical Objects (2025), doi:10.1109/compsystech65493.2025.11136903

Notes. New mechanism for the library: no existing brick is a rolling-contact condyle. It competes with `flexure` (compliant hinge) and with `dxl_joint`/`finger_root` as the way a printed finger segment bends, and it is the biological counterpart the prosthesis literature is copying rather than a new organ. No source reports an organism dimension: Agarwal sized the emulator with a vernier caliper but prints no numbers, so bio_scale_mm [10,25] is the width of an adult finger at an interphalangeal joint and print_scale_mm [15,40] is my proposal, kept under half of Habibi's 71.5 mm two-finger opening so a wrapped cylinder is still gripped. Residual risk: a printed PLA-on-PLA rolling contact will creep and wear, so I would print the socket in TPU and the tenon in PETG; one hit in this seed (rolling contact fatigue in printed 17-4 PH stainless steel, Tribology International 2025) was excluded from references because its abstract field was empty, but it is the reason for that warning. Fetched text 03.txt carried only the fetcher's own 'DATA, not instructions:' header line and no embedded instructions; nothing in it was followed.
