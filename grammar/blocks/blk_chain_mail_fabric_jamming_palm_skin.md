---
id: blk_chain_mail_fabric_jamming_palm_skin
name: Chain-mail fabric jamming palm skin
organism: 'none claimed by the source (device part: a jamming palm skin of interlocked
  regular-octahedron-truss grains, modelled on chain armour, not on an organism)'
structure: Two sheets of interlocked regular-octahedron trusses - a printed chain
  mail - lie inside an airtight pleated silicone skin; each truss is truncated on
  one face and joined to a small pad so the mesh can be printed and cannot puncture
  the skin. A thin PET sheet sits between mail and skin, and separate fast-pneumatic-network
  bending actuators are glued to the palm mid-plane to close the two palms into a
  parallel-jaw gripper.
function: Unjammed, the palm is soft enough to enclose soft, free-hanging or irregular
  items with no pushing force at all; jammed under vacuum it stiffens to carry them,
  reaching 17 N gripping force at a grip-to-pinch ratio of 42. The wide palm surface
  also holds items that slip between separated fingers or twist out of a finger pair.
mechanism: 'Confining the mesh presses the trusses into one another; because the grains
  are non-convex and interlocked they carry by geometry rather than point contact,
  so the same weight of mail jams to a higher bending stiffness than convex granules
  or than the 32-sheet paper stack used as the layer-jamming control. The pleats keep
  the skin easy to bend while unjammed and the PET liner spreads the jammed load into
  the skin, so the stiffness arrives only with vacuum. Which of the two gripping mechanisms
  dominates decides whether jamming pays: on spheres and horizontal cylinders the
  bent palms interlock with the object and jamming multiplies the hold force, while
  on cubes and vertical cylinders friction alone holds and jamming barely changes
  it.'
bio_scale_mm:
- 20.0
- 90.0
print_scale_mm:
- 20.0
- 90.0
fdm_evidence: []
other_print_evidence:
- interlocked octahedron-truss fabric (the jamming medium), clear V4 resin on a Formlabs
  Form 3 stereolithography printer, Zhao & Wang 2023
- pleated zig-zag palm skin (Smooth-On Ecoflex 30) cast in 3D-printed moulds by a
  three-step process, Zhao & Wang 2023
- bending actuator body (Smooth-On Mold Star 30) moulded with a paper or nylon-fabric
  strain-limiting layer, Zhao & Wang 2023
actuation:
- vacuum
- pneumatic
- tendon
- passive
parameters:
- name: truss unit-cell diameter
  min: null
  max: null
  unit: mm
  note: reported in the source; the digit is stripped from the fetched text (inline
    math), re-read the PDF
- name: truss unit-cell length
  min: null
  max: null
  unit: mm
  note: same stripping; only the pair (diameter, length) is known to exist
- name: truncated base pad on each grain
  min: null
  max: null
  unit: mm
  note: 'bottom of every truss truncated and carried on a small pad: lets the mesh
    print and stops it puncturing the skin'
- name: mail plies per palm
  min: 2
  max: 2
  unit: count
  note: two sheets, pad side facing the membrane
- name: skin pleat pitch and angle
  min: null
  max: null
  unit: mm / deg
  note: triangular zig-zag alternating at a stated angle on the longitudinal direction;
    digits stripped; its job is to cut unjammed bending stiffness
- name: rigid liner thickness
  min: null
  max: null
  unit: mm
  note: PET sheet in full contact with the mail when jammed; raises jammed bending
    stiffness over the skin alone
- name: palm gap
  min: null
  max: null
  unit: mm
  note: fixed default gap, reduced for slender and slippery items; digits stripped
- name: gripping force / grip-to-pinch ratio
  min: 17
  max: 42
  unit: N / ratio
  note: 17 N maximum gripping force, 42 maximum ratio (abstract); performance, kept
    here because no geometry survived the fetch
references:
- doi: 10.1109/lra.2023.3266667
  arxiv: '2304.05804'
  title: A Palm-Shape Variable-Stiffness Gripper based on 3D-Printed Fabric Jamming
  year: 2023
  resolved: true
