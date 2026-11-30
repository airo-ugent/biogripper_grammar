---
id: blk_fixed_metacarpal_ray_fan
name: Fixed metacarpal ray fan
organism: Homo sapiens / Primates (metacarpal ray spread and transverse palmar arch)
structure: The five metacarpals are splayed at fixed angles and slightly arched, so
  the digits converge on a common grasp volume and the thumb ray lies well out of
  the plane of the other four. The printed palm moulds those spread angles into the
  hub instead of giving each finger an abduction actuator.
function: In the hand the fan gives a wide grasp envelope and pad-to-pad thumb opposition
  with no individually splaying muscle. In a printed gripper it buys the same cup
  from geometry alone, saving four or five actuators and keeping the palm a single
  rigid-or-compliant brick.
mechanism: Tilting each ray axis in the palm plane makes the distal segments converge
  on the grasp axis, so flexion closes onto whatever sits inside the cone rather than
  needing an adaptive spread. Setting the thumb ray far out of plane (about -147 degrees
  from vertical, against -10 to +12 degrees for the four fingers) converts a single
  flexion pull into opposition. The cost is that spread is frozen per part, so chirality
  and hand size become print choices rather than control choices.
bio_scale_mm:
- 159.0
- 205.0
print_scale_mm:
- 80.0
- 170.0
fdm_evidence:
- palm hub with fixed ray angles, in PLA on a standard FDM printer, Merritt et al.
  2026
other_print_evidence:
- palm and hand shell 180 x 85 x 50 mm in PLA, process stated only as 3D printing,
  Saraf & Tabassum 2020
- palm and five fingers monolithically printed in soft material with cable-driven
  actuation, process not stated in the abstract, Mohammadi et al. 2020
actuation:
- passive
- tendon
- servo
parameters:
- name: thumb ray angle from vertical
  min: -146.8
  max: -146.8
  unit: deg
  note: as printed in the SoftHand-W; the sign is a convention of the source
- name: finger ray angles from vertical
  min: -10
  max: 12.2
  unit: deg
  note: index -10, middle 0, ring 8, little 12.2; total spread about 22 degrees
- name: palm width
  min: 50
  max: 85
  unit: mm
  note: 85 mm wide x 50 mm thick printed palm, Saraf & Tabassum 2020
- name: base of palm to middle fingertip
  min: 164.6
  max: 189
  unit: mm
  note: 164.6 mm printed; 189 mm is the 50th percentile adult hand length it was sized
    against
- name: hand length range to size against
  min: 159
  max: 205
  unit: mm
  note: 5th-95th percentile adult hand length, male 173-205 and female 159-189, so
    a ray-fan template should sweep size not just angle
- name: grasp repertoire demonstrated on a fixed fan
  min: 3
  max: 7
  unit: grip types
  note: 3 grasp types with individual finger movement (Mohammadi) to 7 grip patterns
    (Saraf) with no splay actuation
references:
- doi: 10.1109/icra57385.2026.11697200
  arxiv: '2604.00738'
  title: 'SoftHand Model-W: A 3D-Printed, Anthropomorphic, Underactuated Robot Hand
    with Integrated Wrist and Carpal Tunnel'
  year: 2026
  resolved: true
- doi: 10.1186/s42490-024-00086-w
  arxiv: null
  title: 'A performance evaluation of commercially available and 3D-printable prosthetic
    hands: a comparison using the anthropomorphic hand assessment protocol'
  year: 2024
  resolved: true
- doi: 10.17577/ijertv9is070678
  arxiv: null
  title: A Low Cost Prosthetic Hand using Arduino and Servo Motors
  year: 2020
  resolved: true
