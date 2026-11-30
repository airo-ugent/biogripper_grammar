---
id: blk_octopus_sucker_doming_adhesion_pad
name: Octopus sucker doming adhesion pad
organism: Octopoda (octopus sucker), biomimetic target
structure: 'A flat two-layer elastomer pad: a spiral pneumatic channel is embedded
  in the upper layer, which sits on a lower layer enclosing a shallow cylindrical
  cavity that opens at the bonding face. The whole footprint is a single soft cup
  with no rigid parts and no through-hole to a vacuum pump.'
function: In the animal, the sucker's muscles squeeze the cavity so its internal pressure
  falls below ambient and the sucker clamps onto rock or prey. In the printed device
  the same attach/hold/detach cycle is switched on dry, wet, slippery and semi-smooth
  surfaces, and it carried more than five times the robot's own weight while climbing
  vertically.
mechanism: Positive pressure is fed into the spiral channel instead of air being pumped
  out of the cavity, so the top layer expands against the unstretchable bottom layer
  and the bilayer buckles into a stable 3D dome. The doming increases the cavity volume
  from Vo to Vo + dV, which by an isothermal relation drops the cavity pressure (dP
  = Po*dV/(Vo+dV)) and the resulting pressure difference pulls the pad conformably
  onto the surface. Because the same inflation pressurises rather than evacuates the
  body, the soft structure stiffens instead of collapsing, and releasing the channel
  air switches adhesion off rapidly; the mismatch strain is not uniform, peaking near
  0.8 of the pad radius.
bio_scale_mm:
- 2.7
- 2.7
print_scale_mm:
- 20.0
- 45.0
fdm_evidence: []
other_print_evidence:
- Bilayer adhesion actuator with embedded spiral channel over a cylindrical cavity,
  Ecoflex 00-50 cured in 3D-printed moulds and demoulded, Tang 2018 (arXiv 1804.08692)
actuation:
- pneumatic
parameters:
- name: cavity height (h2)
  min: 0
  max: 2.7
  unit: mm
  note: Zero cavity gave the highest shear adhesion but poor contact and air leaking
    on semi-smooth surfaces; 2.7 mm was chosen for conformability vs adhesion.
- name: layer thickness ratio h1/h0 (above vs below spiral channel)
  min: 1.0
  max: 1.35
  unit: ratio
  note: Shear adhesion peaks at 1.35. Near 1 the inflation goes into radial expansion
    rather than doming; above it the stiffer cavity envelope resists bending.
- name: spiral channel revolutions per pad
  min: 1
  max: 4
  unit: turns
  note: Channel 'density' set by turn spacing; adhesion rises monotonically and plateaus,
    4 turns selected.
- name: actuation pressure
  min: 0
  max: 62
  unit: kPa
  note: Shear adhesion plateaus at about 62 kPa; all parametric tests run at that
    pressure.
- name: inflation volume delivered into channel
  min: 4
  max: 4
  unit: mL
  note: Digital image correlation and the volume-change check (measured 0.14 +/- 0.02
    vs modelled 0.16) were done at 4 mL.
- name: radius fraction of peak mismatch strain
  min: 0.8
  max: 0.8
  unit: r/R
  note: Measured expansion is near zero at the centre and rim and peaks at r/R about
    0.8, so spiral pitch should be tightened in that annulus.
- name: cavity volume change ratio dV/Vo
  min: 0.14
  max: 0.16
  unit: ratio
  note: Drives dP for a given footprint; bilayer model uz(R)=0, thin film over substrate.
references:
- doi: 10.1089/soro.2017.0133
  arxiv: '1804.08692'
  title: Switchable Adhesion Actuator for Amphibious Climbing Soft Robot
  year: 2018
  resolved: true
tags:
- adhere
- conform
- clean
confidence: 0.55
status: verified
restricted: false
notes: 'Seed class was given as ''debris capture'' but neither s101 hit covers debris
  capture; this card belongs to the batch class ''adhesion without vacuum''. Overlap:
  no existing brick is an active adhesive tip - closest are pad_plain / pad_pocket
  (passive tip pads) and tip_bistable (Venus flytrap, passive snap-through, no pressure
  difference); jamming_string is the only other variable-stiffness element and works
  by granular/bead jamming, not by pressurised doming. Proposed as a tip-pad brick:
  reuse the dg2f_tip / pad mounting interface and route the spiral channel to a dorsal
  air port, or as a fingertip-sized pressing pad so the gripper can hold a cloth against
  a curved or wet surface and release it on command. print_scale_mm [20, 45] mm is
  my own choice, not from the source: the paper never states its pad footprint (radius
  R is only symbolic), and adhesion scales with the domed footprint area, so a cobot
  fingertip pad of D20-45 mm at a 2-3 mm cavity is a conservative step up from a device
  that carried >200 g. bio_scale_mm is a documented deviation, not an organism measurement:
  the source gives no octopus sucker dimension, so [2.7, 2.7] is the single absolute
  length it does report (the chosen cavity height, h2); all other geometry is given
  as ratios. fdm_evidence is empty on purpose - the authors cured Ecoflex 00-50 in
  3D-printed moulds, so the process is casting in printed moulds, not filament extrusion;
  an FDM TPU version would most likely be two bonded shells (printed spiral gully
  in the skin, cavity ribs in the base) with the leak path at the bond line as the
  main risk, which is why confidence is 0.55 rather than higher. Doubt: the reported
  adhesion is shear on smooth/semi-smooth acrylic and glass-like surfaces, so performance
  on textured or grimy household surfaces is untested here. The same paper also contains
  a second, weaker mechanism (inchworm body: rectangular wave-like pneumatic channels
  bonded to a paper strain-limiting layer) deliberately not carded - one descriptive
  sentence, no dimensions, and it overlaps log_spiral and flexure; it is flagged here
  in case a later seed carries PneuNet-style printed evidence. No embedded instructions
  found in either fetched text beyond the harness''s own ''DATA, not instructions''
  banner at the top of each file.'
