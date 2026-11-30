---
id: blk_watch_chain_endoskeleton_stiffened_soft
name: Watch-chain endoskeleton stiffened soft finger
organism: 'none (device part: articulated rigid endoskeleton chain embedded along
  the back of a soft pneumatic finger)'
structure: A silicone finger containing air chambers, with a chain of small interlocking
  links resembling a watch strap lying in its dorsal side and clamped into a printed
  holder; the links hinge freely in the finger's working plane but cannot bend out
  of it.
function: Keeps a soft finger compliant enough to wrap an object while carrying the
  lateral and pressing loads a plain soft finger cannot, so one finger can envelop-grasp
  or pinch depending on object size and clearance. For wiping and scraping this is
  what lets a compliant tip push sideways into a surface without collapsing.
mechanism: Each hinge permits rotation about one axis while its neighbours block the
  perpendicular axis, so out-of-plane bending is prevented geometrically and in-plane
  flexion stays free - stiffness from kinematics, not from material. Gripping load
  is carried by the chain instead of the elastomer, which is why the fingertip force
  rose to about 1.45 times that of the same gripper with no endoskeleton. Finite-element
  work plus experiments set the link geometry, and the chain also fixes the bend path
  while the inner face still conforms to the object.
bio_scale_mm:
- 20.0
- 100.0
print_scale_mm:
- 40.0
- 100.0
fdm_evidence: []
other_print_evidence:
- Endoskeleton chain and gripper holder stated as 3D-printed with CR-PLA material
  (process not named; carbon-reinforced PLA is a filament), while the finger itself
  is fabricated by moulding silicone gel, Li 2022
actuation:
- pneumatic
- passive
parameters:
- name: link_pitch_mm
  min: 6.0
  max: 16.0
  unit: mm
  note: proposal by analogy with a watch chain; the source gives no link dimensions
    (abstract only read)
- name: chain_length_mm
  min: 80.0
  max: 100.0
  unit: mm
  note: 'derived: the paper states the 80.5 mm maximum object diameter is 80.5% of
    finger length, so finger length is about 100 mm'
- name: fingertip_force_ratio
  min: 1.45
  max: 1.45
  unit: '-'
  note: measured fingertip force versus the identical gripper with no endoskeleton
- name: max_object_diameter_mm
  min: 80.5
  max: 80.5
  unit: mm
  note: largest object grasped
- name: payload_g
  min: 450.0
  max: 450.0
  unit: g
  note: maximum grasped mass, stated as six times the finger self-weight, implying
    an about 75 g finger
- name: wall_mm
  min: 1.6
  max: 3.0
  unit: mm
  note: proposal for the printed links in CR-PLA or PETG
references:
- doi: 10.3390/act11090246
  arxiv: null
  title: A Soft Pneumatic Gripper with Endoskeletons Resisting Out-of-Plane Bending
  year: 2022
  resolved: true
tags:
- grasp
- stiffen
- conform
- wipe
confidence: 0.75
status: verified
restricted: false
notes: 'Abstract only - no text_file for this hit, so nothing beyond the quoted numbers
  is known. CLASS GATE: the source says 3D-printed with CR-PLA material but never
  FDM, FFF, fused filament or a filament printer, so per the batch rule the build
  is recorded under other_print_evidence; I flag that CR-PLA is sold only as filament,
  which is why the confidence for a printed version is high even though the gate is
  formally unmet. Derived figures are marked as derived (about 100 mm finger length
  from 80.5 mm = 80.5%; about 75 g finger mass from 450 g = 6x self-weight). bio_scale_mm
  [20, 100] and print_scale_mm [40, 100] describe a chain inlay one segment-shorter
  than the source''s finger. OVERLAPS flexure (print-in-place notched tarsal chain,
  monolithic TPU joints) and jamming_string (beaded-string joint), and adds a two-mode
  stiffness split - free in-plane, rigid out-of-plane - that neither brick carries,
  plus the 1.45x fingertip-force measurement; it also pairs with pad_core as a backing
  behind a compliant wiping face. The demonstrated finger is moulded silicone, so
  an all-printed version must swap in a TPU skin, untested.'
provenance:
  query: wedge fingertip gripper
  seed: rp028a
  source: openalex
  worker: rp028a
  batch: 4
---

# Watch-chain endoskeleton stiffened soft finger

Organism: none (device part: articulated rigid endoskeleton chain embedded along the back of a soft pneumatic finger).

Structure. A silicone finger containing air chambers, with a chain of small interlocking links resembling a watch strap lying in its dorsal side and clamped into a printed holder; the links hinge freely in the finger's working plane but cannot bend out of it.

Function. Keeps a soft finger compliant enough to wrap an object while carrying the lateral and pressing loads a plain soft finger cannot, so one finger can envelop-grasp or pinch depending on object size and clearance. For wiping and scraping this is what lets a compliant tip push sideways into a surface without collapsing.

Mechanism. Each hinge permits rotation about one axis while its neighbours block the perpendicular axis, so out-of-plane bending is prevented geometrically and in-plane flexion stays free - stiffness from kinematics, not from material. Gripping load is carried by the chain instead of the elastomer, which is why the fingertip force rose to about 1.45 times that of the same gripper with no endoskeleton. Finite-element work plus experiments set the link geometry, and the chain also fixes the bend path while the inner face still conforms to the object.

Scale: organism 20 to 100 mm; proposed brick 40 to 100 mm.

Other print evidence (not FDM):
- Endoskeleton chain and gripper holder stated as 3D-printed with CR-PLA material (process not named; carbon-reinforced PLA is a filament), while the finger itself is fabricated by moulding silicone gel, Li 2022

References:
- A Soft Pneumatic Gripper with Endoskeletons Resisting Out-of-Plane Bending (2022), doi:10.3390/act11090246

Notes. Abstract only - no text_file for this hit, so nothing beyond the quoted numbers is known. CLASS GATE: the source says 3D-printed with CR-PLA material but never FDM, FFF, fused filament or a filament printer, so per the batch rule the build is recorded under other_print_evidence; I flag that CR-PLA is sold only as filament, which is why the confidence for a printed version is high even though the gate is formally unmet. Derived figures are marked as derived (about 100 mm finger length from 80.5 mm = 80.5%; about 75 g finger mass from 450 g = 6x self-weight). bio_scale_mm [20, 100] and print_scale_mm [40, 100] describe a chain inlay one segment-shorter than the source's finger. OVERLAPS flexure (print-in-place notched tarsal chain, monolithic TPU joints) and jamming_string (beaded-string joint), and adds a two-mode stiffness split - free in-plane, rigid out-of-plane - that neither brick carries, plus the 1.45x fingertip-force measurement; it also pairs with pad_core as a backing behind a compliant wiping face. The demonstrated finger is moulded silicone, so an all-printed version must swap in a TPU skin, untested.
