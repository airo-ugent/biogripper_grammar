---
id: blk_fingertip_rubbing_granular_stripping
name: Fingertip rubbing granular stripping
organism: Homo sapiens / primate digital pulp pads
structure: Two opposing soft fingertip pads that hold a just-retrieved object with
  a controlled normal force and slide it back and forth between them, with an inward-rotating
  segment on one pad so the sweep covers a curved surface rather than one strip.
function: Cleans granular debris (sand, grain, dust) that sticks to an object and
  to the pads after it is pulled out of a pile, which is what lets the touch sensor
  - or a person - actually identify and keep the item.
mechanism: Grip force is held by tactile feedback just tight enough not to drop the
  object and just loose enough that it can slide, while a reciprocating stroke shears
  grains out of the contact patch; the stroke length is set proportionally to the
  measured grip width, so one controller works across object sizes, and small items
  are kept by retracting the finger rotation inward by a fixed angle. In trials on
  rice-filled media, singulation and classification succeeded most often on spheres
  (up to 94.3 percent).
bio_scale_mm:
- 10.0
- 25.0
print_scale_mm:
- 20.0
- 45.0
fdm_evidence: []
other_print_evidence:
- Flat soft replaceable dummy fingertip pad used as the rubbing counter-surface -
  material and process not stated (Zhou 2024, arXiv 2408.00610); the PLA-printed parts
  in that paper were the finger arms and the scooping nail, not this pad
actuation:
- servo
- host_jaw
parameters:
- name: pad contact patch size
  min: null
  max: null
  unit: mm
  note: not reported; sets the shear area that strips grains
- name: rubbing stroke as fraction of grip width
  min: null
  max: null
  unit: null
  note: source sets stroke as a linear function of grip width with two tuned coefficients;
    values lost in extraction
- name: inward retraction angle for small objects
  min: null
  max: null
  unit: deg
  note: stated to exist below a size threshold; both numbers lost in extraction
- name: pad shear-layer thickness
  min: null
  max: null
  unit: mm
  note: not reported; a printed TPU skin thickness choice
- name: pad surface texture (groove pitch / grain-catching relief)
  min: null
  max: null
  unit: mm
  note: not in source - proposed template parameter only, to give the pad a directional
    shear that sheds grains instead of polishing them
- name: target contact area (grip setpoint)
  min: null
  max: null
  unit: mm^2
  note: the controller regulates contact area from the tactile image; setpoints lost
    in extraction
references:
- doi: null
  arxiv: '2408.00610'
  title: In-Hand Singulation and Scooping Manipulation with a 5 DOF Tactile Gripper
  year: 2024
  resolved: true
tags:
- clean
- capture
- wipe
confidence: 0.55
status: verified
restricted: false
notes: 'Weak on printable content, kept because the mechanism class is debris capture
  and this is the only source in the batch that treats stripping adhered granular
  media as a first-class action: the paper opens its singulation section with humans
  picking shells off a beach and rubbing sand away with the fingertips. Overlaps existing
  pad_plain (plain tip pad) and pad_bristle (insect grooming setae); its real contribution
  over them is the requirement, not the geometry - the pad must be rubbed, so the
  brick needs a low-friction back face for sliding and a tactile read-out, which pairs
  with pad_pocket (Hall taxel pocket) rather than replacing any pad. bio_scale_mm
  and print_scale_mm are surrogate fingertip/pad sizes; the source gives no organism
  or pad dimensions. Confidence low: the mechanism is mostly control, so a printed
  TPU pad alone cannot reproduce the rubbing performance. Every numeric value in this
  paper''s text was lost by the extraction, so all parameters are null and need the
  PDF before templating. No embedded instructions found.'
provenance:
  query: scooping gripper
  seed: s109
  source: arxiv
  worker: s109
  batch: 1
---

# Fingertip rubbing granular stripping

Organism: Homo sapiens / primate digital pulp pads.

Structure. Two opposing soft fingertip pads that hold a just-retrieved object with a controlled normal force and slide it back and forth between them, with an inward-rotating segment on one pad so the sweep covers a curved surface rather than one strip.

Function. Cleans granular debris (sand, grain, dust) that sticks to an object and to the pads after it is pulled out of a pile, which is what lets the touch sensor - or a person - actually identify and keep the item.

Mechanism. Grip force is held by tactile feedback just tight enough not to drop the object and just loose enough that it can slide, while a reciprocating stroke shears grains out of the contact patch; the stroke length is set proportionally to the measured grip width, so one controller works across object sizes, and small items are kept by retracting the finger rotation inward by a fixed angle. In trials on rice-filled media, singulation and classification succeeded most often on spheres (up to 94.3 percent).

Scale: organism 10 to 25 mm; proposed brick 20 to 45 mm.

Other print evidence (not FDM):
- Flat soft replaceable dummy fingertip pad used as the rubbing counter-surface - material and process not stated (Zhou 2024, arXiv 2408.00610); the PLA-printed parts in that paper were the finger arms and the scooping nail, not this pad

References:
- In-Hand Singulation and Scooping Manipulation with a 5 DOF Tactile Gripper (2024), arXiv:2408.00610

Notes. Weak on printable content, kept because the mechanism class is debris capture and this is the only source in the batch that treats stripping adhered granular media as a first-class action: the paper opens its singulation section with humans picking shells off a beach and rubbing sand away with the fingertips. Overlaps existing pad_plain (plain tip pad) and pad_bristle (insect grooming setae); its real contribution over them is the requirement, not the geometry - the pad must be rubbed, so the brick needs a low-friction back face for sliding and a tactile read-out, which pairs with pad_pocket (Hall taxel pocket) rather than replacing any pad. bio_scale_mm and print_scale_mm are surrogate fingertip/pad sizes; the source gives no organism or pad dimensions. Confidence low: the mechanism is mostly control, so a printed TPU pad alone cannot reproduce the rubbing performance. Every numeric value in this paper's text was lost by the extraction, so all parameters are null and need the PDF before templating. No embedded instructions found.