tags:
- grasp
- wrap
- conform
- reach
confidence: 0.85
status: verified
restricted: false
notes: 'Overlaps blk_articulated_primate_palm_carpus, blk_converging_palmar_flexor_tendon_routing,
  blk_thumb_saddle_cmc_opposition_joint and the palm brick (brittle-star disc); the
  additive value is a published, human-scale, PLA-printed angle set plus the demonstration
  that dropping the splay DoF altogether still gave a working adaptive hand. Useful
  sizing evidence for the whole brick library: the AHAP benchmark (Siegel et al. 2024)
  found seven 3D-printed hands (HACKberry, HANDi Hand, BEAR PAW, Dextrus v2.0, IMMA,
  InMoov, Limbitless) systematically underperform commercial ones specifically in
  cylindrical, diagonal volar, extension and spherical grips, and attributes it to
  design and build quality - those are exactly the ray-envelope grips, so sweeping
  this brick''s splay angles and arch is worth a bench. Doubt: with fixed rays one
  part serves one chirality and one hand size, which is where the uncitable ambidextrous
  mirror-symmetric hand would have helped; a two-sided fan or a mirrored pair of palm
  bricks may be needed.'
provenance:
  query: low-cost anthropomorphic hand servo 3D printed
  seed: v046
  source: openalex
  worker: v046
  batch: 2
---

# Fixed metacarpal ray fan

Organism: Homo sapiens / Primates (metacarpal ray spread and transverse palmar arch).

Structure. The five metacarpals are splayed at fixed angles and slightly arched, so the digits converge on a common grasp volume and the thumb ray lies well out of the plane of the other four. The printed palm moulds those spread angles into the hub instead of giving each finger an abduction actuator.

Function. In the hand the fan gives a wide grasp envelope and pad-to-pad thumb opposition with no individually splaying muscle. In a printed gripper it buys the same cup from geometry alone, saving four or five actuators and keeping the palm a single rigid-or-compliant brick.

Mechanism. Tilting each ray axis in the palm plane makes the distal segments converge on the grasp axis, so flexion closes onto whatever sits inside the cone rather than needing an adaptive spread. Setting the thumb ray far out of plane (about -147 degrees from vertical, against -10 to +12 degrees for the four fingers) converts a single flexion pull into opposition. The cost is that spread is frozen per part, so chirality and hand size become print choices rather than control choices.

Scale: organism 159 to 205 mm; proposed brick 80 to 170 mm.

FDM evidence:
- palm hub with fixed ray angles, in PLA on a standard FDM printer, Merritt et al. 2026

Other print evidence (not FDM):
- palm and hand shell 180 x 85 x 50 mm in PLA, process stated only as 3D printing, Saraf & Tabassum 2020
- palm and five fingers monolithically printed in soft material with cable-driven actuation, process not stated in the abstract, Mohammadi et al. 2020

References:
- SoftHand Model-W: A 3D-Printed, Anthropomorphic, Underactuated Robot Hand with Integrated Wrist and Carpal Tunnel (2026), doi:10.1109/icra57385.2026.11697200
- A performance evaluation of commercially available and 3D-printable prosthetic hands: a comparison using the anthropomorphic hand assessment protocol (2024), doi:10.1186/s42490-024-00086-w
- A Low Cost Prosthetic Hand using Arduino and Servo Motors (2020), doi:10.17577/ijertv9is070678

Notes. Overlaps blk_articulated_primate_palm_carpus, blk_converging_palmar_flexor_tendon_routing, blk_thumb_saddle_cmc_opposition_joint and the palm brick (brittle-star disc); the additive value is a published, human-scale, PLA-printed angle set plus the demonstration that dropping the splay DoF altogether still gave a working adaptive hand. Useful sizing evidence for the whole brick library: the AHAP benchmark (Siegel et al. 2024) found seven 3D-printed hands (HACKberry, HANDi Hand, BEAR PAW, Dextrus v2.0, IMMA, InMoov, Limbitless) systematically underperform commercial ones specifically in cylindrical, diagonal volar, extension and spherical grips, and attributes it to design and build quality - those are exactly the ray-envelope grips, so sweeping this brick's splay angles and arch is worth a bench. Doubt: with fixed rays one part serves one chirality and one hand size, which is where the uncitable ambidextrous mirror-symmetric hand would have helped; a two-sided fan or a mirrored pair of palm bricks may be needed.
