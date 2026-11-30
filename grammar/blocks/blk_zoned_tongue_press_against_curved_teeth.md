---
id: blk_zoned_tongue_press_against_curved_teeth
name: Zoned tongue press against curved teeth
organism: Homo sapiens (children aged 5 to 12 with a distal bite, n = 31)
structure: The anterior and lateral surfaces of a soft, incompressible tongue bear
  on the palatal and lingual contours of two dental arches, and the load is delivered
  patch by patch - the study mapped seven press zones plus two swallowing zones against
  a film force sensor of fixed 78.5 mm² contact area.
function: Tongue force on the dentition shapes and stabilises the arches; the mapped
  topography put the highest pressures on the lingual surface of the lower dentition
  (frontal-parasagittal and lateral segments), and the same posture change (retruded
  front teeth) raised pressures 1.7 to 2.4 times in most zones, i.e. the organ redistributes
  its own loading to fit the contour it meets.
mechanism: 'Contracting one region of a nearly incompressible body displaces medium
  into another, so the surface presses outward normal to whatever curved contour it
  is against, and which zone presses is selectable. Reported pressures are 20.4 to
  196.6 kPa for a held voluntary press (zone means 52.4 to 84.8 kPa) against the 78.5
  mm² sensor, about 1.6 to 15.4 N per patch by P x A, and an order of magnitude lower
  - 3.8 to 28.7 kPa - during the moving pass of swallowing. A printed copy is a pad
  of shallow sealed blisters, one line per zone, that presses a cloth or sponge wipe
  skin onto a concave surface with a settable normal pressure per zone: high local
  pressure where the surface must be scrubbed, low pressure where the pad must only
  slide.'
bio_scale_mm:
- 10.0
- 90.0
print_scale_mm:
- 50.0
- 110.0
fdm_evidence: []
other_print_evidence: []
actuation:
- pneumatic
- hydraulic
- passive
- host_jaw
parameters:
- name: contact patch area
  min: 78.5
  max: 78.5
  unit: mm2
  note: source value (FlexiForce film sensor area), a 10 mm equivalent circle; use
    as one printed blister footprint
- name: patch pressure, held press
  min: 20
  max: 197
  unit: kPa
  note: source min-max over seven zones (means 52.4-84.8 kPa); 0.2-2 bar is the scrub
    band
- name: patch pressure, moving pass
  min: 4
  max: 29
  unit: kPa
  note: source values during swallowing; the low-pressure wipe band
- name: normal force per patch
  min: 1.6
  max: 15.4
  unit: N
  note: computed here as pressure x 78.5 mm2, not reported as a force by the source
- name: independently pressurized zones
  min: 2
  max: 7
  unit: count
  note: source measured seven press zones (and two swallowing zones); fewer in a print
    because each line costs plumbing
- name: zone-to-zone redistribution ratio
  min: 1.7
  max: 2.4
  unit: x
  note: 'source: how much one zone''s pressure rises when the counter-contour changes
    posture'
- name: blister membrane thickness
  min: 0.8
  max: 2.0
  unit: mm
  note: FDM proposal to reach the kPa band without bursting; not a source value
- name: internal wall height per zone
  min: null
  max: null
  unit: mm
  note: not reported; the stroke that lets one zone press while its neighbour stays
    off the surface
references:
- doi: 10.33295/1992-576x-2025-6-27
  arxiv: null
  title: Features of the Muscular and Functional Activity of the Tongue in Pediatric
    Patients with a Distal Bite
  year: 2026
  resolved: true