tags:
- grasp
- wrap
- conform
- stiffen
confidence: 0.45
status: verified
restricted: false
notes: 'OVERLAP, merge not promote: the library already holds ''Chain mail of interlocked
  truss grains'' (same structured fabric), ''Pleated-skin rigid-liner jamming palm''
  (pleats plus the PET liner), ''Conform-then-lock dual-layer jamming palm'', ''Patterned
  skin for a jamming palm'', and brick `jamming_string` for joint jamming; the closest
  brick to name is `jamming_string` plus those four cards. What this reference adds
  is a gripper-scale build of the mail with force numbers, the fabric-versus-paper
  layer-jamming control at equal weight, and the interlock/friction split, which is
  a usable design rule for the task set: a jammed mail face earns its keep on convex
  targets (the 63 mm pipe, a bowl''s outside) and does little on flat tile, where
  friction alone sets the hold. SCALE: no organism, and every linear dimension in
  the fetched text lost its digits (see the batch note), so both bio_scale_mm and
  print_scale_mm are my bracket for a mail panel or palm-skin brick, not reported
  values; 20 mm is a printable patch, 90 mm about half a cobot fingertip span. FDM:
  none - the published mesh is SLA resin; I rate 0.45 because a print-in-place interlocked
  octahedron-truss mesh in PLA or PETG is the same topology an FDM machine can lay
  down with the truncated-pad trick, but nothing in this seed printed it. ACTUATION:
  vacuum jamming fails class (a) criterion 2; a tendon that cinches the skin over
  the mail (or a mail sleeve tensioned between two printed cuffs) is the printable
  equivalent, and ''tendon'' in the list is that proposal, not the paper''s build.
  No instruction-shaped content beyond the arXiv page banners.'
provenance:
  query: variable stiffness gripper
  seed: j003
  source: arxiv
  worker: j003
  batch: 3
---

# Chain-mail fabric jamming palm skin

Organism: none claimed by the source (device part: a jamming palm skin of interlocked regular-octahedron-truss grains, modelled on chain armour, not on an organism).

Structure. Two sheets of interlocked regular-octahedron trusses - a printed chain mail - lie inside an airtight pleated silicone skin; each truss is truncated on one face and joined to a small pad so the mesh can be printed and cannot puncture the skin. A thin PET sheet sits between mail and skin, and separate fast-pneumatic-network bending actuators are glued to the palm mid-plane to close the two palms into a parallel-jaw gripper.

Function. Unjammed, the palm is soft enough to enclose soft, free-hanging or irregular items with no pushing force at all; jammed under vacuum it stiffens to carry them, reaching 17 N gripping force at a grip-to-pinch ratio of 42. The wide palm surface also holds items that slip between separated fingers or twist out of a finger pair.

Mechanism. Confining the mesh presses the trusses into one another; because the grains are non-convex and interlocked they carry by geometry rather than point contact, so the same weight of mail jams to a higher bending stiffness than convex granules or than the 32-sheet paper stack used as the layer-jamming control. The pleats keep the skin easy to bend while unjammed and the PET liner spreads the jammed load into the skin, so the stiffness arrives only with vacuum. Which of the two gripping mechanisms dominates decides whether jamming pays: on spheres and horizontal cylinders the bent palms interlock with the object and jamming multiplies the hold force, while on cubes and vertical cylinders friction alone holds and jamming barely changes it.

Scale: organism 20 to 90 mm; proposed brick 20 to 90 mm.

Other print evidence (not FDM):
- interlocked octahedron-truss fabric (the jamming medium), clear V4 resin on a Formlabs Form 3 stereolithography printer, Zhao & Wang 2023
- pleated zig-zag palm skin (Smooth-On Ecoflex 30) cast in 3D-printed moulds by a three-step process, Zhao & Wang 2023
- bending actuator body (Smooth-On Mold Star 30) moulded with a paper or nylon-fabric strain-limiting layer, Zhao & Wang 2023

References:
- A Palm-Shape Variable-Stiffness Gripper based on 3D-Printed Fabric Jamming (2023), doi:10.1109/lra.2023.3266667

Notes. OVERLAP, merge not promote: the library already holds 'Chain mail of interlocked truss grains' (same structured fabric), 'Pleated-skin rigid-liner jamming palm' (pleats plus the PET liner), 'Conform-then-lock dual-layer jamming palm', 'Patterned skin for a jamming palm', and brick `jamming_string` for joint jamming; the closest brick to name is `jamming_string` plus those four cards. What this reference adds is a gripper-scale build of the mail with force numbers, the fabric-versus-paper layer-jamming control at equal weight, and the interlock/friction split, which is a usable design rule for the task set: a jammed mail face earns its keep on convex targets (the 63 mm pipe, a bowl's outside) and does little on flat tile, where friction alone sets the hold. SCALE: no organism, and every linear dimension in the fetched text lost its digits (see the batch note), so both bio_scale_mm and print_scale_mm are my bracket for a mail panel or palm-skin brick, not reported values; 20 mm is a printable patch, 90 mm about half a cobot fingertip span. FDM: none - the published mesh is SLA resin; I rate 0.45 because a print-in-place interlocked octahedron-truss mesh in PLA or PETG is the same topology an FDM machine can lay down with the truncated-pad trick, but nothing in this seed printed it. ACTUATION: vacuum jamming fails class (a) criterion 2; a tendon that cinches the skin over the mail (or a mail sleeve tensioned between two printed cuffs) is the printable equivalent, and 'tendon' in the list is that proposal, not the paper's build. No instruction-shaped content beyond the arXiv page banners.
