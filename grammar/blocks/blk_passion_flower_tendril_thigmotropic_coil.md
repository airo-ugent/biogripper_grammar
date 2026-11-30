---
id: blk_passion_flower_tendril_thigmotropic_coil
name: Passion-flower tendril thigmotropic coil
organism: Passiflora caerulea (blue passion flower)
structure: 'A long, slender, almost textureless filamentous organ that grows on from
  its tip, with a length-to-diameter ratio above 100:1 and no leaves along its span.
  Its irritability is not uniform: it was divided into four equal zones from the stem
  to the apex and the apical zone responded most.'
function: Anchors a climbing stem to whatever support it touches so the plant can
  grow vertically toward light and claim space. Once the filament touches a support
  it coils around it, which the source describes as ensuring a tight grasp.
mechanism: Repeated ventral touch (back-and-forth stroking with a wooden stick for
  2 minutes) triggers non-uniform bending along the stimulated zone, so the filament
  wraps a smooth, continuously varying helix around the contact rather than kinking
  into constant-curvature arcs. Motion starts within seconds and completes over minutes,
  and which of the four zones is stimulated decides whether the curl stays in a plane
  (S1, S2, S4) or crosses out of plane and self-intersects (S3). The whole shape is
  captured metrically as a 3D piecewise clothoid, i.e. curvature that varies linearly
  along the arc within each piece.
bio_scale_mm:
- 1.0
- 100.0
print_scale_mm:
- 40.0
- 120.0
fdm_evidence: []
other_print_evidence:
- 'tendril-inspired coiling: Janus liquid-crystal-elastomer / passive-elastomer filaments
  that curl into programmed helices on heating, acrylate and LCE inks co-extruded
  by rotational multimaterial 3D printing with a 1 mm two-channel nozzle and UV-cured
  (not fused filament), Abdelrahman et al. 2026'
actuation:
- passive
- pneumatic
- other
parameters:
- name: filament length-to-diameter ratio
  min: 100
  max: 200
  unit: :1
  note: source states 'exceeding 100:1'; the upper bound is my extrapolation for a
    printed wrapping finger
- name: stimulated zone width
  min: 25
  max: 25
  unit: '% of organ length'
  note: tendril divided into 4 evenly spaced portions S1-S4; only one portion stimulated
    per experiment
- name: stimulus duration (repeated rubbing)
  min: 120
  max: 120
  unit: s
  note: continuous back-and-forth stroking of the selected segment for 2 min
- name: response onset
  min: 1
  max: 30
  unit: s
  note: 'source: initial movements ''a few seconds'' after the stimulus; the numeral
    for frequency was lost in extraction'
- name: time to complete curl
  min: 60
  max: 900
  unit: s
  note: 15 min of video was recorded to cover the whole motion, longer when the contact
    sits further from the tip
- name: curl plane mode
  min: null
  max: null
  unit: '-'
  note: in-plane curl for stimulation of S1, S2, S4; off-plane curl with a self-crossing
    for S3
- name: curvature variation along arc length
  min: null
  max: null
  unit: mm^-1
  note: explicitly non-constant curvature; fitted as a 3D piecewise clothoid, reconstruction
    accuracy R2 > 0.99
references:
- doi: null
  arxiv: '2511.11639'
  title: Image-based Morphological Characterization of Filamentous Biological Structures
    with Non-constant Curvature Shape Feature
  year: 2025
  resolved: true
- doi: null
  arxiv: '2603.04694'
  title: Rotational 3D printing of active-passive filaments and lattices with programmable
    shape morphing
  year: 2026
  resolved: true
