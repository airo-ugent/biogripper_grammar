---
id: blk_half_cycle_carpal_ligament_straps
name: Half-cycle carpal ligament straps
organism: Homo sapiens (fresh cadaver wrist joints, n = 5)
structure: Six short ligament bands stretched across the carpal rows from radius to
  capitate, lunate and triquetrum, with the radiolunate band splitting into two string-like
  bundles.
function: Each band lets the hand travel freely one way and arrests it the other,
  so the wrist keeps a large arc without a muscle spending force on restraint, and
  the rows stay stacked under load.
mechanism: Measured with radio-opaque pellets and roentgen stereophotogrammetry, most
  bands lengthen over only half of a movement cycle, so a band is a one-way tether
  that constrains either a dorsal- or a palmar-directed motion, or a radial- or ulnar-directed
  one, and hangs slack across the rest. Working strain is small and measurable - about
  6.5% for the radiocapitate palmar band at maximum ulnar deviation and 11.7% at maximum
  dorsal flexion, 6.4% for the distal radiolunate string at ulnar deviation - and
  at maximum radial deviation or palmar flexion no band is longer than at neutral,
  so one corner of the workspace is fully slack. One tested band, the lunotriquetral
  palmar part, never lengthens at all, making it a fixed coupling between two bones
  rather than a tether.
bio_scale_mm:
- 15.0
- 35.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- tendon
parameters:
- name: strap_working_cycle_fraction
  min: 0.5
  max: 0.5
  unit: fraction of cycle
  note: most ligaments lengthen over only half a movement cycle, so one strap per
    direction, not an antagonistic pair
- name: strap_peak_strain
  min: 6.4
  max: 11.7
  unit: '%'
  note: 'the three reported significant lengthenings: 6.5% and 11.7% radiocapitate
    palmar, 6.4% distal radiolunate string'
- name: strap_count
  min: 6
  max: 6
  unit: straps
  note: six carpal ligaments measured across five cadaver joints
- name: fixed_coupling_straps
  min: 1
  max: 1
  unit: straps
  note: 'the tested lunotriquetral palmar part never lengthens: print it as a rigid
    bridge, not as a strap'
- name: fully_slack_workspace_corners
  min: 2
  max: 2
  unit: poses
  note: at maximum radial deviation and at maximum palmar flexion no ligament exceeds
    its neutral length
- name: printed_strap_width_mm
  min: 3
  max: 8
  unit: mm
  note: my proposal for a 40-90 mm wrist; no dimension in the source
references:
- doi: 10.1002/jor.1100090509
  arxiv: null
  title: Human carpal ligament recruitment and three-dimensional carpal motion
  year: 1991
  resolved: true
- doi: 10.1115/1.3426233
  arxiv: null
  title: Kinematic and Kinetic Analysis of the Human Wrist by Stereoscopic Instrumentation
  year: 1979
  resolved: true
tags:
- conform
- lock
confidence: 0.8
status: verified
restricted: false
notes: 'Overlap: this is the missing source card for return_strip, whose registered
  biology is ''extensor ligaments'' with no sources - the half-cycle rule says a return
  or limit strap only has to work in one direction, so a single strap per half-cycle
  can replace an antagonistic pair, which also matters for route and for any wrist
  brick. It is the highest-confidence card in this file: printed TPU straps, or a
  laced line through printed eyelets, at 6-12% strain is ordinary FDM, and the useful
  number is precisely that strain band, which is close to TPU 95A''s elastic working
  range and so sets how far a joint can travel before the strap takes up. No printed
  or robotic version appears in the cited papers, so both evidence lists are empty
  by rule. Erdman 1979 is cited because its abstract describes driving the specimen
  both passively and with motors on the principal wrist tendons, recording ligament
  force and screw-axis data - the same tether concept instrumented, and the reason
  I list tendon as an actuation route. Doubt to carry: these are cadaver measurements
  on passingly loaded joints, so the one-way recruitment pattern may soften in vivo
  under muscle control (see the uncited Valero-Cuevas 1997 hit), and the strain percentages
  are relative to a neutral pose that a printed brick has to define as an assembly
  datum. Scales: no millimetres anywhere in the sources; bio_scale_mm is my estimate
  of the strap set spanning the carpal rows, print_scale_mm my proposal for a strap
  set around a 40-90 mm wrist.'
provenance:
  query: human wrist carpal kinematics
  seed: s147
  source: openalex
  worker: s147
  batch: 1
---

# Half-cycle carpal ligament straps

Organism: Homo sapiens (fresh cadaver wrist joints, n = 5).

Structure. Six short ligament bands stretched across the carpal rows from radius to capitate, lunate and triquetrum, with the radiolunate band splitting into two string-like bundles.

Function. Each band lets the hand travel freely one way and arrests it the other, so the wrist keeps a large arc without a muscle spending force on restraint, and the rows stay stacked under load.

Mechanism. Measured with radio-opaque pellets and roentgen stereophotogrammetry, most bands lengthen over only half of a movement cycle, so a band is a one-way tether that constrains either a dorsal- or a palmar-directed motion, or a radial- or ulnar-directed one, and hangs slack across the rest. Working strain is small and measurable - about 6.5% for the radiocapitate palmar band at maximum ulnar deviation and 11.7% at maximum dorsal flexion, 6.4% for the distal radiolunate string at ulnar deviation - and at maximum radial deviation or palmar flexion no band is longer than at neutral, so one corner of the workspace is fully slack. One tested band, the lunotriquetral palmar part, never lengthens at all, making it a fixed coupling between two bones rather than a tether.

Scale: organism 15 to 35 mm; proposed brick 40 to 90 mm.

References:
- Human carpal ligament recruitment and three-dimensional carpal motion (1991), doi:10.1002/jor.1100090509
- Kinematic and Kinetic Analysis of the Human Wrist by Stereoscopic Instrumentation (1979), doi:10.1115/1.3426233

Notes. Overlap: this is the missing source card for return_strip, whose registered biology is 'extensor ligaments' with no sources - the half-cycle rule says a return or limit strap only has to work in one direction, so a single strap per half-cycle can replace an antagonistic pair, which also matters for route and for any wrist brick. It is the highest-confidence card in this file: printed TPU straps, or a laced line through printed eyelets, at 6-12% strain is ordinary FDM, and the useful number is precisely that strain band, which is close to TPU 95A's elastic working range and so sets how far a joint can travel before the strap takes up. No printed or robotic version appears in the cited papers, so both evidence lists are empty by rule. Erdman 1979 is cited because its abstract describes driving the specimen both passively and with motors on the principal wrist tendons, recording ligament force and screw-axis data - the same tether concept instrumented, and the reason I list tendon as an actuation route. Doubt to carry: these are cadaver measurements on passingly loaded joints, so the one-way recruitment pattern may soften in vivo under muscle control (see the uncited Valero-Cuevas 1997 hit), and the strain percentages are relative to a neutral pose that a printed brick has to define as an assembly datum. Scales: no millimetres anywhere in the sources; bio_scale_mm is my estimate of the strap set spanning the carpal rows, print_scale_mm my proposal for a strap set around a 40-90 mm wrist.
