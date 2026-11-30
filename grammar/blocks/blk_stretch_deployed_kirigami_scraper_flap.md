---
id: blk_stretch_deployed_kirigami_scraper_flap
name: Stretch-deployed kirigami scraper flap array
organism: None reported (kirigami cut-sheet engineering abstraction; a swallowable
  gastrointestinal biopsy capsule, not an animal structure)
structure: A flat polymer sheet cut with kirigami slits and wrapped around a capsule
  body, carrying an array of blade-like flaps held down until needed. A compact dual-cam
  mechanism stretches the sheet in-plane, and fan-shaped cavities behind the flaps
  receive whatever the flaps cut loose.
function: The sheet stays flush while the device travels, then turns into protrusions
  that penetrate the stomach or intestinal lining and rotary-scrape to collect histology-ready
  tissue that is retained in the cavities instead of being shed.
mechanism: 'The flaps rise out of plane purely from in-plane strain: at about 15 percent
  stretch they settle at a stable angle near 34 degrees, so engagement depth is set
  by strain and flap geometry rather than by a separate articulated joint. The cam
  converts rotary input into that stretch, giving repeatable deployment and a truly
  flat stowed state. In ex vivo porcine work engagement stayed shallow (median 0.61
  mm, range 0.46-0.66 mm) while still yielding 10.9 mg (stomach) to 18.9 mg (intestine)
  of specimen.'
bio_scale_mm:
- 0.46
- 0.66
print_scale_mm:
- 40.0
- 70.0
fdm_evidence: []
other_print_evidence: []
actuation:
- other
- tendon
parameters:
- name: Flap deployment angle
  min: 30
  max: 38
  unit: deg
  note: source reports about 34 deg as the stable deployed angle
- name: In-plane strain to full deployment
  min: 15
  max: 15
  unit: '%'
  note: the only reported operating point; a printed template should scan roughly
    5-20 % to find the tip-up threshold
- name: Engagement (penetration) depth
  min: 0.46
  max: 0.66
  unit: mm
  note: reported for soft tissue; scaling the same geometry 3-10x for a gripper scraper
    is my proposal, not a source value
- name: Flap-sheet Young modulus
  min: 20
  max: 20
  unit: MPa
  note: PI film in the source; soft filament TPU is the nearest printable match, PETG
    and PLA would need thin webs to reach that bending compliance (my inference, flagged
    as such)
- name: Material collected per stroke
  min: 10.9
  max: 18.9
  unit: mg
  note: stomach to intestine range, ex vivo porcine
- name: Cam lobes per deployment cycle
  min: 2
  max: 2
  unit: count
  note: dual-cam in the source; printable as a two-lobe printed cam, or the stretch
    pulled by a tendon instead
- name: Retention cavity planform
  min: null
  max: null
  unit: null
  note: described only as internal fan-shaped cavities; no dimensions reported
references:
- doi: null
  arxiv: '2602.06207'
  title: Bioinspired Kirigami Capsule Robot for Minimally Invasive Gastrointestinal
    Biopsy
  year: 2026
  resolved: true
tags:
- scrape
- capture
- reach
- conform
confidence: 0.5
status: verified
restricted: false
notes: 'FDM GATE NOT MET: no source in this seed printed anything by any process;
  the flaps are PI film and the fabrication route is not stated in the abstract, which
  is all I had (this hit has no text_file in experiments/scout/batch-03/hits/p004/).
  Value added is quantitative, not new mechanism: it overlaps blk_multi_stable_kirigami_trigger_segment
  (bricks.json:2917), blk_kirigami_slit_tpu_stretch_skin (bricks.json:6289), blk_kirigami_cut_pattern_finger_shell
  (bricks.json:2581), blk_two_stage_cam_path_deploying_finger (bricks.json:8317) and
  blk_lace_zig_zag_printed_deployable_hinges (bricks.json:6308), and contributes the
  strain-to-deployment-angle window (15 % gives about 34 deg), the shallow engagement
  depth band, and the flap-plus-retention-cavity pairing (scrape and keep the debris)
  which the existing kirigami bricks do not carry. bio_scale_mm is deliberately the
  reported penetration range, not an organism structure, because no flap or array
  size is given; print_scale_mm 40-70 mm is my choice for a fingertip-wrapped deployable
  scraper band, not from the source. Actuation is cam-driven in the source (listed
  as ''other''); ''tendon'' is my extension because the same stretch is a uniaxial
  pull. Confidence 0.5: a slit TPU band that raises flaps under stretch should print,
  but FDM cannot give a sharp cutting edge, so treat it as a scrape-and-sweep lip,
  not a blade.'
provenance:
  query: scraping robot
  seed: p004
  source: arxiv
  worker: p004
  batch: 3
---

# Stretch-deployed kirigami scraper flap array

Organism: None reported (kirigami cut-sheet engineering abstraction; a swallowable gastrointestinal biopsy capsule, not an animal structure).

Structure. A flat polymer sheet cut with kirigami slits and wrapped around a capsule body, carrying an array of blade-like flaps held down until needed. A compact dual-cam mechanism stretches the sheet in-plane, and fan-shaped cavities behind the flaps receive whatever the flaps cut loose.

Function. The sheet stays flush while the device travels, then turns into protrusions that penetrate the stomach or intestinal lining and rotary-scrape to collect histology-ready tissue that is retained in the cavities instead of being shed.

Mechanism. The flaps rise out of plane purely from in-plane strain: at about 15 percent stretch they settle at a stable angle near 34 degrees, so engagement depth is set by strain and flap geometry rather than by a separate articulated joint. The cam converts rotary input into that stretch, giving repeatable deployment and a truly flat stowed state. In ex vivo porcine work engagement stayed shallow (median 0.61 mm, range 0.46-0.66 mm) while still yielding 10.9 mg (stomach) to 18.9 mg (intestine) of specimen.

Scale: organism 0.46 to 0.66 mm; proposed brick 40 to 70 mm.

References:
- Bioinspired Kirigami Capsule Robot for Minimally Invasive Gastrointestinal Biopsy (2026), arXiv:2602.06207

Notes. FDM GATE NOT MET: no source in this seed printed anything by any process; the flaps are PI film and the fabrication route is not stated in the abstract, which is all I had (this hit has no text_file in experiments/scout/batch-03/hits/p004/). Value added is quantitative, not new mechanism: it overlaps blk_multi_stable_kirigami_trigger_segment (bricks.json:2917), blk_kirigami_slit_tpu_stretch_skin (bricks.json:6289), blk_kirigami_cut_pattern_finger_shell (bricks.json:2581), blk_two_stage_cam_path_deploying_finger (bricks.json:8317) and blk_lace_zig_zag_printed_deployable_hinges (bricks.json:6308), and contributes the strain-to-deployment-angle window (15 % gives about 34 deg), the shallow engagement depth band, and the flap-plus-retention-cavity pairing (scrape and keep the debris) which the existing kirigami bricks do not carry. bio_scale_mm is deliberately the reported penetration range, not an organism structure, because no flap or array size is given; print_scale_mm 40-70 mm is my choice for a fingertip-wrapped deployable scraper band, not from the source. Actuation is cam-driven in the source (listed as 'other'); 'tendon' is my extension because the same stretch is a uniaxial pull. Confidence 0.5: a slit TPU band that raises flaps under stretch should print, but FDM cannot give a sharp cutting edge, so treat it as a scrape-and-sweep lip, not a blade.