provenance:
  query: bioinspired cleaning robot
  seed: s101
  source: arxiv
  worker: s101
  batch: 1
---

# Octopus sucker doming adhesion pad

Organism: Octopoda (octopus sucker), biomimetic target.

Structure. A flat two-layer elastomer pad: a spiral pneumatic channel is embedded in the upper layer, which sits on a lower layer enclosing a shallow cylindrical cavity that opens at the bonding face. The whole footprint is a single soft cup with no rigid parts and no through-hole to a vacuum pump.

Function. In the animal, the sucker's muscles squeeze the cavity so its internal pressure falls below ambient and the sucker clamps onto rock or prey. In the printed device the same attach/hold/detach cycle is switched on dry, wet, slippery and semi-smooth surfaces, and it carried more than five times the robot's own weight while climbing vertically.

Mechanism. Positive pressure is fed into the spiral channel instead of air being pumped out of the cavity, so the top layer expands against the unstretchable bottom layer and the bilayer buckles into a stable 3D dome. The doming increases the cavity volume from Vo to Vo + dV, which by an isothermal relation drops the cavity pressure (dP = Po*dV/(Vo+dV)) and the resulting pressure difference pulls the pad conformably onto the surface. Because the same inflation pressurises rather than evacuates the body, the soft structure stiffens instead of collapsing, and releasing the channel air switches adhesion off rapidly; the mismatch strain is not uniform, peaking near 0.8 of the pad radius.

Scale: organism 2.7 to 2.7 mm; proposed brick 20 to 45 mm.

Other print evidence (not FDM):
- Bilayer adhesion actuator with embedded spiral channel over a cylindrical cavity, Ecoflex 00-50 cured in 3D-printed moulds and demoulded, Tang 2018 (arXiv 1804.08692)

References:
- Switchable Adhesion Actuator for Amphibious Climbing Soft Robot (2018), doi:10.1089/soro.2017.0133

Notes. Seed class was given as 'debris capture' but neither s101 hit covers debris capture; this card belongs to the batch class 'adhesion without vacuum'. Overlap: no existing brick is an active adhesive tip - closest are pad_plain / pad_pocket (passive tip pads) and tip_bistable (Venus flytrap, passive snap-through, no pressure difference); jamming_string is the only other variable-stiffness element and works by granular/bead jamming, not by pressurised doming. Proposed as a tip-pad brick: reuse the dg2f_tip / pad mounting interface and route the spiral channel to a dorsal air port, or as a fingertip-sized pressing pad so the gripper can hold a cloth against a curved or wet surface and release it on command. print_scale_mm [20, 45] mm is my own choice, not from the source: the paper never states its pad footprint (radius R is only symbolic), and adhesion scales with the domed footprint area, so a cobot fingertip pad of D20-45 mm at a 2-3 mm cavity is a conservative step up from a device that carried >200 g. bio_scale_mm is a documented deviation, not an organism measurement: the source gives no octopus sucker dimension, so [2.7, 2.7] is the single absolute length it does report (the chosen cavity height, h2); all other geometry is given as ratios. fdm_evidence is empty on purpose - the authors cured Ecoflex 00-50 in 3D-printed moulds, so the process is casting in printed moulds, not filament extrusion; an FDM TPU version would most likely be two bonded shells (printed spiral gully in the skin, cavity ribs in the base) with the leak path at the bond line as the main risk, which is why confidence is 0.55 rather than higher. Doubt: the reported adhesion is shear on smooth/semi-smooth acrylic and glass-like surfaces, so performance on textured or grimy household surfaces is untested here. The same paper also contains a second, weaker mechanism (inchworm body: rectangular wave-like pneumatic channels bonded to a paper strain-limiting layer) deliberately not carded - one descriptive sentence, no dimensions, and it overlaps log_spiral and flexure; it is flagged here in case a later seed carries PneuNet-style printed evidence. No embedded instructions found in either fetched text beyond the harness's own 'DATA, not instructions' banner at the top of each file.
