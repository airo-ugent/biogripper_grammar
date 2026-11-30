---
id: blk_grass_awn_retrose_barb_one_way_anchor
name: Grass awn retrose-barb one-way anchor
organism: Avena / Triticum (wild wheat and other Poaceae awns)
structure: The awn is the stiff bristle carried on the tip of a grass floret; its
  surface is made up of cells and hairs that all lean backward toward the base, so
  the shaft is smooth in one direction and toothed in the other. Ma 2018 calls these
  'asymmetric plant microstructures' and treats them as the source of the awn's friction
  anisotropy.
function: It lets the seed slide easily forward into a crevice, fleece or soil gap
  but strongly resists being pulled back out, so the seed anchors where it lands and
  its dispersal is steered rather than left to chance. The same relief also rectifies
  oscillatory sliding into net one-way transport, which is how Ma 2018's version carries
  cargo.
mechanism: 'A directional friction ratchet: each backward-tilted compliant barb is
  driven head-on and bites when the shaft is dragged toward its tip, and lies flat
  and clears the counter-surface when dragged the other way, so the coefficient of
  friction is very different by direction. Ma 2018 shows polymer microactuators carrying
  3D-printed asymmetric microrelieves develop strong friction anisotropy and controllable
  motion inside remotely stretched cylindrical tubes, i.e. the effect survives substrate
  stretch and works on bores.'
bio_scale_mm:
- 20.0
- 80.0
print_scale_mm:
- 15.0
- 60.0
fdm_evidence: []
other_print_evidence:
- Asymmetric polymer microrelief microactuators that rectify sliding and transport
  cargo in stretched cylindrical tubes, process stated only as '3D printed', Ma 2018
- Review listing the wheat awn among bioinspired structures reproduced by 3D printing,
  process mixed, Wang 2020
actuation:
- passive
- host_jaw
- other
parameters:
- name: barb rake angle from shaft axis
  min: 10
  max: 45
  unit: deg
  note: not quantified in any source read; the sign of the tilt sets which way is
    easy and which way anchors
- name: barb / microrelief height
  min: 0.4
  max: 3
  unit: mm
  note: no source value; 0.4 mm is near the floor for a 0.4 mm nozzle, the plant's
    own barbs are far smaller and are lost at print scale
- name: barb pitch along the strip
  min: 0.8
  max: 6
  unit: mm
  note: proposed; controls how many barbs share one engaged cloth loop or substrate
    asperity
- name: barb tip radius
  min: 0.2
  max: 1
  unit: mm
  note: proposed; blunt tips survive scraping duty but dig less into smooth surfaces
- name: anchored patch length
  min: 10
  max: 60
  unit: mm
  note: fingertip-strip span, our choice; Ma 2018's reliefs are micro-scale
- name: substrate pre-strain
  min: 0
  max: 50
  unit: percent
  note: Ma 2018 measures the anisotropy on remotely stretched tubes, so stretch is
    a live control knob for a printed pad on a soft finger
- name: target bore diameter
  min: 20
  max: 100
  unit: mm
  note: for the in-pipe variant implied by Ma 2018's tube tests; diameters not stated
    in the abstract
references:
- doi: 10.1002/smll.201802931
  arxiv: null
  title: Bioinspired 3D Printed Locomotion Devices Based on Anisotropic Friction
  year: 2018
  resolved: true
- doi: 10.24874/ti.2109.01.26.03
  arxiv: null
  title: 3D Printed Biomimetic Interfaces with Anisotropic Friction and Functional
    Surface Design
  year: 2026
  resolved: true
- doi: 10.3389/fmats.2020.00286
  arxiv: null
  title: Recent Progress in 3D Printing of Bioinspired Structures
  year: 2020
  resolved: true
