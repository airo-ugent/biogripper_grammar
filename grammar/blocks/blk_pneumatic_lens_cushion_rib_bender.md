---
id: blk_pneumatic_lens_cushion_rib_bender
name: Pneumatic lens-cushion rib bender
organism: 'Aldrovanda vesiculosa (waterwheel plant), mid-rib; realised as the flectofold
  element (device part: lens-shaped pneumatic cushion between panel and stiff backer)'
structure: A stiff rib band is backed by an airtight lens-shaped cushion and a rigid
  back-part, with the panel anchored to the backer only through sliding connections.
  The cushion outline matches the rib footprint rather than extending under the flaps.
function: It bends the rib on command, and that bend is what drives the two hinged
  flaps. In the biological model an equivalent distributed water-pressure change in
  the mid-rib does the same work.
mechanism: Inflation applies a uniformly distributed pressure over the whole rib footprint,
  so the rib is curved as a band instead of being pulled at a point. The sliding mounts
  let the panel ends travel as the rib arcs, so the frame does not fight the bend,
  and the lens footprint keeps stress concentrations out of both rib and hinge zone.
bio_scale_mm:
- 4.0
- 12.0
print_scale_mm:
- 40.0
- 140.0
fdm_evidence: []
other_print_evidence: []
actuation:
- pneumatic
- hydraulic
parameters:
- name: cushion_to_rib_width_ratio
  min: 0.8
  max: 1.0
  unit: ratio
  note: 'source: the cushion ''fits the dimensions of the stiffer mid-rib'' to spread
    the load'
- name: cushion_length_mm
  min: 35
  max: 120
  unit: mm
  note: proposed rib length for one finger segment
- name: cushion_closed_height_mm
  min: 2
  max: 8
  unit: mm
  note: proposed gap that becomes the rib arc when inflated
- name: actuation_pressure_kPa
  min: 5
  max: 60
  unit: kPa
  note: proposed; the source says only that the airbag fabric withstands high pressures
    and the pressure is regulated by light conditions or user preference
- name: slide_allowance_mm
  min: 3
  max: 15
  unit: mm
  note: proposed travel at the movable connections that compensate the bending displacement
- name: backer_thickness_mm
  min: 3
  max: 8
  unit: mm
  note: proposed stiff back-part, printable in PETG or PLA against a TPU cushion
references:
- doi: 10.52842/conf.acadia.2016.270
  arxiv: null
  title: Bio-Inspired Kinetic Curved-Line Folding for Architectural Applications
  year: 2016
  resolved: true
tags:
- wrap
- conform
- grasp
- stiffen
confidence: 0.45
status: verified
restricted: false
notes: 'Separated from the fold-geometry card because it is the actuator interface:
  distributed surface pressure on a rib plus a sliding mount, which the library has
  no brick for (the actuator family is only coupler, host_jaw, spool). Reported in
  the source but not numeric: pneumatic actuation simulated as uniformly distributed
  pressure on the mid-rib; prototype cushion is lens-shaped, laminated airtight airbag
  fabric, fixed between component and stiffer back-part; movable connections slide
  along the substructure. NO FDM EVIDENCE and no print of any kind in the source (fabric
  laminated onto GFRP), so both evidence lists are empty; a printed version would
  be a TPU pocket welded over a PETG rib, and airtightness of the seam is the main
  risk behind the 0.45 confidence. bio_scale_mm repeated from the trap (source gives
  no rib dimensions). No measured pressure, force or displacement values exist in
  the text.'
provenance:
  query: Aldrovanda inspired compliant mechanism
  seed: c002
  source: s2
  worker: c002
  batch: 4
---

# Pneumatic lens-cushion rib bender

Organism: Aldrovanda vesiculosa (waterwheel plant), mid-rib; realised as the flectofold element (device part: lens-shaped pneumatic cushion between panel and stiff backer).

Structure. A stiff rib band is backed by an airtight lens-shaped cushion and a rigid back-part, with the panel anchored to the backer only through sliding connections. The cushion outline matches the rib footprint rather than extending under the flaps.

Function. It bends the rib on command, and that bend is what drives the two hinged flaps. In the biological model an equivalent distributed water-pressure change in the mid-rib does the same work.

Mechanism. Inflation applies a uniformly distributed pressure over the whole rib footprint, so the rib is curved as a band instead of being pulled at a point. The sliding mounts let the panel ends travel as the rib arcs, so the frame does not fight the bend, and the lens footprint keeps stress concentrations out of both rib and hinge zone.

Scale: organism 4 to 12 mm; proposed brick 40 to 140 mm.

References:
- Bio-Inspired Kinetic Curved-Line Folding for Architectural Applications (2016), doi:10.52842/conf.acadia.2016.270

Notes. Separated from the fold-geometry card because it is the actuator interface: distributed surface pressure on a rib plus a sliding mount, which the library has no brick for (the actuator family is only coupler, host_jaw, spool). Reported in the source but not numeric: pneumatic actuation simulated as uniformly distributed pressure on the mid-rib; prototype cushion is lens-shaped, laminated airtight airbag fabric, fixed between component and stiffer back-part; movable connections slide along the substructure. NO FDM EVIDENCE and no print of any kind in the source (fabric laminated onto GFRP), so both evidence lists are empty; a printed version would be a TPU pocket welded over a PETG rib, and airtightness of the seam is the main risk behind the 0.45 confidence. bio_scale_mm repeated from the trap (source gives no rib dimensions). No measured pressure, force or displacement values exist in the text.
