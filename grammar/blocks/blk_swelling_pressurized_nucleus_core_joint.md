---
id: blk_swelling_pressurized_nucleus_core_joint
name: Swelling-pressurized nucleus core joint
organism: 'Mammalia (vertebrate intervertebral disc: human, rabbit, pig, mouse)'
structure: A hydrated gel core, the nucleus pulposus, whose negatively charged glycosaminoglycans
  draw cations and water into it, confined by two cartilaginous endplates and the
  circumferential annulus fibrosus around it.
function: The confined, swollen gel pressurizes the joint so it spreads and dissipates
  axial load during motion instead of transmitting it straight to bone. Losing water
  and glycosaminoglycan with maturation and ageing leaves the tissue less pressurized
  and more rigid.
mechanism: 'The gel would swell but cannot, so the constraint shell holds it under
  hydrostatic pressure and the joint bends by moving fluid and straining the shell
  rather than by bending a solid beam. When the pressure is lost the load path converts:
  the shell takes compression and the endplates take bending, which raises bending
  stiffness and is what the source blames for annulus tearing and endplate fracture.
  A brick copy is a soft printed or cast chamber core inside a near-inextensible sleeve
  with two end caps, where the pressure state - and so the compliance - is set by
  how far the core is swollen or filled against the shell.'
bio_scale_mm:
- 5.0
- 40.0
print_scale_mm:
- 12.0
- 40.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- tendon
- hydraulic
parameters:
- name: core_fill_pct
  min: 60
  max: 110
  unit: '%'
  note: core volume against chamber volume; above 100 pre-pressurizes the joint. Proposed
    - no source here gives a number
- name: shell_wall_mm
  min: 0.8
  max: 3.0
  unit: mm
  note: annulus analogue; sets burst resistance and bending stiffness
- name: shell_fibre_angle_deg
  min: 0
  max: 90
  unit: deg
  note: orientation of the constraining fibres in the printed sleeve, circumferential
    carrying the hoop load; angle not reported in these sources
- name: endcap_void_pct
  min: 0
  max: 90
  unit: '%'
  note: 'lattice fraction of the end plates: open lets fluid redistribute (soft, rate-dependent),
    closed seals the chamber'
- name: chamber_height_mm
  min: 2
  max: 10
  unit: mm
  note: one disc in a finger chain
- name: segment_od_mm
  min: 10
  max: 35
  unit: mm
  note: vertebral ring diameter the shell and caps clamp
- name: core_hardness
  min: 20
  max: 95
  unit: Shore A
  note: cast-in elastomer surrogate for the hydrated gel
references:
- doi: 10.3389/fcell.2021.780749
  arxiv: null
  title: Notochordal Cell-Based Treatment Strategies and Their Potential in Intervertebral
    Disc Regeneration
  year: 2022
  resolved: true
- doi: 10.18419/opus-319
  arxiv: null
  title: An extended biphasic description of the inhomogeneous and anisotropic intervertebral
    disc
  year: 2009
  resolved: true
- doi: 10.22203/ecm.v036a17
  arxiv: null
  title: 'Osmosensing, osmosignalling and inflammation: how intervertebral disc cells
    respond to altered osmolarity'
  year: 2018
  resolved: true
- doi: 10.4414/smw.2012.13598
  arxiv: null
  title: Intervertebral disc regeneration or repair with biomaterials and stem cell
    therapy – feasible or fiction?
  year: 2012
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
confidence: 0.55
status: verified
restricted: false
notes: 'Bach et al. 2022 (full text read, lines on osmotic water draw, swelling restricted
  by endplates and annulus pressurizing the disc, and the degenerate load conversion
  to annulus compression and endplate bending) is the mechanism reference; Karajan
  2009 supports the biphasic fixed-charge/pore-fluid description; Sadowska 2018 supports
  osmotic imbalance changing the tissue state (abstract only); Chan and Gantenbein
  2012 is cited for the design warning that a hydrogel trades load-bearing capacity
  against biocompatibility, hence the recommendation of a TPU chamber with a cast
  elastomer core rather than a real gel; Guarino 2012 read in full but its fetched
  portion is generic hydrogel chemistry with no disc geometry, used here only for
  swelling ratio and pore/density control of stiffness. No printed version exists
  in this seed, so both evidence lists are empty. Print scale chosen as one disc between
  12 and 40 mm segment OD. Overlap: function matches bricks jamming_string and intervertebral
  (switch a joint between compliant and stiff), and the hydrostatic route matches
  log_spiral/taper; the new content is the pressure-level knob plus the documented
  failure mode of losing it. Promotion risk: criterion 2 excludes pneumatics and hydraulics,
  so the tendon-loaded sleeve (axial tension tightens the hoop constraint, substituting
  for swelling pressure) is the route to develop; that tendon route is my inference,
  not a source statement. Sources report no millimetre dimensions, so both scale fields
  are estimates.'