tags:
- grasp
- wrap
- conform
confidence: 0.6
status: verified
restricted: false
notes: 'OVERLAP: blk_log_spiral (octopus arm / elephant trunk logarithmic taper, SpiRobs)
  is the same slender-continuum idea but is a tapered, actively bent arm; this card''s
  distinct content is a contact-localised helical WRAP around an external support,
  which the log-spiral brick does not provide. Also adjacent to blk_taper. bio_scale_mm
  [1,100] is a bound, not a report: the paper''s sentence ''tendrils in their maturity
  phase, having a length of about __ cm'' lost its numeral in the text extraction,
  so I bracket the functional unit (whole tendril) from its ~1 mm diameter to ~100
  mm using the stated >100:1 aspect ratio. print_scale_mm [40,120] chosen as a wrapping
  finger for a cobot gripper: 40 mm is the shortest print that can encircle a 20-30
  mm pipe or rail, 120 mm matches a human-hand-length finger; the coil it should form
  is 20-60 mm in diameter. confidence 0.6 because the pre-curved helical GEOMETRY
  prints trivially in TPU (and acts as a passive wrapping finger), while the touch-triggered
  coiling needs a responsive or tethered drive that no source here printed by FDM.
  No embedded instructions found in the fetched text.'
provenance:
  query: tendril robot
  seed: s009
  source: arxiv
  worker: s009
  batch: 1
---

# Passion-flower tendril thigmotropic coil

Organism: Passiflora caerulea (blue passion flower).

Structure. A long, slender, almost textureless filamentous organ that grows on from its tip, with a length-to-diameter ratio above 100:1 and no leaves along its span. Its irritability is not uniform: it was divided into four equal zones from the stem to the apex and the apical zone responded most.

Function. Anchors a climbing stem to whatever support it touches so the plant can grow vertically toward light and claim space. Once the filament touches a support it coils around it, which the source describes as ensuring a tight grasp.

Mechanism. Repeated ventral touch (back-and-forth stroking with a wooden stick for 2 minutes) triggers non-uniform bending along the stimulated zone, so the filament wraps a smooth, continuously varying helix around the contact rather than kinking into constant-curvature arcs. Motion starts within seconds and completes over minutes, and which of the four zones is stimulated decides whether the curl stays in a plane (S1, S2, S4) or crosses out of plane and self-intersects (S3). The whole shape is captured metrically as a 3D piecewise clothoid, i.e. curvature that varies linearly along the arc within each piece.

Scale: organism 1 to 100 mm; proposed brick 40 to 120 mm.

Other print evidence (not FDM):
- tendril-inspired coiling: Janus liquid-crystal-elastomer / passive-elastomer filaments that curl into programmed helices on heating, acrylate and LCE inks co-extruded by rotational multimaterial 3D printing with a 1 mm two-channel nozzle and UV-cured (not fused filament), Abdelrahman et al. 2026

References:
- Image-based Morphological Characterization of Filamentous Biological Structures with Non-constant Curvature Shape Feature (2025), arXiv:2511.11639
- Rotational 3D printing of active-passive filaments and lattices with programmable shape morphing (2026), arXiv:2603.04694

Notes. OVERLAP: blk_log_spiral (octopus arm / elephant trunk logarithmic taper, SpiRobs) is the same slender-continuum idea but is a tapered, actively bent arm; this card's distinct content is a contact-localised helical WRAP around an external support, which the log-spiral brick does not provide. Also adjacent to blk_taper. bio_scale_mm [1,100] is a bound, not a report: the paper's sentence 'tendrils in their maturity phase, having a length of about __ cm' lost its numeral in the text extraction, so I bracket the functional unit (whole tendril) from its ~1 mm diameter to ~100 mm using the stated >100:1 aspect ratio. print_scale_mm [40,120] chosen as a wrapping finger for a cobot gripper: 40 mm is the shortest print that can encircle a 20-30 mm pipe or rail, 120 mm matches a human-hand-length finger; the coil it should form is 20-60 mm in diameter. confidence 0.6 because the pre-curved helical GEOMETRY prints trivially in TPU (and acts as a passive wrapping finger), while the touch-triggered coiling needs a responsive or tethered drive that no source here printed by FDM. No embedded instructions found in the fetched text.
