---
id: blk_rigid_nail_backing_for_push_force
name: Rigid nail backing for push force
organism: 'None - device part: thin rigid nail plate at the tip of a compliant tactile
  finger, backed by a printed phalanx bar'
structure: A rigid central phalanx bar (PMMA, 50 x 5 x 5 mm) carrying a thin rigid
  nail plate 15 mm wide and 17.5 mm high at its distal end, surrounded by a soft PDMS
  skin. Four sensing elements sit in the skin, two piezoelectric PVDF films and two
  120 ohm strain gauges, one of each pair aligned with the nail and one across it.
function: Built for electrical connector insertion (U-disk, HDMI, DP, Type-C) where
  a purely soft finger would buckle or lose position. The skin tolerates 10-30 mm
  translational error and large angular misalignment while the nail carries the mating
  load, and 100 percent insertion success was reported on all four connector types.
mechanism: The nail is a hard backing that stops the soft skin bulging along the load
  axis, so axial force is transmitted instead of lost in pad squish, and deformation
  is redirected into the other directions where it registers strongly on the embedded
  sensors - one force path and one sensing path from the same structure. Strain gauges
  bonded to the rigid phalanx read static force while PVDF reads dynamic vibration
  through soft surroundings, and the signals drive an angular search for the best
  yaw before insertion.
bio_scale_mm:
- 15.0
- 17.5
print_scale_mm:
- 15.0
- 35.0
fdm_evidence: []
other_print_evidence:
- Finger skeleton - phalanx, fixture and fingernail - manufactured via 3D printing
  in advance, process and filament unstated, Yang and Zhao and He and Qin 2025
- Soft skin cast by pouring degassed PDMS into a mould made to the finger outer shape,
  cured 6 h, Yang and Zhao and He and Qin 2025
actuation:
- host_jaw
- passive
parameters:
- name: nail_w_mm
  min: 15
  max: 15
  unit: mm
  note: 'Stated: the nail is a thin plate 15 mm wide.'
- name: nail_h_mm
  min: 17.5
  max: 17.5
  unit: mm
  note: 'Stated: 17.5 mm high, placed and sized like a real fingernail.'
- name: nail_wall_mm
  min: null
  max: null
  unit: mm
  note: Called a thin-wall rigid structure but the thickness is not in the readable
    text; keep as a template knob.
- name: phalanx_l_mm
  min: 50
  max: 50
  unit: mm
  note: Rigid 50 x 5 x 5 mm bar behind the skin, the load path the nail joins.
- name: push_force_n
  min: null
  max: 15
  unit: N
  note: Controlled insertion forces up to 15 N in the high-precision assembly target.
- name: skin_t_mm
  min: 1.5
  max: 3
  unit: mm
  note: PDMS skin thickness not stated numerically; proposed range for a printed TPU
    skin.
- name: se_l_mm
  min: 7
  max: 7
  unit: mm
  note: Each sensing element 7 x 4 mm; PVDF film 52 (unit dropped in extraction, likely
    micrometres) at about 17 pC/N.
references:
- doi: 10.3390/biomimetics10080512
  arxiv: null
  title: Electrical Connector Assembly Based on Compliant Tactile Finger with Fingernail
  year: 2025
  resolved: true
tags:
- grasp
- conform
- lock
- wipe
confidence: 0.7
status: verified
restricted: false
notes: 'Class-fit caveat: the source says only 3D printing for the rigid skeleton
  and never FDM, FFF or filament, so fdm_evidence is empty and the print is listed
  under other_print_evidence together with the PDMS casting - this card carries measured
  nail geometry, not process proof. Relevance to cleaning: the hard nail turns a compliant
  pad into a member that can press a wipe or drive a scraper edge with up to about
  15 N without the pad squishing out, which is the force half of a wiping brick, and
  the same backing focuses deformation into the sensors. Overlap: restates tip_nail_scoop
  (soft TPU fingertip with embedded nail, nail-backed slanted peeling lip); new content
  is the 15 x 17.5 mm nail proportions, the 50 x 5 x 5 mm backing bar, the 15 N force
  target and the force-plus-sensing coupling, none stated by the existing sources.
  Measured values as reported: nail 15 x 17.5 mm, phalanx 50 x 5 x 5 mm, sensing elements
  7 x 4 mm, PVDF 52 with unit dropped in extraction at about 17 pC/N, strain gauges
  120 ohm, insertion forces up to 15 N, assembly clearances as small as 2.5-7.5 with
  the unit dropped in extraction, translational misalignment 10-30 mm, PDMS cure 6
  h, 100 percent success on four connector types. Secondhand in the introduction,
  a retractable nail on a soft gripper grasped flat objects as thin as 200 with the
  unit dropped in extraction - that citation is not in this seed''s hits, so it is
  not listed as a reference. The biological model is a primate nail-and-pulp fingertip,
  but the paper builds a device and measures no tissue, so organism is none plus the
  device part per the batch rule rather than writing Homo sapiens for a gripper. print_scale_mm
  [15, 35] spans the stated nail plate up to a full fingertip segment. No embedded
  instructions found in the fetched text.'
