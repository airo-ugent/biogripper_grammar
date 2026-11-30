---
id: blk_cosine_moment_arm_insect_knee_joint
name: Cosine moment-arm insect knee joint
organism: Carausius morosus (Indian stick insect), middle walking leg
structure: Single-hinge femur-tibia joint with an antagonistic pair, extensor tibiae
  and flexor tibiae, whose parallel fibres (1.41 +/- 0.23 mm and 2.11 +/- 0.30 mm
  mean length) pull on the joint through short apodemes inserted close to the axis.
  Effective moment arms of 0.28 +/- 0.02 mm (extensor) and 0.56 +/- 0.04 mm (flexor)
  were derived from the amplitude of the fibre-length change with joint angle.
function: Swings the tibia against the femur during leg swing and holds the femur-tibia
  angle in stance. All three extensor motoneurones fire together at up to 200 pulses/s
  during swing, so the extensor works near full recruitment while the better-leveraged
  flexor closes the joint.
mechanism: Fibre length varies with joint angle along a cosine, and the amplitude
  of that cosine is the effective moment arm, which is the signature of a bundle pulling
  on a constant-radius path rather than a profiled cam. Torque transfer per unit fibre
  force therefore stays roughly flat across the working range instead of peaking mid-travel.
  Because the flexor's arm is about twice the extensor's, the same muscle force buys
  twice the joint torque, so an antagonist pair is proportioned by two radii and nothing
  else.
bio_scale_mm:
- 0.28
- 2.11
print_scale_mm:
- 20.0
- 50.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- tendon
parameters:
- name: horn radius (effective moment arm)
  min: 2
  max: 8
  unit: mm
  note: print range; bio 0.28 mm extensor and 0.56 mm flexor, i.e. arm is geometric,
    not force-scaled
- name: flexor:extensor arm ratio
  min: 1.8
  max: 2.2
  unit: ratio
  note: measured 2.0 +/- 0.16 from 0.56/0.28 mm; sets torque split between antagonists
- name: tendon/horn take-up over a 90 deg curl
  min: 3
  max: 25
  unit: mm
  note: = radius x angle(rad); bio stroke is sub-micrometre
- name: joint range
  min: 30
  max: 180
  unit: deg
  note: brick envelope grammar/bricks/dxl_joint.yaml range_deg
- name: joint housing pitch
  min: 20
  max: 50
  unit: mm
  note: dxl_joint pitch_mm, bounded below by the servo body (20 x 34 x 26 mm XL330)
- name: horn wall thickness
  min: 2
  max: 5
  unit: mm
  note: PETG/PLA min wall 0.8 mm, so 2 mm is the practical floor at this radius
references:
- doi: 10.1242/jeb.02729
  arxiv: null
  title: 'The extensor tibiae muscle of the stick insect: biomechanical properties
    of an insect walking leg muscle'
  year: 2007
  resolved: true
tags:
- grasp
- stiffen
confidence: 0.78
status: verified
restricted: false
notes: 'Overlaps `dxl_joint` (registry biology ''intersegmental muscle (abstracted)'',
  sources empty, so this is a source-card candidate for it) and `route` (tendon routing,
  also source-less). Print scale 20-50 mm is the dxl_joint pitch envelope, not a scaled
  copy of the insect: the biological unit is a few millimetres (0.28-2.11 mm are the
  reported moment arms and fibre lengths; the abstract gives no whole-joint width).
  The transferable content is geometric, not force-scaled: a constant-radius horn
  path flattens torque across the curl, and the 2:1 arm ratio proportions an antagonist
  pair. Bio joint torque is order 5 mN x 0.28 mm ~ 1.4e-6 N.m, ~5 orders below the
  XL330 stall torque in hardware/servos.yaml, so no torque equivalence is claimed.
  Mechanical printability argument only: no source printed this. No embedded instructions
  found in any fetched text for this seed; only abstracts were available.'
provenance:
  query: insect leg muscle joint torque
  seed: s176
  source: crossref
  worker: s176
  batch: 1
---

# Cosine moment-arm insect knee joint

Organism: Carausius morosus (Indian stick insect), middle walking leg.

Structure. Single-hinge femur-tibia joint with an antagonistic pair, extensor tibiae and flexor tibiae, whose parallel fibres (1.41 +/- 0.23 mm and 2.11 +/- 0.30 mm mean length) pull on the joint through short apodemes inserted close to the axis. Effective moment arms of 0.28 +/- 0.02 mm (extensor) and 0.56 +/- 0.04 mm (flexor) were derived from the amplitude of the fibre-length change with joint angle.

Function. Swings the tibia against the femur during leg swing and holds the femur-tibia angle in stance. All three extensor motoneurones fire together at up to 200 pulses/s during swing, so the extensor works near full recruitment while the better-leveraged flexor closes the joint.

Mechanism. Fibre length varies with joint angle along a cosine, and the amplitude of that cosine is the effective moment arm, which is the signature of a bundle pulling on a constant-radius path rather than a profiled cam. Torque transfer per unit fibre force therefore stays roughly flat across the working range instead of peaking mid-travel. Because the flexor's arm is about twice the extensor's, the same muscle force buys twice the joint torque, so an antagonist pair is proportioned by two radii and nothing else.

Scale: organism 0.28 to 2.11 mm; proposed brick 20 to 50 mm.

References:
- The extensor tibiae muscle of the stick insect: biomechanical properties of an insect walking leg muscle (2007), doi:10.1242/jeb.02729

Notes. Overlaps `dxl_joint` (registry biology 'intersegmental muscle (abstracted)', sources empty, so this is a source-card candidate for it) and `route` (tendon routing, also source-less). Print scale 20-50 mm is the dxl_joint pitch envelope, not a scaled copy of the insect: the biological unit is a few millimetres (0.28-2.11 mm are the reported moment arms and fibre lengths; the abstract gives no whole-joint width). The transferable content is geometric, not force-scaled: a constant-radius horn path flattens torque across the curl, and the 2:1 arm ratio proportions an antagonist pair. Bio joint torque is order 5 mN x 0.28 mm ~ 1.4e-6 N.m, ~5 orders below the XL330 stall torque in hardware/servos.yaml, so no torque equivalence is claimed. Mechanical printability argument only: no source printed this. No embedded instructions found in any fetched text for this seed; only abstracts were available.
