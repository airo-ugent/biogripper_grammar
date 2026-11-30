---
id: blk_limpet_buccal_mass_press_and_drag_stroke
name: Limpet buccal-mass press-and-drag stroke
organism: Patella vulgata (common limpet)
structure: 'A protrusible feeding head built as a soft articulated frame: five pairs
  of cartilages bound together by muscles, dorsal, lateral and ventral protractor
  muscles running from the body wall onto a posterior pair of radular cartilages,
  a single powerful retractor, and a subradular membrane under the tooth band.'
function: Per act of feeding it sets the tooth band onto the rock, drags it lengthwise
  to collect food, then withdraws the whole apparatus back into the buccal cavity.
  The same muscle group opens the mouth and lips and presses the jaw against the buccal
  mass, which loads the apparatus onto the substrate.
mechanism: Protraction and retraction are antagonistic pulls, and the frame's shape
  and normal force come from haemolymph turgor rather than rigid bone, so the tool
  presses and conforms at the same time. There is no erection of individual teeth
  at the bending plane, meaning the load is carried by bending the band over its own
  support; a printed version therefore needs a conforming articulated frame with one
  stroke, not per-tooth actuators.
bio_scale_mm:
- 2.0
- 5.0
print_scale_mm:
- 45.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- hydraulic
- passive
parameters:
- name: stroke_mm
  min: 4
  max: 18
  unit: mm
  note: proposed; the biological stroke is the 2-5 mm protruded band (Wang 2022) plus
    withdrawal
- name: cartilage_pairs
  min: 2
  max: 5
  unit: pairs
  note: five pairs support the Patella buccal mass (Graham 1964)
- name: cartilage_spacing_mm
  min: 3
  max: 9
  unit: mm
  note: proposed; no source gives cartilage dimensions
- name: tendon_channel_diameter_mm
  min: 1.75
  max: 3.2
  unit: mm
  note: proposed, sized for standard Dyneema/monofilament line
- name: turgor_chamber_thickness_mm
  min: 3
  max: 10
  unit: mm
  note: pneumatic or hydraulic analogue of haemolymph turgor (Graham 1964)
- name: pad_radius_of_curvature_mm
  min: 20
  max: 120
  unit: mm
  note: proposed so the pressed pad conforms to concave cleaning targets
- name: subradular_backing_thickness_mm
  min: 1
  max: 4
  unit: mm
  note: compliant membrane between the frame and the rasp band
references:
- doi: 10.1111/j.1469-7998.1964.tb03862.x
  arxiv: null
  title: THE FUNCTIONAL ANATOMY OF THE BUCCAL MASS OF THE LIMPET (PATELLA VULGATA)
  year: 1964
  resolved: true
- doi: 10.3389/fmars.2022.1038644
  arxiv: null
  title: A novel protein CtCBP-1 functions as a crucial macromolecule during mineralization
    of limpet teeth
  year: 2022
  resolved: true
tags:
- scrape
- wipe
- conform
- clean
confidence: 0.6
status: verified
restricted: false
notes: 'Overlap: sits in the wrist/mount family with dxl_wrist, wrist and vertebra
  (articulated compliant mounts), and contributes something they lack - an antagonistic
  tendon pull combined with fluid pre-load that both presses and conforms a tool face.
  It is the load-and-drive partner of the rasp-band card, so the two would promote
  as a pair (tip brick plus stroke mount). Only two sources are cited because the
  1964 anatomy paper is the sole source of the mechanism; its record carries no mm
  measurements, so every geometric value except cartilage count is proposed. Turgor
  is my hydraulic/pneumatic reading of ''blood pressure'' in Graham''s text.'
provenance:
  query: limpet radula teeth feeding
  seed: s068
  source: openalex
  worker: s068
  batch: 1
---

# Limpet buccal-mass press-and-drag stroke

Organism: Patella vulgata (common limpet).

Structure. A protrusible feeding head built as a soft articulated frame: five pairs of cartilages bound together by muscles, dorsal, lateral and ventral protractor muscles running from the body wall onto a posterior pair of radular cartilages, a single powerful retractor, and a subradular membrane under the tooth band.

Function. Per act of feeding it sets the tooth band onto the rock, drags it lengthwise to collect food, then withdraws the whole apparatus back into the buccal cavity. The same muscle group opens the mouth and lips and presses the jaw against the buccal mass, which loads the apparatus onto the substrate.

Mechanism. Protraction and retraction are antagonistic pulls, and the frame's shape and normal force come from haemolymph turgor rather than rigid bone, so the tool presses and conforms at the same time. There is no erection of individual teeth at the bending plane, meaning the load is carried by bending the band over its own support; a printed version therefore needs a conforming articulated frame with one stroke, not per-tooth actuators.

Scale: organism 2 to 5 mm; proposed brick 45 to 90 mm.

References:
- THE FUNCTIONAL ANATOMY OF THE BUCCAL MASS OF THE LIMPET (PATELLA VULGATA) (1964), doi:10.1111/j.1469-7998.1964.tb03862.x
- A novel protein CtCBP-1 functions as a crucial macromolecule during mineralization of limpet teeth (2022), doi:10.3389/fmars.2022.1038644

Notes. Overlap: sits in the wrist/mount family with dxl_wrist, wrist and vertebra (articulated compliant mounts), and contributes something they lack - an antagonistic tendon pull combined with fluid pre-load that both presses and conforms a tool face. It is the load-and-drive partner of the rasp-band card, so the two would promote as a pair (tip brick plus stroke mount). Only two sources are cited because the 1964 anatomy paper is the sole source of the mechanism; its record carries no mm measurements, so every geometric value except cartilage count is proposed. Turgor is my hydraulic/pneumatic reading of 'blood pressure' in Graham's text.