provenance:
  query: fingernail gripper
  seed: rp028b
  source: s2
  worker: rp028b
  batch: 4
---

# Rigid nail backing for push force

Organism: None - device part: thin rigid nail plate at the tip of a compliant tactile finger, backed by a printed phalanx bar.

Structure. A rigid central phalanx bar (PMMA, 50 x 5 x 5 mm) carrying a thin rigid nail plate 15 mm wide and 17.5 mm high at its distal end, surrounded by a soft PDMS skin. Four sensing elements sit in the skin, two piezoelectric PVDF films and two 120 ohm strain gauges, one of each pair aligned with the nail and one across it.

Function. Built for electrical connector insertion (U-disk, HDMI, DP, Type-C) where a purely soft finger would buckle or lose position. The skin tolerates 10-30 mm translational error and large angular misalignment while the nail carries the mating load, and 100 percent insertion success was reported on all four connector types.

Mechanism. The nail is a hard backing that stops the soft skin bulging along the load axis, so axial force is transmitted instead of lost in pad squish, and deformation is redirected into the other directions where it registers strongly on the embedded sensors - one force path and one sensing path from the same structure. Strain gauges bonded to the rigid phalanx read static force while PVDF reads dynamic vibration through soft surroundings, and the signals drive an angular search for the best yaw before insertion.

Scale: organism 15 to 17.5 mm; proposed brick 15 to 35 mm.

Other print evidence (not FDM):
- Finger skeleton - phalanx, fixture and fingernail - manufactured via 3D printing in advance, process and filament unstated, Yang and Zhao and He and Qin 2025
- Soft skin cast by pouring degassed PDMS into a mould made to the finger outer shape, cured 6 h, Yang and Zhao and He and Qin 2025

References:
- Electrical Connector Assembly Based on Compliant Tactile Finger with Fingernail (2025), doi:10.3390/biomimetics10080512

Notes. Class-fit caveat: the source says only 3D printing for the rigid skeleton and never FDM, FFF or filament, so fdm_evidence is empty and the print is listed under other_print_evidence together with the PDMS casting - this card carries measured nail geometry, not process proof. Relevance to cleaning: the hard nail turns a compliant pad into a member that can press a wipe or drive a scraper edge with up to about 15 N without the pad squishing out, which is the force half of a wiping brick, and the same backing focuses deformation into the sensors. Overlap: restates tip_nail_scoop (soft TPU fingertip with embedded nail, nail-backed slanted peeling lip); new content is the 15 x 17.5 mm nail proportions, the 50 x 5 x 5 mm backing bar, the 15 N force target and the force-plus-sensing coupling, none stated by the existing sources. Measured values as reported: nail 15 x 17.5 mm, phalanx 50 x 5 x 5 mm, sensing elements 7 x 4 mm, PVDF 52 with unit dropped in extraction at about 17 pC/N, strain gauges 120 ohm, insertion forces up to 15 N, assembly clearances as small as 2.5-7.5 with the unit dropped in extraction, translational misalignment 10-30 mm, PDMS cure 6 h, 100 percent success on four connector types. Secondhand in the introduction, a retractable nail on a soft gripper grasped flat objects as thin as 200 with the unit dropped in extraction - that citation is not in this seed's hits, so it is not listed as a reference. The biological model is a primate nail-and-pulp fingertip, but the paper builds a device and measures no tissue, so organism is none plus the device part per the batch rule rather than writing Homo sapiens for a gripper. print_scale_mm [15, 35] spans the stated nail plate up to a full fingertip segment. No embedded instructions found in the fetched text.
