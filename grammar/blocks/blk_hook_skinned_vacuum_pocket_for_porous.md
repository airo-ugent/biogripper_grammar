---
id: blk_hook_skinned_vacuum_pocket_for_porous
name: Hook-skinned vacuum pocket for porous fabric
organism: 'none - hybrid jaw face: printed hook or pin skin and sealing rim over a
  vacuum-fed compliant pocket'
structure: A TPU fingertip pad whose core is an open-cell or lattice cavity fed by
  a vacuum line, faced by a printed hook/pin skin and edged by a soft sealing rim.
  The lattice is the same pad-core idea as the library's spring-array and auxetic-rib
  liners, so the pad conforms to a curved acoustic pad while the face engages it mechanically.
function: 'Grasps porous fibre parts where suction alone leaks through the fabric
  and intrusive pins alone damage it: the astrictive part carries the lift over the
  pocket area while the ingressive part stops sliding, so each mechanism is used below
  the limit where it fails.'
mechanism: Suction acts over the pocket area while the hook or pin face pierces only
  the loose surface fibres inside the seal, so the trapped volume stays closed during
  the press and the pad area does the carrying. Pull-out load splits between the pressure
  deficit across the pocket and the geometric engagement of the face, and because
  the two fail in opposite directions - leak on the porous side, damage on the intrusive
  side - the balance is tuned by pocket area against hook count rather than by grip
  force. Release vents by breaking the rim seal sideways, or by retracting the pocket
  to atmosphere.
bio_scale_mm:
- 12.0
- 40.0
print_scale_mm:
- 20.0
- 50.0
fdm_evidence: []
other_print_evidence: []
actuation:
- vacuum
- passive
- host_jaw
parameters:
- name: seal_dia_mm
  min: 15.0
  max: 40.0
  unit: mm
  note: rim footprint on the part; sets the suction area
- name: pocket_depth_mm
  min: 3.0
  max: 8.0
  unit: mm
  note: cavity height that lets the rim conform before the face loads
- name: lattice_cell_mm
  min: 2.0
  max: 6.0
  unit: mm
  note: open-cell size of the pad core; overlaps pad_core cell 2-6 mm
- name: rim_wall_mm
  min: 0.8
  max: 2.0
  unit: mm
  note: proposed sealing wall thickness for TPU at 0.4 mm width
- name: hooks_inside_seal
  min: 4
  max: 30
  unit: count
  note: anti-slide engagement inside the rim; the damage knob
- name: vacuum_kPa
  min: 20.0
  max: 70.0
  unit: kPa
  note: proposed working band only - no source in this seed reports an adhesion pressure
    or a leak rate on porous fabric
- name: skirt_height_mm
  min: 2.0
  max: 6.0
  unit: mm
  note: rim stand-off that keeps the lattice from bottoming out on a curved part
references:
- doi: 10.1016/j.heliyon.2024.e40387
  arxiv: null
  title: A systematic review of developments in gripper technologies for rigid fabric
    parts
  year: 2024
  resolved: true
- doi: 10.3390/machines12120887
  arxiv: null
  title: 'Soft Grippers in Robotics: Progress of Last 10 Years'
  year: 2024
  resolved: true
