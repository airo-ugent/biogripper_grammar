---
id: blk_palmar_plate_extension_end_stop_sheet
name: Palmar plate extension end-stop sheet
organism: Homo sapiens (finger metacarpophalangeal and interphalangeal joints)
structure: A fibrocartilaginous plate lies on the palmar face of the finger joints,
  thin and membranous proximally, firmer where it grips the base of the phalanx distally,
  and continuous sideways with the accessory collateral band and with the deep transverse
  metacarpal ligament. Sagittal MRI and cadaver sections resolve it as a distinct
  sheet spanning the palmar width of the joint.
function: It blocks hyperextension and resists volar subluxation of the phalanx on
  the metacarpal head, and it spreads pinch load across the palmar side of the joint.
  Clinicians read laxity in full extension as palmar-plate or accessory-band failure
  and laxity at 30 degrees of flexion as proper-collateral failure, which places the
  plate at the extension end of the arc.
mechanism: 'It acts as a tension-only sheet: its thin proximal part folds and pays
  out while its distal edge stays fixed, so it ends the extension travel without opposing
  flexion. Sectioning studies find it contributes little to side-to-side stability,
  so its printed analogue should be loaded in-plane along the flexion axis and not
  asked to work as a lateral stay. Printed as a TPU palmar skin over the hinge, thicker
  at the phalangeal-side anchor and thinning to about one millimetre over the fold
  line, it gives a built-in end stop and a load-spreading backplate behind a grip
  pad.'
bio_scale_mm:
- 8.0
- 20.0
print_scale_mm:
- 12.0
- 35.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: plate_width_mm
  min: 8.0
  max: 20.0
  unit: mm
  note: estimated as the palmar width of a finger joint; not dimensioned in this seed
- name: distal_anchor_thickness_mm
  min: 1.6
  max: 3.0
  unit: mm
  note: my proposal for the firm phalangeal-side edge, matching return_strip thickness
    range 2-5 mm
- name: fold_zone_thickness_mm
  min: 0.8
  max: 1.2
  unit: mm
  note: proposal at the tpu95a minimum wall in the brick printability blocks, so the
    proximal part folds
- name: extension_limit_deg
  min: 0
  max: 30
  unit: deg
  note: the plate restrains at full extension; the joint is deliberately pinned at
    20-30 deg of flexion to protect it
- name: anchor_cuff_width_mm
  min: 2.0
  max: 2.0
  unit: mm
  note: tissue cuff width left at the insertion during repair, usable as the printed
    potting margin
- name: anchor_tunnel_diameter_mm
  min: 3.2
  max: 3.2
  unit: mm
  note: bicortical tunnel diameter for anatomic fixation at the plate's distal edge
- name: fault_laxity_deg
  min: 15
  max: 30
  unit: deg
  note: opening at full extension that marks the plate as failed; a bench target for
    the printed end stop
references:
- doi: 10.1148/radiol.2222010181
  arxiv: null
  title: MR Imaging of the Metacarpophalangeal Joints of the Fingers
  year: 2002
  resolved: true
- doi: 10.1148/radiol.2222010182
  arxiv: null
  title: MR Imaging of the Metacarpophalangeal Joints of the Fingers
  year: 2002
  resolved: true
- doi: 10.1016/0363-5023(92)90134-b
  arxiv: null
  title: A biomechanical study of the collateral ligaments of the proximal interphalangeal
    joint
  year: 1992
  resolved: true
- doi: 10.1007/s12178-017-9381-z
  arxiv: null
  title: Thumb collateral ligament injuries in the athlete
  year: 2017
  resolved: true
tags:
- stiffen
- conform
- grasp
confidence: 0.75
status: verified
restricted: false
notes: 'Two Radiology 2002 records share an almost identical title with different
  DOIs (...181 normal anatomy, ...182 simulated injuries); both DOIs copied verbatim
  from the hits file. Thickness values are my proposals, not source figures, and are
  flagged as such in the parameter notes. Overlap: sits on the far side of the joint
  from return_strip (extension block versus flexion return) and behind the tip pads,
  so it is a restraint backplate rather than a friction surface - no overlap with
  pad_plain, pad_scales or pad_pocket except that it can carry them. The mechanical
  end-stop role overlaps intervertebral, which is a positive form-fit lock rather
  than a tension-only sheet, so both can coexist. No source printed or modelled it.'
provenance:
  query: ligament joint human finger collateral
  seed: s207
  source: openalex
  worker: s207
  batch: 1
---

# Palmar plate extension end-stop sheet

Organism: Homo sapiens (finger metacarpophalangeal and interphalangeal joints).

Structure. A fibrocartilaginous plate lies on the palmar face of the finger joints, thin and membranous proximally, firmer where it grips the base of the phalanx distally, and continuous sideways with the accessory collateral band and with the deep transverse metacarpal ligament. Sagittal MRI and cadaver sections resolve it as a distinct sheet spanning the palmar width of the joint.

Function. It blocks hyperextension and resists volar subluxation of the phalanx on the metacarpal head, and it spreads pinch load across the palmar side of the joint. Clinicians read laxity in full extension as palmar-plate or accessory-band failure and laxity at 30 degrees of flexion as proper-collateral failure, which places the plate at the extension end of the arc.

Mechanism. It acts as a tension-only sheet: its thin proximal part folds and pays out while its distal edge stays fixed, so it ends the extension travel without opposing flexion. Sectioning studies find it contributes little to side-to-side stability, so its printed analogue should be loaded in-plane along the flexion axis and not asked to work as a lateral stay. Printed as a TPU palmar skin over the hinge, thicker at the phalangeal-side anchor and thinning to about one millimetre over the fold line, it gives a built-in end stop and a load-spreading backplate behind a grip pad.

Scale: organism 8 to 20 mm; proposed brick 12 to 35 mm.

References:
- MR Imaging of the Metacarpophalangeal Joints of the Fingers (2002), doi:10.1148/radiol.2222010181
- MR Imaging of the Metacarpophalangeal Joints of the Fingers (2002), doi:10.1148/radiol.2222010182
- A biomechanical study of the collateral ligaments of the proximal interphalangeal joint (1992), doi:10.1016/0363-5023(92)90134-b
- Thumb collateral ligament injuries in the athlete (2017), doi:10.1007/s12178-017-9381-z

Notes. Two Radiology 2002 records share an almost identical title with different DOIs (...181 normal anatomy, ...182 simulated injuries); both DOIs copied verbatim from the hits file. Thickness values are my proposals, not source figures, and are flagged as such in the parameter notes. Overlap: sits on the far side of the joint from return_strip (extension block versus flexion return) and behind the tip pads, so it is a restraint backplate rather than a friction surface - no overlap with pad_plain, pad_scales or pad_pocket except that it can carry them. The mechanical end-stop role overlaps intervertebral, which is a positive form-fit lock rather than a tension-only sheet, so both can coexist. No source printed or modelled it.
