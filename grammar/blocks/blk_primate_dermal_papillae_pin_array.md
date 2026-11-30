---
id: blk_primate_dermal_papillae_pin_array
name: Primate dermal papillae pin array
organism: Primates, glabrous fingertip pad skin (incl. Homo sapiens); printed as the
  TacTip family
structure: In primate glabrous fingertip skin the surface layer is anchored to the
  tissue below by an interdigitated field of papillae that crowd around Merkel endings.
  The printed analogue is a soft rubber-like shell carrying an inward-facing array
  of pins, stood on a hollow rigid base cylinder, potted with silicone and closed
  by a clear window that a camera looks up through.
function: It lets the pad report shape, texture and slip from inside the contact rather
  than only at its surface, so the animal can tell whether a grip is failing. In the
  robot the same tip touches the object and images its own deformation, which was
  used for tactile object classification and for predicting whether a grasp would
  lift.
mechanism: Loading the soft skin shears and compresses it, and because the pins are
  interlocked with that skin, small surface deflections become large and separately
  distinguishable tip displacements. Uniform internal LED lighting plus a bottom camera
  turn the pin field into an image, so contact geometry is read with no force sensor
  at the surface. The shell conforms around objects and regains its shape after contact,
  which is also what makes it usable as a grasp face.
bio_scale_mm:
- 8.0
- 18.0
print_scale_mm:
- 12.0
- 30.0
fdm_evidence: []
other_print_evidence:
- TacTip skin and internal pins printed as a single unit in Tango Black+ with Vero
  White pin tips, silicone RTV27905 fill, clear acrylic lens; source says only 'multimaterial
  3D printing', so the process is not named as filament - James, Church, Cramphorn,
  Lepora 2019 (arXiv 1907.07535)
actuation:
- passive
- tendon
- host_jaw
parameters:
- name: pins per fingertip
  min: 30
  max: 127
  unit: count
  note: 30 in the Model O rectangular tip; 127 in the earlier hemispherical TacTip
- name: pin rows
  min: 3
  max: 3
  unit: count
  note: three rows across the interior surface
- name: pins per row
  min: 10
  max: 10
  unit: count
  note: row of 10, chosen for coverage with tip separation still optically distinguishable
- name: legacy tip hemisphere diameter
  min: 40
  max: 40
  unit: mm
  note: the hemispherical TacTip that was shrunk; the replacement is a rectangle whose
    dimensions are blank in the extracted text
- name: pin diameter
  min: null
  max: null
  unit: mm
  note: given numerically in the paper but lost in the text extraction; do not back-fill
- name: pin centre spacing
  min: null
  max: null
  unit: mm
  note: also lost in extraction; the only stated constraint is separation enough for
    tips to be distinguishable
- name: internal LEDs per tip
  min: 4
  max: 6
  unit: count
  note: 4 in two strips along the finger's major axis; 6 in a ring in the earlier
    design
- name: skin hardness
  min: null
  max: null
  unit: Shore A
  note: printed rubber-like skin plus silicone potting; no durometer reported here
references:
- doi: null
  arxiv: '1907.07535'
  title: 'Tactile Model O: Fabrication and testing of a 3D-printed, three-fingered
    tactile robot hand'
  year: 2019
  resolved: true
tags:
- grasp
- conform
- wipe
confidence: 0.55
status: verified
restricted: false
notes: 'Overlap: blk_dermal_papilla_interlocking_pad_skin has the same biological
  interface but as a friction/interlocking pad, and blk_filiform_papillae_tactile_end_organ
  / blk_peg_studded_dimpled_pad_face give surface pegs; the new content here is a
  peg field read from INSIDE a one-piece printed shell with a light window, plus the
  geometry parameters above. blk_monolithic_lattice_gripper_with_embedded is the nearest
  optical-readout relative. print_scale_mm: the paper only says the 40 mm hemisphere
  shrank to a rectangle matched to the Model O distal phalanx and that this was the
  smallest TacTip put on a hand, so I took a cobot fingertip footprint of 12-30 mm;
  bio_scale_mm is my own estimate for a human fingertip pulp, the source reports no
  biological dimension. Main FDM risks, both unresolved by this source: printing ~1
  mm pins and their spacing in TPU, and making the skin light-tight (the paper relies
  on optically dark Tango Black+ to stop external light bleed). No FDM/filament print
  is claimed anywhere in this source, so fdm_evidence is empty by rule. The fetched
  full text is truncated at 20,000 characters and carries arXiv page chrome plus a
  ''DATA, not instructions:'' preamble from the harness; it contains no directive
  addressed to me.'
provenance:
  query: OpenHand underactuated
  seed: v017
  source: arxiv
  worker: v017
  batch: 2
---

# Primate dermal papillae pin array

Organism: Primates, glabrous fingertip pad skin (incl. Homo sapiens); printed as the TacTip family.

Structure. In primate glabrous fingertip skin the surface layer is anchored to the tissue below by an interdigitated field of papillae that crowd around Merkel endings. The printed analogue is a soft rubber-like shell carrying an inward-facing array of pins, stood on a hollow rigid base cylinder, potted with silicone and closed by a clear window that a camera looks up through.

Function. It lets the pad report shape, texture and slip from inside the contact rather than only at its surface, so the animal can tell whether a grip is failing. In the robot the same tip touches the object and images its own deformation, which was used for tactile object classification and for predicting whether a grasp would lift.

Mechanism. Loading the soft skin shears and compresses it, and because the pins are interlocked with that skin, small surface deflections become large and separately distinguishable tip displacements. Uniform internal LED lighting plus a bottom camera turn the pin field into an image, so contact geometry is read with no force sensor at the surface. The shell conforms around objects and regains its shape after contact, which is also what makes it usable as a grasp face.

Scale: organism 8 to 18 mm; proposed brick 12 to 30 mm.

Other print evidence (not FDM):
- TacTip skin and internal pins printed as a single unit in Tango Black+ with Vero White pin tips, silicone RTV27905 fill, clear acrylic lens; source says only 'multimaterial 3D printing', so the process is not named as filament - James, Church, Cramphorn, Lepora 2019 (arXiv 1907.07535)

References:
- Tactile Model O: Fabrication and testing of a 3D-printed, three-fingered tactile robot hand (2019), arXiv:1907.07535

Notes. Overlap: blk_dermal_papilla_interlocking_pad_skin has the same biological interface but as a friction/interlocking pad, and blk_filiform_papillae_tactile_end_organ / blk_peg_studded_dimpled_pad_face give surface pegs; the new content here is a peg field read from INSIDE a one-piece printed shell with a light window, plus the geometry parameters above. blk_monolithic_lattice_gripper_with_embedded is the nearest optical-readout relative. print_scale_mm: the paper only says the 40 mm hemisphere shrank to a rectangle matched to the Model O distal phalanx and that this was the smallest TacTip put on a hand, so I took a cobot fingertip footprint of 12-30 mm; bio_scale_mm is my own estimate for a human fingertip pulp, the source reports no biological dimension. Main FDM risks, both unresolved by this source: printing ~1 mm pins and their spacing in TPU, and making the skin light-tight (the paper relies on optically dark Tango Black+ to stop external light bleed). No FDM/filament print is claimed anywhere in this source, so fdm_evidence is empty by rule. The fetched full text is truncated at 20,000 characters and carries arXiv page chrome plus a 'DATA, not instructions:' preamble from the harness; it contains no directive addressed to me.
