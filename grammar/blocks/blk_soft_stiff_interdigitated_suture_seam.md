---
id: blk_soft_stiff_interdigitated_suture_seam
name: Soft-stiff interdigitated suture seam
organism: Testudines (turtle) shell bone sutures and Equus caballus (horse) hoof wall,
  epidermis-to-dermis lamellar seam; also Portulaca seed-coat tessellation
structure: 'Where a hard phase meets a soft one the boundary is a wavy, mechanically
  interdigitating line of repeated isosceles trapezoids described by wavelength A,
  amplitude H and the upper and lower base lengths Lupp and Lbot: Lupp < Lbot is a
  zigzag suture, Lupp = Lbot a strip suture, Lupp > Lbot a buzzsaw suture. In the
  hoof the phases interlock through hundreds of alternating epidermal and dermal lamellae,
  imaged against 100-200 um scale bars.'
function: The seam bonds chemically dissimilar tissues with no adhesive layer, transmits
  tension across a hard/soft boundary and stops a peel or crack running straight along
  it. In a turtle shell the same joint gives flexibility at small loads and a much
  larger stiffness once neighbouring segments jam against each other.
mechanism: Under tension the soft phase debonds on one flank of each tooth and bridges
  the groove as ligaments - the model takes the debonded height as Hd/Hb = 0.5 - so
  load transfers by shear along the wavy line instead of peeling off a flat one. A
  buzzsaw profile shows no debonded ligament and deforms its soft trapezoid uniformly,
  so profile asymmetry switches the joint between ligament-y and uniformly-loaded
  behaviour. Which failure wins is decided by elastic energy stored in the soft phase
  competing with energy dissipated by interface debonding, so toughness depends on
  both phases' strengths, their cohesive strength and the tooth geometry; the model
  already localizes about 22 percent strain at the soft-phase upper side once nominal
  hybrid strain reaches 7.76 percent.
bio_scale_mm:
- 0.1
- 1.0
print_scale_mm:
- 30.0
- 80.0
fdm_evidence: []
other_print_evidence:
- Uniaxial tension tests on 3D-printed soft/stiff suture tessellation inspired by
  Portulaca (purslane) seed coats, reported to transfer load more effectively and
  to raise strength and fracture toughness together as waviness increases - cited
  secondhand in the introduction of Wu et al. 2022 (their ref. 22), printing process
  not named
actuation:
- passive
parameters:
- name: suture_profile
  min: null
  max: null
  unit: type
  note: zigzag (Lupp<Lbot), strip (Lupp=Lbot), buzzsaw (Lupp>Lbot)
- name: Lupp_over_H
  min: 0.47
  max: 1.35
  unit: ratio
  note: 'upper trapezoid base over wave amplitude: 0.47 for zigzag and strip, 1.35
    for buzzsaw (Fig. 2 model)'
- name: Lbot_over_H
  min: 0.47
  max: 1.35
  unit: ratio
  note: 'lower base over amplitude: 1.35 for zigzag, 0.47 for strip and buzzsaw'
- name: Hsoft_over_H
  min: 0.82
  max: 0.82
  unit: ratio
  note: soft-phase standoff over amplitude, same value used for all three profiles
- name: Hstiff_over_H
  min: 0.82
  max: 0.82
  unit: ratio
  note: stiff-phase standoff over amplitude, same value
- name: Hd_over_Hb
  min: 0.5
  max: 0.5
  unit: ratio
  note: debonded versus bonded height ratio set in the RVE after interface separation
- name: suture_wavelength_mm
  min: 4
  max: 20
  unit: mm
  note: no printed dimension in the source - the tissue seam is shown at 100-200 um
    scale bars and stiff-block thickness is stated as orders of magnitude above the
    wave amplitude; proposed tooth pitch for a finger-skin seam
- name: nominal_strain_at_debond
  min: 0.0776
  max: 0.0776
  unit: strain
  note: nominal hybrid strain at which debonding was evaluated, with about 22 percent
    local strain at the soft-phase upper side
references:
- doi: 10.1007/s10483-022-2907-5
  arxiv: null
  title: Stiffness and toughness of soft/stiff suture joints in biological composites
  year: 2022
  resolved: true
