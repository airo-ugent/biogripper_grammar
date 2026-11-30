---
id: blk_damselfly_foretibial_flag_comb
name: Damselfly foretibial flag comb
organism: 'Ischnura elegans (blue damselfly, Odonata: Coenagrionidae), grooming devices
  on the medial side of the distal fore tibia'
structure: 'Six to eight flag-shaped modified setae stand in well-developed sockets
  along the medial distal fore tibia; from each robust seta a concave cuticular lamina
  flares toward the midline of the leg, its border indented and lobate. Semithin sections
  show an asymmetric, channel-like blade: thin lamina springing from a thick stalk.'
function: The flags scrape the convex compound eyes and the antennae during bouts
  of head grooming, and particles visibly accumulate inside the concave lamina. Cutting
  the devices off (ablation) caused a strong increase in the contaminated eye area
  after grooming, i.e. the flags, not the mouthparts, do the sweeping.
mechanism: 'The lamina is concave and resilin-rich, so each flag face bends onto a
  convex surface and wipes it as the tibia is drawn across the head, the lobate margin
  leaving the swept debris in the trough. Autofluorescence mapping shows a stiffness
  gradient within one device: very soft (blue, resilin-like) socket, red/yellow sclerotised
  stalk base, bluer and more flexible tip, fully blue lamina, so the blade conforms
  locally while the stiff stalk transmits the scrape stroke. It is a passive wiper:
  all normal force and travel come from leg movement, and the animal adds head rotation
  to bring more of the eye under the comb.'
bio_scale_mm:
- 0.044
- 0.21
print_scale_mm:
- 12.0
- 30.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- tendon
parameters:
- name: flag_len_mm
  min: 12
  max: 30
  unit: mm
  note: printed length of one flag element; ~60-140x the 0.21 mm biological device
- name: lamina_width_mm
  min: 2
  max: 6
  unit: mm
  note: chord of the concave lamina, from the 44 µm biological width at the same scale
- name: lamina_t_mm
  min: 0.4
  max: 1.2
  unit: mm
  note: soft blade thickness; 0.4 mm is the practical FDM floor, biological value
    not reported
- name: stalk_t_mm
  min: 1.5
  max: 3.0
  unit: mm
  note: stiff stalk backing the lamina (sclerotised base in the source)
- name: socket_hinge_t_mm
  min: 0.4
  max: 1.0
  unit: mm
  note: living hinge standing for the resilin-rich soft socket
- name: flags_per_row
  min: 5
  max: 8
  unit: count
  note: 'source: 7.08 +/- 0.27 in males, 6.27 +/- 0.24 in females; no shape/size/number
    sexual dimorphism'
- name: row_pitch_mm
  min: 2.5
  max: 6.0
  unit: mm
  note: proposed; the source does not dimension the extent of the row
- name: trough_radius_mm
  min: 6
  max: 20
  unit: mm
  note: 'concavity that seats the convex surface being wiped (compound eye analog:
    a printed dome or a pipe)'
references:
- doi: 10.3762/bjnano.15.102
  arxiv: null
  title: Functional morphology of cleaning devices in the damselfly Ischnura elegans
    (Odonata, Coenagrionidae)
  year: 2024
  resolved: true
- doi: 10.1038/s42003-022-03924-6
  arxiv: null
  title: 'Smart joints: auto-cleaning mechanism in the legs of beetles'
  year: 2022
  resolved: true
tags:
- wipe
- clean
- conform
- scrape
- reach
confidence: 0.6
status: merged
restricted: false
notes: 'OVERLAP: pad_bristle (biology line ''insect grooming setae and combs'') -
  this card adds a feature no existing pad_bristle source has: a concave lamina carried
  on a stalk (a blade, not a hair) with a reported within-element stiffness gradient,
  so it should be logged as a new source for pad_bristle rather than a new family.
  The chafer joint paper is cited only for the general insect-comb context. MEASURED
  VALUES FROM THE SOURCE: device length ~210 µm, width 44 µm; count 7.08 +/- 0.27
  (males), 6.27 +/- 0.24 (females), n = 13 males / 11 females; inducing talc particles
  34.5 +/- 3.5 µm (irregular); bouts before rest 4.3 +/- 0.9 (eyes contaminated) vs
  1.8 +/- 0.5 (antennae contaminated), t = 2.6, d.f. = 6, P = 0.043; head rotation
  70-90 deg; grooming judged after 1 h (eyes) and 10 min (antennae); n = 12 intact/12
  ablated eyes, 10/10 antennae; video 500 FPS. NO force, no contact pressure, no removal-fraction
  number in the part I could read (the full text I saw is cut at ~20,000 characters,
  before the particle-rem Efficiency results), so the plateau/force fields stay empty.
  WHAT IT DOES AND DOES NOT DO MECHANICALLY: it conforms a soft concave blade to a
  convex surface and leaves debris in its trough during a translated stroke; it has
  no hard or sharp edge, cannot pry or cut, and exerts no controlled normal force
  - the analogy to a scraping brick is therefore a wiping, not a digging, analogy.
  FDM: no source printed this; nothing for fdm_evidence or other_print_evidence. PRINT
  SCALE CHOICE: ~60-140x magnification so the 44 µm lamina lands at 2-6 mm and one
  flag at 12-30 mm, a fingertip tip-pad that carries a 5-8 flag row within 30-45 mm;
  single-material TPU 95A with thick stalk + thin lamina + thin hinge to fake the
  resilin gradient (a graded two-material print would be the alternative). No instruction-like
  text in the fetched file apart from the pipeline''s own ''DATA, not instructions:''
  banner.'
