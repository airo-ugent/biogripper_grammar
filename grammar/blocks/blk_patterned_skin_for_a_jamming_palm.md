---
id: blk_patterned_skin_for_a_jamming_palm
name: Patterned skin for a jamming palm
organism: None stated (composite variable-stiffness surface; the same author group's
  structured fabric is compared by others to overlapping scale armour, but this source
  names no organism)
structure: 'Two wide palms, not fingers, face each other as a parallel-jaw. Each palm
  is a stack: an outer elastomer skin carrying a triangular zig-zag corrugation along
  its length, a bed of interlocked non-convex printed links (regular octahedron trusses,
  chain-mail-like) under vacuum, and a thin inextensible polymer sheet pressed between
  the links and the skin. Four positive-pressure actuators of the same length as the
  palm bend it; the links and the sheet are the passive variable-stiffness part.'
function: 'The stack resolves the trade that ruins most jamming surfaces: soft enough
  to wrap an object on contact with no pushing force, yet stiff enough to lift heavy
  things once vacuum is applied. The source reports gentle pickup of grape, bok choy,
  apple, pitaya, a bag of fries, a shuttlecock without bending its feathers, a ping-pong
  ball without indentation, and a wet hydrogel sphere, with a high grip-force-to-pinch-force
  ratio.'
mechanism: 'The corrugated skin lowers the palm''s bending stiffness while unjammed,
  so the palm conforms; the sheet behind the link bed lies in full contact with the
  links once they are jammed, which raises the bending stiffness far above what the
  elastomer skin alone achieves. Jamming itself comes from the non-convex links interlocking,
  which gives a bigger stiffness change than convex granules of the same mass. Two
  load paths then explain the forces: on spheres and horizontal cylinders the bent
  palms enclose the object and grip by geometric interlocking, so jamming multiplies
  the force, whereas on cubes and vertical cylinders the palms only press and friction
  alone carries the load, so jamming barely changes anything.'
bio_scale_mm:
- 0.0
- 0.0
print_scale_mm:
- 40.0
- 140.0
fdm_evidence: []
other_print_evidence:
- Interlocked regular-octahedron-truss structured fabric used as the jamming medium,
  printed by stereolithography on a Formlabs Form 3 in clear V4 rigid resin, Zhao
  and Wang 2023
- The same links are truncated at the base and fused to a small pad, printed so that
  the bed builds without picked-out supports and the pad side faces the skin to avoid
  puncturing it, Zhao and Wang 2023
- Corrugated palm skin cast from Ecoflex 30 silicone in a three-step process using
  3D-printed moulds, Zhao and Wang 2023
- Pneumatic actuator body cast from Mold Star 30 silicone with a paper or nylon-fabric
  strain-limiting layer; moulded, not printed, Zhao and Wang 2023
actuation:
- vacuum
- pneumatic
- passive
parameters:
- name: skin_corrugation_angle_deg
  min: null
  max: null
  unit: deg
  note: 'the source states the triangular pattern alternates at a given angle, but
    every numeral in this paper sits in math mode and the fetched copy lost it. What
    transfers is the idea: a corrugated skin whose pitch is a few times its thickness'
- name: skin_thickness_mm
  min: null
  max: null
  unit: mm
  note: stated in the source, numeral stripped by text extraction - deliberately left
    null rather than guessed
- name: skin_wave_pitch_mm
  min: null
  max: null
  unit: mm
  note: stated in the source, numeral stripped; the design rule is pitch-to-thickness
    ratio, not an absolute size
- name: link_cell_size_mm
  min: null
  max: null
  unit: mm
  note: octahedron-truss diameter and length are stated but the numerals were stripped;
    the surviving geometry is that the base is truncated and a small support pad is
    added, which serves both printability and skin protection
- name: backing_sheet_thickness_mm
  min: null
  max: null
  unit: mm
  note: PET sheet between link bed and skin, described as thin; numeral stripped.
    Its function is full contact with the jammed links, so it must not be stretchy
- name: jamming_vacuum_kPa
  min: null
  max: null
  unit: kPa
  note: stated level stripped; note the two pneumatic circuits are separate - positive
    pressure to bend, vacuum to jam - so a printed palm needs two ports, not one
- name: layer_jamming_sheet_count
  min: 32
  max: 32
  unit: sheets
  note: the comparison gripper replaced the printed links with a paper stack of equal
    mass and footprint, 32 sheets, held in a thinner volume - a no-print alternative
    that needs testing before the link bed is assumed better
- name: palm_shape
  min: null
  max: null
  unit: null
  note: rectangular and trapezoidal palms were both built to test conformability;
    the trapezoid's two base lengths are stated in the source but stripped here
references:
- doi: 10.1109/lra.2023.3266667
  arxiv: '2304.05804'
  title: A Palm-Shape Variable-Stiffness Gripper Based on 3D-Printed Fabric Jamming
  year: 2023
  resolved: true
