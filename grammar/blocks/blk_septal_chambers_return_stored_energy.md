---
id: blk_septal_chambers_return_stored_energy
name: Septal chambers return stored energy
organism: Homo sapiens (human subcalcaneal heel fat pad, and flap tissue replacing
  it)
structure: Collagen-rich fibrous septa run from the skin to the periosteum of the
  calcaneus and close the closely packed fat cells into large sealed compartments.
  Muscle or fasciocutaneous flaps moved onto the weight-bearing heel carry fat and
  skin but none of this chamber mesh, which shows up on ultrasound as missing septal
  echoes.
function: The chambered pad attenuates the impact peak of heel strike and gives part
  of the energy back as elastic recoil in push-off; the reconstructed pads could not,
  and the authors link that shortfall to shock-induced discomfort and ulceration.
mechanism: Compressing fat inside a closed cell puts the wall into tension, so most
  of the deformation is recoverable and only 23.4% of the work in a load-unload cycle
  leaves as heat. Unchambered flap tissue of similar thickness, stiffness and compressibility
  instead flows, and dissipated 53.7% with a visibly poor rebound on the unloading
  curve. The intact pad's load-displacement slope also steepens in three successive
  phases, so the stiffness profile is programmed by chamber geometry rather than by
  a single modulus.
bio_scale_mm:
- 14.6
- 18.4
print_scale_mm:
- 5.0
- 12.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: energy dissipation ratio per cycle
  min: 23.4
  max: 53.7
  unit: '%'
  note: Wang 1999, intact chambered side vs flap side of the same patients (p = 0.003);
    use the low value as the recoil target for a closed-cell print
- name: unloaded pad thickness
  min: 14.6
  max: 18.4
  unit: mm
  note: mean reconstructed vs uninjured, difference not significant (p = 0.142), which
    is what makes the recoil difference structural
- name: elastic modulus Ep
  min: 1.04
  max: 1.23
  unit: kg/cm^2
  note: peak pressure over peak displacement fraction; about 102-121 kPa
- name: test pressure ceiling
  min: 0.6
  max: 0.6
  unit: kg/cm^2
  note: about 59 kPa, reached in 0.5 kg steps to a 3 kg maximum over a 5 cm2 probe
- name: compressibility index
  min: 46.2
  max: 58.6
  unit: '%'
  note: intact vs reconstructed; the flaps were softer and more compressible yet functionally
    worse
- name: loading rate
  min: 0.6
  max: 0.6
  unit: mm/s
  note: probe cranked at 0.0006 m/s, about 5 s per measurement step; quasi-static
- name: stiffening phases in the loading curve
  min: 3
  max: 3
  unit: count
  note: slope steepens three times, so no single modulus describes the pad
references:
- doi: 10.1302/0301-620x.81b2.9056
  arxiv: null
  title: Mechanical properties of heel pads reconstructed with flaps
  year: 1999
  resolved: true
tags:
- wipe
- stiffen
- scrape
- conform
confidence: 0.6
status: verified
restricted: false
notes: 'Overlaps blk_septal_strain_stiffening_heel_fat_pad (merged, which is about
  the stiffening half of the same septal mesh) and blk_heel_pad_closed_cell_septal_mesh
  / blk_paw_pad_trilayer_hydrostatic_cushion (geometry). The new content is the clinical
  natural experiment that separates damping from recoil, with numbers: two pads on
  the same person, matched thickness and stiffness, one with chambers and one without,
  differing only in loop-area energy loss and rebound, plus a protocol (load-unload
  loop area over loading-curve area) a printed pad can actually be measured against.
  Doubt: Wang quotes in vitro isolated-pad tests at about 30% energy loss against
  their 23.4% in vivo, so the intact figure depends on septal pre-tension from living
  tissue; a monolithic TPU print will not hit stiffness and recoil at once, so treat
  23% as a wall-dominated design target, not a fill-level one. print_scale_mm is the
  pad brick through-thickness, scaled from the 14.6-18.4 mm human pad to a cobot fingertip;
  no source printed one.'
provenance:
  query: heel pad adipose chambers
  seed: rz003
  source: openalex
  worker: rz003
  batch: 3
---

# Septal chambers return stored energy

Organism: Homo sapiens (human subcalcaneal heel fat pad, and flap tissue replacing it).

Structure. Collagen-rich fibrous septa run from the skin to the periosteum of the calcaneus and close the closely packed fat cells into large sealed compartments. Muscle or fasciocutaneous flaps moved onto the weight-bearing heel carry fat and skin but none of this chamber mesh, which shows up on ultrasound as missing septal echoes.

Function. The chambered pad attenuates the impact peak of heel strike and gives part of the energy back as elastic recoil in push-off; the reconstructed pads could not, and the authors link that shortfall to shock-induced discomfort and ulceration.

Mechanism. Compressing fat inside a closed cell puts the wall into tension, so most of the deformation is recoverable and only 23.4% of the work in a load-unload cycle leaves as heat. Unchambered flap tissue of similar thickness, stiffness and compressibility instead flows, and dissipated 53.7% with a visibly poor rebound on the unloading curve. The intact pad's load-displacement slope also steepens in three successive phases, so the stiffness profile is programmed by chamber geometry rather than by a single modulus.

Scale: organism 14.6 to 18.4 mm; proposed brick 5 to 12 mm.

References:
- Mechanical properties of heel pads reconstructed with flaps (1999), doi:10.1302/0301-620x.81b2.9056

Notes. Overlaps blk_septal_strain_stiffening_heel_fat_pad (merged, which is about the stiffening half of the same septal mesh) and blk_heel_pad_closed_cell_septal_mesh / blk_paw_pad_trilayer_hydrostatic_cushion (geometry). The new content is the clinical natural experiment that separates damping from recoil, with numbers: two pads on the same person, matched thickness and stiffness, one with chambers and one without, differing only in loop-area energy loss and rebound, plus a protocol (load-unload loop area over loading-curve area) a printed pad can actually be measured against. Doubt: Wang quotes in vitro isolated-pad tests at about 30% energy loss against their 23.4% in vivo, so the intact figure depends on septal pre-tension from living tissue; a monolithic TPU print will not hit stiffness and recoil at once, so treat 23% as a wall-dominated design target, not a fill-level one. print_scale_mm is the pad brick through-thickness, scaled from the 14.6-18.4 mm human pad to a cobot fingertip; no source printed one.
