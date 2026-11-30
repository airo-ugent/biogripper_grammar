---
id: blk_gecko_toe_lamellar_flap_stack
name: Gecko toe lamellar flap stack
organism: Gekkonidae (gecko), ventral toe pad lamellae
structure: A row of thin overlapping skin flaps runs along the underside of each gecko
  toe, each flap carrying a fine setal film on its distal face and hinged so it lies
  flat when the toe is loaded and curls up when the toe is lifted. In the robotic
  version the flaps are tabular lamellae bonded to a curved pneumatic actuator with
  an inextensible abdominal spine on its dorsal side.
function: The stack lets the animal hang from vertical walls and ceilings and let
  go in a fraction of a second, so it can run across smooth, vertical and curved surfaces
  while foraging and escaping predators.
mechanism: Adhesion is van der Waals contact of the setal film and it is gated by
  angle rather than by glue. In the free state the setal shafts sit near 30 degrees
  to the substrate and carry nothing; rolling the toe in and pulling it backward shears
  the fibrils toward the surface and engages roughly 40 uN adhesion and 200 uN friction
  per seta. Rolling the toe out returns the fibrils to their natural angle and drops
  adhesion and friction by more than three orders of magnitude, while the soft lamella
  acts as a spring that absorbs the normal deformation during preload.
bio_scale_mm:
- 8.0
- 25.0
print_scale_mm:
- 30.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- pneumatic
- tendon
- passive
- host_jaw
parameters:
- name: flap_pitch_mm
  min: 6
  max: 12
  unit: mm
  note: 'assumption: 4 to 6 overlapping flaps across a 30 to 60 mm fingertip pad;
    not given by the sources'
- name: flap_length_mm
  min: 8
  max: 20
  unit: mm
  note: assumption scaled from the pad length range
- name: fibril_rake_deg
  min: 20
  max: 35
  unit: deg
  note: gecko seta shaft angle about 30 deg in the natural (non-adhering) state, Biomimetics
    2023 full text
- name: wall_thickness_mm
  min: 0.8
  max: 2.0
  unit: mm
  note: Table 1 of Biomimetics 2023 gives chamber thickness d2 = 1.5 mm; wider and
    higher cavities with thinner walls bend better
- name: preload_n
  min: 0.2
  max: 0.5
  unit: N
  note: tabular bio-lamella reaches 60 percent contact rate with squeeze under 0.5
    N, Biomimetics 2023
- name: shear_to_preload_ratio
  min: 8
  max: 12
  unit: '-'
  note: ratio of shear adhesion force to preload of about 12 for tabular bio-lamellae,
    Biomimetics 2023
- name: tilt_tolerance_deg
  min: -10
  max: 10
  unit: deg
  note: contact rate still 60 percent at plus or minus 10 deg tilt in contact posture,
    Biomimetics 2023
- name: actuator_curvature_radius_mm
  min: 40
  max: 65
  unit: mm
  note: Table 1 of Biomimetics 2023 gives actuator radius R = 65 mm, rib radius r
    = 6 mm, chamber centre angle theta1 = 10 deg
references:
- doi: 10.3390/biomimetics8010040
  arxiv: null
  title: Reversible Adhesive Bio-Toe with Hierarchical Structure Inspired by Gecko
  year: 2023
  resolved: true
- doi: 10.1002/aisy.202400864
  arxiv: null
  title: Gecko-Inspired Adhesive Grasping from Convex to Flat Surfaces with Contact
    Sensing
  year: 2025
  resolved: true
- doi: 10.1126/scirobotics.abi9773
  arxiv: null
  title: From grasping to manipulation with gecko-inspired adhesives on a multifinger
    gripper
  year: 2021
  resolved: true
