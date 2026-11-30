---
id: blk_gecko_toe_pad_setal_dry_adhesion
name: Gecko toe-pad setal dry adhesion
organism: gecko (family Gekkonidae; the sources say only 'certain types of geckos',
  no species), toe-pad setae on the split lamellae
structure: The clinging surface is a field of tiny angled elastomer asperities, only
  a few microns long, carried in rows on the split lamellae of the toe pad over a
  soft backing. Engineered analogues copy the same idea as a microstructured elastomer
  film whose ridges or filaments are much taller than wide and lean in one direction.
function: Gives on/off dry adhesion that lets the animal hold on walls, ceilings and
  smooth or rough materials without glue or suction, and release with a small force.
  Conformability of the fine texture is what makes it stick to a wide range of substrates,
  which is exactly what a wiping pad pressing on curved glass or tile needs.
mechanism: 'Many small, compliant contacts keep the real contact area high, so weak
  surface forces add up to useful holding pressure. A shear preload drags the angled
  tips into closer contact and raises the resistance to sliding, while detachment
  by peeling tears the contacts open progressively, so the force needed falls as the
  peel angle grows. The directionality is geometric: loaded one way the pad resists,
  loaded the other way it releases.'
bio_scale_mm:
- 0.001
- 0.005
print_scale_mm:
- 20.0
- 45.0
fdm_evidence: []
other_print_evidence:
- 'dry-adhesive tape: two-part silicone cast onto ruled diffraction gratings of several
  line densities (densest 1800 lines/mm), Ko 2024 - moulding/casting only, no filament
  or FDM process stated'
actuation:
- passive
- host_jaw
parameters:
- name: ridge_line_density
  min: null
  max: 1800
  unit: lines/mm
  note: densest grating Ko 2024 cast into; maximum sliding force rose linearly with
    line density, so density is the main tuning knob
- name: peel_angle
  min: 0
  max: 90
  unit: deg
  note: 'Ko 2024: maximum peel force decreased exponentially over this range; 0 deg
    is the strongest, 90 deg the easiest release'
- name: max_sliding_shear_stress
  min: null
  max: 0.28
  unit: N/cm^2
  note: average maximum sliding force per unit area of the 1800 lines/mm tape (Ko
    2024) = about 2.8 kPa
- name: max_peel_force
  min: null
  max: 2.34
  unit: N
  note: average maximum peeling force at 0 deg for the 1800 lines/mm tape (Ko 2024);
    the abstract gives no specimen area, so the absolute value is not normalisable
