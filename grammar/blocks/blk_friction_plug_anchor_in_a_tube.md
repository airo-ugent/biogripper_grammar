---
id: blk_friction_plug_anchor_in_a_tube
name: Friction plug anchor in a tube
organism: None - engineered; the host tube is the same muscular-hydrostat-style fluid
  bladder as the everting hand
structure: A small dumbbell-shaped plug with two shoulders and a narrower waist, pressed
  into the bore of a compliant fluid-filled tube by its own interference fit, with
  a tether leading back out of the tube to it. Whether the tether is tied around the
  waist or passed through a hole is not stated.
function: It gives a soft body with no rigid parts a fixed internal reaction point,
  so a light pull on the tether rolls the tube inside-out instead of merely dragging
  fluid along with the plug. Its position also sets where the eversion starts, and
  the source placed it near the tip with 2.5 cm of tube protruding at rest.
mechanism: 'Interference between the plug and the bore creates contact pressure, so
  the plug holds while the tether load stays under a friction threshold and slips
  only when deliberately pulled past it; the waist lets the membrane flex around it
  without peeling. Once it does move, the fluid pressure reverses the membrane against
  the plug''s shoulder and the inversion front propagates from there. Read as a brick
  on its own, it is a re-settable tendon anchor: slide it to take up cord slack, and
  friction alone holds the tension - no clamp, thread-lock or adhesive, which is why
  a printed cable tensioner block in the same literature does the same job for nylon
  cords.'
bio_scale_mm:
- 14.0
- 18.0
print_scale_mm:
- 10.0
- 30.0
fdm_evidence: []
other_print_evidence:
- dumbbell stopper, 14 mm diameter x 18 mm, 3D printed with material and process not
  stated, Park 2025
- e-NABLE prosthetic tensioner block for holding and adjusting nylon cord tension,
  printed (process not stated), Khalaf 2024
actuation:
- passive
- tendon
parameters:
- name: plug_dia_mm
  min: 12
  max: 18
  unit: mm
  note: source 14 mm in a hydrostat about 51 mm across
- name: plug_height_mm
  min: 12
  max: 24
  unit: mm
  note: source 18 mm; roughly 1.3x its diameter
- name: shoulder_to_waist_dia_ratio
  min: 1.15
  max: 1.6
  unit: ratio
  note: proposed; the source says dumbbell-shaped but gives no waist dimension
- name: interference_percent
  min: 2
  max: 10
  unit: '%'
  note: proposed; sets the slip threshold, and FDM dimensional tolerance is the practical
    control knob
- name: tether_hold_force_N
  min: 0.5
  max: 5.0
  unit: N
  note: 'source: the plug must not slip while the hand inverts at 1.6 N peak (up to
    3.0 N in the vertical orientation) cable tension'
- name: host_bore_dia_mm
  min: 28
  max: 51
  unit: mm
  note: source gives the 51 mm outer diameter of the tube, not the bore; lower bound
    proposed for a printed sleeve
references:
- doi: 10.1109/robosoft63089.2025.11020905
  arxiv: '2503.01585'
  title: Soft Everting Prosthetic Hand and Comparison with Existing Body-Powered Terminal
    Devices
  year: 2025
  resolved: true
- doi: 10.46254/gc02.20240080
  arxiv: null
  title: 'Proposed Design for Adjustability: Body Powered Prosthetic Hand'
  year: 2024
  resolved: true
tags:
- lock
- reach
confidence: 0.7
status: verified
restricted: false
notes: 'Not a grasp mechanism by itself - it is a companion lock/anchor, split out
  from the everting-hand card because it prints as one small TPU part and is useful
  wherever a tendon or a soft body needs a re-settable fixed point, which is why it
  is tagged reach (it is what makes an everting probe possible at all). OVERLAP: fills
  part of the registry''s empty route and spool families, both of which have no source
  card. Khalaf 2024''s tensioner block is cited as a second, independent printed instance
  of the same hold-by-friction-then-adjust function; it is a different geometry (block
  in a slot) and only the figures name it, with no dimensions. Risk to flag: an FDM
  tube bore is not round or consistent enough to give a repeatable slip threshold,
  so the plug should be tuned against a printed mandrel, or the interference carried
  on two printed ribs rather than the whole flange. No embedded instructions in either
  text.'
provenance:
  query: prosthetic hand locking mechanism body-powered
  seed: s028
  source: s2
  worker: s028
  batch: 1
---

# Friction plug anchor in a tube

Organism: None - engineered; the host tube is the same muscular-hydrostat-style fluid bladder as the everting hand.

Structure. A small dumbbell-shaped plug with two shoulders and a narrower waist, pressed into the bore of a compliant fluid-filled tube by its own interference fit, with a tether leading back out of the tube to it. Whether the tether is tied around the waist or passed through a hole is not stated.

Function. It gives a soft body with no rigid parts a fixed internal reaction point, so a light pull on the tether rolls the tube inside-out instead of merely dragging fluid along with the plug. Its position also sets where the eversion starts, and the source placed it near the tip with 2.5 cm of tube protruding at rest.

Mechanism. Interference between the plug and the bore creates contact pressure, so the plug holds while the tether load stays under a friction threshold and slips only when deliberately pulled past it; the waist lets the membrane flex around it without peeling. Once it does move, the fluid pressure reverses the membrane against the plug's shoulder and the inversion front propagates from there. Read as a brick on its own, it is a re-settable tendon anchor: slide it to take up cord slack, and friction alone holds the tension - no clamp, thread-lock or adhesive, which is why a printed cable tensioner block in the same literature does the same job for nylon cords.

Scale: organism 14 to 18 mm; proposed brick 10 to 30 mm.

Other print evidence (not FDM):
- dumbbell stopper, 14 mm diameter x 18 mm, 3D printed with material and process not stated, Park 2025
- e-NABLE prosthetic tensioner block for holding and adjusting nylon cord tension, printed (process not stated), Khalaf 2024

References:
- Soft Everting Prosthetic Hand and Comparison with Existing Body-Powered Terminal Devices (2025), doi:10.1109/robosoft63089.2025.11020905
- Proposed Design for Adjustability: Body Powered Prosthetic Hand (2024), doi:10.46254/gc02.20240080

Notes. Not a grasp mechanism by itself - it is a companion lock/anchor, split out from the everting-hand card because it prints as one small TPU part and is useful wherever a tendon or a soft body needs a re-settable fixed point, which is why it is tagged reach (it is what makes an everting probe possible at all). OVERLAP: fills part of the registry's empty route and spool families, both of which have no source card. Khalaf 2024's tensioner block is cited as a second, independent printed instance of the same hold-by-friction-then-adjust function; it is a different geometry (block in a slot) and only the figures name it, with no dimensions. Risk to flag: an FDM tube bore is not round or consistent enough to give a repeatable slip threshold, so the plug should be tuned against a printed mandrel, or the interference carried on two printed ribs rather than the whole flange. No embedded instructions in either text.
