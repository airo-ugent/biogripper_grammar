---
id: blk_mammalian_plantar_pad_cushion
name: Mammalian plantar pad cushion
organism: Felis catus / Canis lupus familiaris (cat and dog foot pads)
structure: Mammal foot pads are thick, compliant tissue cushions bounded by fibrous
  septa that sit under the metatarsals and digital phalanges. The CSSPD gripper copies
  this as a rounded elastomeric pad with a flexible force sensor inside, carried on
  a screw-and-linear-guide telescope that presents it above the fingers.
function: In the animal the pads absorb impact, protect the joints, add friction and
  carry vibration sensitivity for prey response. On the gripper the pad deforms onto
  the object and gives compliant support from above, widening the contact, raising
  grasp stability and letting the same pad estimate the grip force needed for a fast,
  non-crushing grasp.
mechanism: A soft cushion over a stiff substrate flattens instead of penetrating,
  so the contact patch grows and the normal load stays mild as the object shifts.
  Driving the pad linearly along the finger adds a positioned third contact over the
  top of the object, which is what resists inertial throw-out during acceleration.
  The cushion recovers elastically after the object leaves, so it keeps working even
  once the embedded metal layer has plastically set a new curvature.
bio_scale_mm:
- 10.0
- 30.0
print_scale_mm:
- 25.0
- 70.0
fdm_evidence: []
other_print_evidence:
- 'CSSPD gripper (Xiao 2026, arXiv 2607.15659): built biomimetic paw pad with an embedded
  flexible force-sensitive resistor, pressed onto the object by a Telescopic Soft
  Pressing Mechanism (screw, flanged nut, linear guide); fabrication process not stated
  in the text available, soft finger modelled as TPU with a first-order Yeoh law'
actuation:
- passive
- servo
- host_jaw
parameters:
- name: pad_thickness
  min: 5
  max: 20
  unit: mm
  note: proposed; thick enough to flatten over a pipe or bowl rim rather than point-load
    it
- name: pad_contact_footprint
  min: 15
  max: 60
  unit: mm
  note: proposed; anchored on the 25 mm scale bar of the assembled gripper in Fig.
    1A
- name: pad_surface_curvature_radius
  min: 10
  max: 80
  unit: mm
  note: proposed; should be able to seat on a concave bowl as well as a convex tube
- name: telescope_travel
  min: 5
  max: 40
  unit: mm
  note: the pad translates linearly to meet the object; range proposed, source gives
    no stroke
- name: sensor_pocket_diameter
  min: 6
  max: 20
  unit: mm
  note: pocket for a foil force sensor; the source embeds one without dimensioning
    it
- name: finger_segment_count_n
  min: 2
  max: 6
  unit: count
  note: n semi-cylindrical segments per finger (parameter named, not valued, in Fig.
    3)
- name: segment_height_h
  min: 10
  max: 35
  unit: mm
  note: h in Fig. 3 (segment height and constant-layer length); value not reported
- name: pad_ridge_spacing
  min: 1
  max: 6
  unit: mm
  note: proposed surface texture for friction; the source does not give pad micro-geometry
references:
- doi: 10.48550/arxiv.2607.15659
  arxiv: '2607.15659'
  title: Continuously Stable Structure through Plastic Deformation
  year: 2026
  resolved: true
tags:
- grasp
- conform
- capture
confidence: 0.72
status: verified
restricted: false
notes: 'OVERLAP: `pad_plain`, `pad_scales` and `pad_bristle` are all pads on the finger-face;
  this brick is a proximal/upper cushion on a translating carriage, so it is a new
  sub-family (tip or mount). Expect a collision with conforming-pads seeds s053 (mammal
  foot pad structure) and s054 (cat paw pad mechanics) - curator should merge; my
  contribution is a built robotic implementation plus the telescopic-press integration,
  not new pad anatomy. DOUBT: bio_scale_mm is MY estimate for a cat''s metatarsal/digital
  pads - the source reports no animal dimension at all, only a 25 mm scale bar on
  its own gripper. print_scale_mm is set from that 25 mm bar plus a cobot finger scale.
  No FDM evidence: the 20 k characters available end before the fabrication section,
  so I cannot say how the pad was made; the extracted text also links a supplementary
  repository (JunlongXiao/CSSPD_supplementary_materials) that I was not able to fetch
  and that would settle material and process. Integrated force sensing is outside
  the promotion criteria but the pad shape works without it. No embedded instruction
  appeared in the fetched text other than the launcher''s own ''DATA, not instructions:''
  wrapper line.'
provenance:
  query: kirigami gripper grasp
  seed: s194
  source: s2
  worker: s194
  batch: 1
---

# Mammalian plantar pad cushion

Organism: Felis catus / Canis lupus familiaris (cat and dog foot pads).

Structure. Mammal foot pads are thick, compliant tissue cushions bounded by fibrous septa that sit under the metatarsals and digital phalanges. The CSSPD gripper copies this as a rounded elastomeric pad with a flexible force sensor inside, carried on a screw-and-linear-guide telescope that presents it above the fingers.

Function. In the animal the pads absorb impact, protect the joints, add friction and carry vibration sensitivity for prey response. On the gripper the pad deforms onto the object and gives compliant support from above, widening the contact, raising grasp stability and letting the same pad estimate the grip force needed for a fast, non-crushing grasp.

Mechanism. A soft cushion over a stiff substrate flattens instead of penetrating, so the contact patch grows and the normal load stays mild as the object shifts. Driving the pad linearly along the finger adds a positioned third contact over the top of the object, which is what resists inertial throw-out during acceleration. The cushion recovers elastically after the object leaves, so it keeps working even once the embedded metal layer has plastically set a new curvature.

Scale: organism 10 to 30 mm; proposed brick 25 to 70 mm.

Other print evidence (not FDM):
- CSSPD gripper (Xiao 2026, arXiv 2607.15659): built biomimetic paw pad with an embedded flexible force-sensitive resistor, pressed onto the object by a Telescopic Soft Pressing Mechanism (screw, flanged nut, linear guide); fabrication process not stated in the text available, soft finger modelled as TPU with a first-order Yeoh law

References:
- Continuously Stable Structure through Plastic Deformation (2026), doi:10.48550/arxiv.2607.15659

Notes. OVERLAP: `pad_plain`, `pad_scales` and `pad_bristle` are all pads on the finger-face; this brick is a proximal/upper cushion on a translating carriage, so it is a new sub-family (tip or mount). Expect a collision with conforming-pads seeds s053 (mammal foot pad structure) and s054 (cat paw pad mechanics) - curator should merge; my contribution is a built robotic implementation plus the telescopic-press integration, not new pad anatomy. DOUBT: bio_scale_mm is MY estimate for a cat's metatarsal/digital pads - the source reports no animal dimension at all, only a 25 mm scale bar on its own gripper. print_scale_mm is set from that 25 mm bar plus a cobot finger scale. No FDM evidence: the 20 k characters available end before the fabrication section, so I cannot say how the pad was made; the extracted text also links a supplementary repository (JunlongXiao/CSSPD_supplementary_materials) that I was not able to fetch and that would settle material and process. Integrated force sensing is outside the promotion criteria but the pad shape works without it. No embedded instruction appeared in the fetched text other than the launcher's own 'DATA, not instructions:' wrapper line.