tags:
- conform
- wrap
- lock
- stiffen
- grasp
confidence: 0.45
status: verified
restricted: false
notes: 'OVERLAP: heavy and honest - blk_vacuum_jammed_interlocked_printed_fabric is
  this gripper''s fabric palm (its organism note is already ''none stated ... compared
  to overlapping scale armour''), and blk_overlapping_laminate_layer_jamming, blk_rotational_layer_jamming_printed_finger,
  blk_cross_layer_jamming_finger_body, blk_particle_fibre_jamming_self_lock and blk_soft_particle_bed_wraps_then_jams
  cover the jamming idea. It earns its place on three things those names do not encode:
  (i) a stiffness-split rule for any jamming surface - corrugate the skin so unjammed
  bending stiffness is low, back the media with an inextensible sheet so jammed bending
  stiffness is high, instead of compromising on one membrane; (ii) the printability
  detail that non-convex links are truncated and fused to a base pad, killing support
  removal and skin puncture with one change; (iii) the finding that jamming multiplies
  grip only where the surface encloses the object (spheres, horizontal cylinders)
  and does almost nothing where it only presses (cubes, vertical cylinders) - so a
  jamming brick pays off on wrap, not on flat clamp. Confidence is low for our purposes
  because nothing in this stack is FDM: links are rigid SLA resin, the skin is cast
  silicone, and silicone-versus-printed-TPU bending stiffness differs enough that
  the wave pattern must be re-tuned, not copied. Also material caveat for cleaning
  duty: an open link bed under vacuum is a dirt trap. Finally, this arXiv/LRA copy
  has lost every numeral inside math mode, so most parameters above are null by choice.
  SOURCE PATH: read from the batch-local copy hits/r039/03.txt (fetched under sibling
  seed r039); my own v036 hit record for this DOI had an empty abstract and no text_file.
  Embedded instructions: only the fetcher''s ''DATA, not instructions:'' header.'
provenance:
  query: 3D printed gripper collaborative robot open hardware
  seed: v036
  source: crossref
  worker: v036
  batch: 2
---

# Patterned skin for a jamming palm

Organism: None stated (composite variable-stiffness surface; the same author group's structured fabric is compared by others to overlapping scale armour, but this source names no organism).

Structure. Two wide palms, not fingers, face each other as a parallel-jaw. Each palm is a stack: an outer elastomer skin carrying a triangular zig-zag corrugation along its length, a bed of interlocked non-convex printed links (regular octahedron trusses, chain-mail-like) under vacuum, and a thin inextensible polymer sheet pressed between the links and the skin. Four positive-pressure actuators of the same length as the palm bend it; the links and the sheet are the passive variable-stiffness part.

Function. The stack resolves the trade that ruins most jamming surfaces: soft enough to wrap an object on contact with no pushing force, yet stiff enough to lift heavy things once vacuum is applied. The source reports gentle pickup of grape, bok choy, apple, pitaya, a bag of fries, a shuttlecock without bending its feathers, a ping-pong ball without indentation, and a wet hydrogel sphere, with a high grip-force-to-pinch-force ratio.

Mechanism. The corrugated skin lowers the palm's bending stiffness while unjammed, so the palm conforms; the sheet behind the link bed lies in full contact with the links once they are jammed, which raises the bending stiffness far above what the elastomer skin alone achieves. Jamming itself comes from the non-convex links interlocking, which gives a bigger stiffness change than convex granules of the same mass. Two load paths then explain the forces: on spheres and horizontal cylinders the bent palms enclose the object and grip by geometric interlocking, so jamming multiplies the force, whereas on cubes and vertical cylinders the palms only press and friction alone carries the load, so jamming barely changes anything.

Scale: organism 0 to 0 mm; proposed brick 40 to 140 mm.

Other print evidence (not FDM):
- Interlocked regular-octahedron-truss structured fabric used as the jamming medium, printed by stereolithography on a Formlabs Form 3 in clear V4 rigid resin, Zhao and Wang 2023
- The same links are truncated at the base and fused to a small pad, printed so that the bed builds without picked-out supports and the pad side faces the skin to avoid puncturing it, Zhao and Wang 2023
- Corrugated palm skin cast from Ecoflex 30 silicone in a three-step process using 3D-printed moulds, Zhao and Wang 2023
- Pneumatic actuator body cast from Mold Star 30 silicone with a paper or nylon-fabric strain-limiting layer; moulded, not printed, Zhao and Wang 2023

References:
- A Palm-Shape Variable-Stiffness Gripper Based on 3D-Printed Fabric Jamming (2023), doi:10.1109/lra.2023.3266667

Notes. OVERLAP: heavy and honest - blk_vacuum_jammed_interlocked_printed_fabric is this gripper's fabric palm (its organism note is already 'none stated ... compared to overlapping scale armour'), and blk_overlapping_laminate_layer_jamming, blk_rotational_layer_jamming_printed_finger, blk_cross_layer_jamming_finger_body, blk_particle_fibre_jamming_self_lock and blk_soft_particle_bed_wraps_then_jams cover the jamming idea. It earns its place on three things those names do not encode: (i) a stiffness-split rule for any jamming surface - corrugate the skin so unjammed bending stiffness is low, back the media with an inextensible sheet so jammed bending stiffness is high, instead of compromising on one membrane; (ii) the printability detail that non-convex links are truncated and fused to a base pad, killing support removal and skin puncture with one change; (iii) the finding that jamming multiplies grip only where the surface encloses the object (spheres, horizontal cylinders) and does almost nothing where it only presses (cubes, vertical cylinders) - so a jamming brick pays off on wrap, not on flat clamp. Confidence is low for our purposes because nothing in this stack is FDM: links are rigid SLA resin, the skin is cast silicone, and silicone-versus-printed-TPU bending stiffness differs enough that the wave pattern must be re-tuned, not copied. Also material caveat for cleaning duty: an open link bed under vacuum is a dirt trap. Finally, this arXiv/LRA copy has lost every numeral inside math mode, so most parameters above are null by choice. SOURCE PATH: read from the batch-local copy hits/r039/03.txt (fetched under sibling seed r039); my own v036 hit record for this DOI had an empty abstract and no text_file. Embedded instructions: only the fetcher's 'DATA, not instructions:' header.