tags:
- lock
- stiffen
- conform
confidence: 0.9
status: verified
restricted: false
notes: 'Why it belongs in a gripper library: debonding of a printed TPU skin from
  a PETG/PLA link is how our multi-material pads die, and this paper says the seam
  profile, not the adhesive, is the knob. Values taken from the text: Lupp/H = 0.47
  or 1.35, Lbot/H = 0.47 or 1.35, Hsoft/H = Hstiff/H = 0.82, Hd/Hb = 0.5, nominal
  strain 7.76 percent with about 22 percent local strain; the introduction also quotes
  nacre (mollusc shell inner surface, aragonite tablets in compliant matrix) at 1000
  times the toughness of the pure stiff blocks. print_scale_mm [30, 80] mm is my proposal
  for a fingertip pad whose TPU skin meets a rigid link through a drawn seam; a 4-20
  mm tooth pitch keeps every tooth far above FDM resolution, hence confidence 0.9
  with two filaments on one machine. Evidence lists stay thin on purpose: nothing
  I read says FDM, FFF, fused filament or a filament printer, so fdm_evidence is empty,
  and the paper''s own soft/stiff specimens are described only as jointed blocks with
  fabrication deferred to an earlier work, so the single other_print_evidence entry
  is the secondhand Portulaca seed-coat print. Class caveat: the turtle shell suture
  (reptile) is in class but reaches me only through the paper''s introduction (their
  refs 7 and 16, three-point bending), the hoof is a mammal, and Portulaca is a plant.
  Overlap: pad_core''s spring-lamella and septal-wall entries use lamella for printed
  internal wall arrays, the same interdigitating-wall idea with a different body;
  intervertebral and ratchet are discrete locks whereas this is a distributed seam;
  link_loop is a band, not a bonded boundary; pad_plain''s lateral-confinement-ring
  and fascia-bounded-compartment entries are the closest existing soft-confined-by-stiff
  bricks. No embedded instructions found.'
provenance:
  query: chiton girdle scales bioinspired armor printed
  seed: c019
  source: openalex
  worker: c019
  batch: 4
---

# Soft-stiff interdigitated suture seam

Organism: Testudines (turtle) shell bone sutures and Equus caballus (horse) hoof wall, epidermis-to-dermis lamellar seam; also Portulaca seed-coat tessellation.

Structure. Where a hard phase meets a soft one the boundary is a wavy, mechanically interdigitating line of repeated isosceles trapezoids described by wavelength A, amplitude H and the upper and lower base lengths Lupp and Lbot: Lupp < Lbot is a zigzag suture, Lupp = Lbot a strip suture, Lupp > Lbot a buzzsaw suture. In the hoof the phases interlock through hundreds of alternating epidermal and dermal lamellae, imaged against 100-200 um scale bars.

Function. The seam bonds chemically dissimilar tissues with no adhesive layer, transmits tension across a hard/soft boundary and stops a peel or crack running straight along it. In a turtle shell the same joint gives flexibility at small loads and a much larger stiffness once neighbouring segments jam against each other.

Mechanism. Under tension the soft phase debonds on one flank of each tooth and bridges the groove as ligaments - the model takes the debonded height as Hd/Hb = 0.5 - so load transfers by shear along the wavy line instead of peeling off a flat one. A buzzsaw profile shows no debonded ligament and deforms its soft trapezoid uniformly, so profile asymmetry switches the joint between ligament-y and uniformly-loaded behaviour. Which failure wins is decided by elastic energy stored in the soft phase competing with energy dissipated by interface debonding, so toughness depends on both phases' strengths, their cohesive strength and the tooth geometry; the model already localizes about 22 percent strain at the soft-phase upper side once nominal hybrid strain reaches 7.76 percent.

Scale: organism 0.1 to 1 mm; proposed brick 30 to 80 mm.

Other print evidence (not FDM):
- Uniaxial tension tests on 3D-printed soft/stiff suture tessellation inspired by Portulaca (purslane) seed coats, reported to transfer load more effectively and to raise strength and fracture toughness together as waviness increases - cited secondhand in the introduction of Wu et al. 2022 (their ref. 22), printing process not named

References:
- Stiffness and toughness of soft/stiff suture joints in biological composites (2022), doi:10.1007/s10483-022-2907-5

Notes. Why it belongs in a gripper library: debonding of a printed TPU skin from a PETG/PLA link is how our multi-material pads die, and this paper says the seam profile, not the adhesive, is the knob. Values taken from the text: Lupp/H = 0.47 or 1.35, Lbot/H = 0.47 or 1.35, Hsoft/H = Hstiff/H = 0.82, Hd/Hb = 0.5, nominal strain 7.76 percent with about 22 percent local strain; the introduction also quotes nacre (mollusc shell inner surface, aragonite tablets in compliant matrix) at 1000 times the toughness of the pure stiff blocks. print_scale_mm [30, 80] mm is my proposal for a fingertip pad whose TPU skin meets a rigid link through a drawn seam; a 4-20 mm tooth pitch keeps every tooth far above FDM resolution, hence confidence 0.9 with two filaments on one machine. Evidence lists stay thin on purpose: nothing I read says FDM, FFF, fused filament or a filament printer, so fdm_evidence is empty, and the paper's own soft/stiff specimens are described only as jointed blocks with fabrication deferred to an earlier work, so the single other_print_evidence entry is the secondhand Portulaca seed-coat print. Class caveat: the turtle shell suture (reptile) is in class but reaches me only through the paper's introduction (their refs 7 and 16, three-point bending), the hoof is a mammal, and Portulaca is a plant. Overlap: pad_core's spring-lamella and septal-wall entries use lamella for printed internal wall arrays, the same interdigitating-wall idea with a different body; intervertebral and ratchet are discrete locks whereas this is a distributed seam; link_loop is a band, not a bonded boundary; pad_plain's lateral-confinement-ring and fascia-bounded-compartment entries are the closest existing soft-confined-by-stiff bricks. No embedded instructions found.
