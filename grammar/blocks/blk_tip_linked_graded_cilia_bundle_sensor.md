---
id: blk_tip_linked_graded_cilia_bundle_sensor
name: Tip-linked graded cilia bundle sensor
organism: Fishes, mechanosensory hair-cell ciliary bundle of the lateral line (stereocilia,
  tip links, overlying cupula); no species named in the source
structure: In the fish, a tightly spaced bundle of gradiating-height hair-like stereocilia
  whose distal tips are cross-linked by fine tip-link filaments and whose crowns sit
  in a gelatinous cupula. The artificial copy is a closely spaced array of polymer
  micropillars of gradiating heights, tip links of electrospun aligned PVDF piezoelectric
  nanofibres joining the pillar crowns, and a drop-cast hyaluronic-acid and methacrylic-anhydride
  hydrogel cupula tuned to biological cupula properties that encapsulates the bundle.
function: The fish bundle is a near-field flow and water-motion sensor, and the engineered
  version is described as ultrasensitive with a detection threshold matching the biological
  example. For a gripper the same layout turns contact into a signal while keeping
  the compliant capture elements separate from the fragile sensing elements, so bristle
  wear does not remove the sensor.
mechanism: Fluid drag on the compliant cupula is delivered to the pillar tips, so
  the bundle shears as a unit and load is carried by tension in the tip links instead
  of by bending at the pillar roots. Because the pillar heights grade across the bundle,
  each link takes a defined share of the shear and the piezoelectric nanofibre stretches
  to give charge. Sliding plus stretching is therefore the sensing mode, with the
  graded heights concentrating deformation at the links rather than at the anchors.
bio_scale_mm:
- 0.05
- 0.5
print_scale_mm:
- 12.0
- 30.0
fdm_evidence: []
other_print_evidence:
- not FDM - polymer micropillar array with gradiating heights, process unstated in
  the abstract (Asadnia 2015, arXiv 1505.02340)
- not FDM - tip links made by electrospinning aligned PVDF piezoelectric nanofibres
  (Asadnia 2015, arXiv 1505.02340)
- not FDM - artificial cupula encapsulating the bundle, drop-cast from hyaluronic
  acid-methacrylic anhydride hydrogel (Asadnia 2015, arXiv 1505.02340)
actuation:
- passive
- host_jaw
parameters:
- name: pillar_height_gradiation
  min: null
  max: null
  unit: ratio
  note: source says only 'gradiating heights', no values; a printed ramp 3 to 10 mm
    across the bundle would copy the monotonic grading
- name: bundle_length
  min: 12
  max: 30
  unit: mm
  note: my proposal, aligned to the pad_bristle length range 8-30 mm for a fingertip
    brick
- name: bristle_diameter
  min: 0.6
  max: 1.2
  unit: mm
  note: pad_bristle library range; the source pillars are micrometre-scale polymer
- name: tip_link_span
  min: 0.5
  max: 2
  unit: mm
  note: my proposal for the bridgeable distance between neighbouring bristle crowns
    in one TPU print; the source links are nanofibres between micropillars
- name: cupula_overmould
  min: null
  max: null
  unit: null
  note: source encapsulates the bundle in drop-cast hydrogel; the printed analog is
    a soft TPU overmould or a taped skin joining the crowns
- name: sensing_element
  min: null
  max: null
  unit: null
  note: PVDF piezoelectric nanofibre in the source; a printed brick would embed a
    PVDF film or a resistive trace in the bridge, an add-on rather than a print
references:
- doi: null
  arxiv: '1505.02340'
  title: Artificial ciliary bundles with nano fiber tip links
  year: 2015
  resolved: true
