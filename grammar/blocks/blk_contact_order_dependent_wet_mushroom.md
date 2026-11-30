---
id: blk_contact_order_dependent_wet_mushroom
name: Contact-order-dependent wet mushroom adhesion
organism: Chrysomelidae (leaf beetles), tarsal mushroom-shaped setae; measured on
  the artificial replica underwater and in oil
structure: A dense field of plate-tipped pillars standing on a thin supporting film,
  with open gaps between elements that can hold either air or liquid when the pad
  is lowered into a wet surface.
function: Determines how much of the pad's attachment survives a wet or oiled cleaning
  task, and in which order the water and the contact should be applied. With an entrapped
  air layer the pull-off is higher than in air; fully flooded it drops to about half.
mechanism: 'Detaching a plate traps the liquid inclusions in its contact and puts
  them under tension, and microcavitation is visible at 54,000-100,000 fps, but the
  pull-off force still falls to about 50 per cent of the dry value - so cavitation
  is not what makes the wet pad stick. The strong underwater case is an air layer
  held in the gaps between elements, which means a dry-made-then-submerged contact
  (about 55 per cent of dry) beats a contact formed underwater (about 50 per cent,
  and as low as 25 per cent in one run). An oil film is different again: the microstructured
  surface out-adheres both the smooth control and its own dry state, and keeps fluid
  on its elements after detachment.'
bio_scale_mm:
- 0.05
- 2.0
print_scale_mm:
- 20.0
- 45.0
fdm_evidence: []
other_print_evidence:
- 'not a print: individual MSAMSs cut from a replica-cast PVS microstructured tape
  with a supporting film about 900 µm thick (Heepe et al. 2014)'
- 'not a print: MSAMS replica-cast polymer arrays tested submerged and in oil (Kizilkan
  et al. 2013; Kovalev et al. 2012)'
- 'unstated process: the same mushroom geometry described as having reached large-scale
  industrial production (Kizilkan et al. 2013)'
actuation:
- passive
- host_jaw
parameters:
- name: wet_to_dry_pulloff_fraction
  min: 0.25
  max: 0.55
  unit: ratio
  note: about 0.55 when contact is made dry then submerged, about 0.50 when made underwater,
    0.25 worst case
- name: individual_element_pulloff_uN
  min: 490
  max: 570
  unit: uN
  note: median dry pull-off of single elements, two samples
- name: pull_off_rate_um_s
  min: 10
  max: 10
  unit: um/s
  note: single-element test; slow enough that the viscous sealing-leak effect of Heepe
    2010 is minimal
- name: support_film_thickness_mm
  min: 0.9
  max: 0.9
  unit: mm
  note: backing film behind the element field
- name: vdw_reduction_with_water_layer_pct
  min: 86
  max: 86
  unit: '%'
  note: expected loss of the van der Waals term if a thin water film separates the
    contact (Heepe 2014)
- name: printed_element_pitch_mm
  min: 1.5
  max: 5
  unit: mm
  note: 'my proposal: the gap volume is what retains an air layer under spray'
- name: printed_backing_thickness_mm
  min: 1
  max: 4
  unit: mm
  note: scaled from the 0.3-0.9 mm cast film; also the drainage layer
- name: drain_groove_depth_mm
  min: 0.6
  max: 2
  unit: mm
  note: my proposal, not a source value - the knob for pushing fluid out of the contact
    before loading
references:
- doi: 10.3762/bjnano.5.103
  arxiv: null
  title: Direct observation of microcavitation in underwater adhesion of mushroom-shaped
    adhesive microstructure
  year: 2014
  resolved: true
- doi: 10.1039/9781849737135-00065
  arxiv: null
  title: 'Underwater Adhesion of Mushroom‐shaped Adhesive Microstructure: An Air‐entrapment
    Effect'
  year: 2013
  resolved: true
- doi: 10.1039/c2sm25431j
  arxiv: null
  title: Wet versus dry adhesion of biomimetic mushroom-shaped microstructures
  year: 2012
  resolved: true
