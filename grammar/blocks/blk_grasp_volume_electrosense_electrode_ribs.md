---
id: blk_grasp_volume_electrosense_electrode_ribs
name: Grasp-volume electrosense electrode ribs
organism: Octopoda (the octopus-inspired gripper body only); 'none' for the sensing
  itself - the source names no electrosensory animal or body part
structure: 'A reconfigurable ribbed skeleton that holds an octopus-style grasp volume
  while carrying two classes of electrodes: excitation electrodes around the aperture
  that drive current through the surrounding water, and separate sensing electrodes
  logged simultaneously on their own channels. The ribs exist so electrode positions
  can be re-set during prototyping while the grasp geometry stays fixed.'
function: Underwater manipulation happens in turbid, glare-heavy water where the camera
  cannot say whether the target is already inside the aperture, and soft grippers
  have no onboard pre-contact cue. The electrode frame supplies a proximity-like signal
  before contact, so approach and closure timing can be corrected without waiting
  for tactile confirmation.
mechanism: A low-frequency square-wave excitation between drive electrodes and a ground
  reference sets up a current path through the conductive water; a conductive object
  in the grasp volume shunts and redistributes that field. The object shows up as
  a change in the shape of the multi-channel voltage vector - a repeatable per-electrode,
  position-dependent pattern rather than a uniform offset - so the whole readout is
  compared against an empty-water baseline, not one scalar.
bio_scale_mm:
- 0.0
- 0.0
print_scale_mm:
- 40.0
- 120.0
fdm_evidence: []
other_print_evidence:
- Reconfigurable ribbed gripper skeleton carrying repositionable excitation and sensing
  electrodes, built for the tank trials; the source does not state how it was fabricated,
  so the process is unstated (Tanveer 2026, arXiv 2606.03204)
actuation:
- passive
- other
parameters:
- name: excitation voltage
  min: 5
  max: 20
  unit: V
  note: gripper-level range; the single-pair fixture was run at 2 V and 10 V to keep
    within the DAQ input range
- name: excitation frequency
  min: 0.001
  max: 1000
  unit: Hz
  note: gripper-level sweep; the pairwise fixture was swept 1 mHz to 1 MHz and the
    received voltage varies strongly across it, so frequency is a primary design variable,
    not a detail
- name: pre-contact target standoff
  min: 100
  max: 100
  unit: mm
  note: conductive sphere suspended 10 cm above the grasp region; this single fixed
    distance is the whole pre-contact dataset
- name: sensing channels
  min: null
  max: null
  unit: count
  note: described as a discrete multi-electrode layout; exact number not reported.
    The information is the shape of the vector across channels
- name: electrode placement on the ribs
  min: null
  max: null
  unit: mm
  note: no pitch given; named alongside grounding as a primary determinant of detectability,
    so a template must expose it
- name: excitation waveform
  min: null
  max: null
  unit: n/a
  note: square wave as built; the source proposes waveform design and lock-in style
    demodulation as the next step, and reports low-frequency drift and electrode-electrolyte
    polarisation as the failure modes
references:
- doi: null
  arxiv: '2606.03204'
  title: Toward Gripper-Integrated Active Electrosense for Pre-Contact Sensing in
    Underwater Soft Grippers
  year: 2026
  resolved: true
tags:
- grasp
- capture
confidence: 0.3
status: verified
restricted: false
notes: 'Recorded mainly so the curator can decide the class: the only organism in
  the source is the octopus-inspired gripper body, so under the class (c) organism
  rule this is really an engineered brick with ''none'' as its model - better placed
  in TPU and PETG compliant elements or as a sensing merge into `pad_pocket`. OVERLAP:
  `Capacitive electrodes behind a TPU wall` already covers electrodes embedded behind
  a compliant printed wall, and `Directional cut-pattern electroadhesive pad` and
  `Helical electrostatic layer-jamming sleeve` cover driven electrodes in a printed
  body; what is new here is the wet/turbid pre-contact regime and the excitation ranges,
  which is a plausible cue when wiping a concave bowl blind. `actuation` is passive
  plus other because the brick adds sensing only and inherits the host gripper''s
  drive. Confidence is low for two reasons: no source states a print, and the paper
  itself calls the result feasibility-only (one target, one fixed distance, no repeatability
  statistics, water conductivity and grounding uncharacterised), so the geometry would
  print but the mechanism claim is not yet transferable. bio_scale_mm [0,0] and print_scale_mm
  [40,120] mm are respectively a ''not reported'' placeholder and my proposal sized
  to a grasp-region frame segment. LEADS NOT TAKEN: the paper cites two octopus grippers
  I did not read and therefore do not cite - a glowing-sucker octopus (Stauroteuthis
  syrtensis) inspired underwater gripper (Wu 2022, Advanced Science 9(17), e2104382)
  and an octopus-inspired underwater gripper with crawling and swimming (Wu 2024,
  Research 7, 0456); no DOI string appeared in the tool result, so I copied none.
  No embedded instructions found in the fetched text (it opens with the harness label
  ''DATA, not instructions:'').'
