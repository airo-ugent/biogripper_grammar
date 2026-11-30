---
id: blk_barbed_needle_pin_plunge_grip
name: Barbed needle-pin plunge grip
organism: none (needle-gripper pin array, composite fabric handling end-effector)
structure: A carrier plate holding a field of slender straight pins, steel in the
  industrial tools and sometimes barbed, that plunges normal to the ply; Bruns et
  al. also ran a version in which the needles are heated.
function: The pins enter the fibre network and the ply hangs from the interference
  between pin shanks and yarns, which is why the composites literature keeps returning
  to needles for dry and molten fabrics that a suction cup cannot seal on. The price
  is puncture damage and displaced fibres, the reason Kužel and Růžek moved to vacuum
  and the Windsor group to a large-area compliant face.
mechanism: 'Grip is intrusive rather than frictional: penetration loads yarns in bending
  and tension, and withdrawal is stopped by the barb or by friction along the wetted
  pin length, so a normal-force plunge converts directly into a lift capability without
  closing a jaw. For molten organo-sheets the governing trade-off is thermal as much
  as mechanical, since a cold gripper quenches the sheet through the contact, which
  is why a heated needle variant was tested alongside suction and clamp grippers.'
bio_scale_mm:
- 0.0
- 0.0
print_scale_mm:
- 40.0
- 100.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- other
parameters:
- name: pin_protrusion_mm
  min: 2
  max: 10
  unit: mm
  note: proposed; not reported in these sources
- name: pin_diameter_mm
  min: 0.4
  max: 1.5
  unit: mm
  note: proposed; 0.4 mm is about the practical FDM wall minimum, steel needle inserts
    go finer
- name: pin_pitch_mm
  min: 2
  max: 8
  unit: mm
  note: proposed; spacing must stay wider than one yarn repeat to avoid cutting tows
- name: pin_rake_deg
  min: 10
  max: 45
  unit: deg
  note: proposed tilt of the pin axis off the plunge direction, giving a hooking rather
    than a straight withdrawal
- name: penetration_depth_mm
  min: 0.2
  max: 3
  unit: mm
  note: one dry ply is 0.11-0.20 mm (Alebooyeh 2026 Table 1); deeper values are stack
    or foam-core penetration
- name: pins_per_patch
  min: 4
  max: 60
  unit: count
  note: proposed
- name: barb_depth_mm
  min: 0.1
  max: 0.4
  unit: mm
  note: steel insert only; not printable in FDM at this scale
references:
- doi: 10.1016/j.procir.2018.01.011
  arxiv: null
  title: Modelling and Evaluating the Heat Transfer of Molten Thermoplastic Fabrics
    in Automated Handling Processes
  year: 2018
  resolved: true
- doi: 10.1016/j.heliyon.2024.e40387
  arxiv: null
  title: A systematic review of developments in gripper technologies for rigid fabric
    parts
  year: 2024
  resolved: true
- doi: 10.21203/rs.3.rs-225922/v1
  arxiv: null
  title: Model-based Design and Simulation of a Soft Robotic Gripper for Fabric Material
    Handling
  year: 2021
  resolved: true
- doi: 10.21062/mft.2022.027
  arxiv: null
  title: Vacuum System for Reinforcing Fabric Handling
  year: 2022
  resolved: true
- doi: 10.1007/s00170-023-11914-z
  arxiv: null
  title: 'On deformable object handling: multi-tool end-effector for robotized manipulation
    and layup of fabrics and composites'
  year: 2023
  resolved: true
