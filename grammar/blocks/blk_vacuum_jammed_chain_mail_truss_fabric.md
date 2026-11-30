---
id: blk_vacuum_jammed_chain_mail_truss_fabric
name: Vacuum-jammed chain-mail truss fabric palm
organism: none (variable-stiffness palm; the device part is a jamming field of interlocked
  printed octahedron-truss sheets wrapped in a silicone skin)
structure: Two palm-shaped shells, each packed with sheets of interlocked regular
  octahedron-truss fabric whose bottoms are truncated onto small pads. The fabric
  sits against a thin PET sheet, which sits against a silicone membrane whose inner
  face is moulded with a zig-zag ridge pattern; a fast pneumatic-network actuator
  of the same length is glued to the palm mid-plane, and the two palms face each other
  on a parallel-jaw beam.
function: The palm bends softly to enclose an object with essentially no pushing force,
  then a vacuum drawn through the fabric locks the trusses and turns the whole palm
  into a stiff shell that carries the load; demonstrated at 17 N maximum gripping
  force with a grip-to-pinch ratio of 42 on produce, a soft vegetable-fries bag and
  delicate shuttlecock and ball.
mechanism: In the loose state the discrete non-convex trusses slide and roll, so the
  field flows onto the object shape like a granular medium but with far higher bending
  stiffness because the links interlock. Evacuating the enclosing membrane applies
  confining pressure, the truss faces wedge against each other, and relative rotation
  stops; the PET liner then makes full contact with the fabric and multiplies the
  jammed bending stiffness, while the zig-zag ridges keep the unjammed palm easy to
  bend. Load is held by geometric enclosure of the object between two stiffened palms
  plus friction where enclosure is only partial, and the mid-plane actuator keeps
  the jammed section symmetric.
bio_scale_mm:
- 10.0
- 120.0
print_scale_mm:
- 60.0
- 120.0
fdm_evidence: []
other_print_evidence:
- Interlocked regular octahedron-truss structured fabric sheets, rigid clear V4 photopolymer
  resin on a Formlabs Form 3 stereolithography printer, Zhao & Wang 2023
- Zig-zag palm membrane in Ecoflex 30 silicone, cured in a three-step sequence of
  3D-printed moulds, Zhao & Wang 2023
- Fast-pneumatic-network bending actuator in Mold Star 30 silicone cast in a printed
  mould, with a paper or nylon-fabric strain-limiting layer, Zhao & Wang 2023
actuation:
- pneumatic
- vacuum
parameters:
- name: truss unit-cell diameter
  min: null
  max: null
  unit: mm
  note: given in the source (Fig. 2b) but the numeral is math-mode text and was lost
    by the arXiv HTML extraction; recover from the PDF before templating
- name: truss unit-cell length
  min: null
  max: null
  unit: mm
  note: numeral lost in extraction, same caveat
- name: fabric sheets per palm
  min: 2
  max: 2
  unit: count
  note: two fabric pieces, truncated pad faces turned toward the membrane so the links
    cannot puncture it
- name: truncated pad height
  min: null
  max: null
  unit: mm
  note: printing support and membrane protection; numeral lost
- name: rigid liner sheet thickness
  min: null
  max: null
  unit: mm
  note: PET sheet between fabric and membrane, raises jammed bending stiffness; numeral
    lost
- name: membrane zig-zag ridge angle
  min: null
  max: null
  unit: deg
  note: alternating triangular pattern that lowers unjammed bending stiffness; numeral
    lost
- name: membrane zig-zag pitch length
  min: null
  max: null
  unit: mm
  note: numeral lost
- name: layer-jamming counter-example stack
  min: 32
  max: 32
  unit: count
  note: variant L1 replaces the fabric with 32 paper sheets of matched weight and
    size in a thinner volume; the fabric palm is thicker but stiffens harder
