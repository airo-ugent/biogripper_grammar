---
id: blk_hierarchical_gecko_micro_wedge_pillar
name: Hierarchical gecko micro-wedge pillar patch
organism: Gekko spp. (gecko), lamellae and setal arrays of the toe pad
structure: 'Two bonded elastomer layers: an upper sheet of directional micro-wedges
  about 100 um tall with a 25.5 deg tip angle cast in Shore 30A silicone, standing
  on a lower array of softer pillars about 300 um wide, 2 mm tall and 600 um apart
  on centres. This copies the gecko toe, where roughly twenty rows of lamellae each
  carry about twenty setal arrays whose shafts split into 100-1000 nanoscale spatulae.'
function: In the animal it lets the toe conform to rough and curved surfaces and carry
  body weight on walls and ceilings, attaching and detaching within tens of milliseconds
  per step. In the robotic patch the hierarchy roughly doubled true contact area and
  raised normal adhesion about 1.5 times over the same patch without a pillar layer.
mechanism: 'Contact splitting: each level bends or buckles independently, so only
  the smallest tips must match the surface, giving an array stiffness orders of magnitude
  below the bulk material while the shafts stay stiff enough not to mat together.
  Shear preload tilts the wedges down onto the substrate and grows the contact, whereas
  reversing into a peel past about 30 deg detaches it, so adhesion and friction differ
  by orders of magnitude between the two directions.'
bio_scale_mm:
- 2.0
- 20.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence:
- 'Review-level only: fused deposition modeling listed among fabrication techniques
  for gecko-inspired adhesives, with no named filament, printed part or measurement
  in the excerpt read - Sikdar 2022'
other_print_evidence: []
actuation:
- passive
- host_jaw
- servo
parameters:
- name: wedge_height_um
  min: 100
  max: 100
  unit: um
  note: microwedge mould height in the cast patch (Pang 2022); far below FDM resolution,
    so scale up or move to a mould
- name: wedge_tip_angle_deg
  min: 25.5
  max: 25.5
  unit: deg
  note: asymmetry angle of the moulded wedge tip (Pang 2022)
- name: wedge_tile_mm
  min: 3
  max: 3
  unit: mm
  note: side of one microwedge tile moulded at a time (Pang 2022)
- name: pillar_height_mm
  min: 0.5
  max: 2
  unit: mm
  note: 2 mm in the cast version; 0.5-2 mm is the span an FDM template could hold
    with a 0.2-0.4 mm nozzle
- name: pillar_diameter_um
  min: 300
  max: 800
  unit: um
  note: 300 um mould hole; the upper end is roughly the coarsest printable TPU wall
- name: pillar_pitch_um
  min: 600
  max: 1500
  unit: um
  note: 600 um centre-to-centre cast; a printed template must keep about one nozzle
    width of web between pillars
- name: layer_hardness_shore_A
  min: 30
  max: 40
  unit: Shore A
  note: Shore 30A wedge layer over Shore 40A pillars was the best normal-adhesion
    pair; TPU 95A is harder than both, so a printed version needs porosity rather
    than durometer
- name: preload_N
  min: 1
  max: 5
  unit: N
  note: contact-area runs used 3 N preload; the grip-versus-release asymmetry only
    appears once the pads are preloaded in shear
references:
- doi: 10.1109/lra.2022.3183249
  arxiv: null
  title: 'Viko 2.0: A Hierarchical Gecko-Inspired Adhesive Gripper With Visuotactile
    Sensor'
  year: 2022
  resolved: true
- doi: 10.1007/s40544-013-0011-5
  arxiv: null
  title: Recent advances in gecko adhesion and friction mechanisms and development
    of gecko-inspired dry adhesive surfaces
  year: 2013
  resolved: true
- doi: 10.3390/robotics11060143
  arxiv: null
  title: Gecko-Inspired Adhesive Mechanisms and Adhesives for Robots-A Review
  year: 2022
  resolved: true
