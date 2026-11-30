---
id: blk_roughness_cutoff_mushroom_contact_pad
name: Roughness-cutoff mushroom contact pad
organism: Chrysomelidae (leaf beetles), male tarsal mushroom-shaped adhesive setae;
  tested as the artificial replica (MSAMS)
structure: A hexagonal array of short pillars, about 100 µm tall, each ending in a
  thin flared circular plate roughly 50 µm across, so the plates cover 43-48 per cent
  of the apparent area. The array is a skin about 0.3-0.9 mm thick cast in one piece
  onto a supporting elastomer film, with the polymer at about 3 MPa Young's modulus.
function: Lets the beetle attach and detach repeatedly on smooth plant and glass-like
  surfaces with almost no preload, and the same geometry gives the artificial pad
  a pull-off force up to about 40 times that of a smooth patch of the same polymer.
mechanism: 'Adhesion comes from van der Waals contact plus a flared rim that traps
  the detachment crack, so a peel front has to start inside the contact rather than
  at its edge. That geometry makes the pad far less sensitive to counterface roughness
  than a smooth surface, but only up to a limit: above a critical integrated roughness
  Ri (built from asperity density, summit radius and asperity-height scatter, not
  from Ra) neither the structured nor the smooth patch attaches at all. The cutoff
  is set by whether the plates can still seat flat on asperity summits.'
bio_scale_mm:
- 0.05
- 2.0
print_scale_mm:
- 20.0
- 45.0
fdm_evidence: []
other_print_evidence:
- 'not a print: replica-cast polyvinylsiloxane (PVS) poured into a holed template
  at room temperature, tape about 0.3 mm thick, made by Gottlieb binder GmbH (Kasem
  & Varenberg 2013)'
- 'not a print: epoxy counterfaces cast by two-step moulding of 12 replicated surfaces,
  so only topography varied (Kasem & Varenberg 2013)'
- PVS discs of 2 mm diameter, structured and smooth, cast from the same microstructured
  tape (Heepe et al. 2010)
actuation:
- passive
- host_jaw
parameters:
- name: contact_element_height_um
  min: 100
  max: 100
  unit: um
  note: as fabricated in the sources; ~100x finer than a 0.4 mm FDM nozzle can place
- name: contact_plate_diameter_um
  min: 50
  max: 50
  unit: um
  note: terminal flared plate
- name: contact_plate_areal_fraction_pct
  min: 43
  max: 48
  unit: '%'
  note: Heepe 2010 gives 43, Kasem 2013 gives 48
- name: counterface_Ra_um
  min: 0.193
  max: 4.363
  unit: um
  note: 12 epoxy replicas, from microscope slide to office table; Ra alone did NOT
    predict adhesion
- name: asperity_height_sd_um
  min: 2.01
  max: 10.327
  unit: um
  note: sigma_s, one of the three inputs of the integrative roughness parameter Ri
- name: asperity_summit_radius_um
  min: 7.651
  max: 24.554
  unit: um
  note: beta; adhesion rises with larger summit radius and lower height scatter
- name: structured_to_smooth_pulloff_ratio
  min: 0
  max: 44.6
  unit: ratio
  note: measured 0-217 mN structured vs 0-48 mN smooth; ratio collapses to nothing
    past the roughness cutoff
- name: printed_element_height_mm
  min: 1
  max: 3
  unit: mm
  note: my proposal for a TPU version at printable scale, not a source value
- name: printed_cap_diameter_mm
  min: 0.8
  max: 3
  unit: mm
  note: my proposal; the overhanging cap is what survives bridging without support
    in TPU
references:
- doi: 10.1098/rsif.2013.0620
  arxiv: null
  title: Effect of counterface roughness on adhesion of mushroom-shaped microstructure
  year: 2013
  resolved: true
- doi: 10.1098/rsif.2010.0420
  arxiv: null
  title: Suction component in adhesion of mushroom-shaped microstructure
  year: 2010
  resolved: true