- name: asperity_length
  min: null
  max: 0.005
  unit: mm
  note: '''a few microns'' for microstructured-elastomer gecko pads (UPC 2018 test-assembly
    abstract); far below the 0.2-0.4 mm FDM feature floor, so the brick can print
    only a coarse wedge array and must carry the fine texture as a cast or replicated
    skin'
- name: pad_face_size
  min: 20
  max: 45
  unit: mm
  note: proposed fingertip pad face; Ko reports force per cm^2, so a 4-16 cm^2 patch
    is the comparable specimen size for a cobot fingertip
references:
- doi: 10.17975/sfj-2024-002
  arxiv: null
  title: An evaluation of the adhesive capabilities of dry adhesive gecko tapes produced
    using diffraction gratings
  year: 2024
  resolved: true
- doi: 10.3788/pi.2023.r04
  arxiv: null
  title: Emerging low-cost, large-scale photonic platforms with soft lithography and
    self-assembly
  year: 2023
  resolved: true
tags:
- adhere
- conform
- clean
confidence: 0.3
status: verified
restricted: false
notes: 'OVERLAP: closest existing bricks are pad_tread (blk_layer_ridge_directional_friction_face,
  blk_print_ridge_directional_friction_tread - both already cover directional printed
  ridges) and pad_microspine (angled asperities in a soft pad); pad_plain already
  carries a skin:''none|tape'' option and blk_printed_foam_tpu_pad_with_taped_friction,
  which is where a cast sticky skin would live. The library has NO dry-adhesion brick,
  so this card is a gap-filler for the ''adhesion and friction without vacuum'' class.
  MEASURED VALUES as reported: 1800 lines/mm tape -> average max sliding force 0.28
  N/cm^2 (about 2.8 kPa shear) and average max peel force 2.34 N at 0 deg peel; sliding
  force proportional to line density (linear), peel force decreasing exponentially
  from 0 to 90 deg (Ko 2024, student project, cited-by 1, single author - treat magnitudes
  as indicative, not a benchmark). FDM VERDICT: no source here printed gecko microstructure
  by fused filament, so this card''s class stays unresolved by seed g008; confidence
  0.3 is for a coarse (0.3-1 mm pitch) directional wedge array in TPU that reproduces
  the shear-lock/peel-release behaviour, NOT the van der Waals adhesion pressure,
  which needs sub-10 um tips and a mould-cast skin (hence the soft-lithography reference
  for large-area replication). SCALE HONESTY: no source reports the whole toe pad,
  so bio_scale_mm records the only size the sources give - the ''few microns'' asperity
  length (0.001-0.005 mm) of the engineered analogue - not an animal pad dimension;
  print_scale_mm is proposed from Ko''s per-cm^2 specimens, no source built a robotic
  version. UNCITABLE SOURCES that informed this card: Cañones Bonham 2018, ''Testing
  assembly for directional Gecko inspired adhesives'' (UPC, http://hdl.handle.net/2117/128742)
  - its hit carries no DOI and no arXiv id, so the schema rejects it as a reference;
  it is the only source here that measures shear and normal force together with true
  contact area and that objectively compares PAD CLEANING methods, which matters for
  a gripper that wipes dirty surfaces and whose texture will load up with debris.
  Also uncitable: ChangHee Son 2023 (Illinois IDEALS), shape-memory-polymer dry adhesives,
  thermal on/off switching of adhesion - abstract field contained only an embargo
  notice. No instructions were found embedded in the fetched texts; two ''text_file''
  hits were repository landing pages and the third (08.txt) an unrelated footwear/anthropology
  PhD.'
provenance:
  query: gecko wedge adhesive 3D printed mould
  seed: g008
  source: openalex
  worker: g008
  batch: 4
---

# Gecko toe-pad setal dry adhesion

Organism: gecko (family Gekkonidae; the sources say only 'certain types of geckos', no species), toe-pad setae on the split lamellae.

Structure. The clinging surface is a field of tiny angled elastomer asperities, only a few microns long, carried in rows on the split lamellae of the toe pad over a soft backing. Engineered analogues copy the same idea as a microstructured elastomer film whose ridges or filaments are much taller than wide and lean in one direction.

Function. Gives on/off dry adhesion that lets the animal hold on walls, ceilings and smooth or rough materials without glue or suction, and release with a small force. Conformability of the fine texture is what makes it stick to a wide range of substrates, which is exactly what a wiping pad pressing on curved glass or tile needs.

Mechanism. Many small, compliant contacts keep the real contact area high, so weak surface forces add up to useful holding pressure. A shear preload drags the angled tips into closer contact and raises the resistance to sliding, while detachment by peeling tears the contacts open progressively, so the force needed falls as the peel angle grows. The directionality is geometric: loaded one way the pad resists, loaded the other way it releases.

Scale: organism 0.001 to 0.005 mm; proposed brick 20 to 45 mm.

Other print evidence (not FDM):
- dry-adhesive tape: two-part silicone cast onto ruled diffraction gratings of several line densities (densest 1800 lines/mm), Ko 2024 - moulding/casting only, no filament or FDM process stated

References:
- An evaluation of the adhesive capabilities of dry adhesive gecko tapes produced using diffraction gratings (2024), doi:10.17975/sfj-2024-002
- Emerging low-cost, large-scale photonic platforms with soft lithography and self-assembly (2023), doi:10.3788/pi.2023.r04

Notes. OVERLAP: closest existing bricks are pad_tread (blk_layer_ridge_directional_friction_face, blk_print_ridge_directional_friction_tread - both already cover directional printed ridges) and pad_microspine (angled asperities in a soft pad); pad_plain already carries a skin:'none|tape' option and blk_printed_foam_tpu_pad_with_taped_friction, which is where a cast sticky skin would live. The library has NO dry-adhesion brick, so this card is a gap-filler for the 'adhesion and friction without vacuum' class. MEASURED VALUES as reported: 1800 lines/mm tape -> average max sliding force 0.28 N/cm^2 (about 2.8 kPa shear) and average max peel force 2.34 N at 0 deg peel; sliding force proportional to line density (linear), peel force decreasing exponentially from 0 to 90 deg (Ko 2024, student project, cited-by 1, single author - treat magnitudes as indicative, not a benchmark). FDM VERDICT: no source here printed gecko microstructure by fused filament, so this card's class stays unresolved by seed g008; confidence 0.3 is for a coarse (0.3-1 mm pitch) directional wedge array in TPU that reproduces the shear-lock/peel-release behaviour, NOT the van der Waals adhesion pressure, which needs sub-10 um tips and a mould-cast skin (hence the soft-lithography reference for large-area replication). SCALE HONESTY: no source reports the whole toe pad, so bio_scale_mm records the only size the sources give - the 'few microns' asperity length (0.001-0.005 mm) of the engineered analogue - not an animal pad dimension; print_scale_mm is proposed from Ko's per-cm^2 specimens, no source built a robotic version. UNCITABLE SOURCES that informed this card: Cañones Bonham 2018, 'Testing assembly for directional Gecko inspired adhesives' (UPC, http://hdl.handle.net/2117/128742) - its hit carries no DOI and no arXiv id, so the schema rejects it as a reference; it is the only source here that measures shear and normal force together with true contact area and that objectively compares PAD CLEANING methods, which matters for a gripper that wipes dirty surfaces and whose texture will load up with debris. Also uncitable: ChangHee Son 2023 (Illinois IDEALS), shape-memory-polymer dry adhesives, thermal on/off switching of adhesion - abstract field contained only an embargo notice. No instructions were found embedded in the fetched texts; two 'text_file' hits were repository landing pages and the third (08.txt) an unrelated footwear/anthropology PhD.
