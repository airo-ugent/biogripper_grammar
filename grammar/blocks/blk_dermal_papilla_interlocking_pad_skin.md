---
id: blk_dermal_papilla_interlocking_pad_skin
name: Dermal papilla interlocking pad skin
organism: Epixerus ebii paw pads; primate finger pad skin has the same papilla-to-ridge
  interface
structure: 'The underside of the pad''s hard worn layer is deeply serrated: very long
  dermal papillae of acute angle, numerous and close together, interdigitate up into
  the non-cornified epidermis and give rise to the epidermal ridges above. In the
  palm squirrel this interdigitation is strong in pad skin and nearly absent in trunk
  skin, where papillae are blunt, sparse and shallow, and in human finger skin double
  rows of papillae sit under each furrow between ridges.'
function: Anchors a thin wear layer to a soft core so the gripping face survives repeated
  shear and abrasion without peeling away, and holds pad shape under load. It is also
  the forming interface that puts the ridge relief on the surface of primate friction
  skin.
mechanism: Interlocking pegs turn interfacial shear into compression and bending of
  the pegs, so debonding must tear a field of pegs rather than unzip a flat plane,
  and the bonded area is several times the projected area. That lets the hard layer
  stay thin (75.54 um in the squirrel pad against 19.03 um on the flank) while its
  edge loading is carried by the dermis underneath.
bio_scale_mm:
- 9.8
- 16.4
print_scale_mm:
- 15.0
- 40.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: peg_height_mm
  min: 0.4
  max: 2.5
  unit: mm
  note: dermal papilla depth; bio is micrometres and the source only says long versus
    blunt, so this is an FDM-feasible scale-up
- name: peg_pitch_mm
  min: 0.5
  max: 3.0
  unit: mm
  note: spacing of adjacent pegs; papillae in pad skin are reported as very close
    to each other
- name: peg_taper_angle_deg
  min: 20
  max: 80
  unit: deg
  note: acute-angle papillae in pads versus blunt papillae in trunk skin; a dovetail
    (under 45 deg) resists peel best
- name: wear_layer_thickness_mm
  min: 0.4
  max: 3.0
  unit: mm
  note: bio cornified layer 0.076 mm in pad skin and 0.019 mm in trunk skin; scaled
    up to printable skin
- name: compliant_core_thickness_mm
  min: 2
  max: 10
  unit: mm
  note: dermis analog under the interface; proposed
- name: interface_area_multiplier
  min: 1.2
  max: 4.0
  unit: ratio
  note: bonded area over projected area from the serration; derived from peg geometry,
    not measured in any source
- name: serration_direction_deg
  min: 0
  max: 90
  unit: deg
  note: peg rows run under the surface furrows; orient them transverse to the wipe
    stroke so shear loads the pegs in compression
references:
- doi: 10.33899/ijvs.2019.126047.1216
  arxiv: null
  title: Functional morphology of the trunk and paw pad skin of the African palm squirrel
    (Epixerus ebii)
  year: 2020
  resolved: true
- doi: 10.18778/1898-6773.85.1.02
  arxiv: null
  title: Usefulness of the analysis of the average ridge width of fingerprints in
    archaeological research
  year: 2022
  resolved: true
tags:
- conform
- lock
- adhere
confidence: 0.7
status: verified
restricted: false
notes: 'Worth printing because a bonded or glued TPU skin on a finger is the usual
  failure point under wiping shear, and the biology avoids it with one continuous
  interlocked interface rather than an adhesive. Two-material case: a stiff skin over
  a softer core in one print, or a serrated interface between two durometers of the
  same filament. Doubt: the sources are histology, with no adhesion, peel or delamination
  measurement, and peg geometry is qualitative, so peg_height, peg_pitch and the area
  multiplier are scaled guesses and not source numbers. Overlap: mechanically it is
  a passive lock in the same family as intervertebral (brittle-star boss and recess),
  but at the scale of a pad skin layer, so promote it as a feature of the pad tips,
  not as a new lock brick. bio_scale_mm is source-reported whole-paw size; per-pad
  dimensions are not given.'
provenance:
  query: primate palm friction ridged skin
  seed: s057
  source: openalex
  worker: s057
  batch: 1
---

# Dermal papilla interlocking pad skin

Organism: Epixerus ebii paw pads; primate finger pad skin has the same papilla-to-ridge interface.

Structure. The underside of the pad's hard worn layer is deeply serrated: very long dermal papillae of acute angle, numerous and close together, interdigitate up into the non-cornified epidermis and give rise to the epidermal ridges above. In the palm squirrel this interdigitation is strong in pad skin and nearly absent in trunk skin, where papillae are blunt, sparse and shallow, and in human finger skin double rows of papillae sit under each furrow between ridges.

Function. Anchors a thin wear layer to a soft core so the gripping face survives repeated shear and abrasion without peeling away, and holds pad shape under load. It is also the forming interface that puts the ridge relief on the surface of primate friction skin.

Mechanism. Interlocking pegs turn interfacial shear into compression and bending of the pegs, so debonding must tear a field of pegs rather than unzip a flat plane, and the bonded area is several times the projected area. That lets the hard layer stay thin (75.54 um in the squirrel pad against 19.03 um on the flank) while its edge loading is carried by the dermis underneath.

Scale: organism 9.8 to 16.4 mm; proposed brick 15 to 40 mm.

References:
- Functional morphology of the trunk and paw pad skin of the African palm squirrel (Epixerus ebii) (2020), doi:10.33899/ijvs.2019.126047.1216
- Usefulness of the analysis of the average ridge width of fingerprints in archaeological research (2022), doi:10.18778/1898-6773.85.1.02

Notes. Worth printing because a bonded or glued TPU skin on a finger is the usual failure point under wiping shear, and the biology avoids it with one continuous interlocked interface rather than an adhesive. Two-material case: a stiff skin over a softer core in one print, or a serrated interface between two durometers of the same filament. Doubt: the sources are histology, with no adhesion, peel or delamination measurement, and peg geometry is qualitative, so peg_height, peg_pitch and the area multiplier are scaled guesses and not source numbers. Overlap: mechanically it is a passive lock in the same family as intervertebral (brittle-star boss and recess), but at the scale of a pad skin layer, so promote it as a feature of the pad tips, not as a new lock brick. bio_scale_mm is source-reported whole-paw size; per-pad dimensions are not given.