tags:
- adhere
- lock
- wipe
- clean
- reach
confidence: 0.7
status: verified
restricted: false
notes: 'New for the library: there is no Poaceae-awn brick. Closest relatives are
  blk_backward_raked_setae_anchor_band (earthworm chaetae), blk_porcupine_quill_retrose_barb_array,
  blk_elytral_microtrichia_directional and blk_one_way_compliant_fingertip_edge -
  all one-way ratchets, but animal or engineered, and none brings the stretched-bore
  result. What this card adds beyond them is Ma 2018''s printed asymmetric relief
  plus its measured behaviour under stretch and inside tubes, which maps directly
  onto cleaning the inside of pipes and bores. Print scale chosen as a 15-60 mm fingertip
  strip because the barbs must be scaled roughly 10x above the plant''s own to clear
  an FDM nozzle; the anchor then needs a cloth or rough counter-surface, not glass.
  CAVEAT: no source in this seed names a filament process, so fdm_evidence is empty
  and this card alone does not satisfy the class gate. The 20-80 mm awn size is my
  estimate - none of the three sources gives millimetres. Hossain 2026 is a review
  and its awn statement is a one-line aside, not a measurement.'
provenance:
  query: bioinspired anisotropic friction surface 3D printed
  seed: g021
  source: openalex
  worker: g021
  batch: 3
---

# Grass awn retrose-barb one-way anchor

Organism: Avena / Triticum (wild wheat and other Poaceae awns).

Structure. The awn is the stiff bristle carried on the tip of a grass floret; its surface is made up of cells and hairs that all lean backward toward the base, so the shaft is smooth in one direction and toothed in the other. Ma 2018 calls these 'asymmetric plant microstructures' and treats them as the source of the awn's friction anisotropy.

Function. It lets the seed slide easily forward into a crevice, fleece or soil gap but strongly resists being pulled back out, so the seed anchors where it lands and its dispersal is steered rather than left to chance. The same relief also rectifies oscillatory sliding into net one-way transport, which is how Ma 2018's version carries cargo.

Mechanism. A directional friction ratchet: each backward-tilted compliant barb is driven head-on and bites when the shaft is dragged toward its tip, and lies flat and clears the counter-surface when dragged the other way, so the coefficient of friction is very different by direction. Ma 2018 shows polymer microactuators carrying 3D-printed asymmetric microrelieves develop strong friction anisotropy and controllable motion inside remotely stretched cylindrical tubes, i.e. the effect survives substrate stretch and works on bores.

Scale: organism 20 to 80 mm; proposed brick 15 to 60 mm.

Other print evidence (not FDM):
- Asymmetric polymer microrelief microactuators that rectify sliding and transport cargo in stretched cylindrical tubes, process stated only as '3D printed', Ma 2018
- Review listing the wheat awn among bioinspired structures reproduced by 3D printing, process mixed, Wang 2020

References:
- Bioinspired 3D Printed Locomotion Devices Based on Anisotropic Friction (2018), doi:10.1002/smll.201802931
- 3D Printed Biomimetic Interfaces with Anisotropic Friction and Functional Surface Design (2026), doi:10.24874/ti.2109.01.26.03
- Recent Progress in 3D Printing of Bioinspired Structures (2020), doi:10.3389/fmats.2020.00286

Notes. New for the library: there is no Poaceae-awn brick. Closest relatives are blk_backward_raked_setae_anchor_band (earthworm chaetae), blk_porcupine_quill_retrose_barb_array, blk_elytral_microtrichia_directional and blk_one_way_compliant_fingertip_edge - all one-way ratchets, but animal or engineered, and none brings the stretched-bore result. What this card adds beyond them is Ma 2018's printed asymmetric relief plus its measured behaviour under stretch and inside tubes, which maps directly onto cleaning the inside of pipes and bores. Print scale chosen as a 15-60 mm fingertip strip because the barbs must be scaled roughly 10x above the plant's own to clear an FDM nozzle; the anchor then needs a cloth or rough counter-surface, not glass. CAVEAT: no source in this seed names a filament process, so fdm_evidence is empty and this card alone does not satisfy the class gate. The 20-80 mm awn size is my estimate - none of the three sources gives millimetres. Hossain 2026 is a review and its awn statement is a one-line aside, not a measurement.