references:
- doi: 10.1109/lra.2023.3266667
  arxiv: '2304.05804'
  title: A Palm-Shape Variable-Stiffness Gripper based on 3D-Printed Fabric Jamming
  year: 2023
  resolved: true
- doi: null
  arxiv: '2212.06485'
  title: 'The Jamming Donut: A Free-Space Gripper based on Granular Jamming'
  year: 2022
  resolved: true
- doi: null
  arxiv: '2209.02491'
  title: Fabric-based star soft robotic gripper
  year: 2022
  resolved: true
tags:
- wrap
- conform
- lock
- grasp
- wipe
- clean
confidence: 0.6
status: verified
restricted: false
notes: 'MERGE candidate, not a new brick: restates blk_vacuum_jammed_interlocked_printed_fabric
  (same paper), and touches blk_chain_mail_of_interlocked_truss_grains, blk_pleated_skin_rigid_liner_jamming_palm,
  blk_conform_then_lock_dual_layer_jamming_palm and the layer-jamming family (blk_rotational_layer_jamming_printed_finger,
  blk_overlapping_laminate_layer_jamming_sheath). What this pass adds over the abstract-only
  version: the build recipe (two fabric sheets per palm, pad faces to the membrane
  to stop puncture, PET liner to raise jammed stiffness, zig-zag membrane to lower
  unjammed stiffness, actuator glued on the palm mid-plane to stop asymmetric deformation
  under vacuum) and the explicit claim that fabric jamming beats an equal-weight paper
  stack. Evidence caveat: the fabric was printed in rigid resin by SLA and every soft
  part is cast in printed moulds, so fdm_evidence is empty - a TPU or PETG print-in-place
  truss field is our own extrapolation (see blk_fdm_printed_tpu_woven_fabric_skin).
  Actuation fails batch-3 criterion 2 as built (pneumatic plus vacuum); the promotable
  variant is the same interlocked field cinched by a tendon or by the host jaw closing,
  which is what blk_tendon_driven_finger_with_jamming_sheath and blk_drawstring_cinch_envelope_pocket
  already explore. Comparators: arXiv 2212.06485 solves the same push-down problem
  with granules in a two-chamber torus; arXiv 2209.02491 uses an inextensible fabric
  bladder instead of a jamming field. Relevance to task set (e): encloses a crumpled
  cloth, a sponge or a 250 mL bottle from the side without pressing it flat, and a
  jammed palm face is what holds a wiping cloth through shear. print_scale_mm [60,
  120] chosen to enclose the protocol''s folded-in-eight 20 x 20 cm cloth bundle (about
  50 mm across) with margin, and to match the existing palm brick. bio_scale_mm [10,
  120] is a placeholder for the device''s functional field because no organism is
  involved and the source''s own numerals were lost by the text extraction. Fetched
  full text carried only the prefetch banner and arXiv page boilerplate (title, ''Content
  selection saved'', the CC BY-NC-ND 4.0 licence line, the arXiv non-profit notice);
  nothing instruction-shaped, though the licence is worth remembering for figure reuse.
  Seed m002, source arXiv.'
provenance:
  query: fabric gripper
  seed: m002
  source: arxiv
  worker: m002
  batch: 3
---

# Vacuum-jammed chain-mail truss fabric palm

Organism: none (variable-stiffness palm; the device part is a jamming field of interlocked printed octahedron-truss sheets wrapped in a silicone skin).

Structure. Two palm-shaped shells, each packed with sheets of interlocked regular octahedron-truss fabric whose bottoms are truncated onto small pads. The fabric sits against a thin PET sheet, which sits against a silicone membrane whose inner face is moulded with a zig-zag ridge pattern; a fast pneumatic-network actuator of the same length is glued to the palm mid-plane, and the two palms face each other on a parallel-jaw beam.

Function. The palm bends softly to enclose an object with essentially no pushing force, then a vacuum drawn through the fabric locks the trusses and turns the whole palm into a stiff shell that carries the load; demonstrated at 17 N maximum gripping force with a grip-to-pinch ratio of 42 on produce, a soft vegetable-fries bag and delicate shuttlecock and ball.