provenance:
  query: vertebrate intervertebral disc stiffness bending
  seed: s048
  source: openalex
  worker: s048
  batch: 1
---

# Swelling-pressurized nucleus core joint

Organism: Mammalia (vertebrate intervertebral disc: human, rabbit, pig, mouse).

Structure. A hydrated gel core, the nucleus pulposus, whose negatively charged glycosaminoglycans draw cations and water into it, confined by two cartilaginous endplates and the circumferential annulus fibrosus around it.

Function. The confined, swollen gel pressurizes the joint so it spreads and dissipates axial load during motion instead of transmitting it straight to bone. Losing water and glycosaminoglycan with maturation and ageing leaves the tissue less pressurized and more rigid.

Mechanism. The gel would swell but cannot, so the constraint shell holds it under hydrostatic pressure and the joint bends by moving fluid and straining the shell rather than by bending a solid beam. When the pressure is lost the load path converts: the shell takes compression and the endplates take bending, which raises bending stiffness and is what the source blames for annulus tearing and endplate fracture. A brick copy is a soft printed or cast chamber core inside a near-inextensible sleeve with two end caps, where the pressure state - and so the compliance - is set by how far the core is swollen or filled against the shell.

Scale: organism 5 to 40 mm; proposed brick 12 to 40 mm.

References:
- Notochordal Cell-Based Treatment Strategies and Their Potential in Intervertebral Disc Regeneration (2022), doi:10.3389/fcell.2021.780749
- An extended biphasic description of the inhomogeneous and anisotropic intervertebral disc (2009), doi:10.18419/opus-319
- Osmosensing, osmosignalling and inflammation: how intervertebral disc cells respond to altered osmolarity (2018), doi:10.22203/ecm.v036a17
- Intervertebral disc regeneration or repair with biomaterials and stem cell therapy – feasible or fiction? (2012), doi:10.4414/smw.2012.13598
- Hydrogel-Based Platforms for the Regeneration of Osteochondral Tissue and Intervertebral Disc (2012), doi:10.3390/polym4031590

Notes. Bach et al. 2022 (full text read, lines on osmotic water draw, swelling restricted by endplates and annulus pressurizing the disc, and the degenerate load conversion to annulus compression and endplate bending) is the mechanism reference; Karajan 2009 supports the biphasic fixed-charge/pore-fluid description; Sadowska 2018 supports osmotic imbalance changing the tissue state (abstract only); Chan and Gantenbein 2012 is cited for the design warning that a hydrogel trades load-bearing capacity against biocompatibility, hence the recommendation of a TPU chamber with a cast elastomer core rather than a real gel; Guarino 2012 read in full but its fetched portion is generic hydrogel chemistry with no disc geometry, used here only for swelling ratio and pore/density control of stiffness. No printed version exists in this seed, so both evidence lists are empty. Print scale chosen as one disc between 12 and 40 mm segment OD. Overlap: function matches bricks jamming_string and intervertebral (switch a joint between compliant and stiff), and the hydrostatic route matches log_spiral/taper; the new content is the pressure-level knob plus the documented failure mode of losing it. Promotion risk: criterion 2 excludes pneumatics and hydraulics, so the tendon-loaded sleeve (axial tension tightens the hoop constraint, substituting for swelling pressure) is the route to develop; that tendon route is my inference, not a source statement. Sources report no millimetre dimensions, so both scale fields are estimates.