tags:
- adhere
- conform
- grasp
- wipe
confidence: 0.25
status: verified
restricted: false
notes: 'Overlap: refines blk_beetle_mushroom_shaped_fibrillar_pad (the basic pad)
  and sits beside blk_necked_mushroom_contact_tilt_tolerance, but adds the missing
  counterface rule - neither geometry nor material buys adhesion on a rough surface.
  That is a qualification rule for the whole adhesion class: a mushroom pad brick
  is worth engaging only on glass, glazed tile, stainless or lacquered panels, and
  should be rejected for painted wall, wood, plaster or dusty grout, where pad_plain
  / pad_bristle bricks take over. NO FDM EVIDENCE in this seed: every source replica-casts
  PVS or polyurethane in a template. FDM cannot place a 50 µm plate on a 100 µm pillar;
  at 0.4 mm nozzle scale the same shape keeps the conformability, the crack-trapping
  rim and the mechanical keying, but loses the van der Waals term, so confidence is
  capped. print_scale_mm [20,45] chosen as one replaceable fingertip contact patch
  that mounts to the existing pad/tip interface; the element sizes in parameters are
  my own upscaling, flagged as such. Also relevant: the thesis hit Ko 2020 (Scholarworks@UNIST)
  proposes modulus-tunable mushroom arrays that conform at low modulus then recover
  stiffness to carry load - appealing crossover with the stiffness-switching class,
  but the hit record carries no DOI or arXiv id, so it cannot be cited under our reference
  rule and no card is built on it. Fetched texts contained no embedded instructions.'
provenance:
  query: mushroom-shaped microstructure adhesion
  seed: g024
  source: openalex
  worker: g024
  batch: 3
---

# Roughness-cutoff mushroom contact pad

Organism: Chrysomelidae (leaf beetles), male tarsal mushroom-shaped adhesive setae; tested as the artificial replica (MSAMS).

Structure. A hexagonal array of short pillars, about 100 µm tall, each ending in a thin flared circular plate roughly 50 µm across, so the plates cover 43-48 per cent of the apparent area. The array is a skin about 0.3-0.9 mm thick cast in one piece onto a supporting elastomer film, with the polymer at about 3 MPa Young's modulus.

Function. Lets the beetle attach and detach repeatedly on smooth plant and glass-like surfaces with almost no preload, and the same geometry gives the artificial pad a pull-off force up to about 40 times that of a smooth patch of the same polymer.

Mechanism. Adhesion comes from van der Waals contact plus a flared rim that traps the detachment crack, so a peel front has to start inside the contact rather than at its edge. That geometry makes the pad far less sensitive to counterface roughness than a smooth surface, but only up to a limit: above a critical integrated roughness Ri (built from asperity density, summit radius and asperity-height scatter, not from Ra) neither the structured nor the smooth patch attaches at all. The cutoff is set by whether the plates can still seat flat on asperity summits.

Scale: organism 0.05 to 2 mm; proposed brick 20 to 45 mm.

Other print evidence (not FDM):
- not a print: replica-cast polyvinylsiloxane (PVS) poured into a holed template at room temperature, tape about 0.3 mm thick, made by Gottlieb binder GmbH (Kasem & Varenberg 2013)
- not a print: epoxy counterfaces cast by two-step moulding of 12 replicated surfaces, so only topography varied (Kasem & Varenberg 2013)
- PVS discs of 2 mm diameter, structured and smooth, cast from the same microstructured tape (Heepe et al. 2010)

References:
- Effect of counterface roughness on adhesion of mushroom-shaped microstructure (2013), doi:10.1098/rsif.2013.0620
- Suction component in adhesion of mushroom-shaped microstructure (2010), doi:10.1098/rsif.2010.0420

Notes. Overlap: refines blk_beetle_mushroom_shaped_fibrillar_pad (the basic pad) and sits beside blk_necked_mushroom_contact_tilt_tolerance, but adds the missing counterface rule - neither geometry nor material buys adhesion on a rough surface. That is a qualification rule for the whole adhesion class: a mushroom pad brick is worth engaging only on glass, glazed tile, stainless or lacquered panels, and should be rejected for painted wall, wood, plaster or dusty grout, where pad_plain / pad_bristle bricks take over. NO FDM EVIDENCE in this seed: every source replica-casts PVS or polyurethane in a template. FDM cannot place a 50 µm plate on a 100 µm pillar; at 0.4 mm nozzle scale the same shape keeps the conformability, the crack-trapping rim and the mechanical keying, but loses the van der Waals term, so confidence is capped. print_scale_mm [20,45] chosen as one replaceable fingertip contact patch that mounts to the existing pad/tip interface; the element sizes in parameters are my own upscaling, flagged as such. Also relevant: the thesis hit Ko 2020 (Scholarworks@UNIST) proposes modulus-tunable mushroom arrays that conform at low modulus then recover stiffness to carry load - appealing crossover with the stiffness-switching class, but the hit record carries no DOI or arXiv id, so it cannot be cited under our reference rule and no card is built on it. Fetched texts contained no embedded instructions.
