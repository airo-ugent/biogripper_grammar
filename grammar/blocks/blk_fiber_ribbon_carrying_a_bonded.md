---
id: blk_fiber_ribbon_carrying_a_bonded
name: Fiber ribbon carrying a bonded replacement tooth
organism: Homo sapiens (human anterior dentition; a clinical prosthodontic technique,
  not a zoological mechanism)
structure: A high-modulus fibre reinforcement ribbon (Ribbond Multi-Purpose bondable
  ribbon) is wetted into composite resin and run across the gap, bonding to the teeth
  either side, and the patient's own extracted anterior tooth is re-used as the pontic
  hung on that ribbon. The hard element is discrete and the load-carrying member is
  one continuous flexible band.
function: It replaces one missing front tooth immediately at the chair, cheaply, restoring
  appearance and space while a custom restoration is being made. It also re-uses a
  tooth that has already been extracted and would otherwise be discarded, seating
  it in a compliant matrix rather than cementing it rigidly.
mechanism: Load goes into the ribbon in tension, transferred to the two abutments
  by bonded areas, with the replacement element held in a resin matrix that tolerates
  its exact shape. Because the band is continuous and the elements are discrete, element
  position, height and spacing are set where each is bonded, and a new element can
  be worked onto the same band without remaking the whole span.
bio_scale_mm:
- 12.0
- 25.0
print_scale_mm:
- 40.0
- 80.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- other
parameters:
- name: ribbon_width_mm
  min: 4.0
  max: 12.0
  unit: mm
  note: proposed; the abstract names a bondable reinforcement ribbon but gives no
    width
- name: ribbon_thickness_mm
  min: 0.3
  max: 1.0
  unit: mm
  note: proposed; a fibre-filled band thin enough to bend around a fingertip crown
- name: element_spacing_mm
  min: 6.0
  max: 20.0
  unit: mm
  note: proposed; set at bonding, which is the whole point of a continuous band
- name: bond_wrap_length_per_side_mm
  min: 3.0
  max: 10.0
  unit: mm
  note: proposed bonded area either side of each element
- name: elements_per_band
  min: 2.0
  max: 6.0
  unit: count
  note: proposed per 40 to 80 mm band on a finger
- name: covering_soft_layer_thickness_mm
  min: 0.5
  max: 2.0
  unit: mm
  note: proposed TPU skin over the band so the hard elements present only their working
    faces
references:
- doi: 10.1111/j.1532-849x.2006.00125.x
  arxiv: null
  title: 'An Innovative Approach to Chairside Provisional Replacement of an Extracted
    Anterior Tooth: Use of Fiber-Reinforced Ribbon-Composites and a Natural Tooth'
  year: 2006
  resolved: true
tags:
- grasp
- clean
- scrape
confidence: 0.3
status: parked
restricted: false
notes: 'OFF-CLASS AND LOW VALUE: recommend dropping or merging. It is human clinical
  work, and brief-02''s scope section steers batch 2 away from human-centred cards
  and asks zoology seeds for a non-human organism, so this does not belong to the
  zoology grounding class beyond the fact that the organism is our own species. It
  is the only mechanism legible in the five prosthodontic hits this keyword query
  returned (the other dental hits, 10.4103/0974-5009.101864, 10.7759/cureus.19605,
  10.1097/00008505-199700640-00016 and 10.1007/s10266-014-0168-z, are title-only to
  me and are not cited), and they are noise from the word ''ribbon'' in the query,
  not biology. The one transferable idea, which the curator may want as a convention
  rather than a brick: a continuous tensioned fibre band with discrete hard elements
  bonded at chosen stations, i.e. a re-tippable finger that takes a salvaged printed
  element off a worn part, which is the same consumable-tip logic already carried
  by blk_advancing_radular_tooth_row_ribbon and by pad_plain. Nothing printed: no
  FDM, resin or other print is mentioned in the abstract, so both evidence lists are
  empty and criterion 1 rests only on the plain mechanical argument that a 4 to 12
  mm wide, 0.3 to 1 mm thick PETG or fibre-filled band with press-fit or adhesively
  seated hard elements at 6 to 20 mm spacing bends around a printed finger. bio_scale_mm
  is my estimate for the functional unit (one pontic plus the two bonded wings), not
  a source dimension; print_scale_mm is my proposal for a band long enough to bridge
  a fingertip''s two joints.'
provenance:
  query: radula tooth replacement ribbon
  seed: z013
  source: crossref
  worker: z013
  batch: 2
---

# Fiber ribbon carrying a bonded replacement tooth

Organism: Homo sapiens (human anterior dentition; a clinical prosthodontic technique, not a zoological mechanism).

Structure. A high-modulus fibre reinforcement ribbon (Ribbond Multi-Purpose bondable ribbon) is wetted into composite resin and run across the gap, bonding to the teeth either side, and the patient's own extracted anterior tooth is re-used as the pontic hung on that ribbon. The hard element is discrete and the load-carrying member is one continuous flexible band.

Function. It replaces one missing front tooth immediately at the chair, cheaply, restoring appearance and space while a custom restoration is being made. It also re-uses a tooth that has already been extracted and would otherwise be discarded, seating it in a compliant matrix rather than cementing it rigidly.

Mechanism. Load goes into the ribbon in tension, transferred to the two abutments by bonded areas, with the replacement element held in a resin matrix that tolerates its exact shape. Because the band is continuous and the elements are discrete, element position, height and spacing are set where each is bonded, and a new element can be worked onto the same band without remaking the whole span.

Scale: organism 12 to 25 mm; proposed brick 40 to 80 mm.

References:
- An Innovative Approach to Chairside Provisional Replacement of an Extracted Anterior Tooth: Use of Fiber-Reinforced Ribbon-Composites and a Natural Tooth (2006), doi:10.1111/j.1532-849x.2006.00125.x

Notes. OFF-CLASS AND LOW VALUE: recommend dropping or merging. It is human clinical work, and brief-02's scope section steers batch 2 away from human-centred cards and asks zoology seeds for a non-human organism, so this does not belong to the zoology grounding class beyond the fact that the organism is our own species. It is the only mechanism legible in the five prosthodontic hits this keyword query returned (the other dental hits, 10.4103/0974-5009.101864, 10.7759/cureus.19605, 10.1097/00008505-199700640-00016 and 10.1007/s10266-014-0168-z, are title-only to me and are not cited), and they are noise from the word 'ribbon' in the query, not biology. The one transferable idea, which the curator may want as a convention rather than a brick: a continuous tensioned fibre band with discrete hard elements bonded at chosen stations, i.e. a re-tippable finger that takes a salvaged printed element off a worn part, which is the same consumable-tip logic already carried by blk_advancing_radular_tooth_row_ribbon and by pad_plain. Nothing printed: no FDM, resin or other print is mentioned in the abstract, so both evidence lists are empty and criterion 1 rests only on the plain mechanical argument that a 4 to 12 mm wide, 0.3 to 1 mm thick PETG or fibre-filled band with press-fit or adhesively seated hard elements at 6 to 20 mm spacing bends around a printed finger. bio_scale_mm is my estimate for the functional unit (one pontic plus the two bonded wings), not a source dimension; print_scale_mm is my proposal for a band long enough to bridge a fingertip's two joints.
