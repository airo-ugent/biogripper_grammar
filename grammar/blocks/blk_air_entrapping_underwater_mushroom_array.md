---
id: blk_air_entrapping_underwater_mushroom_array
name: Air-entrapping underwater mushroom array
organism: Chrysomelidae leaf-beetle-inspired mushroom array used submerged
structure: Mushroom-tip pillars whose gaps hold air when the pad is under water, so
  a gas layer sits between the contact plates and the substrate instead of water flooding
  the interface. Individual elements are thin plates on short pillars bonded to a
  supporting polymer film about 0.9 mm thick.
function: Lets a nominally dry adhesive geometry grip while the part or the surface
  is under water. With an entrapped air layer the pull-off was distinctly higher than
  measurements in air; when the same element was completely wetted the pull-off fell
  to roughly half the dry value.
mechanism: The array keeps a gas layer between elements, so the plates reach the substrate
  through air and the intermolecular attraction is not screened by a water film; that,
  and not cavitation, is what the direct observation supports. Water that is nevertheless
  trapped at the confined interface goes into tension during withdrawal and flashes
  (a contrast change lasting under 20 us at 54,000-100,000 fps), so each element also
  acts briefly as a passive sucker with a low-pressure zone. Before final separation
  the contact shrinks to about 60 per cent of its initial area without losing attachment,
  i.e. the plate peels against itself rather than from one edge.
bio_scale_mm:
- 0.1
- 0.9
print_scale_mm:
- 20.0
- 40.0
fdm_evidence: []
other_print_evidence:
- Individual mushroom elements cut from a polyvinylsiloxane microstructured tape with
  a 900 um supporting polymer film and glued to a force transducer (moulded tape,
  not filament printed), Heepe et al. 2014
actuation:
- passive
- host_jaw
parameters:
- name: support_film_thickness
  min: 0.3
  max: 0.9
  unit: mm
  note: cast tape thickness in the two read sources
- name: pillar_height
  min: 0.1
  max: 0.1
  unit: mm
  note: shared mushroom-array geometry
- name: contact_plate_diameter
  min: 0.05
  max: 0.05
  unit: mm
  note: shared mushroom-array geometry
- name: single_element_pull_off
  min: 0.49
  max: 0.57
  unit: mN
  note: median dry pull-off of two individual elements on glass at 10 um/s
- name: wet_to_dry_adhesion_ratio
  min: 0.5
  max: 1.2
  unit: ratio
  note: about 0.5 fully wetted; above 1 when an air layer is retained (Kizilkan et
    al. 2013)
- name: contact_area_at_detachment
  min: 60
  max: 60
  unit: '%'
  note: fraction of initial contact still attached at the moment of failure
- name: separation_velocity
  min: 0.01
  max: 0.01
  unit: mm/s
  note: single-element retraction speed used underwater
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
tags:
- adhere
- clean
- conform
confidence: 0.45
status: verified
restricted: false
notes: 'Design rule for the wet case: the pad must not flood. Entrapped gas helps,
  full wetting halves the grip, so a printed version wants a hydrophobic, open pillar
  field with enough gap volume to hold gas and a drain path so the operator can choose
  to seat it dry. Distinguished from the oil card on purpose: that one deliberately
  carries a liquid film, this one protects a gas layer, and the two demand opposite
  gap/spacing settings - useful as two template variants of one brick family. Overlaps
  the first card''s geometry and pad_plain''s mounting. FDM risk that caps confidence:
  the plastron in the sources is a ~100 um-scale effect, and printed layer lines plus
  trapped moisture may flood the array; a coarse TPU pillar field with a hydrophobic
  finish is the test, and the layered surface texture of FDM may actually help by
  adding roughness that resists wetting. High-speed visualisation is the only evidence
  for the cavitation step and was done on single elements, so the magnitude of the
  sucker contribution at array scale is not established. Note the second reference
  is a book chapter (RSC) with a series DOI; both pull-off magnitudes I cite are per
  single element, not per pad.'
provenance:
  query: mushroom-shaped microstructures adhesion
  seed: s127
  source: openalex
  worker: s127
  batch: 1
---

# Air-entrapping underwater mushroom array

Organism: Chrysomelidae leaf-beetle-inspired mushroom array used submerged.

Structure. Mushroom-tip pillars whose gaps hold air when the pad is under water, so a gas layer sits between the contact plates and the substrate instead of water flooding the interface. Individual elements are thin plates on short pillars bonded to a supporting polymer film about 0.9 mm thick.

Function. Lets a nominally dry adhesive geometry grip while the part or the surface is under water. With an entrapped air layer the pull-off was distinctly higher than measurements in air; when the same element was completely wetted the pull-off fell to roughly half the dry value.

Mechanism. The array keeps a gas layer between elements, so the plates reach the substrate through air and the intermolecular attraction is not screened by a water film; that, and not cavitation, is what the direct observation supports. Water that is nevertheless trapped at the confined interface goes into tension during withdrawal and flashes (a contrast change lasting under 20 us at 54,000-100,000 fps), so each element also acts briefly as a passive sucker with a low-pressure zone. Before final separation the contact shrinks to about 60 per cent of its initial area without losing attachment, i.e. the plate peels against itself rather than from one edge.

Scale: organism 0.1 to 0.9 mm; proposed brick 20 to 40 mm.

Other print evidence (not FDM):
- Individual mushroom elements cut from a polyvinylsiloxane microstructured tape with a 900 um supporting polymer film and glued to a force transducer (moulded tape, not filament printed), Heepe et al. 2014

References:
- Direct observation of microcavitation in underwater adhesion of mushroom-shaped adhesive microstructure (2014), doi:10.3762/bjnano.5.103
- Underwater Adhesion of Mushroom‐shaped Adhesive Microstructure: An Air‐entrapment Effect (2013), doi:10.1039/9781849737135-00065

Notes. Design rule for the wet case: the pad must not flood. Entrapped gas helps, full wetting halves the grip, so a printed version wants a hydrophobic, open pillar field with enough gap volume to hold gas and a drain path so the operator can choose to seat it dry. Distinguished from the oil card on purpose: that one deliberately carries a liquid film, this one protects a gas layer, and the two demand opposite gap/spacing settings - useful as two template variants of one brick family. Overlaps the first card's geometry and pad_plain's mounting. FDM risk that caps confidence: the plastron in the sources is a ~100 um-scale effect, and printed layer lines plus trapped moisture may flood the array; a coarse TPU pillar field with a hydrophobic finish is the test, and the layered surface texture of FDM may actually help by adding roughness that resists wetting. High-speed visualisation is the only evidence for the cavitation step and was done on single elements, so the magnitude of the sucker contribution at array scale is not established. Note the second reference is a book chapter (RSC) with a series DOI; both pull-off magnitudes I cite are per single element, not per pad.
