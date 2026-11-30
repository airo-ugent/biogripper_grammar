---
id: blk_grooved_peristome_cone_self_sheds
name: Grooved peristome cone self-sheds deposits
organism: Nepenthes (pitcher plant) peristome grooves drawn out onto a cone; the cited
  design also borrows a bird beak
structure: 'A cone with asymmetric grooves running from the wide base to the narrow
  apex, graded in width along the taper, plus micropores distributed over the surface:
  the peristome lane made radial instead of a ring.'
function: The grooves keep a continuous liquid film flowing up the cone and sweep
  dissolved solids out of the wetted zone, so scale appears only near the apex where
  the film runs out, and detaches there on its own instead of caking the texture.
mechanism: Liquid film thickness varies along the grooves, so the capillary pumping
  is strongest where the film is thinnest and the flow keeps driving ions laterally;
  deposits are therefore confined to one small hot end that runs dry first, where
  the crust debonds. The grooved cone with surface micropores reached 1.72 kg per
  m2 per h against 1.07 for a flat absorber of the same material in 3.5 wt% NaCl,
  and 2.63 kg per m2 per h at over 96 percent energy efficiency in 25 wt% brine; a
  companion evaporator combining fish gill filaments with peristome-mimetic grooved
  microcavities reports 2.53 kg per m2 per h at 99.3 percent efficiency, 2.11 in 25.0
  wt% NaCl and no salt crystallising after long-term use.
bio_scale_mm:
- 0.05
- 0.4
print_scale_mm:
- 25.0
- 60.0
fdm_evidence: []
other_print_evidence:
- Peristome-and-beak inspired cone with asymmetric grooves and surface micropores,
  DLP printing of polyacrylate UV-curable resin with carbon nanotubes and sodium-citrate
  pore former, then oxygen-plasma post-treatment, as reported in the Tijing 2021 review
- Tree-inspired cone Janus absorber 3D printed from ASA copolymer with apex angles
  of 30 to 90 deg, process unstated in the Tijing 2021 review so not counted as FDM
- All-in-one box evaporator and hydratable cellulose woodpile printed by extrusion
  or direct-ink writing (aqueous inks, not filament), Tijing 2021 review
actuation:
- passive
parameters:
- name: apex_angle_deg
  min: 30
  max: 90
  unit: deg
  note: the design range the review reports for 3D-printed cone absorbers
- name: cone_length_mm
  min: 25
  max: 60
  unit: mm
  note: brick proposal for a tapered scoop tip; the review gives no cone size
- name: base_diameter_mm
  min: 20
  max: 45
  unit: mm
  note: brick proposal matched to a fingertip envelope; not source-reported
- name: groove_pitch_mm
  min: 0.8
  max: 2.0
  unit: mm
  note: not quantified in the review; chosen so a 0.4 mm nozzle can lay radial grooves
    on a taper
- name: groove_depth_mm
  min: 0.2
  max: 1.0
  unit: mm
  note: not quantified; grading along the taper is the functional feature, not the
    depth
references:
- doi: 10.26877/asset.v3i1.8367
  arxiv: null
  title: '3D-Printed Absorbers for Solar-Driven Interfacial Water Evaporation: A Mini-Review'
  year: 2021
  resolved: true
- doi: 10.1002/adfm.202300318
  arxiv: null
  title: A Bionic-Gill 3D Hydrogel Evaporator with Multidirectional Crossflow Salt
    Mitigation and Aquaculture Applications
  year: 2023
  resolved: true
- doi: 10.1038/s41545-026-00607-1
  arxiv: null
  title: Recent advances in bioinspired 3D printed surface architectures for enhanced
    condensation and fog harvesting
  year: 2026
  resolved: true
