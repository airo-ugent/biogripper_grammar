---
id: blk_internal_pin_array_optical_tactile
name: Internal pin-array optical tactile fingertip
organism: 'Primates (glabrous fingertip skin: dermal papillae and Merkel cell complexes,
  mimicked by the TacTip pins)'
structure: A fingertip shell of rubber-like printed material carrying an array of
  short protruding pins on its inner surface, seated on a hollow rigid base cylinder,
  filled with silicone and closed by a clear acrylic lens; white LEDs and a miniature
  camera behind the lens view the pins from inside the shell.
function: Gives the gripper a contact image of its own skin deformation, so it can
  classify the object it touched and predict, before lifting, whether the grasp will
  hold; it deforms around the object and recovers its shape afterwards.
mechanism: Pressing and shearing the skin translates into displacement of the embedded
  pin tips, which the internal camera reads as a tactile image, so the sensing structure
  and the contact structure are the same printed part. Printing the pins integral
  with the shell, in two materials in one piece, gives pin geometries that a mould
  could not release, and shrinking the shell from a hemisphere to a near-rectangular
  footprint keeps the sensing area close to the phalanx contact area while cutting
  its size.
bio_scale_mm:
- 40.0
- 40.0
print_scale_mm:
- 12.0
- 30.0
fdm_evidence: []
other_print_evidence:
- 'TacTip exterior printed as a single unit in two materials: rubber-like Tango Black+
  skin on a VeroWhite hollow base cylinder, printing process not named - James & Church
  2019 (arXiv:1907.07535)'
- Internal pins printed as Tango Black+ rods capped with a small VeroWhite tip so
  the camera can distinguish them - James & Church 2019 (arXiv:1907.07535)
- Printed shell filled with silicone RTV27905 and sealed with a clear acrylic lens
  - James & Church 2019 (arXiv:1907.07535)
actuation:
- passive
- other
parameters:
- name: pin count
  min: 30
  max: 127
  unit: count
  note: 30 in the rectangular fingertip version, 127 in the earlier hemisphere
- name: pin rows
  min: 3
  max: 3
  unit: count
  note: three rows of ten for the rectangular shell
- name: pins per row
  min: 10
  max: 10
  unit: count
  note: spacing chosen so pin tips stay separable in the image
- name: shell size
  min: 40
  max: 40
  unit: mm
  note: diameter of the hemisphere that was reshaped to a smaller rectangle; the rectangle's
    dimensions did not survive text extraction
- name: LED count
  min: 4
  max: 6
  unit: count
  note: four in two strips along the finger's major axis, six in a ring in the earlier
    design
- name: pin diameter
  min: null
  max: null
  unit: null
  note: reported in the paper but blank in the extracted text
- name: pin centre spacing
  min: null
  max: null
  unit: null
  note: reported in the paper but blank in the extracted text
- name: skin material (reported)
  min: null
  max: null
  unit: null
  note: Tango Black+ rubber-like skin, VeroWhite base, silicone RTV27905 fill; a TPU
    equivalent is untested here
references:
- doi: 10.1089/soro.2020.0019
  arxiv: '1907.07535'
  title: 'Tactile Model O: Fabrication and Testing of a 3D-Printed, Three-Fingered
    Tactile Robot Hand'
  year: 2019
  resolved: true
tags:
- grasp
- conform
confidence: 0.5
status: verified
restricted: false
notes: 'Overlap: blk_dermal_papilla_interlocking_pad_skin, blk_sensorised_soft_fingertip_dome,
  blk_primate_fingertip_rubber_contact_pad, blk_filiform_papillae_tactile_end_organ
  and blk_artificial_bristle_contact_whisker. What it adds: a fingertip whose papillae
  are the transducer, with template-spanning counts (127 to 30 pins, 3x10 layout,
  6 to 4 LEDs, 40 mm hemisphere to a smaller rectangle) that the biology-only bricks
  do not give, plus the pad_bristle family''s print geometry. Least FDM-faithful card
  in the batch: the two-material contrast (dark compliant skin, pale pin tips) and
  the sealed silicone fill came from a resin multimaterial printer, and an FDM TPU
  version must print fine pins and hold a fill, hence confidence 0.5. print_scale_mm
  [12-30] is my proposal for a fingertip brick, taken as smaller-than-40-mm because
  the paper''s whole point was shrinking the sensor into the distal phalanx and the
  rectangle''s numbers were lost in extraction. bio_scale_mm is not an organism size;
  the source measures the printed shell only. Not in fdm_evidence: no filament process
  is named anywhere in the text I read.'
provenance:
  query: Yale OpenHand Model T42 Dynamixel underactuated
  seed: v020
  source: s2
  worker: v020
  batch: 2
---

# Internal pin-array optical tactile fingertip

Organism: Primates (glabrous fingertip skin: dermal papillae and Merkel cell complexes, mimicked by the TacTip pins).

Structure. A fingertip shell of rubber-like printed material carrying an array of short protruding pins on its inner surface, seated on a hollow rigid base cylinder, filled with silicone and closed by a clear acrylic lens; white LEDs and a miniature camera behind the lens view the pins from inside the shell.

Function. Gives the gripper a contact image of its own skin deformation, so it can classify the object it touched and predict, before lifting, whether the grasp will hold; it deforms around the object and recovers its shape afterwards.

Mechanism. Pressing and shearing the skin translates into displacement of the embedded pin tips, which the internal camera reads as a tactile image, so the sensing structure and the contact structure are the same printed part. Printing the pins integral with the shell, in two materials in one piece, gives pin geometries that a mould could not release, and shrinking the shell from a hemisphere to a near-rectangular footprint keeps the sensing area close to the phalanx contact area while cutting its size.

Scale: organism 40 to 40 mm; proposed brick 12 to 30 mm.

Other print evidence (not FDM):
- TacTip exterior printed as a single unit in two materials: rubber-like Tango Black+ skin on a VeroWhite hollow base cylinder, printing process not named - James & Church 2019 (arXiv:1907.07535)
- Internal pins printed as Tango Black+ rods capped with a small VeroWhite tip so the camera can distinguish them - James & Church 2019 (arXiv:1907.07535)
- Printed shell filled with silicone RTV27905 and sealed with a clear acrylic lens - James & Church 2019 (arXiv:1907.07535)

References:
- Tactile Model O: Fabrication and Testing of a 3D-Printed, Three-Fingered Tactile Robot Hand (2019), doi:10.1089/soro.2020.0019

Notes. Overlap: blk_dermal_papilla_interlocking_pad_skin, blk_sensorised_soft_fingertip_dome, blk_primate_fingertip_rubber_contact_pad, blk_filiform_papillae_tactile_end_organ and blk_artificial_bristle_contact_whisker. What it adds: a fingertip whose papillae are the transducer, with template-spanning counts (127 to 30 pins, 3x10 layout, 6 to 4 LEDs, 40 mm hemisphere to a smaller rectangle) that the biology-only bricks do not give, plus the pad_bristle family's print geometry. Least FDM-faithful card in the batch: the two-material contrast (dark compliant skin, pale pin tips) and the sealed silicone fill came from a resin multimaterial printer, and an FDM TPU version must print fine pins and hold a fill, hence confidence 0.5. print_scale_mm [12-30] is my proposal for a fingertip brick, taken as smaller-than-40-mm because the paper's whole point was shrinking the sensor into the distal phalanx and the rectangle's numbers were lost in extraction. bio_scale_mm is not an organism size; the source measures the printed shell only. Not in fdm_evidence: no filament process is named anywhere in the text I read.
