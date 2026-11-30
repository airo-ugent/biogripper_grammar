---
id: blk_bristle_seal_with_sliding_membrane_wiper
name: Bristle seal with sliding membrane wiper
organism: Pachnoda marginata (Congo rose chafer)
structure: 'The dorsal gap of the same joint, spanned by two parts: a microsetal pad
  250 µm long and 330 µm wide on the tibial base, made of very dense semi-adjacent
  bristles 20 to 50 µm long and 2 to 3 µm thick all pointing distally, facing a membraneous
  plate about 150 µm long and 450 µm wide, 35 to 40 µm thick at its root and about
  1 µm at its free edge, whose supporting ledge carries roughly 30 stout short spines.'
function: A proactive seal that prevents contaminants from entering the open joint
  cavity in the first place; with the pad and plate removed, penetration of metallic
  test particles of 1 to 3, 2 to 5 and 20 to 50 µm rose significantly at every size.
mechanism: The gap between plate and pad varies with joint posture from 30 to 100
  µm, and the plate translates over the pad during flexion, scraping off everything
  larger than that local gap. The bristles are oriented along the direction of tibial
  extension so they do not resist the wiper, and because they hold particles on their
  tips they reduce the real contact area with the underlying cuticle, which suppresses
  adhesive stiction and leaves the captured debris easy to displace.
bio_scale_mm:
- 0.25
- 0.33
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: seal_brush_length_mm
  min: 8
  max: 20
  unit: mm
  note: bio pad 0.25 mm long
- name: seal_brush_width_mm
  min: 12
  max: 35
  unit: mm
  note: bio pad 0.33 mm wide
- name: seal_bristle_length_mm
  min: 1.0
  max: 3.0
  unit: mm
  note: bio 0.020 to 0.050 mm
- name: seal_bristle_pitch_mm
  min: 0.4
  max: 1.2
  unit: mm
  note: bio bristles semi-adjacent, 0.002 to 0.003 mm thick
- name: seal_gap_mm
  min: 0.3
  max: 1.2
  unit: mm
  note: bio gap 0.030 to 0.100 mm over posture; sets the rejection size
- name: wiper_flap_length_mm
  min: 10
  max: 25
  unit: mm
  note: bio plate 0.15 mm
- name: wiper_flap_root_thickness_mm
  min: 0.4
  max: 1.2
  unit: mm
  note: bio root 0.035 to 0.040 mm; free edge must print thicker than the biological
    0.001 mm
- name: ledge_spine_count
  min: 8
  max: 30
  unit: count
  note: bio about 30 thick short spines on the ledge above the plate
references:
- doi: 10.1038/s42003-022-03924-6
  arxiv: null
  title: 'Smart joints: auto-cleaning mechanism in the legs of beetles'
  year: 2022
  resolved: true
tags:
- brush
- clean
- capture
- conform
confidence: 0.5
status: verified
restricted: false
notes: 'Splits the same joint into its second subsystem: a conforming bristle carpet
  plus a thin flap that wipes itself clean, as opposed to the long sweeping brush.
  Candidate brick for the throat of a compliant wrist or the pocket of a dxl_joint,
  where a printed flap on the moving link slides over a bristle field on the fixed
  one and rejects debris larger than the running gap. Scale-up caveat: the biological
  seal rejects particles down to a few micrometres only because its gap is 30 to 100
  µm; at printed gaps it will block crumbs and fibres (0.3 mm and up) but not dust,
  so its value is jamming prevention in a close-fitting joint rather than filtration.
  No printed version in the source; mechanical argument is one TPU 95A part with a
  bristle field and a 0.4 mm thin-web flap printed at an angle, both within H2D capability.
  Overlaps the hairy-brush card, pad_bristle and the conforming pads family.'
provenance:
  query: fly leg grooming setae particle removal
  seed: s086
  source: s2
  worker: s086
  batch: 1
---

# Bristle seal with sliding membrane wiper

Organism: Pachnoda marginata (Congo rose chafer).

Structure. The dorsal gap of the same joint, spanned by two parts: a microsetal pad 250 µm long and 330 µm wide on the tibial base, made of very dense semi-adjacent bristles 20 to 50 µm long and 2 to 3 µm thick all pointing distally, facing a membraneous plate about 150 µm long and 450 µm wide, 35 to 40 µm thick at its root and about 1 µm at its free edge, whose supporting ledge carries roughly 30 stout short spines.

Function. A proactive seal that prevents contaminants from entering the open joint cavity in the first place; with the pad and plate removed, penetration of metallic test particles of 1 to 3, 2 to 5 and 20 to 50 µm rose significantly at every size.

Mechanism. The gap between plate and pad varies with joint posture from 30 to 100 µm, and the plate translates over the pad during flexion, scraping off everything larger than that local gap. The bristles are oriented along the direction of tibial extension so they do not resist the wiper, and because they hold particles on their tips they reduce the real contact area with the underlying cuticle, which suppresses adhesive stiction and leaves the captured debris easy to displace.

Scale: organism 0.25 to 0.33 mm; proposed brick 20 to 60 mm.

References:
- Smart joints: auto-cleaning mechanism in the legs of beetles (2022), doi:10.1038/s42003-022-03924-6

Notes. Splits the same joint into its second subsystem: a conforming bristle carpet plus a thin flap that wipes itself clean, as opposed to the long sweeping brush. Candidate brick for the throat of a compliant wrist or the pocket of a dxl_joint, where a printed flap on the moving link slides over a bristle field on the fixed one and rejects debris larger than the running gap. Scale-up caveat: the biological seal rejects particles down to a few micrometres only because its gap is 30 to 100 µm; at printed gaps it will block crumbs and fibres (0.3 mm and up) but not dust, so its value is jamming prevention in a close-fitting joint rather than filtration. No printed version in the source; mechanical argument is one TPU 95A part with a bristle field and a 0.4 mm thin-web flap printed at an angle, both within H2D capability. Overlaps the hairy-brush card, pad_bristle and the conforming pads family.
