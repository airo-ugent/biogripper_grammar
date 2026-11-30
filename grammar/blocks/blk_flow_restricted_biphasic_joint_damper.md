---
id: blk_flow_restricted_biphasic_joint_damper
name: Flow-restricted biphasic joint damper
organism: Mammalia (human lumbar intervertebral disc)
structure: 'The disc read as a two-phase material: an extracellular-matrix skeleton
  carrying fixed negative charges, saturated by a pore fluid of water with dissolved
  anions and cations, closed by the permeable endplates and the annulus.'
function: It is strongly dissipative, so the joint damps shocks and its stiffness
  depends on how fast it is loaded. Slow creep lets fluid redistribute and the joint
  gives; a fast bend finds the fluid trapped and the joint resists.
mechanism: Loading drives pore fluid through the fine matrix, and the friction of
  that flow, plus the osmotic hold of the fixed charges on the water, is what dissipates
  the energy. The flow rate is set by the permeability of the path, so a brick copy
  is a fluid chamber whose internal flow is throttled by a printed narrow channel,
  a labyrinth, or a printed porous plug between two chambers or across an end cap.
  Fast deflection of the finger pressurizes the leading chamber and the joint holds;
  slow deflection drains it and the pad conforms to the surface.
bio_scale_mm:
- 5.0
- 40.0
print_scale_mm:
- 12.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- hydraulic
parameters:
- name: throttle_width_mm
  min: 0.4
  max: 2.0
  unit: mm
  note: single-channel width of the printed flow restriction; start at 2-3 perimeters
    on a 0.4 mm nozzle
- name: throttle_length_mm
  min: 5
  max: 60
  unit: mm
  note: total flow path length; longer path means slower drainage and a longer time
    constant
- name: chamber_volume_mm3
  min: 200
  max: 5000
  unit: mm^3
  note: fluid volume per joint, sets how much displacement the throttle can absorb
- name: plug_void_pct
  min: 10
  max: 80
  unit: '%'
  note: lattice fraction of a printed porous plug as the alternative restriction;
    Guarino 2012 ties porous-gel stiffness to pore size and gel density
- name: plug_thickness_mm
  min: 1
  max: 6
  unit: mm
  note: plug thickness along the flow direction
- name: chamber_wall_mm
  min: 0.4
  max: 2.0
  unit: mm
  note: wall thickness of the chamber faces; thin walls let the chamber change volume
    under load and soften the response
references:
- doi: 10.18419/opus-319
  arxiv: null
  title: An extended biphasic description of the inhomogeneous and anisotropic intervertebral
    disc
  year: 2009
  resolved: true
- doi: 10.3389/fcell.2021.780749
  arxiv: null
  title: Notochordal Cell-Based Treatment Strategies and Their Potential in Intervertebral
    Disc Regeneration
  year: 2022
  resolved: true
- doi: 10.3390/polym4031590
  arxiv: null
  title: Hydrogel-Based Platforms for the Regeneration of Osteochondral Tissue and
    Intervertebral Disc
  year: 2012
  resolved: true
tags:
- stiffen
- conform
- wipe
confidence: 0.45
status: verified
restricted: false
notes: 'Rate-dependent stiffening rather than a pressure level, so it is a different
  knob from the swelling-pressurized core card and a curator may merge the two into
  one fluid-core family. Karajan 2009 (abstract read) is the mechanism source for
  the two-phase, fixed-charge, strongly dissipative description; Bach 2022 for the
  confined hydrated gel and its permeable endplates; Guarino 2012 for pore size and
  gel density setting the mechanical properties of a porous gel. A separate un-citable
  source, Jennifer N. Jackson 2005, ''Mechanical Properties Of The Intervertebral
  Disc As An Estimator Of Postmortem Interval'' (no DOI in the hit set), ran cyclic
  conditioning, compression and stress-relaxation on intact single human and pig discs
  - useful only as evidence that the relaxation behaviour is measurable on a one-joint
  coupon. Main risk, and the reason for 0.45: FDM TPU walls are diffusively leaky
  and seam porosity is likely, so a sealed fluid chamber with a calibrated throttle
  probably needs a printed chamber inside a cast silicone pocket, or a tubing loop
  with a printed restrictor, and the source gives no permeability or time-constant
  numbers to size it. Hydraulic actuation is recorded truthfully but nothing pumps
  here - once filled and sealed the brick is passive damping, which should be how
  it is judged against criterion 2. Print scale chosen as a wrist-or-finger joint
  at 12-45 mm; no dimension is reported by any source, so bio_scale_mm is my estimate
  for a lumbar disc.'
provenance:
  query: vertebrate intervertebral disc stiffness bending
  seed: s048
  source: openalex
  worker: s048
  batch: 1
---

# Flow-restricted biphasic joint damper

Organism: Mammalia (human lumbar intervertebral disc).

Structure. The disc read as a two-phase material: an extracellular-matrix skeleton carrying fixed negative charges, saturated by a pore fluid of water with dissolved anions and cations, closed by the permeable endplates and the annulus.

Function. It is strongly dissipative, so the joint damps shocks and its stiffness depends on how fast it is loaded. Slow creep lets fluid redistribute and the joint gives; a fast bend finds the fluid trapped and the joint resists.

Mechanism. Loading drives pore fluid through the fine matrix, and the friction of that flow, plus the osmotic hold of the fixed charges on the water, is what dissipates the energy. The flow rate is set by the permeability of the path, so a brick copy is a fluid chamber whose internal flow is throttled by a printed narrow channel, a labyrinth, or a printed porous plug between two chambers or across an end cap. Fast deflection of the finger pressurizes the leading chamber and the joint holds; slow deflection drains it and the pad conforms to the surface.

Scale: organism 5 to 40 mm; proposed brick 12 to 45 mm.

References:
- An extended biphasic description of the inhomogeneous and anisotropic intervertebral disc (2009), doi:10.18419/opus-319
- Notochordal Cell-Based Treatment Strategies and Their Potential in Intervertebral Disc Regeneration (2022), doi:10.3389/fcell.2021.780749
- Hydrogel-Based Platforms for the Regeneration of Osteochondral Tissue and Intervertebral Disc (2012), doi:10.3390/polym4031590

Notes. Rate-dependent stiffening rather than a pressure level, so it is a different knob from the swelling-pressurized core card and a curator may merge the two into one fluid-core family. Karajan 2009 (abstract read) is the mechanism source for the two-phase, fixed-charge, strongly dissipative description; Bach 2022 for the confined hydrated gel and its permeable endplates; Guarino 2012 for pore size and gel density setting the mechanical properties of a porous gel. A separate un-citable source, Jennifer N. Jackson 2005, 'Mechanical Properties Of The Intervertebral Disc As An Estimator Of Postmortem Interval' (no DOI in the hit set), ran cyclic conditioning, compression and stress-relaxation on intact single human and pig discs - useful only as evidence that the relaxation behaviour is measurable on a one-joint coupon. Main risk, and the reason for 0.45: FDM TPU walls are diffusively leaky and seam porosity is likely, so a sealed fluid chamber with a calibrated throttle probably needs a printed chamber inside a cast silicone pocket, or a tubing loop with a printed restrictor, and the source gives no permeability or time-constant numbers to size it. Hydraulic actuation is recorded truthfully but nothing pumps here - once filled and sealed the brick is passive damping, which should be how it is judged against criterion 2. Print scale chosen as a wrist-or-finger joint at 12-45 mm; no dimension is reported by any source, so bio_scale_mm is my estimate for a lumbar disc.