tags:
- adhere
- conform
- grasp
- wipe
confidence: 0.35
status: verified
restricted: false
notes: 'Measured values. Pang 2022 (full text read): hierarchical versus non-hierarchical
  structure gave about 1.5x normal adhesion and about 2x contact area; contact area
  measured by FTIR under 3 N preload; laser mould holes 300 um diameter by 2 mm high
  at 600 um centre-to-centre; microwedge height 100 um, tip angle 25.5 deg, tile 3
  by 3 mm; markers stamped with a 10 by 10 pin array at 2.5 mm spacing, so the patterned
  patch is at least about 25 mm across; layers cured at 60 deg C; contact-area ranking
  Mold Star 16 and Sorta Clear 40 above Mold Star 30, and Sorta Clear 40 above Mold
  Star 16 in normal adhesion; slip and contact reported at 24 Hz. Zhou 2013 (full
  text read): about 20 rows of lamellae per toe and about 20 setal arrays per lamella;
  seta about 110 um long and 4-6 um diameter, bifurcating into 100-1000 spatulae;
  spatula about 200 nm wide with about 10 nN adhesion; single seta maximum friction
  about 200 uN and adhesion 20-40 uN; setal-array friction 0.37 N over about 1.0 mm2
  apparent contact; single toe 4.3 N over about 200 mm2 (2 cm2); a seta spontaneously
  detaches when its shaft subtends 30 deg with the surface; shear stresses from several
  kPa up to about 1000 kPa; setal-array effective elastic modulus 1000-10000 kPa against
  bulk beta-keratin 1.3-2.5 GPa (1.4-1.6 GPa by resonance); peel strength varies by
  one order of magnitude with peel angle and adhesion strength by two orders of magnitude
  with fibre tilt angle. Sikdar 2022 (excerpt read): seta about 100 um long and 5
  um diameter; front two feet develop about 20 N frictional force. Doubt: the same
  review''s per-seta shear figures (mean 6.2 N, maximum 194 N) are implausible as
  printed and I did not use them. FDM limits: the 100 um wedge and 600 um pillar pitch
  are below filament-print resolution, so a directly printed brick becomes a coarse
  directional wedge (0.2-0.4 mm walls, 1-3 mm tall) that grips by mechanical interlock
  and shear-induced friction on rough, porous or textured surfaces, not by van der
  Waals; the true micro-wedge skin needs an FDM-printed mould plus cast silicone.
  print_scale_mm 20-60 mm chosen from the at-least-25 mm patterned patch and the 3
  by 3 mm wedge tile in Pang 2022, sized to a cobot fingertip pad. Overlap: restates
  part of pad_core (spring-lamella and buckling-post TPU fingertip pads) and of pad_tread
  (layer-ridge directional friction face, print-ridge directional friction tread),
  and shares intent with pad_scales (anisotropic friction); what it adds is a measured
  wedge geometry (100 um height, 25.5 deg tip, 600 um pitch, 2 mm pillars) and the
  two-layer hardness split that pad_core does not carry. The only FDM statement in
  this whole seed is the review-level one in fdm_evidence; cards 3, 4, 5 and 6 leave
  fdm_evidence empty and point back here.'
provenance:
  query: 3D printed gecko-inspired adhesive
  seed: g006
  source: openalex
  worker: g006
  batch: 4
---

# Hierarchical gecko micro-wedge pillar patch

Organism: Gekko spp. (gecko), lamellae and setal arrays of the toe pad.

Structure. Two bonded elastomer layers: an upper sheet of directional micro-wedges about 100 um tall with a 25.5 deg tip angle cast in Shore 30A silicone, standing on a lower array of softer pillars about 300 um wide, 2 mm tall and 600 um apart on centres. This copies the gecko toe, where roughly twenty rows of lamellae each carry about twenty setal arrays whose shafts split into 100-1000 nanoscale spatulae.

Function. In the animal it lets the toe conform to rough and curved surfaces and carry body weight on walls and ceilings, attaching and detaching within tens of milliseconds per step. In the robotic patch the hierarchy roughly doubled true contact area and raised normal adhesion about 1.5 times over the same patch without a pillar layer.