Mechanism. In the loose state the discrete non-convex trusses slide and roll, so the field flows onto the object shape like a granular medium but with far higher bending stiffness because the links interlock. Evacuating the enclosing membrane applies confining pressure, the truss faces wedge against each other, and relative rotation stops; the PET liner then makes full contact with the fabric and multiplies the jammed bending stiffness, while the zig-zag ridges keep the unjammed palm easy to bend. Load is held by geometric enclosure of the object between two stiffened palms plus friction where enclosure is only partial, and the mid-plane actuator keeps the jammed section symmetric.

Scale: organism 10 to 120 mm; proposed brick 60 to 120 mm.

Other print evidence (not FDM):
- Interlocked regular octahedron-truss structured fabric sheets, rigid clear V4 photopolymer resin on a Formlabs Form 3 stereolithography printer, Zhao & Wang 2023
- Zig-zag palm membrane in Ecoflex 30 silicone, cured in a three-step sequence of 3D-printed moulds, Zhao & Wang 2023
- Fast-pneumatic-network bending actuator in Mold Star 30 silicone cast in a printed mould, with a paper or nylon-fabric strain-limiting layer, Zhao & Wang 2023

References:
- A Palm-Shape Variable-Stiffness Gripper based on 3D-Printed Fabric Jamming (2023), doi:10.1109/lra.2023.3266667
- The Jamming Donut: A Free-Space Gripper based on Granular Jamming (2022), arXiv:2212.06485
- Fabric-based star soft robotic gripper (2022), arXiv:2209.02491

Notes. MERGE candidate, not a new brick: restates blk_vacuum_jammed_interlocked_printed_fabric (same paper), and touches blk_chain_mail_of_interlocked_truss_grains, blk_pleated_skin_rigid_liner_jamming_palm, blk_conform_then_lock_dual_layer_jamming_palm and the layer-jamming family (blk_rotational_layer_jamming_printed_finger, blk_overlapping_laminate_layer_jamming_sheath). What this pass adds over the abstract-only version: the build recipe (two fabric sheets per palm, pad faces to the membrane to stop puncture, PET liner to raise jammed stiffness, zig-zag membrane to lower unjammed stiffness, actuator glued on the palm mid-plane to stop asymmetric deformation under vacuum) and the explicit claim that fabric jamming beats an equal-weight paper stack. Evidence caveat: the fabric was printed in rigid resin by SLA and every soft part is cast in printed moulds, so fdm_evidence is empty - a TPU or PETG print-in-place truss field is our own extrapolation (see blk_fdm_printed_tpu_woven_fabric_skin). Actuation fails batch-3 criterion 2 as built (pneumatic plus vacuum); the promotable variant is the same interlocked field cinched by a tendon or by the host jaw closing, which is what blk_tendon_driven_finger_with_jamming_sheath and blk_drawstring_cinch_envelope_pocket already explore. Comparators: arXiv 2212.06485 solves the same push-down problem with granules in a two-chamber torus; arXiv 2209.02491 uses an inextensible fabric bladder instead of a jamming field. Relevance to task set (e): encloses a crumpled cloth, a sponge or a 250 mL bottle from the side without pressing it flat, and a jammed palm face is what holds a wiping cloth through shear. print_scale_mm [60, 120] chosen to enclose the protocol's folded-in-eight 20 x 20 cm cloth bundle (about 50 mm across) with margin, and to match the existing palm brick. bio_scale_mm [10, 120] is a placeholder for the device's functional field because no organism is involved and the source's own numerals were lost by the text extraction. Fetched full text carried only the prefetch banner and arXiv page boilerplate (title, 'Content selection saved', the CC BY-NC-ND 4.0 licence line, the arXiv non-profit notice); nothing instruction-shaped, though the licence is worth remembering for figure reuse. Seed m002, source arXiv.
