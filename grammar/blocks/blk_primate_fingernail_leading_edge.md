---
id: blk_primate_fingernail_leading_edge
name: Primate fingernail leading edge
organism: Primates (Haplorhini) - human/great-ape fingertip
structure: A stiff keratin plate lies dorsally on the distal phalanx and its free
  edge projects just past the soft finger pulp. The pulp beneath is a compliant, high-friction
  pad that is backed, but not covered, by that plate.
function: Lets the fingertip press a thin flexible sheet against a surface and drive
  the free edge underneath it, so paper, labels, fabric or a peel can be lifted without
  puncturing. The plate also stops the pad from folding over when the finger pushes.
mechanism: The push load is concentrated into a narrow wedge edge, so a small normal
  force gives enough local pressure to open the gap between sheet and substrate. The
  pad behind the edge keeps friction on the lifted sheet and conforms to it as it
  is drawn into the grip. The rigid plate behind the pad stops the contact from rolling
  away, which is why nail and pad must be one brick.
bio_scale_mm:
- 10.0
- 20.0
print_scale_mm:
- 10.0
- 30.0
fdm_evidence:
- GET finger backings with the rigid fingernails printed into the same body, Onyx
  (nylon with chopped carbon fibre) on a Markforged filament printer, Burgess & Adelson
  2025
other_print_evidence:
- Press-fit front casing for the LED boards, Markforged Onyx filament print, Burgess
  & Adelson 2025
- Fingerpads cast from optically clear silicone (XP-565) in Markforged-printed molds
  whose layer lines copy onto the gel as fingerprint-like rings, Burgess & Adelson
  2025
actuation:
- passive
- host_jaw
parameters:
- name: nail_protrusion_past_pad
  min: 0.5
  max: 6.0
  unit: mm
  note: proposed; the GET paper defines fingernail dimensions only in a figure, no
    numbers in the text
- name: nail_edge_thickness
  min: 0.3
  max: 1.5
  unit: mm
  note: proposed; thin enough to split the sheet/substrate gap, but >=2 perimeters
    for PETG/TPU
- name: nail_width
  min: 6.0
  max: 20.0
  unit: mm
  note: about one fingertip width; GET glues a 0.10 in (2.54 mm) acrylic sheet into
    the backing, so 2.5 mm rigid stock is a proven thickness
- name: wedge_included_angle
  min: 10
  max: 40
  unit: deg
  note: proposed; shallower edges enter easier but dig in and snag the medium
- name: nail_curvature_radius
  min: 8
  max: 40
  unit: mm
  note: proposed; the nail arcs over the pulp, GET keeps the transition into the pad
    smooth so big objects are still graspable
- name: pad_depth_behind_edge
  min: 1.5
  max: 4.5
  unit: mm
  note: 'source: GET silicone gel is 4.5 mm deep at the finger base and tapers toward
    the tip'
- name: edge_to_pad_step
  min: 0.0
  max: 2.0
  unit: mm
  note: 'source-supported limit: GET wants the nail to blend into the pad with no
    step that would catch on the medium'
references:
- doi: 10.1109/iros60139.2025.11247777
  arxiv: '2505.09771'
  title: 'Grasp EveryThing (GET): 1-DoF, 3-Fingered Gripper with Tactile Sensing for
    Robust Grasping'
  year: 2025
  resolved: true
tags:
- grasp
- reach
- capture
- clean
- scrape
confidence: 0.85
status: merged
restricted: false
notes: 'New function for the library: no existing brick is a rigid thin edge. Overlaps
  pad_plain and pad_scales only in that all three are tip bricks; this one is the
  lead-in that gets a pad or a wiping medium under a sheet. Host it as a fingertip-front
  element (mate face to finger_root / rq85_finger), hard nail insert printed over/under
  a TPU pad, which is the two-material route the GET finger uses with its Onyx backing
  plus silicone gel. Using the edge to scrape under dried deposits is my extension,
  not demonstrated by this source. bio_scale_mm is an anatomical estimate (nail plate
  plus pulp unit of a human finger), since the source reports no nail dimensions -
  the only hard numbers in it are gel 4.5 mm, acrylic 0.10 in, VHB tape 0.5 mm. GET
  credits earlier robotic fingernail fingers as its own refs [31-33]; I did not see
  those abstracts in this session, so they are not listed. arXiv id 2505.09771 accompanies
  the DOI.'
provenance:
  query: fingernail inspired gripper thin object
  seed: s187
  source: s2
  worker: s187
  batch: 1
---

# Primate fingernail leading edge

Organism: Primates (Haplorhini) - human/great-ape fingertip.

Structure. A stiff keratin plate lies dorsally on the distal phalanx and its free edge projects just past the soft finger pulp. The pulp beneath is a compliant, high-friction pad that is backed, but not covered, by that plate.

Function. Lets the fingertip press a thin flexible sheet against a surface and drive the free edge underneath it, so paper, labels, fabric or a peel can be lifted without puncturing. The plate also stops the pad from folding over when the finger pushes.

Mechanism. The push load is concentrated into a narrow wedge edge, so a small normal force gives enough local pressure to open the gap between sheet and substrate. The pad behind the edge keeps friction on the lifted sheet and conforms to it as it is drawn into the grip. The rigid plate behind the pad stops the contact from rolling away, which is why nail and pad must be one brick.

Scale: organism 10 to 20 mm; proposed brick 10 to 30 mm.

FDM evidence:
- GET finger backings with the rigid fingernails printed into the same body, Onyx (nylon with chopped carbon fibre) on a Markforged filament printer, Burgess & Adelson 2025

Other print evidence (not FDM):
- Press-fit front casing for the LED boards, Markforged Onyx filament print, Burgess & Adelson 2025
- Fingerpads cast from optically clear silicone (XP-565) in Markforged-printed molds whose layer lines copy onto the gel as fingerprint-like rings, Burgess & Adelson 2025

References:
- Grasp EveryThing (GET): 1-DoF, 3-Fingered Gripper with Tactile Sensing for Robust Grasping (2025), doi:10.1109/iros60139.2025.11247777

Notes. New function for the library: no existing brick is a rigid thin edge. Overlaps pad_plain and pad_scales only in that all three are tip bricks; this one is the lead-in that gets a pad or a wiping medium under a sheet. Host it as a fingertip-front element (mate face to finger_root / rq85_finger), hard nail insert printed over/under a TPU pad, which is the two-material route the GET finger uses with its Onyx backing plus silicone gel. Using the edge to scrape under dried deposits is my extension, not demonstrated by this source. bio_scale_mm is an anatomical estimate (nail plate plus pulp unit of a human finger), since the source reports no nail dimensions - the only hard numbers in it are gel 4.5 mm, acrylic 0.10 in, VHB tape 0.5 mm. GET credits earlier robotic fingernail fingers as its own refs [31-33]; I did not see those abstracts in this session, so they are not listed. arXiv id 2505.09771 accompanies the DOI.