tags:
- adhere
- grasp
- lock
- wipe
confidence: 0.35
status: verified
restricted: false
notes: 'The most speculative of the three and the only one whose justification is
  a review''s general statement: heliyon.e40387 finds vacuum grippers prevalent despite
  the inherent porosity of fibrous materials, notes Bernoulli and Coanda and electro-adhesion
  as alternatives, and concludes that hybrid grasping contraptions can be devised
  to overcome the limitations of their individual constituents; machines12120887 supplies
  the two classes being combined (astrictive vacuum/electro-adhesion versus ingressive
  pins/hooks) and adds that the classification is about contact quality and surface
  penetration. Nothing in either source gives a pocket, a rim, a lattice, a vacuum
  level, a leak measurement or a print, so all seven parameters are proposed ranges
  and the vacuum band is engineering default, not data. This card should not be promoted
  past template without a leak test on a real non-woven part. Overlap: pad_pocket
  is already the pad-with-cavity brick (Hall taxel pocket) and would be the natural
  host - the new content is only the hook-faced, rim-sealed variant for porous targets;
  pad_core hosts the lattice liner (spring-array, auxetic-rib, buckling-post variants)
  and pad_plain already carries the printed foam-TPU pad with taped friction skin
  and foamed/infill-graded TPU faces, which is the non-vacuum answer to the same leak.
  Cards 1 and 2 supply the face; this one only adds the seal-and-suction half. Deliberately
  not carded from this seed: a Bernoulli/Coanda non-contact face (no geometry in the
  text), electro-adhesion (needs electrodes, outside an FDM brick), and cryogenic
  gripping (out of scope for the gripper). confidence 0.35 reflects a printable geometry
  but zero printed or measured support.'
provenance:
  query: pin gripper fabric penetration
  seed: h012
  source: openalex
  worker: h012
  batch: 4
---

# Hook-skinned vacuum pocket for porous fabric

Organism: none - hybrid jaw face: printed hook or pin skin and sealing rim over a vacuum-fed compliant pocket.

Structure. A TPU fingertip pad whose core is an open-cell or lattice cavity fed by a vacuum line, faced by a printed hook/pin skin and edged by a soft sealing rim. The lattice is the same pad-core idea as the library's spring-array and auxetic-rib liners, so the pad conforms to a curved acoustic pad while the face engages it mechanically.

Function. Grasps porous fibre parts where suction alone leaks through the fabric and intrusive pins alone damage it: the astrictive part carries the lift over the pocket area while the ingressive part stops sliding, so each mechanism is used below the limit where it fails.

Mechanism. Suction acts over the pocket area while the hook or pin face pierces only the loose surface fibres inside the seal, so the trapped volume stays closed during the press and the pad area does the carrying. Pull-out load splits between the pressure deficit across the pocket and the geometric engagement of the face, and because the two fail in opposite directions - leak on the porous side, damage on the intrusive side - the balance is tuned by pocket area against hook count rather than by grip force. Release vents by breaking the rim seal sideways, or by retracting the pocket to atmosphere.

Scale: organism 12 to 40 mm; proposed brick 20 to 50 mm.

References:
- A systematic review of developments in gripper technologies for rigid fabric parts (2024), doi:10.1016/j.heliyon.2024.e40387
- Soft Grippers in Robotics: Progress of Last 10 Years (2024), doi:10.3390/machines12120887

Notes. The most speculative of the three and the only one whose justification is a review's general statement: heliyon.e40387 finds vacuum grippers prevalent despite the inherent porosity of fibrous materials, notes Bernoulli and Coanda and electro-adhesion as alternatives, and concludes that hybrid grasping contraptions can be devised to overcome the limitations of their individual constituents; machines12120887 supplies the two classes being combined (astrictive vacuum/electro-adhesion versus ingressive pins/hooks) and adds that the classification is about contact quality and surface penetration. Nothing in either source gives a pocket, a rim, a lattice, a vacuum level, a leak measurement or a print, so all seven parameters are proposed ranges and the vacuum band is engineering default, not data. This card should not be promoted past template without a leak test on a real non-woven part. Overlap: pad_pocket is already the pad-with-cavity brick (Hall taxel pocket) and would be the natural host - the new content is only the hook-faced, rim-sealed variant for porous targets; pad_core hosts the lattice liner (spring-array, auxetic-rib, buckling-post variants) and pad_plain already carries the printed foam-TPU pad with taped friction skin and foamed/infill-graded TPU faces, which is the non-vacuum answer to the same leak. Cards 1 and 2 supply the face; this one only adds the seal-and-suction half. Deliberately not carded from this seed: a Bernoulli/Coanda non-contact face (no geometry in the text), electro-adhesion (needs electrodes, outside an FDM brick), and cryogenic gripping (out of scope for the gripper). confidence 0.35 reflects a printable geometry but zero printed or measured support.
