---
id: blk_thin_lipid_film_intermolecular_adhesion
name: Thin lipid film intermolecular adhesion
organism: Coccinella septempunctata (seven-spotted ladybird beetle)
structure: 'The setal terminals do not touch the substrate directly: cryo-SEM of pads
  on gold-palladium coated glass shows a secretion meniscus 370-2000 nm thick at the
  proximal edge of each contact and about 100 nm at the distal edge, yet the layer
  under the terminal''s actual contact face is thinner than 10-20 nm, since 9.3 nm
  and 19.4 nm AuPd markers still stand proud of it. The fluid is lipid, with 9-methylheptacosane
  as its main component, and the four terminal types (pointed, lanceolate, discoid
  in males only, spatulate) leave different amounts of it.'
function: Gives traction of 3.0-11.9 mN on smooth plates depending on substrate and
  sex, strongest on polystyrene and weakest on methacrylate resin, and lets the beetle
  walk vertically and upside down; the same film wets and cleans the contact and keeps
  the resilin-rich tips hydrated so they stay soft.
mechanism: 'Measured force scales with the work of adhesion and specifically with
  the square root of the dispersive component of substrate surface free energy, with
  no effect from the polar component, i.e. van der Waals contact across a film too
  thin to carry a capillary meniscus; a PDMS pillar control reproduced the same split,
  linear with work of adhesion when dry and linear with Laplace pressure when oiled.
  Where the film is thicker proximally the meniscus is weaker, so the joint always
  starts to break at the trailing edge and runs forward as a peel. Film supply is
  self-limiting: a large secretion volume lowers adhesion, and attachment peaks at
  60 percent relative humidity, falling at 15 and 99 percent.'
bio_scale_mm:
- 0.76
- 1.26
print_scale_mm:
- 30.0
- 60.0
fdm_evidence: []
other_print_evidence:
- PDMS microstructure of thin plates on top of pillars, pull-off tested dry and under
  a paraffin-oil layer, fabrication process not stated (likely moulding, not printing),
  Hosoda 2021
actuation:
- passive
- host_jaw
parameters:
- name: contact_film_thickness_nm
  min: 10
  max: 20
  unit: nm
  note: upper bound on the fluid layer directly under the contact face; sets the intermolecular
    regime
- name: distal_meniscus_thickness_nm
  min: 50
  max: 100
  unit: nm
  note: thin leading-side film, roughly 40 times the Laplace pull of the proximal
    side
- name: proximal_meniscus_thickness_nm
  min: 370
  max: 2000
  unit: nm
  note: thick trailing-side film where detachment initiates
- name: printed_skin_thickness_mm
  min: 1.0
  max: 3.0
  unit: mm
  note: 'my substitute for the fluid film''s job: a thin printed elastomer membrane
    that conforms to the adherend'
- name: printed_pad_diameter_mm
  min: 20
  max: 60
  unit: mm
  note: fingertip skin scale for a cobot gripper; no printed version in these sources
- name: printed_surface_finish_mm
  min: 0.05
  max: 0.2
  unit: mm
  note: 'my requirement: layer lines must stay below the asperity scale that would
    hold the pad off the surface'
- name: substrate_surface_free_energy_mN_per_m
  min: 25
  max: 65
  unit: mN/m
  note: natural substrates; glass 50.5-52.0 with dispersive part only 15.9-18.6, so
    grip is best on waxy or oily low-polar surfaces
- name: optimum_relative_humidity_percent
  min: 60
  max: 60
  unit: '%'
  note: attachment measured at 15, 60 and 99 percent RH; both extremes were significantly
    worse
references:
- doi: 10.1038/s41598-021-87383-9
  arxiv: null
  title: Evidence for intermolecular forces involved in ladybird beetle tarsal setae
    adhesion
  year: 2021
  resolved: true
- doi: 10.3762/bjnano.7.123
  arxiv: null
  title: Influence of ambient humidity on the attachment ability of ladybird beetles
    (Coccinella septempunctata)
  year: 2016
  resolved: true
- doi: 10.1038/ncomms2576
  arxiv: null
  title: Evidence for a material gradient in the adhesive tarsal setae of the ladybird
    beetle Coccinella septempunctata
  year: 2013
  resolved: true
- doi: 10.1080/00222938300770481
  arxiv: null
  title: The adherence of beetle tarsal setae to glass
  year: 1983
  resolved: true
