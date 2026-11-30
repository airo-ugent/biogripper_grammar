---
id: blk_oil_retaining_mushroom_microstructure
name: Oil-retaining mushroom microstructure adhesion
organism: Chrysomelidae leaf-beetle setae (artificial mushroom array tested in oil)
structure: The standard flared-tip pillar array used with an oil film on the substrate
  or carried inside the array, so liquid is held in the valleys between elements rather
  than squeezed out to a uniform wetting film.
function: Gives a reversible grip on wet or lubricated surfaces, where most dry biomimetic
  adhesives stop working, and the pad can be detached and re-used because the array
  itself keeps a fluid film. The authors propose it as a route to adhesives that work
  in a fluid environment.
mechanism: Adhesion of the structured surface beat a chemically identical smooth control
  on both smooth and rough substrates, dry or oiled, and the oiled measurements came
  out higher than the dry ones, so the liquid adds rather than screens. After detachment
  the structured side retained fluid far more effectively than the smooth control,
  which is what keeps the menisci available for the next attach cycle. Geometry still
  controls crack propagation as in dry use, so capillary contribution and crack trapping
  stack.
bio_scale_mm:
- 0.1
- 2.0
print_scale_mm:
- 20.0
- 40.0
fdm_evidence: []
other_print_evidence:
- Mushroom-shaped microstructured adhesive characterised in flat-on-flat contact against
  chemically identical smooth and rough substrates, dry and oiled (fabrication process
  not stated in the abstract I read), Kovalev et al. 2012
actuation:
- passive
- host_jaw
parameters:
- name: oil_film_presence
  min: null
  max: null
  unit: boolean
  note: the studied variable is a film on the substrate or on the adhesive; thickness
    not reported in the abstract
- name: pillar_height
  min: 0.1
  max: 0.1
  unit: mm
  note: shared mushroom-array geometry, from Heepe 2010 / Kasem 2013 (abstract-only
    source gives none)
- name: contact_plate_diameter
  min: 0.05
  max: 0.05
  unit: mm
  note: shared mushroom-array geometry, from the sibling papers
- name: contact_plate_area_density
  min: 43
  max: 48
  unit: '%'
  note: fluid-holding valley fraction is the complement of this; from the sibling
    papers
- name: backing_film_thickness
  min: 0.3
  max: 0.9
  unit: mm
  note: from the sibling papers
- name: counterface_roughness_Ra
  min: 0.193
  max: 4.363
  unit: um
  note: roughness was one of the two studied variables; structured surface still won
    on the rough substrates
references:
- doi: 10.1039/c2sm25431j
  arxiv: null
  title: Wet versus dry adhesion of biomimetic mushroom-shaped microstructures
  year: 2012
  resolved: true
- doi: 10.1098/rsif.2013.0620
  arxiv: null
  title: Effect of counterface roughness on adhesion of mushroom-shaped microstructure
  year: 2013
  resolved: true
tags:
- adhere
- wipe
- clean
- conform
confidence: 0.5
status: verified
restricted: false
notes: 'Most mission-relevant card in the seed: the gripper wipes curved surfaces,
  usually with fluid or cleaning medium present, and this is the one adhesion class
  in the batch that gets stronger, not weaker, with an interface liquid. Overlaps
  the first card''s geometry (same pillar field, different interface state) and pairs
  naturally with media handling, for which the library has no brick yet. Confidence
  is higher than the dry van der Waals case because the useful effect is capillary
  and geometry-mediated: a coarse printed TPU pillar field with 1-3 mm pitch holds
  a liquid film at least as well as a 100 um one, and capillary force scales with
  wetted perimeter, which FDM can deliver. Doubts: the study used intentionally prepared
  chemically identical substrates in a lab, not soiled or porous household surfaces;
  the abstract gives no film thickness, no pull-off magnitudes and no printing, so
  several parameters are the shared geometry flagged as borrowed. bio_scale_mm again
  refers to the artificial array (element height to tested patch), the only dimensioned
  unit in this seed.'
provenance:
  query: mushroom-shaped microstructures adhesion
  seed: s127
  source: openalex
  worker: s127
  batch: 1
---

# Oil-retaining mushroom microstructure adhesion

Organism: Chrysomelidae leaf-beetle setae (artificial mushroom array tested in oil).

Structure. The standard flared-tip pillar array used with an oil film on the substrate or carried inside the array, so liquid is held in the valleys between elements rather than squeezed out to a uniform wetting film.

Function. Gives a reversible grip on wet or lubricated surfaces, where most dry biomimetic adhesives stop working, and the pad can be detached and re-used because the array itself keeps a fluid film. The authors propose it as a route to adhesives that work in a fluid environment.

Mechanism. Adhesion of the structured surface beat a chemically identical smooth control on both smooth and rough substrates, dry or oiled, and the oiled measurements came out higher than the dry ones, so the liquid adds rather than screens. After detachment the structured side retained fluid far more effectively than the smooth control, which is what keeps the menisci available for the next attach cycle. Geometry still controls crack propagation as in dry use, so capillary contribution and crack trapping stack.

Scale: organism 0.1 to 2 mm; proposed brick 20 to 40 mm.

Other print evidence (not FDM):
- Mushroom-shaped microstructured adhesive characterised in flat-on-flat contact against chemically identical smooth and rough substrates, dry and oiled (fabrication process not stated in the abstract I read), Kovalev et al. 2012

References:
- Wet versus dry adhesion of biomimetic mushroom-shaped microstructures (2012), doi:10.1039/c2sm25431j
- Effect of counterface roughness on adhesion of mushroom-shaped microstructure (2013), doi:10.1098/rsif.2013.0620

Notes. Most mission-relevant card in the seed: the gripper wipes curved surfaces, usually with fluid or cleaning medium present, and this is the one adhesion class in the batch that gets stronger, not weaker, with an interface liquid. Overlaps the first card's geometry (same pillar field, different interface state) and pairs naturally with media handling, for which the library has no brick yet. Confidence is higher than the dry van der Waals case because the useful effect is capillary and geometry-mediated: a coarse printed TPU pillar field with 1-3 mm pitch holds a liquid film at least as well as a 100 um one, and capillary force scales with wetted perimeter, which FDM can deliver. Doubts: the study used intentionally prepared chemically identical substrates in a lab, not soiled or porous household surfaces; the abstract gives no film thickness, no pull-off magnitudes and no printing, so several parameters are the shared geometry flagged as borrowed. bio_scale_mm again refers to the artificial array (element height to tested patch), the only dimensioned unit in this seed.
