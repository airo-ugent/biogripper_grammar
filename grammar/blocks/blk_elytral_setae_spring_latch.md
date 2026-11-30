---
id: blk_elytral_setae_spring_latch
name: Elytral setae spring latch
organism: Coccinella septempunctata (seven-spot ladybird)
structure: Micro-CT and SEM show two rows of setae along the internal edges of the
  coupling where the paired elytra meet; the same cuticle is pierced one-to-one by
  pore canals each carrying a surface seta spaced about 30 µm, and the hollow honeycomb
  columns tying the two cuticular skins also top out in setae.
function: 'The setae are elastically deformed while the elytra are locked, so the
  closed coupling is a loaded spring that helps throw the covers open: the elytra
  open within 3 ms in the initial phase at 66.49 +/- 21.29 rad/s, and the released
  strain energy supplies about 40% of the power needed.'
mechanism: Closing drives the mating edges past each other so the setal rows are squashed
  sideways, storing bending energy distributed along the whole seam instead of at
  one catch. When the catch slips, that stored energy dumps into rotation of the covers,
  giving a fast release from a low distributed actuation force. The lock itself is
  geometric (overlapping edges); the setae do double duty as spring and as the friction
  that holds the seam shut.
bio_scale_mm:
- 5.0
- 8.0
print_scale_mm:
- 30.0
- 70.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: setal rows in the coupling
  min: 2
  max: 2
  unit: rows
  note: Two rows on the internal edges of the elytra coupling, Yuan 2022
- name: setal pitch (bio)
  min: 30
  max: 30
  unit: um
  note: From Du & Hao 2018 on C. septempunctata elytral surface setae, not measured
    on the coupling edge
- name: share of deployment power from stored strain
  min: 40
  max: 40
  unit: '%'
  note: Elastic potential energy in the compressed setae, Yuan 2022
- name: muscle power deficit
  min: 30
  max: 30
  unit: '%'
  note: Elytral muscles produce only 70% of the power required to initiate deployment,
    Yuan 2022
- name: initial opening time
  min: 3
  max: 3
  unit: ms
  note: Yuan 2022 kinematics
- name: peak angular velocity
  min: 45.2
  max: 87.8
  unit: rad/s
  note: 66.49 +/- 21.29 rad/s reported; min/max are mean -/+ SD
- name: printed bristle length
  min: 2
  max: 6
  unit: mm
  note: 'Proposal: TPU cantilevers that print monolithically and survive repeated
    latching'
- name: printed bristle diameter
  min: 0.4
  max: 1.2
  unit: mm
  note: 'Proposal: 13-40x the 30 um bio pitch, to stay above nozzle resolution'
references:
- doi: 10.1242/jeb.244343
  arxiv: null
  title: 'Inside the coupling of ladybird beetle elytra: elastic setae can facilitate
    swift deployment'
  year: 2022
  resolved: true
- doi: 10.3390/nano8090667
  arxiv: null
  title: Investigation on Microstructure of Beetle Elytra and Energy Absorption Properties
    of Bio-Inspired Honeycomb Thin-Walled Structure under Axial Dynamic Crushing
  year: 2018
  resolved: true
tags:
- lock
- capture
- brush
confidence: 0.7
status: verified
restricted: false
notes: 'A latch that also ejects: useful as the release that pops a fouled fingertip
  cover or drops captured debris. No printed analogue in these sources. bio_scale_mm
  [5, 8] mm is my estimate for a C. septempunctata elytron - neither paper reports
  appendage length (Du & Hao give only cuticle thicknesses in µm). print_scale_mm
  = a latched finger shell or fingertip cowl. Only the abstract of jeb.244343 was
  available (no text_file), so setal stiffness and interference are absent; the 30
  µm pitch is borrowed from the same species'' outer surface and is flagged as such.'
provenance:
  query: beetle elytra locking microstructure
  seed: s021
  source: openalex
  worker: s021
  batch: 1
---

# Elytral setae spring latch

Organism: Coccinella septempunctata (seven-spot ladybird).

Structure. Micro-CT and SEM show two rows of setae along the internal edges of the coupling where the paired elytra meet; the same cuticle is pierced one-to-one by pore canals each carrying a surface seta spaced about 30 µm, and the hollow honeycomb columns tying the two cuticular skins also top out in setae.

Function. The setae are elastically deformed while the elytra are locked, so the closed coupling is a loaded spring that helps throw the covers open: the elytra open within 3 ms in the initial phase at 66.49 +/- 21.29 rad/s, and the released strain energy supplies about 40% of the power needed.

Mechanism. Closing drives the mating edges past each other so the setal rows are squashed sideways, storing bending energy distributed along the whole seam instead of at one catch. When the catch slips, that stored energy dumps into rotation of the covers, giving a fast release from a low distributed actuation force. The lock itself is geometric (overlapping edges); the setae do double duty as spring and as the friction that holds the seam shut.

Scale: organism 5 to 8 mm; proposed brick 30 to 70 mm.

References:
- Inside the coupling of ladybird beetle elytra: elastic setae can facilitate swift deployment (2022), doi:10.1242/jeb.244343
- Investigation on Microstructure of Beetle Elytra and Energy Absorption Properties of Bio-Inspired Honeycomb Thin-Walled Structure under Axial Dynamic Crushing (2018), doi:10.3390/nano8090667

Notes. A latch that also ejects: useful as the release that pops a fouled fingertip cover or drops captured debris. No printed analogue in these sources. bio_scale_mm [5, 8] mm is my estimate for a C. septempunctata elytron - neither paper reports appendage length (Du & Hao give only cuticle thicknesses in µm). print_scale_mm = a latched finger shell or fingertip cowl. Only the abstract of jeb.244343 was available (no text_file), so setal stiffness and interference are absent; the 30 µm pitch is borrowed from the same species' outer surface and is flagged as such.