tags:
- adhere
- wipe
- clean
- conform
confidence: 0.3
status: verified
restricted: false
notes: 'Overlap: this is the quantitative companion to blk_air_entrapping_underwater_mushroom_array
  and blk_oil_retaining_mushroom_microstructure; it does not add a printed mechanism
  but adds the ORDER effect (press dry, then wet beats press while wet) plus the pull-off
  fractions, which is what a wet-wiping brick actually needs. Only Kizilkan 2013 and
  Kovalev 2012 abstracts were seen (no full text), so their numbers stay qualitative;
  the 55/50/25 per cent figures and the 490-570 µN element forces are from the Beilstein
  full text. Cavitation is explicitly ruled out as the source of enhanced underwater
  adhesion, so do not design a brick around a cavitation sucker. No FDM evidence in
  this seed: all three sources use replica-cast PVS/polyurethane, so a printed TPU
  version cannot reproduce van der Waals adhesion at all underwater and the realistic
  target is air retention plus drainage under a spray - a wettable friction pad rather
  than an adhesive. print_scale_mm [20,45] = fingertip pad with an open-gap element
  field.'
provenance:
  query: mushroom-shaped microstructure adhesion
  seed: g024
  source: openalex
  worker: g024
  batch: 3
---

# Contact-order-dependent wet mushroom adhesion

Organism: Chrysomelidae (leaf beetles), tarsal mushroom-shaped setae; measured on the artificial replica underwater and in oil.

Structure. A dense field of plate-tipped pillars standing on a thin supporting film, with open gaps between elements that can hold either air or liquid when the pad is lowered into a wet surface.

Function. Determines how much of the pad's attachment survives a wet or oiled cleaning task, and in which order the water and the contact should be applied. With an entrapped air layer the pull-off is higher than in air; fully flooded it drops to about half.

Mechanism. Detaching a plate traps the liquid inclusions in its contact and puts them under tension, and microcavitation is visible at 54,000-100,000 fps, but the pull-off force still falls to about 50 per cent of the dry value - so cavitation is not what makes the wet pad stick. The strong underwater case is an air layer held in the gaps between elements, which means a dry-made-then-submerged contact (about 55 per cent of dry) beats a contact formed underwater (about 50 per cent, and as low as 25 per cent in one run). An oil film is different again: the microstructured surface out-adheres both the smooth control and its own dry state, and keeps fluid on its elements after detachment.

Scale: organism 0.05 to 2 mm; proposed brick 20 to 45 mm.

Other print evidence (not FDM):
- not a print: individual MSAMSs cut from a replica-cast PVS microstructured tape with a supporting film about 900 µm thick (Heepe et al. 2014)
- not a print: MSAMS replica-cast polymer arrays tested submerged and in oil (Kizilkan et al. 2013; Kovalev et al. 2012)
- unstated process: the same mushroom geometry described as having reached large-scale industrial production (Kizilkan et al. 2013)

References:
- Direct observation of microcavitation in underwater adhesion of mushroom-shaped adhesive microstructure (2014), doi:10.3762/bjnano.5.103
- Underwater Adhesion of Mushroom‐shaped Adhesive Microstructure: An Air‐entrapment Effect (2013), doi:10.1039/9781849737135-00065
- Wet versus dry adhesion of biomimetic mushroom-shaped microstructures (2012), doi:10.1039/c2sm25431j

Notes. Overlap: this is the quantitative companion to blk_air_entrapping_underwater_mushroom_array and blk_oil_retaining_mushroom_microstructure; it does not add a printed mechanism but adds the ORDER effect (press dry, then wet beats press while wet) plus the pull-off fractions, which is what a wet-wiping brick actually needs. Only Kizilkan 2013 and Kovalev 2012 abstracts were seen (no full text), so their numbers stay qualitative; the 55/50/25 per cent figures and the 490-570 µN element forces are from the Beilstein full text. Cavitation is explicitly ruled out as the source of enhanced underwater adhesion, so do not design a brick around a cavitation sucker. No FDM evidence in this seed: all three sources use replica-cast PVS/polyurethane, so a printed TPU version cannot reproduce van der Waals adhesion at all underwater and the realistic target is air retention plus drainage under a spray - a wettable friction pad rather than an adhesive. print_scale_mm [20,45] = fingertip pad with an open-gap element field.