tags:
- adhere
- wipe
- clean
- conform
confidence: 0.65
status: verified
restricted: false
notes: 'The non-vacuum adhesion lesson for the gripper: a soft, smooth, dry elastomer
  skin gets its grip from intermolecular contact and actually prefers high-dispersive
  (waxy, oily, greasy) surfaces, which is exactly what this gripper cleans; peel-release
  is programmed by making one edge mechanically different. Closest existing brick
  is pad_plain (currently biology: none) - this card supplies the biological justification
  plus the surface-energy and humidity limits for it, and no printed precedent was
  found. Doubt 1: Heepe 2016 reads the same beetle''s adhesion as capillarity of an
  oily secretion while Hosoda 2021 argues intermolecular forces dominate; they are
  in tension and I flag it rather than pick a side. Doubt 2: none of the reported
  film thicknesses (10-2000 nm) are printable, so the brick can only copy the consequence
  (thin compliant skin, asymmetric trailing edge) not the fluid. Doubt 3: TPU printed
  at 0.1-0.3 mm layer height will not reach the biological contact finish without
  post-processing.'
provenance:
  query: beetle tarsal setae attachment
  seed: s115
  source: openalex
  worker: s115
  batch: 1
---

# Thin lipid film intermolecular adhesion

Organism: Coccinella septempunctata (seven-spotted ladybird beetle).

Structure. The setal terminals do not touch the substrate directly: cryo-SEM of pads on gold-palladium coated glass shows a secretion meniscus 370-2000 nm thick at the proximal edge of each contact and about 100 nm at the distal edge, yet the layer under the terminal's actual contact face is thinner than 10-20 nm, since 9.3 nm and 19.4 nm AuPd markers still stand proud of it. The fluid is lipid, with 9-methylheptacosane as its main component, and the four terminal types (pointed, lanceolate, discoid in males only, spatulate) leave different amounts of it.

Function. Gives traction of 3.0-11.9 mN on smooth plates depending on substrate and sex, strongest on polystyrene and weakest on methacrylate resin, and lets the beetle walk vertically and upside down; the same film wets and cleans the contact and keeps the resilin-rich tips hydrated so they stay soft.

Mechanism. Measured force scales with the work of adhesion and specifically with the square root of the dispersive component of substrate surface free energy, with no effect from the polar component, i.e. van der Waals contact across a film too thin to carry a capillary meniscus; a PDMS pillar control reproduced the same split, linear with work of adhesion when dry and linear with Laplace pressure when oiled. Where the film is thicker proximally the meniscus is weaker, so the joint always starts to break at the trailing edge and runs forward as a peel. Film supply is self-limiting: a large secretion volume lowers adhesion, and attachment peaks at 60 percent relative humidity, falling at 15 and 99 percent.

Scale: organism 0.76 to 1.26 mm; proposed brick 30 to 60 mm.

Other print evidence (not FDM):
- PDMS microstructure of thin plates on top of pillars, pull-off tested dry and under a paraffin-oil layer, fabrication process not stated (likely moulding, not printing), Hosoda 2021

References:
- Evidence for intermolecular forces involved in ladybird beetle tarsal setae adhesion (2021), doi:10.1038/s41598-021-87383-9
- Influence of ambient humidity on the attachment ability of ladybird beetles (Coccinella septempunctata) (2016), doi:10.3762/bjnano.7.123
- Evidence for a material gradient in the adhesive tarsal setae of the ladybird beetle Coccinella septempunctata (2013), doi:10.1038/ncomms2576
- The adherence of beetle tarsal setae to glass (1983), doi:10.1080/00222938300770481

Notes. The non-vacuum adhesion lesson for the gripper: a soft, smooth, dry elastomer skin gets its grip from intermolecular contact and actually prefers high-dispersive (waxy, oily, greasy) surfaces, which is exactly what this gripper cleans; peel-release is programmed by making one edge mechanically different. Closest existing brick is pad_plain (currently biology: none) - this card supplies the biological justification plus the surface-energy and humidity limits for it, and no printed precedent was found. Doubt 1: Heepe 2016 reads the same beetle's adhesion as capillarity of an oily secretion while Hosoda 2021 argues intermolecular forces dominate; they are in tension and I flag it rather than pick a side. Doubt 2: none of the reported film thicknesses (10-2000 nm) are printable, so the brick can only copy the consequence (thin compliant skin, asymmetric trailing edge) not the fluid. Doubt 3: TPU printed at 0.1-0.3 mm layer height will not reach the biological contact finish without post-processing.
