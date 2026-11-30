---
id: blk_triangular_squeegee_lip_with_liquid
name: Triangular squeegee lip with liquid recovery
organism: None reported (high-rise glass cleaning robot; the source calls its scraper
  'biomimetic' but names no organism or body part)
structure: A triangular-section polyurethane scraper blade, loaded with 5 percent
  nano-silica, sits downstream of an atomising nozzle and in front of a distributed
  negative-pressure array built from 4 x 6 cm modules covering 113.2 cm2 in total,
  with the tool carried at a 15 degree yaw.
function: It spreads a fine cleaning mist onto vertical glass, squeegees it off in
  one line, and immediately lifts the waste liquid back into a closed loop, so the
  surface is left dry and the recovered fluid is recycled rather than run off the
  facade.
mechanism: The mist (droplets of 45 +/- 5 micrometres) supplies just enough fluid
  for the triangular lip to shear it into a single collected bead, and the low suction
  behind the lip pulls that bead off the surface, which is how the source reaches
  86.7 percent waste-liquid recovery. Splitting the holding force into many small
  modules means the pressure needed to hold the tool drops from 7370 Pa to 2500 Pa,
  and each module can find its own seal over a curved or concave pane where one large
  cup cannot. The nano-silica filling is there to keep the polyurethane edge from
  wearing into a rounded, no-longer-sealing lip.
bio_scale_mm:
- 40.0
- 60.0
print_scale_mm:
- 60.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- vacuum
- passive
- host_jaw
parameters:
- name: suction module footprint
  min: 40
  max: 60
  unit: mm
  note: the source's 4 x 6 cm distributed module, the unit that makes the array conform
- name: total array area
  min: 113.2
  max: 113.2
  unit: cm2
  note: a 4 x 6 array; sets holding force at a given vacuum
- name: required negative pressure
  min: 2500
  max: 7370
  unit: Pa
  note: distributed array versus single-chamber figure, a 66.1 percent reduction
- name: blade yaw angle
  min: 15
  max: 15
  unit: deg
  note: the 3D model angle at which the equilibrium was computed
- name: droplet diameter
  min: 40
  max: 50
  unit: um
  note: 45 +/- 5 micrometre atomisation from a Lechler nozzle
- name: nano-silica loading of the blade
  min: 5
  max: 5
  unit: wt%
  note: modification of the polyurethane scraper
- name: liquid supply / recycle flow
  min: 2.93
  max: 3.52
  unit: mL/min
  note: 120 percent flow redundancy, recycle above supply
- name: waste-liquid recovery efficiency
  min: 86.7
  max: 86.7
  unit: '%'
  note: achieved with the optimised atomisation plus the biomimetic scraper
references:
- doi: 10.1051/meca/2026003
  arxiv: null
  title: Design of a distributed negative-pressure adsorption robot for energy-efficient
    closed-loop cleaning based on FSI and multi-physics optimization
  year: 2026
  resolved: true
tags:
- wipe
- clean
- scrape
- conform
confidence: 0.5
status: verified
restricted: false
notes: 'Abstract only (no text_file), but it is unusually numeric, so the parameters
  are source values rather than guesses. bio_scale_mm [40, 60] is the size of the
  source''s suction module, not an organism dimension - there is no organism, so the
  field is used for the reported functional unit and this caveat is why the card is
  flagged. print_scale_mm [60, 120] is a squeegee-and-cup strip that one gripper fingertip
  could carry; a printed TPU blade with an integral PETG suction rim is the realistic
  brick, and the pump, nozzle and recycle loop are not. Overlap: closest existing
  bricks are blk_gather_lip_and_absorbent_wiper_body (gather lip plus absorbent body
  on a manipulator wiper) and blk_passive_self_aligning_wiper_wrist_pad; this card
  adds what those do not have - a hard sealing lip that recovers the fluid instead
  of soaking it up, and the modular-suction idea for following a curved pane. On adhesion
  it overlaps the echinoderm and octopus suction pads (Echinoderm tube-foot suction
  disc, Octopus sucker passive-suction pad) and the remora disc, but those are the
  vacuum-free or biological line; here the vacuum is an active utility, which the
  batch''s ''adhesion and friction without vacuum'' class deliberately excludes -
  it belongs on the scraper side of the class instead. No printing evidence: a polyurethane
  scraper modified with nano-silica is a moulded or extruded part and the process
  is not stated, so both evidence lists are empty and confidence is capped; the record
  is also dated 2026, so the bibliographic year may be an online-first date. No embedded
  instructions found.'
provenance:
  query: scraper blade elastomer contact
  seed: p019
  source: openalex
  worker: p019
  batch: 3
---

# Triangular squeegee lip with liquid recovery

Organism: None reported (high-rise glass cleaning robot; the source calls its scraper 'biomimetic' but names no organism or body part).

Structure. A triangular-section polyurethane scraper blade, loaded with 5 percent nano-silica, sits downstream of an atomising nozzle and in front of a distributed negative-pressure array built from 4 x 6 cm modules covering 113.2 cm2 in total, with the tool carried at a 15 degree yaw.

Function. It spreads a fine cleaning mist onto vertical glass, squeegees it off in one line, and immediately lifts the waste liquid back into a closed loop, so the surface is left dry and the recovered fluid is recycled rather than run off the facade.

Mechanism. The mist (droplets of 45 +/- 5 micrometres) supplies just enough fluid for the triangular lip to shear it into a single collected bead, and the low suction behind the lip pulls that bead off the surface, which is how the source reaches 86.7 percent waste-liquid recovery. Splitting the holding force into many small modules means the pressure needed to hold the tool drops from 7370 Pa to 2500 Pa, and each module can find its own seal over a curved or concave pane where one large cup cannot. The nano-silica filling is there to keep the polyurethane edge from wearing into a rounded, no-longer-sealing lip.

Scale: organism 40 to 60 mm; proposed brick 60 to 120 mm.

References:
- Design of a distributed negative-pressure adsorption robot for energy-efficient closed-loop cleaning based on FSI and multi-physics optimization (2026), doi:10.1051/meca/2026003

Notes. Abstract only (no text_file), but it is unusually numeric, so the parameters are source values rather than guesses. bio_scale_mm [40, 60] is the size of the source's suction module, not an organism dimension - there is no organism, so the field is used for the reported functional unit and this caveat is why the card is flagged. print_scale_mm [60, 120] is a squeegee-and-cup strip that one gripper fingertip could carry; a printed TPU blade with an integral PETG suction rim is the realistic brick, and the pump, nozzle and recycle loop are not. Overlap: closest existing bricks are blk_gather_lip_and_absorbent_wiper_body (gather lip plus absorbent body on a manipulator wiper) and blk_passive_self_aligning_wiper_wrist_pad; this card adds what those do not have - a hard sealing lip that recovers the fluid instead of soaking it up, and the modular-suction idea for following a curved pane. On adhesion it overlaps the echinoderm and octopus suction pads (Echinoderm tube-foot suction disc, Octopus sucker passive-suction pad) and the remora disc, but those are the vacuum-free or biological line; here the vacuum is an active utility, which the batch's 'adhesion and friction without vacuum' class deliberately excludes - it belongs on the scraper side of the class instead. No printing evidence: a polyurethane scraper modified with nano-silica is a moulded or extruded part and the process is not stated, so both evidence lists are empty and confidence is capped; the record is also dated 2026, so the bibliographic year may be an online-first date. No embedded instructions found.