Mechanism. Contact splitting: each level bends or buckles independently, so only the smallest tips must match the surface, giving an array stiffness orders of magnitude below the bulk material while the shafts stay stiff enough not to mat together. Shear preload tilts the wedges down onto the substrate and grows the contact, whereas reversing into a peel past about 30 deg detaches it, so adhesion and friction differ by orders of magnitude between the two directions.

Scale: organism 2 to 20 mm; proposed brick 20 to 60 mm.

FDM evidence:
- Review-level only: fused deposition modeling listed among fabrication techniques for gecko-inspired adhesives, with no named filament, printed part or measurement in the excerpt read - Sikdar 2022

References:
- Viko 2.0: A Hierarchical Gecko-Inspired Adhesive Gripper With Visuotactile Sensor (2022), doi:10.1109/lra.2022.3183249
- Recent advances in gecko adhesion and friction mechanisms and development of gecko-inspired dry adhesive surfaces (2013), doi:10.1007/s40544-013-0011-5
- Gecko-Inspired Adhesive Mechanisms and Adhesives for Robots-A Review (2022), doi:10.3390/robotics11060143

Notes. Measured values. Pang 2022 (full text read): hierarchical versus non-hierarchical structure gave about 1.5x normal adhesion and about 2x contact area; contact area measured by FTIR under 3 N preload; laser mould holes 300 um diameter by 2 mm high at 600 um centre-to-centre; microwedge height 100 um, tip angle 25.5 deg, tile 3 by 3 mm; markers stamped with a 10 by 10 pin array at 2.5 mm spacing, so the patterned patch is at least about 25 mm across; layers cured at 60 deg C; contact-area ranking Mold Star 16 and Sorta Clear 40 above Mold Star 30, and Sorta Clear 40 above Mold Star 16 in normal adhesion; slip and contact reported at 24 Hz. Zhou 2013 (full text read): about 20 rows of lamellae per toe and about 20 setal arrays per lamella; seta about 110 um long and 4-6 um diameter, bifurcating into 100-1000 spatulae; spatula about 200 nm wide with about 10 nN adhesion; single seta maximum friction about 200 uN and adhesion 20-40 uN; setal-array friction 0.37 N over about 1.0 mm2 apparent contact; single toe 4.3 N over about 200 mm2 (2 cm2); a seta spontaneously detaches when its shaft subtends 30 deg with the surface; shear stresses from several kPa up to about 1000 kPa; setal-array effective elastic modulus 1000-10000 kPa against bulk beta-keratin 1.3-2.5 GPa (1.4-1.6 GPa by resonance); peel strength varies by one order of magnitude with peel angle and adhesion strength by two orders of magnitude with fibre tilt angle. Sikdar 2022 (excerpt read): seta about 100 um long and 5 um diameter; front two feet develop about 20 N frictional force. Doubt: the same review's per-seta shear figures (mean 6.2 N, maximum 194 N) are implausible as printed and I did not use them. FDM limits: the 100 um wedge and 600 um pillar pitch are below filament-print resolution, so a directly printed brick becomes a coarse directional wedge (0.2-0.4 mm walls, 1-3 mm tall) that grips by mechanical interlock and shear-induced friction on rough, porous or textured surfaces, not by van der Waals; the true micro-wedge skin needs an FDM-printed mould plus cast silicone. print_scale_mm 20-60 mm chosen from the at-least-25 mm patterned patch and the 3 by 3 mm wedge tile in Pang 2022, sized to a cobot fingertip pad. Overlap: restates part of pad_core (spring-lamella and buckling-post TPU fingertip pads) and of pad_tread (layer-ridge directional friction face, print-ridge directional friction tread), and shares intent with pad_scales (anisotropic friction); what it adds is a measured wedge geometry (100 um height, 25.5 deg tip, 600 um pitch, 2 mm pillars) and the two-layer hardness split that pad_core does not carry. The only FDM statement in this whole seed is the review-level one in fdm_evidence; cards 3, 4, 5 and 6 leave fdm_evidence empty and point back here.