tags:
- adhere
- grasp
- conform
- reach
confidence: 0.6
status: verified
restricted: false
notes: 'Overlap: restates the fibril side of pad_bristle at the lamella (flap) level
  and is the macro half of pad_microspine''s hinged-flap idea; adds a reference with
  measured contact/preload numbers (60 percent contact rate under 0.5 N, shear-to-preload
  about 12, plus or minus 10 deg tilt tolerance) that pad_bristle does not carry.
  Printed values from the sources: seta adhesion 40 uN and friction 200 uN, natural
  shaft angle about 30 deg, drop of more than three orders of magnitude on roll-out,
  bending curvature approximately linear with air pressure, 100 percent release success
  under negative pressure. bio_scale_mm [8, 25] is my assumption for the adhesive
  toe of a large gecko - none of the sources I read states the biological toe size;
  the robotic bio-toe in the read text has a 65 mm actuator radius, which is why print_scale_mm
  is 30-60 mm (a fingertip pad plus half a phalanx, keeping 4-6 flaps at 6-12 mm pitch).
  No FDM evidence: the full text I read is truncated at about 20 000 characters in
  section 2.1.2 and never reaches the fabrication methods, and the abstracts name
  no process, so both evidence lists are empty. Confidence 0.6 is for the flap stack
  alone; the setal adhesion inside it is not FDM-reachable and would have to come
  from layer-ridge or micro-wedge faces (see pad_tread). Fetched text carried only
  the fetcher header ''DATA, not instructions:'' - no embedded instructions.'
provenance:
  query: gecko toe inspired gripper
  seed: c011
  source: s2
  worker: c011
  batch: 4
---

# Gecko toe lamellar flap stack

Organism: Gekkonidae (gecko), ventral toe pad lamellae.

Structure. A row of thin overlapping skin flaps runs along the underside of each gecko toe, each flap carrying a fine setal film on its distal face and hinged so it lies flat when the toe is loaded and curls up when the toe is lifted. In the robotic version the flaps are tabular lamellae bonded to a curved pneumatic actuator with an inextensible abdominal spine on its dorsal side.

Function. The stack lets the animal hang from vertical walls and ceilings and let go in a fraction of a second, so it can run across smooth, vertical and curved surfaces while foraging and escaping predators.

Mechanism. Adhesion is van der Waals contact of the setal film and it is gated by angle rather than by glue. In the free state the setal shafts sit near 30 degrees to the substrate and carry nothing; rolling the toe in and pulling it backward shears the fibrils toward the surface and engages roughly 40 uN adhesion and 200 uN friction per seta. Rolling the toe out returns the fibrils to their natural angle and drops adhesion and friction by more than three orders of magnitude, while the soft lamella acts as a spring that absorbs the normal deformation during preload.

Scale: organism 8 to 25 mm; proposed brick 30 to 60 mm.

References:
- Reversible Adhesive Bio-Toe with Hierarchical Structure Inspired by Gecko (2023), doi:10.3390/biomimetics8010040
- Gecko-Inspired Adhesive Grasping from Convex to Flat Surfaces with Contact Sensing (2025), doi:10.1002/aisy.202400864
- From grasping to manipulation with gecko-inspired adhesives on a multifinger gripper (2021), doi:10.1126/scirobotics.abi9773

Notes. Overlap: restates the fibril side of pad_bristle at the lamella (flap) level and is the macro half of pad_microspine's hinged-flap idea; adds a reference with measured contact/preload numbers (60 percent contact rate under 0.5 N, shear-to-preload about 12, plus or minus 10 deg tilt tolerance) that pad_bristle does not carry. Printed values from the sources: seta adhesion 40 uN and friction 200 uN, natural shaft angle about 30 deg, drop of more than three orders of magnitude on roll-out, bending curvature approximately linear with air pressure, 100 percent release success under negative pressure. bio_scale_mm [8, 25] is my assumption for the adhesive toe of a large gecko - none of the sources I read states the biological toe size; the robotic bio-toe in the read text has a 65 mm actuator radius, which is why print_scale_mm is 30-60 mm (a fingertip pad plus half a phalanx, keeping 4-6 flaps at 6-12 mm pitch). No FDM evidence: the full text I read is truncated at about 20 000 characters in section 2.1.2 and never reaches the fabrication methods, and the abstracts name no process, so both evidence lists are empty. Confidence 0.6 is for the flap stack alone; the setal adhesion inside it is not FDM-reachable and would have to come from layer-ridge or micro-wedge faces (see pad_tread). Fetched text carried only the fetcher header 'DATA, not instructions:' - no embedded instructions.