tags:
- brush
- conform
- capture
confidence: 0.2
status: verified
restricted: false
notes: 'OVERLAP: pad_bristle (a rooted bristle field); the new content is the crown-level
  tip link, tying bristle tips together with a spanning member so contact load goes
  into the link in tension. That is close to the pad_bristle sources already in the
  library (''bridged bristle tuft freed by cutting'', ''drag-strung single-root bristle
  field'', ''long-span bridged brush tuft''), and those printed entries are far better
  FDM evidence than this card, which has none. Confidence 0.2 because nothing here
  is in a process a 5-150 mm FDM brick could copy: the sensor is a MEMS pillar bundle
  read out by electrospun PVDF and a drop-cast hydrogel. Basis is the abstract alone
  - this hit had no text_file - so bio_scale_mm 0.05-0.5 mm is an order-of-magnitude
  placeholder taken from the artificial micro-pillar bundle and not from the organism;
  the abstract reports no dimension, no force, no numeric threshold, only the qualitative
  claim that the detection limit matches the biological example. No brushing or wiping
  measurement and no FDM or filament evidence, so this card also fails the class gate
  and should be kept as a contact-sensing layout note unless a printed tip-link source
  is found.'
provenance:
  query: artificial cilia array
  seed: w003
  source: arxiv
  worker: w003
  batch: 4
---

# Tip-linked graded cilia bundle sensor

Organism: Fishes, mechanosensory hair-cell ciliary bundle of the lateral line (stereocilia, tip links, overlying cupula); no species named in the source.

Structure. In the fish, a tightly spaced bundle of gradiating-height hair-like stereocilia whose distal tips are cross-linked by fine tip-link filaments and whose crowns sit in a gelatinous cupula. The artificial copy is a closely spaced array of polymer micropillars of gradiating heights, tip links of electrospun aligned PVDF piezoelectric nanofibres joining the pillar crowns, and a drop-cast hyaluronic-acid and methacrylic-anhydride hydrogel cupula tuned to biological cupula properties that encapsulates the bundle.

Function. The fish bundle is a near-field flow and water-motion sensor, and the engineered version is described as ultrasensitive with a detection threshold matching the biological example. For a gripper the same layout turns contact into a signal while keeping the compliant capture elements separate from the fragile sensing elements, so bristle wear does not remove the sensor.

Mechanism. Fluid drag on the compliant cupula is delivered to the pillar tips, so the bundle shears as a unit and load is carried by tension in the tip links instead of by bending at the pillar roots. Because the pillar heights grade across the bundle, each link takes a defined share of the shear and the piezoelectric nanofibre stretches to give charge. Sliding plus stretching is therefore the sensing mode, with the graded heights concentrating deformation at the links rather than at the anchors.

Scale: organism 0.05 to 0.5 mm; proposed brick 12 to 30 mm.

Other print evidence (not FDM):
- not FDM - polymer micropillar array with gradiating heights, process unstated in the abstract (Asadnia 2015, arXiv 1505.02340)
- not FDM - tip links made by electrospinning aligned PVDF piezoelectric nanofibres (Asadnia 2015, arXiv 1505.02340)
- not FDM - artificial cupula encapsulating the bundle, drop-cast from hyaluronic acid-methacrylic anhydride hydrogel (Asadnia 2015, arXiv 1505.02340)

References:
- Artificial ciliary bundles with nano fiber tip links (2015), arXiv:1505.02340

Notes. OVERLAP: pad_bristle (a rooted bristle field); the new content is the crown-level tip link, tying bristle tips together with a spanning member so contact load goes into the link in tension. That is close to the pad_bristle sources already in the library ('bridged bristle tuft freed by cutting', 'drag-strung single-root bristle field', 'long-span bridged brush tuft'), and those printed entries are far better FDM evidence than this card, which has none. Confidence 0.2 because nothing here is in a process a 5-150 mm FDM brick could copy: the sensor is a MEMS pillar bundle read out by electrospun PVDF and a drop-cast hydrogel. Basis is the abstract alone - this hit had no text_file - so bio_scale_mm 0.05-0.5 mm is an order-of-magnitude placeholder taken from the artificial micro-pillar bundle and not from the organism; the abstract reports no dimension, no force, no numeric threshold, only the qualitative claim that the detection limit matches the biological example. No brushing or wiping measurement and no FDM or filament evidence, so this card also fails the class gate and should be kept as a contact-sensing layout note unless a printed tip-link source is found.