tags:
- conform
- wipe
- clean
- grasp
confidence: 0.6
status: parked
restricted: false
notes: 'The value of this card is numeric rather than morphological: it is the only
  source in the seed that quotes real tongue contact PRESSURES in kPa over a defined
  contact area, which turns ''wiping a concave surface'' into a target band (about
  10 kPa to slide, 50-200 kPa to scrub, 1.6-15 N on a 10 mm patch) for any pad brick.
  OVERLAP: blk_tongue_hydrostat_imprint_pad is the nearest (a mammalian tongue pad
  that moulds to a counter-surface and holds it), but that card is about moulding
  plus field-freezing an imprint with magnetorheological fluid and reports no pressure;
  this one is about zonal normal load on a curved hard contour and needs no smart
  medium. Also compare blk_cup_moulding_breast_pressure_pad, blk_origami_endoskeleton_backed_conforming_pad
  and blk_zoned_directional_tarsal_pads (zones for direction, not for load). Source
  honesty: a paediatric orthodontic cohort with a malocclusion, so these are pathological-occlusion
  pressures rather than a healthy reference, means are from small per-zone n, and
  the topographic pattern is argued to be an adaptation to the altered arch position.
  Our hit record gives year 2026 while the fetched text is issue 6/2025; the DOI is
  reproduced from the hits file (the paper prints it with an uppercase X). Nothing
  was printed in this source, so both evidence lists are empty and pneumatic/hydraulic
  actuation is my extrapolation from the measured pressures. Main risk: holding 0.2-2
  bar of air in a printed blister is the hard part - sealed TPU pockets need internal
  walls and a pause-fill-seal print, as in the Feng 2025 recipe recorded on the imprint-pad
  brick - so a hydraulic fill is the safer first build.'
provenance:
  query: muscular hydrostat tongue shape change
  seed: z016
  source: s2
  worker: z016
  batch: 2
---

# Zoned tongue press against curved teeth

Organism: Homo sapiens (children aged 5 to 12 with a distal bite, n = 31).

Structure. The anterior and lateral surfaces of a soft, incompressible tongue bear on the palatal and lingual contours of two dental arches, and the load is delivered patch by patch - the study mapped seven press zones plus two swallowing zones against a film force sensor of fixed 78.5 mm² contact area.

Function. Tongue force on the dentition shapes and stabilises the arches; the mapped topography put the highest pressures on the lingual surface of the lower dentition (frontal-parasagittal and lateral segments), and the same posture change (retruded front teeth) raised pressures 1.7 to 2.4 times in most zones, i.e. the organ redistributes its own loading to fit the contour it meets.

Mechanism. Contracting one region of a nearly incompressible body displaces medium into another, so the surface presses outward normal to whatever curved contour it is against, and which zone presses is selectable. Reported pressures are 20.4 to 196.6 kPa for a held voluntary press (zone means 52.4 to 84.8 kPa) against the 78.5 mm² sensor, about 1.6 to 15.4 N per patch by P x A, and an order of magnitude lower - 3.8 to 28.7 kPa - during the moving pass of swallowing. A printed copy is a pad of shallow sealed blisters, one line per zone, that presses a cloth or sponge wipe skin onto a concave surface with a settable normal pressure per zone: high local pressure where the surface must be scrubbed, low pressure where the pad must only slide.

Scale: organism 10 to 90 mm; proposed brick 50 to 110 mm.

References:
- Features of the Muscular and Functional Activity of the Tongue in Pediatric Patients with a Distal Bite (2026), doi:10.33295/1992-576x-2025-6-27

Notes. The value of this card is numeric rather than morphological: it is the only source in the seed that quotes real tongue contact PRESSURES in kPa over a defined contact area, which turns 'wiping a concave surface' into a target band (about 10 kPa to slide, 50-200 kPa to scrub, 1.6-15 N on a 10 mm patch) for any pad brick. OVERLAP: blk_tongue_hydrostat_imprint_pad is the nearest (a mammalian tongue pad that moulds to a counter-surface and holds it), but that card is about moulding plus field-freezing an imprint with magnetorheological fluid and reports no pressure; this one is about zonal normal load on a curved hard contour and needs no smart medium. Also compare blk_cup_moulding_breast_pressure_pad, blk_origami_endoskeleton_backed_conforming_pad and blk_zoned_directional_tarsal_pads (zones for direction, not for load). Source honesty: a paediatric orthodontic cohort with a malocclusion, so these are pathological-occlusion pressures rather than a healthy reference, means are from small per-zone n, and the topographic pattern is argued to be an adaptation to the altered arch position. Our hit record gives year 2026 while the fetched text is issue 6/2025; the DOI is reproduced from the hits file (the paper prints it with an uppercase X). Nothing was printed in this source, so both evidence lists are empty and pneumatic/hydraulic actuation is my extrapolation from the measured pressures. Main risk: holding 0.2-2 bar of air in a printed blister is the hard part - sealed TPU pockets need internal walls and a pause-fill-seal print, as in the Feng 2025 recipe recorded on the imprint-pad brick - so a hydraulic fill is the safer first build.
