---
id: blk_bill_tip_mechanosensory_probe_window
name: Bill-tip mechanosensory probe window
organism: Aves, probing/invertivorous birds (the review names the bill-tip mechanosensory
  organ but no taxon in its abstract)
structure: A discrete mechanosensory region in the soft skin at the very apex of the
  bill, wrapped around the terminal bone and covered by the keratin sheath. The review
  treats it as the focus of bill sensory biomechanics.
function: It gives contact feedback while the tip is buried in opaque sediment or
  inside a dark crevice, so the animal can locate prey and hard stops without seeing
  them. It is the sensing half of probing foraging, the counterpart of the reach geometry
  in the other cards.
mechanism: 'An object contacted at the apex indents the thin keratin sheath, which
  strains the soft tissue beneath it and deforms the encapsulated end-organs. The
  printed analogue is exactly that path: a compliant window at the tip of a rigid
  probe transmitting apex contact into a sensor pocket behind it. The controlling
  trade-off is window thickness, thick enough to survive abrasion in sediment and
  thin enough to pass small contacts.'
bio_scale_mm:
- 3.0
- 15.0
print_scale_mm:
- 6.0
- 25.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: sensory_window_length_mm
  min: 4
  max: 20
  unit: mm
  note: How much of the apex is thin-skinned; in birds this is the tip organ region,
    sized to the bill.
- name: window_skin_thickness_mm
  min: 0.6
  max: 2.4
  unit: mm
  note: Abrasion resistance versus sensitivity; one to three perimeters of soft filament.
- name: sensor_standoff_mm
  min: 1
  max: 6
  unit: mm
  note: Gap between the inner face of the window and the taxel; sets the deflection
    the sensor sees.
- name: apex_radius_mm
  min: 0.4
  max: 2
  unit: mm
  note: Blunted apex so the window is loaded by indentation rather than cut.
- name: window_shore_hardness
  min: 20
  max: 65
  unit: Shore A
  note: Filament choice axis, soft TPU up to 95A; not a biological value.
- name: n_taxels_in_window
  min: 1
  max: 4
  unit: count
  note: Spatial sampling of the crevice wall; the bird packs many corpuscles, a print
    hosts a few Hall or piezo elements.
- name: window_opening_pitch_mm
  min: 1.5
  max: 5
  unit: mm
  note: If the window is perforated to raise compliance, the spacing of the openings.
references:
- doi: 10.1242/jeb.245171
  arxiv: null
  title: Biomechanics illuminates form-function relationships in bird bills
  year: 2023
  resolved: true
- doi: 10.1111/j.0014-3820.2005.tb01808.x
  arxiv: null
  title: 'A BIOGEOGRAPHIC PATTERN IN SPARROW BILL MORPHOLOGY: PARALLEL ADAPTATION
    TO TIDAL MARSHES'
  year: 2005
  resolved: true
tags:
- reach
- conform
- capture
confidence: 0.45
status: verified
restricted: false
notes: 'Overlap: this is the biological grounding for the existing pad_pocket brick
  (Hall taxel pocket with Halberd header) and for blk_sensorised_soft_fingertip_dome
  (line 3664); blk_filiform_papillae_tactile_end_organ_array (line 1720) already carries
  a mammalian tactile-array version, so the new content here is a reference plus a
  new geometry, a window buried behind an abrasion skin on a slender probe. Doubt:
  the review abstract names the organ but gives no dimensions, innervation density
  or sensitivity figures, so every number is mine. Confidence is the lowest of the
  four because a print reproduces the mechanics of the window while the sensing itself
  is electronics outside FDM. Grenier and Greenberg 2005 is cited only as the probing
  ecology that motivates blind sensing.'
provenance:
  query: bird bill probing crevices foraging morphology
  seed: c014
  source: openalex
  worker: c014
  batch: 2
---

# Bill-tip mechanosensory probe window

Organism: Aves, probing/invertivorous birds (the review names the bill-tip mechanosensory organ but no taxon in its abstract).

Structure. A discrete mechanosensory region in the soft skin at the very apex of the bill, wrapped around the terminal bone and covered by the keratin sheath. The review treats it as the focus of bill sensory biomechanics.

Function. It gives contact feedback while the tip is buried in opaque sediment or inside a dark crevice, so the animal can locate prey and hard stops without seeing them. It is the sensing half of probing foraging, the counterpart of the reach geometry in the other cards.

Mechanism. An object contacted at the apex indents the thin keratin sheath, which strains the soft tissue beneath it and deforms the encapsulated end-organs. The printed analogue is exactly that path: a compliant window at the tip of a rigid probe transmitting apex contact into a sensor pocket behind it. The controlling trade-off is window thickness, thick enough to survive abrasion in sediment and thin enough to pass small contacts.

Scale: organism 3 to 15 mm; proposed brick 6 to 25 mm.

References:
- Biomechanics illuminates form-function relationships in bird bills (2023), doi:10.1242/jeb.245171
- A BIOGEOGRAPHIC PATTERN IN SPARROW BILL MORPHOLOGY: PARALLEL ADAPTATION TO TIDAL MARSHES (2005), doi:10.1111/j.0014-3820.2005.tb01808.x

Notes. Overlap: this is the biological grounding for the existing pad_pocket brick (Hall taxel pocket with Halberd header) and for blk_sensorised_soft_fingertip_dome (line 3664); blk_filiform_papillae_tactile_end_organ_array (line 1720) already carries a mammalian tactile-array version, so the new content here is a reference plus a new geometry, a window buried behind an abrasion skin on a slender probe. Doubt: the review abstract names the organ but gives no dimensions, innervation density or sensitivity figures, so every number is mine. Confidence is the lowest of the four because a print reproduces the mechanics of the window while the sensing itself is electronics outside FDM. Grenier and Greenberg 2005 is cited only as the probing ecology that motivates blind sensing.