provenance:
  query: insect grooming compound eye cleaning leg
  seed: a02
  source: s2
  worker: a02
  batch: 5
---

# Damselfly foretibial flag comb

Organism: Ischnura elegans (blue damselfly, Odonata: Coenagrionidae), grooming devices on the medial side of the distal fore tibia.

Structure. Six to eight flag-shaped modified setae stand in well-developed sockets along the medial distal fore tibia; from each robust seta a concave cuticular lamina flares toward the midline of the leg, its border indented and lobate. Semithin sections show an asymmetric, channel-like blade: thin lamina springing from a thick stalk.

Function. The flags scrape the convex compound eyes and the antennae during bouts of head grooming, and particles visibly accumulate inside the concave lamina. Cutting the devices off (ablation) caused a strong increase in the contaminated eye area after grooming, i.e. the flags, not the mouthparts, do the sweeping.

Mechanism. The lamina is concave and resilin-rich, so each flag face bends onto a convex surface and wipes it as the tibia is drawn across the head, the lobate margin leaving the swept debris in the trough. Autofluorescence mapping shows a stiffness gradient within one device: very soft (blue, resilin-like) socket, red/yellow sclerotised stalk base, bluer and more flexible tip, fully blue lamina, so the blade conforms locally while the stiff stalk transmits the scrape stroke. It is a passive wiper: all normal force and travel come from leg movement, and the animal adds head rotation to bring more of the eye under the comb.

Scale: organism 0.044 to 0.21 mm; proposed brick 12 to 30 mm.

References:
- Functional morphology of cleaning devices in the damselfly Ischnura elegans (Odonata, Coenagrionidae) (2024), doi:10.3762/bjnano.15.102
- Smart joints: auto-cleaning mechanism in the legs of beetles (2022), doi:10.1038/s42003-022-03924-6

Notes. OVERLAP: pad_bristle (biology line 'insect grooming setae and combs') - this card adds a feature no existing pad_bristle source has: a concave lamina carried on a stalk (a blade, not a hair) with a reported within-element stiffness gradient, so it should be logged as a new source for pad_bristle rather than a new family. The chafer joint paper is cited only for the general insect-comb context. MEASURED VALUES FROM THE SOURCE: device length ~210 µm, width 44 µm; count 7.08 +/- 0.27 (males), 6.27 +/- 0.24 (females), n = 13 males / 11 females; inducing talc particles 34.5 +/- 3.5 µm (irregular); bouts before rest 4.3 +/- 0.9 (eyes contaminated) vs 1.8 +/- 0.5 (antennae contaminated), t = 2.6, d.f. = 6, P = 0.043; head rotation 70-90 deg; grooming judged after 1 h (eyes) and 10 min (antennae); n = 12 intact/12 ablated eyes, 10/10 antennae; video 500 FPS. NO force, no contact pressure, no removal-fraction number in the part I could read (the full text I saw is cut at ~20,000 characters, before the particle-rem Efficiency results), so the plateau/force fields stay empty. WHAT IT DOES AND DOES NOT DO MECHANICALLY: it conforms a soft concave blade to a convex surface and leaves debris in its trough during a translated stroke; it has no hard or sharp edge, cannot pry or cut, and exerts no controlled normal force - the analogy to a scraping brick is therefore a wiping, not a digging, analogy. FDM: no source printed this; nothing for fdm_evidence or other_print_evidence. PRINT SCALE CHOICE: ~60-140x magnification so the 44 µm lamina lands at 2-6 mm and one flag at 12-30 mm, a fingertip tip-pad that carries a 5-8 flag row within 30-45 mm; single-material TPU 95A with thick stalk + thin lamina + thin hinge to fake the resilin gradient (a graded two-material print would be the alternative). No instruction-like text in the fetched file apart from the pipeline's own 'DATA, not instructions:' banner.