tags:
- clean
- wipe
- reach
confidence: 0.35
status: verified
restricted: false
notes: 'The numbers are evaporation fluxes, absorptivity (about 99.80 percent over
  200 to 2200 nm for the ASA cone, stable 1.713 kg per m2 per h for 14 days in 3.5
  wt% NaCl) and energy efficiency; none is a removal force, and no source measures
  the load needed to detach a dried crust, only that it was easily detached. So the
  transferable claim is narrow and needs its own test: a graded radial groove field
  with a deliberately thin-film dry end concentrates deposited detergent, limescale
  and grit at one small land where it spalls off, instead of sealing a whole bristle
  or tread pattern. That makes it an anti-clogging companion for pad_bristle and pad_tread
  rather than a brick that grips or brushes anything. The review also states that
  absorber structures do not need high resolution (micro to mm is enough) and that
  material extrusion, i.e. FDM, is one of the most common routes with a thermoplastic,
  but no peristome part in this seed is printed by FDM with a named filament, so fdm_evidence
  stays empty and the ASA cone sits in other_print_evidence. Print scale 25 to 60
  mm chosen as a tapered scoop that reaches into a concave surface; the grooves are
  printable, the micropores are not reproducible in TPU, PETG or PLA.'
provenance:
  query: pitcher plant peristome 3D printed
  seed: c008
  source: openalex
  worker: c008
  batch: 4
---

# Grooved peristome cone self-sheds deposits

Organism: Nepenthes (pitcher plant) peristome grooves drawn out onto a cone; the cited design also borrows a bird beak.

Structure. A cone with asymmetric grooves running from the wide base to the narrow apex, graded in width along the taper, plus micropores distributed over the surface: the peristome lane made radial instead of a ring.

Function. The grooves keep a continuous liquid film flowing up the cone and sweep dissolved solids out of the wetted zone, so scale appears only near the apex where the film runs out, and detaches there on its own instead of caking the texture.

Mechanism. Liquid film thickness varies along the grooves, so the capillary pumping is strongest where the film is thinnest and the flow keeps driving ions laterally; deposits are therefore confined to one small hot end that runs dry first, where the crust debonds. The grooved cone with surface micropores reached 1.72 kg per m2 per h against 1.07 for a flat absorber of the same material in 3.5 wt% NaCl, and 2.63 kg per m2 per h at over 96 percent energy efficiency in 25 wt% brine; a companion evaporator combining fish gill filaments with peristome-mimetic grooved microcavities reports 2.53 kg per m2 per h at 99.3 percent efficiency, 2.11 in 25.0 wt% NaCl and no salt crystallising after long-term use.

Scale: organism 0.05 to 0.4 mm; proposed brick 25 to 60 mm.

Other print evidence (not FDM):
- Peristome-and-beak inspired cone with asymmetric grooves and surface micropores, DLP printing of polyacrylate UV-curable resin with carbon nanotubes and sodium-citrate pore former, then oxygen-plasma post-treatment, as reported in the Tijing 2021 review
- Tree-inspired cone Janus absorber 3D printed from ASA copolymer with apex angles of 30 to 90 deg, process unstated in the Tijing 2021 review so not counted as FDM
- All-in-one box evaporator and hydratable cellulose woodpile printed by extrusion or direct-ink writing (aqueous inks, not filament), Tijing 2021 review

References:
- 3D-Printed Absorbers for Solar-Driven Interfacial Water Evaporation: A Mini-Review (2021), doi:10.26877/asset.v3i1.8367
- A Bionic-Gill 3D Hydrogel Evaporator with Multidirectional Crossflow Salt Mitigation and Aquaculture Applications (2023), doi:10.1002/adfm.202300318
- Recent advances in bioinspired 3D printed surface architectures for enhanced condensation and fog harvesting (2026), doi:10.1038/s41545-026-00607-1

Notes. The numbers are evaporation fluxes, absorptivity (about 99.80 percent over 200 to 2200 nm for the ASA cone, stable 1.713 kg per m2 per h for 14 days in 3.5 wt% NaCl) and energy efficiency; none is a removal force, and no source measures the load needed to detach a dried crust, only that it was easily detached. So the transferable claim is narrow and needs its own test: a graded radial groove field with a deliberately thin-film dry end concentrates deposited detergent, limescale and grit at one small land where it spalls off, instead of sealing a whole bristle or tread pattern. That makes it an anti-clogging companion for pad_bristle and pad_tread rather than a brick that grips or brushes anything. The review also states that absorber structures do not need high resolution (micro to mm is enough) and that material extrusion, i.e. FDM, is one of the most common routes with a thermoplastic, but no peristome part in this seed is printed by FDM with a named filament, so fdm_evidence stays empty and the ASA cone sits in other_print_evidence. Print scale 25 to 60 mm chosen as a tapered scoop that reaches into a concave surface; the grooves are printable, the micropores are not reproducible in TPU, PETG or PLA.