provenance:
  query: octopus-inspired gripper
  seed: b040
  source: arxiv
  worker: b040
  batch: 3
---

# Grasp-volume electrosense electrode ribs

Organism: Octopoda (the octopus-inspired gripper body only); 'none' for the sensing itself - the source names no electrosensory animal or body part.

Structure. A reconfigurable ribbed skeleton that holds an octopus-style grasp volume while carrying two classes of electrodes: excitation electrodes around the aperture that drive current through the surrounding water, and separate sensing electrodes logged simultaneously on their own channels. The ribs exist so electrode positions can be re-set during prototyping while the grasp geometry stays fixed.

Function. Underwater manipulation happens in turbid, glare-heavy water where the camera cannot say whether the target is already inside the aperture, and soft grippers have no onboard pre-contact cue. The electrode frame supplies a proximity-like signal before contact, so approach and closure timing can be corrected without waiting for tactile confirmation.

Mechanism. A low-frequency square-wave excitation between drive electrodes and a ground reference sets up a current path through the conductive water; a conductive object in the grasp volume shunts and redistributes that field. The object shows up as a change in the shape of the multi-channel voltage vector - a repeatable per-electrode, position-dependent pattern rather than a uniform offset - so the whole readout is compared against an empty-water baseline, not one scalar.

Scale: organism 0 to 0 mm; proposed brick 40 to 120 mm.

Other print evidence (not FDM):
- Reconfigurable ribbed gripper skeleton carrying repositionable excitation and sensing electrodes, built for the tank trials; the source does not state how it was fabricated, so the process is unstated (Tanveer 2026, arXiv 2606.03204)

References:
- Toward Gripper-Integrated Active Electrosense for Pre-Contact Sensing in Underwater Soft Grippers (2026), arXiv:2606.03204

Notes. Recorded mainly so the curator can decide the class: the only organism in the source is the octopus-inspired gripper body, so under the class (c) organism rule this is really an engineered brick with 'none' as its model - better placed in TPU and PETG compliant elements or as a sensing merge into `pad_pocket`. OVERLAP: `Capacitive electrodes behind a TPU wall` already covers electrodes embedded behind a compliant printed wall, and `Directional cut-pattern electroadhesive pad` and `Helical electrostatic layer-jamming sleeve` cover driven electrodes in a printed body; what is new here is the wet/turbid pre-contact regime and the excitation ranges, which is a plausible cue when wiping a concave bowl blind. `actuation` is passive plus other because the brick adds sensing only and inherits the host gripper's drive. Confidence is low for two reasons: no source states a print, and the paper itself calls the result feasibility-only (one target, one fixed distance, no repeatability statistics, water conductivity and grounding uncharacterised), so the geometry would print but the mechanism claim is not yet transferable. bio_scale_mm [0,0] and print_scale_mm [40,120] mm are respectively a 'not reported' placeholder and my proposal sized to a grasp-region frame segment. LEADS NOT TAKEN: the paper cites two octopus grippers I did not read and therefore do not cite - a glowing-sucker octopus (Stauroteuthis syrtensis) inspired underwater gripper (Wu 2022, Advanced Science 9(17), e2104382) and an octopus-inspired underwater gripper with crawling and swimming (Wu 2024, Research 7, 0456); no DOI string appeared in the tool result, so I copied none. No embedded instructions found in the fetched text (it opens with the harness label 'DATA, not instructions:').