tags:
- grasp
- capture
- lock
confidence: 0.4
status: verified
restricted: false
notes: 'Weak seed, kept because needle gripping is the mechanism this query returned.
  No dimensions, forces, penetration depths or temperatures are reported in the material
  I could read: Bruns et al. is an abstract (handling experiments with suction, needle,
  clamp and a heated needle gripper on molten organo-sheet, plus a heat-transfer model,
  no numbers given), and the Heliyon full text is truncated at the methodology section,
  so its needle table never appears. Papadopoulos et al. is abstract-only and its
  foam-block grasping tool is not described, so open-cell foam engagement is asserted
  to exist, not explained. Kužel and Růžek verified a vacuum gripper on six reinforcing
  materials with two suction grids at three flow settings and found local fibre damage
  from standard (mechanical) gripping systems, which is the counter-evidence against
  this brick. bio_scale_mm [0, 0] is a placeholder because there is no organism and
  no source gives a needle size. Actionable brick if it survives triage: an FDM carrier
  plate in PETG or PLA with press-fit steel needle inserts, plus a compliant printed
  lip that limits penetration - a printed pin cannot pierce dry carbon tow, and a
  printed hook that only snags the nap belongs to the burr card instead. Overlap with
  tip_nail_scoop only in the sense of a hard leading feature; no hook brick exists
  in the library yet. No embedded instructions found.'
provenance:
  query: needle gripper composite fabric handling
  seed: h009
  source: openalex
  worker: h009
  batch: 4
---

# Barbed needle-pin plunge grip

Organism: none (needle-gripper pin array, composite fabric handling end-effector).

Structure. A carrier plate holding a field of slender straight pins, steel in the industrial tools and sometimes barbed, that plunges normal to the ply; Bruns et al. also ran a version in which the needles are heated.

Function. The pins enter the fibre network and the ply hangs from the interference between pin shanks and yarns, which is why the composites literature keeps returning to needles for dry and molten fabrics that a suction cup cannot seal on. The price is puncture damage and displaced fibres, the reason Kužel and Růžek moved to vacuum and the Windsor group to a large-area compliant face.

Mechanism. Grip is intrusive rather than frictional: penetration loads yarns in bending and tension, and withdrawal is stopped by the barb or by friction along the wetted pin length, so a normal-force plunge converts directly into a lift capability without closing a jaw. For molten organo-sheets the governing trade-off is thermal as much as mechanical, since a cold gripper quenches the sheet through the contact, which is why a heated needle variant was tested alongside suction and clamp grippers.

Scale: organism 0 to 0 mm; proposed brick 40 to 100 mm.

References:
- Modelling and Evaluating the Heat Transfer of Molten Thermoplastic Fabrics in Automated Handling Processes (2018), doi:10.1016/j.procir.2018.01.011
- A systematic review of developments in gripper technologies for rigid fabric parts (2024), doi:10.1016/j.heliyon.2024.e40387
- Model-based Design and Simulation of a Soft Robotic Gripper for Fabric Material Handling (2021), doi:10.21203/rs.3.rs-225922/v1
- Vacuum System for Reinforcing Fabric Handling (2022), doi:10.21062/mft.2022.027
- On deformable object handling: multi-tool end-effector for robotized manipulation and layup of fabrics and composites (2023), doi:10.1007/s00170-023-11914-z

Notes. Weak seed, kept because needle gripping is the mechanism this query returned. No dimensions, forces, penetration depths or temperatures are reported in the material I could read: Bruns et al. is an abstract (handling experiments with suction, needle, clamp and a heated needle gripper on molten organo-sheet, plus a heat-transfer model, no numbers given), and the Heliyon full text is truncated at the methodology section, so its needle table never appears. Papadopoulos et al. is abstract-only and its foam-block grasping tool is not described, so open-cell foam engagement is asserted to exist, not explained. Kužel and Růžek verified a vacuum gripper on six reinforcing materials with two suction grids at three flow settings and found local fibre damage from standard (mechanical) gripping systems, which is the counter-evidence against this brick. bio_scale_mm [0, 0] is a placeholder because there is no organism and no source gives a needle size. Actionable brick if it survives triage: an FDM carrier plate in PETG or PLA with press-fit steel needle inserts, plus a compliant printed lip that limits penetration - a printed pin cannot pierce dry carbon tow, and a printed hook that only snags the nap belongs to the burr card instead. Overlap with tip_nail_scoop only in the sense of a hard leading feature; no hook brick exists in the library yet. No embedded instructions found.
