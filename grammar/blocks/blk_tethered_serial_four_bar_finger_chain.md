---
id: blk_tethered_serial_four_bar_finger_chain
name: Tethered serial four-bar finger chain
organism: Homo sapiens (finger MCP, PIP and DIP joints; body-powered tether actuation
  by an adjacent finger)
structure: A single-DOF chain of serial four-bar dyad sub-linkages that drives three
  pseudo-joints mapped to the MCP, PIP and DIP of a natural finger, with a mounting
  socket on the stump, a connector ring worn on a neighbouring finger, 2 mm-thick
  printed links and 3 mm joint pins; overall length matches an average index finger
  of about 110 mm.
function: 'It restores basic grasp to trans-phalangeal amputees without electronics:
  bending the residual finger pulls the tether, curling the prosthetic from straight
  to a fingertip-to-palm fist able to hold roughly 30 mm objects, and it carried a
  load on the order of a few kilograms before mechanical slip.'
mechanism: One input rotation of about 90 degrees propagates through the serial four-bar
  dyads so the joints flex in sequence along an anatomically tuned path; link lengths
  were optimised in MATLAB against extended, half-bent (45 deg pseudo-PIP) and fully
  bent (90 deg pseudo-PIP) postures taken from human ROM data (MCP 0-130 deg, PIP
  0-90 deg). Extension is passive, by the user relaxing the tether. Printed PLA joint
  pins proved fragile and had to be reprinted in resin, so the pins, not the links,
  are the weak section.
bio_scale_mm:
- 110.0
- 110.0
print_scale_mm:
- 80.0
- 115.0
fdm_evidence:
- Prosthetic finger links, socket, connector ring and spacers printed in PLA by fused
  deposition modelling at 0.2 mm layers and 20% infill, Ramadani et al. 2026
other_print_evidence:
- Joint pins printed in photopolymer resin by stereolithography after PLA pins fractured,
  Ramadani et al. 2026
actuation:
- tendon
- passive
parameters:
- name: link thickness
  min: 2
  max: 2
  unit: mm
  note: per link plate; thin enough to stack within a finger width
- name: joint pin diameter
  min: 3
  max: 3
  unit: mm
  note: takes small screws or printed dowels; resin reprint needed after PLA failure
- name: layer height
  min: 0.2
  max: 0.2
  unit: mm
  note: stated FDM setting
- name: infill
  min: 20
  max: 20
  unit: '%'
  note: stated FDM setting
- name: finger length MCP to tip
  min: 110
  max: 110
  unit: mm
  note: scaled to an average index finger (~11 cm) from anthropometry
- name: input link rotation for full curl
  min: 90
  max: 90
  unit: deg
  note: stated; drives the whole serial chain
- name: pseudo-PIP flexion
  min: 45
  max: 90
  unit: deg
  note: half-bent to fully-bent synthesis targets
- name: graspable cylinder diameter
  min: 30
  max: 30
  unit: mm
  note: stated test target, a cylindrical handle
references:
- doi: 10.51510/siest.v1i2.3059
  arxiv: null
  title: Design and Fabrication of a Body-Powered 3D-Printed Finger Prosthesis for
    Trans-Phalangeal Amputation
  year: 2026
  resolved: true
tags:
- grasp
- capture
confidence: 0.85
status: verified
restricted: false
notes: 'OVERLAP: this is the printed build recipe that blk_single_dof_four_bar_finger_linkage
  (Homo sapiens MCP-IP chain) lacks, and it adds a serial-dyad branch geometry plus
  a documented pin failure mode; it also answers the parked blk_single_servo_linkage_coupled_finger
  with a tendon (body-powered) instead of servo drive. New for the library: explicit
  FDM PLA parameters (layer, infill, link and pin size) validated by a working curl.
  print_scale_mm 80-115 mm is my choice for a finger-length brick that scales down
  from the human original. Doubt: load capacity is vague (''on the order of a few
  kilograms'', no measured figure), fit required hand grinding/sanding, so printed
  hole-pin clearance is unresolved.'
provenance:
  query: single servo linkage finger 3D printed gripper
  seed: k006
  source: s2
  worker: k006
  batch: 2
---

# Tethered serial four-bar finger chain

Organism: Homo sapiens (finger MCP, PIP and DIP joints; body-powered tether actuation by an adjacent finger).

Structure. A single-DOF chain of serial four-bar dyad sub-linkages that drives three pseudo-joints mapped to the MCP, PIP and DIP of a natural finger, with a mounting socket on the stump, a connector ring worn on a neighbouring finger, 2 mm-thick printed links and 3 mm joint pins; overall length matches an average index finger of about 110 mm.

Function. It restores basic grasp to trans-phalangeal amputees without electronics: bending the residual finger pulls the tether, curling the prosthetic from straight to a fingertip-to-palm fist able to hold roughly 30 mm objects, and it carried a load on the order of a few kilograms before mechanical slip.

Mechanism. One input rotation of about 90 degrees propagates through the serial four-bar dyads so the joints flex in sequence along an anatomically tuned path; link lengths were optimised in MATLAB against extended, half-bent (45 deg pseudo-PIP) and fully bent (90 deg pseudo-PIP) postures taken from human ROM data (MCP 0-130 deg, PIP 0-90 deg). Extension is passive, by the user relaxing the tether. Printed PLA joint pins proved fragile and had to be reprinted in resin, so the pins, not the links, are the weak section.

Scale: organism 110 to 110 mm; proposed brick 80 to 115 mm.

FDM evidence:
- Prosthetic finger links, socket, connector ring and spacers printed in PLA by fused deposition modelling at 0.2 mm layers and 20% infill, Ramadani et al. 2026

Other print evidence (not FDM):
- Joint pins printed in photopolymer resin by stereolithography after PLA pins fractured, Ramadani et al. 2026

References:
- Design and Fabrication of a Body-Powered 3D-Printed Finger Prosthesis for Trans-Phalangeal Amputation (2026), doi:10.51510/siest.v1i2.3059

Notes. OVERLAP: this is the printed build recipe that blk_single_dof_four_bar_finger_linkage (Homo sapiens MCP-IP chain) lacks, and it adds a serial-dyad branch geometry plus a documented pin failure mode; it also answers the parked blk_single_servo_linkage_coupled_finger with a tendon (body-powered) instead of servo drive. New for the library: explicit FDM PLA parameters (layer, infill, link and pin size) validated by a working curl. print_scale_mm 80-115 mm is my choice for a finger-length brick that scales down from the human original. Doubt: load capacity is vague ('on the order of a few kilograms', no measured figure), fit required hand grinding/sanding, so printed hole-pin clearance is unresolved.
