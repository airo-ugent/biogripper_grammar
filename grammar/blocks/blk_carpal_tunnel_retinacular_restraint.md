---
id: blk_carpal_tunnel_retinacular_restraint
name: Carpal tunnel retinacular restraint
organism: Homo sapiens / Mammalia (primate carpus)
structure: A tough fibrous arch roofs a bony groove at the wrist and holds the nine
  long flexor tendons, together with the median nerve, in a tunnel against the carpal
  bones. SoftHand Model-W copies the idea as a carpal-tunnel-inspired routing that
  lets its motors sit in the forearm.
function: Stops the tendons bowstringing away from the joint when they are tensioned,
  so muscle shortening becomes finger flexion instead of a bulge, and lets a remote
  actuator pull in a straight line into the palm.
mechanism: 'The tensioned tendon presses on the underside of a stiff bridge, trading
  a little radial freedom for a fixed moment arm close to the joint axis and a predictable
  cable length. The cost is contact force and therefore friction, which grows with
  wrap angle and route length: MM-Hand analyses tendon-sheath length variation and
  friction loss precisely to size its routing and motor hub.'
bio_scale_mm:
- 25.0
- 40.0
print_scale_mm:
- 30.0
- 60.0
fdm_evidence:
- Aero Hand Open two-part printed palm in PLA on a Bambu Lab X1C (FDM) housing all
  seven motors and anchoring six cables plus one linkage, with cables over printed
  pulleys, Wang 2026
other_print_evidence:
- SoftHand Model-W 3D-printed hand with carpal-tunnel-inspired routing and remote
  forearm motor placement, reducing distal inertia at a compact form factor, process
  not stated, Merritt 2026
actuation:
- tendon
- passive
- servo
parameters:
- name: retinaculum arch span
  min: 25
  max: 40
  unit: mm
  note: human carpal arch, general anatomy; no source in this seed reports the dimension,
    so treat as the printed palm-bridge width to be verified
- name: tendons per constrained channel
  min: 2
  max: 9
  unit: count
  note: nine long flexors in the human tunnel; Aero bundles six cables, H-PAC one
    route per finger
- name: remote route length
  min: 100
  max: 1000
  unit: mm
  note: MM-Hand keeps 25 N at the fingertip over a 1 m sheath transmission
- name: guide wrap angle
  min: null
  max: null
  unit: deg
  note: sets the capstan normal force and hence friction loss; the sources analyse
    the effect without publishing a range
- name: repeatability of the routed transmission
  min: 0.15
  max: 0.15
  unit: mm
  note: positioning repeatability of the Lee 2026 tendon hand; Aero returns to the
    same posture within a stated cable excursion whose value is blank in our scrape
- name: channel clearance over the cable
  min: 1.2
  max: 2.0
  unit: mm
  note: 'our own proposal, not a source figure: 1 mm stainless tendon (Yuan 2025)
    inside a printed channel, leaving 0.2-1.0 mm for a low-friction glide'
references:
- doi: null
  arxiv: '2604.00738'
  title: 'SoftHand Model-W: A 3D-Printed, Anthropomorphic, Underactuated Robot Hand
    with Integrated Wrist and Carpal Tunnel'
  year: 2026
  resolved: true
- doi: null
  arxiv: '2604.17245'
  title: 'MM-Hand: A 21-DOF Multi-modal Modular Dexterous Robotic Hand with Remote
    Actuation'
  year: 2026
  resolved: true
- doi: null
  arxiv: '2608.28578'
  title: 'Aero Hand Open: A Simulation-Ready Tendon-Driven Hand for Dexterous Manipulation
    Learning'
  year: 2026
  resolved: true
- doi: null
  arxiv: '2606.13601'
  title: 'MCR-Bionic Hand: Anatomical Structural Priors for Dexterous Manipulation'
  year: 2026
  resolved: true
- doi: null
  arxiv: '2512.10349'
  title: Design and Validation of an Under-actuated Robotic Finger with Synchronous
    Tendon Routing
  year: 2025
  resolved: true
tags:
- grasp
- reach
confidence: 0.85
status: verified
restricted: false
notes: 'Overlaps ''route'' (tendon family) and ''palm'' (hub): the brick is a printed
  arch or bridge that clamps a tendon bundle to the palm or wrist face, the single
  part that makes remote actuation and slim fingers possible. Adds printed evidence
  for the routing family (Model-W names the carpal tunnel outright; MCR uses anatomical
  flexor routing and cross-wrist tendons; MM-Hand quantifies the sheath friction penalty).
  Doubt: H-PAC reduces guide friction with stepped metacarpal heads and joint bearings,
  and its bearings are not printed, so a printed channel''s wear life under wiping
  loads is unverified in these sources.'
provenance:
  query: tendon routing hand
  seed: s200
  source: arxiv
  worker: s200
  batch: 1
---

# Carpal tunnel retinacular restraint

Organism: Homo sapiens / Mammalia (primate carpus).

Structure. A tough fibrous arch roofs a bony groove at the wrist and holds the nine long flexor tendons, together with the median nerve, in a tunnel against the carpal bones. SoftHand Model-W copies the idea as a carpal-tunnel-inspired routing that lets its motors sit in the forearm.

Function. Stops the tendons bowstringing away from the joint when they are tensioned, so muscle shortening becomes finger flexion instead of a bulge, and lets a remote actuator pull in a straight line into the palm.

Mechanism. The tensioned tendon presses on the underside of a stiff bridge, trading a little radial freedom for a fixed moment arm close to the joint axis and a predictable cable length. The cost is contact force and therefore friction, which grows with wrap angle and route length: MM-Hand analyses tendon-sheath length variation and friction loss precisely to size its routing and motor hub.

Scale: organism 25 to 40 mm; proposed brick 30 to 60 mm.

FDM evidence:
- Aero Hand Open two-part printed palm in PLA on a Bambu Lab X1C (FDM) housing all seven motors and anchoring six cables plus one linkage, with cables over printed pulleys, Wang 2026

Other print evidence (not FDM):
- SoftHand Model-W 3D-printed hand with carpal-tunnel-inspired routing and remote forearm motor placement, reducing distal inertia at a compact form factor, process not stated, Merritt 2026

References:
- SoftHand Model-W: A 3D-Printed, Anthropomorphic, Underactuated Robot Hand with Integrated Wrist and Carpal Tunnel (2026), arXiv:2604.00738
- MM-Hand: A 21-DOF Multi-modal Modular Dexterous Robotic Hand with Remote Actuation (2026), arXiv:2604.17245
- Aero Hand Open: A Simulation-Ready Tendon-Driven Hand for Dexterous Manipulation Learning (2026), arXiv:2608.28578
- MCR-Bionic Hand: Anatomical Structural Priors for Dexterous Manipulation (2026), arXiv:2606.13601
- Design and Validation of an Under-actuated Robotic Finger with Synchronous Tendon Routing (2025), arXiv:2512.10349

Notes. Overlaps 'route' (tendon family) and 'palm' (hub): the brick is a printed arch or bridge that clamps a tendon bundle to the palm or wrist face, the single part that makes remote actuation and slim fingers possible. Adds printed evidence for the routing family (Model-W names the carpal tunnel outright; MCR uses anatomical flexor routing and cross-wrist tendons; MM-Hand quantifies the sheath friction penalty). Doubt: H-PAC reduces guide friction with stepped metacarpal heads and joint bearings, and its bearings are not printed, so a printed channel's wear life under wiping loads is unverified in these sources.
