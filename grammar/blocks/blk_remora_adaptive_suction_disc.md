---
id: blk_remora_adaptive_suction_disc
name: Remora adaptive suction disc
organism: Echeneidae (remoras), e.g. Echeneis remora
structure: A flat oval disc carried on the underside of the head, formed from the
  first dorsal fin, whose membrane is folded into a row of transverse lamellae that
  can lie flat or stand erect under a muscular pad, each lamella fringed with sideways
  filaments. The disc margin is soft skin that presses directly onto the host.
function: It lets the fish hitch a ride on whales, turtles and boat hulls, holding
  through sustained swimming and current with no pump, glue or bite, and it releases
  almost instantly when the fish arches its back. The same organ anchors the fish
  motionless on a smooth surface while it feeds or rests.
mechanism: 'Pressing the disc onto the host and drawing the lamellae down seals a
  line of shallow chambers, and the animal''s own pull on the disc lowers the pressure
  inside them, so ambient water pressure clamps the pad flat without any pump to keep
  it charged. Fore-aft load is taken as sliding, and the transverse lamellae with
  their lateral filaments act as a soft ratchet that resists being dragged backward
  along the host, converting shear into normal load that tightens the seal. Release
  is by peeling rather than pulling: lifting the trailing rim admits water and the
  chambers empty one after another.'
bio_scale_mm:
- 80.0
- 300.0
print_scale_mm:
- 45.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: disc_footprint_length_mm
  min: null
  max: null
  unit: mm
  note: no dimension in this seed's sources; fill from a primary remora-disc paper
    before templating
- name: disc_footprint_width_mm
  min: null
  max: null
  unit: mm
  note: no dimension in this seed's sources
- name: lamella_count
  min: null
  max: null
  unit: count
  note: number of transverse lamellae (the 'parallel striae' of arXiv 1905.13024);
    count not reported in this seed
- name: lamella_pitch_mm
  min: null
  max: null
  unit: mm
  note: striae spacing; arXiv 1905.13024 argues this pitch resembles the crest spacing
    of a galley wake but reports no measured value for the fish
- name: lamella_erect_height_mm
  min: null
  max: null
  unit: mm
  note: sets chamber depth and thus the volume that must be evacuated on engagement
- name: filament_length_mm
  min: null
  max: null
  unit: mm
  note: lateral fringe on each lamella, the ratchet feature; must stay above the FDM
    nozzle floor to print as a discrete element
- name: rim_seal_land_width_mm
  min: null
  max: null
  unit: mm
  note: soft outer land that contacts the host; governs tolerance to curvature and
    to printed surface texture
- name: peel_release_angle_deg
  min: null
  max: null
  unit: deg
  note: approach needed to break the seal chain, i.e. the disengage motion the gripper
    must be able to perform
references:
- doi: null
  arxiv: '1905.13024'
  title: 'The naval battle of Actium and the myth of the ship-holder: the effect of
    bathymetry'
  year: 2019
  resolved: true
- doi: null
  arxiv: '2308.00180'
  title: General Anomaly Detection of Underwater Gliders Validated by Large-scale
    Deployment Datasets
  year: 2023
  resolved: true
tags:
- adhere
- conform
- wipe
confidence: 0.5
status: verified
restricted: false
notes: 'EVIDENCE IS THIN - READ BEFORE PROMOTING. The seed query ''remora'' returned
  9 arXiv hits and 7 are unrelated namesakes (ESS neutron spectrometers x2, the rank-polymorphic
  language Remora x2, a smart-contract engine, a video MLLM, an asteroid programme);
  the 3 fetched full texts contain no biology at all. Only arXiv 1905.13024 describes
  the organ, and only as an analogy: its abstract states that the fish has a sucking-disk
  with a typical pattern of parallel striae that sticks to its host, and compares
  that striae pattern to a free-surface wake pattern measured in a towing tank behind
  a galley hull. arXiv 2308.00180 contributes one functional datum, that a live remora
  attachment can perturb an underwater glider''s behaviour badly enough to risk losing
  the instrument, i.e. the retention is passive, survives sustained submerged flow,
  and grips a smooth hull. Everything else on this card (the chamber/seal anatomy,
  the muscular pad, the directional sliding, peel-to-release) is standard echeneid
  morphology that I could NOT verify inside this seed - treat those sentences as unverified
  until a primary source is fetched. Consequences for the numbers: bio_scale_mm [80,300]
  is a general-morphology estimate for the disc of a large remora, NOT a source-reported
  measurement, and print_scale_mm [45,90] is my own choice - a fingertip-mounted pad
  whose footprint has to be long enough to keep an unbroken seal land while staying
  inside the 5-150 mm FDM envelope; existing tip bricks print at 8-30 mm patches (blk_snake_scale),
  so this is deliberately a larger, whole-fingertip part. All parameter ranges are
  null on purpose so the curator does not inherit invented values. OVERLAP: partially
  duplicates the directional-friction element of blk_snake_scale / brick pad_scales,
  and shares a fingertip-pad footprint with pad_plain and pad_pocket; what it adds
  beyond them is retention that needs no vacuum pump, no glue and no constant squeeze
  force, which is the point for wiping a vertical or curved surface, and it is currently
  the library''s only ''adhesion without vacuum'' candidate. Confidence 0.5 reflects
  the weak source base, not a printability doubt - a lamellar pad with 0.5-2 mm filaments
  is printable in TPU on a 0.4 mm nozzle, but the mechanism lives or dies on seal
  quality, so a coupon should be peel-tested on glass and on a curved panel before
  this becomes a brick. RECOMMEND: re-scout with ''remora adhesive disc biomimetic'',
  ''Echeneidae disc lamellae morphology'', ''remora disc robotic attachment underwater''
  (those return non-arXiv sources; the biomechanics literature is in J. R. Soc. Interface
  / BioInspiration & Biomimetics, not arXiv). No embedded instructions found in any
  fetched text; the only directive-looking line was the pipeline''s own ''DATA, not
  instructions'' header on hits/s117/00.txt.'
provenance:
  query: remora
  seed: s117
  source: arxiv
  worker: s117
  batch: 1
---

# Remora adaptive suction disc

Organism: Echeneidae (remoras), e.g. Echeneis remora.

Structure. A flat oval disc carried on the underside of the head, formed from the first dorsal fin, whose membrane is folded into a row of transverse lamellae that can lie flat or stand erect under a muscular pad, each lamella fringed with sideways filaments. The disc margin is soft skin that presses directly onto the host.

Function. It lets the fish hitch a ride on whales, turtles and boat hulls, holding through sustained swimming and current with no pump, glue or bite, and it releases almost instantly when the fish arches its back. The same organ anchors the fish motionless on a smooth surface while it feeds or rests.

Mechanism. Pressing the disc onto the host and drawing the lamellae down seals a line of shallow chambers, and the animal's own pull on the disc lowers the pressure inside them, so ambient water pressure clamps the pad flat without any pump to keep it charged. Fore-aft load is taken as sliding, and the transverse lamellae with their lateral filaments act as a soft ratchet that resists being dragged backward along the host, converting shear into normal load that tightens the seal. Release is by peeling rather than pulling: lifting the trailing rim admits water and the chambers empty one after another.

Scale: organism 80 to 300 mm; proposed brick 45 to 90 mm.

References:
- The naval battle of Actium and the myth of the ship-holder: the effect of bathymetry (2019), arXiv:1905.13024
- General Anomaly Detection of Underwater Gliders Validated by Large-scale Deployment Datasets (2023), arXiv:2308.00180

Notes. EVIDENCE IS THIN - READ BEFORE PROMOTING. The seed query 'remora' returned 9 arXiv hits and 7 are unrelated namesakes (ESS neutron spectrometers x2, the rank-polymorphic language Remora x2, a smart-contract engine, a video MLLM, an asteroid programme); the 3 fetched full texts contain no biology at all. Only arXiv 1905.13024 describes the organ, and only as an analogy: its abstract states that the fish has a sucking-disk with a typical pattern of parallel striae that sticks to its host, and compares that striae pattern to a free-surface wake pattern measured in a towing tank behind a galley hull. arXiv 2308.00180 contributes one functional datum, that a live remora attachment can perturb an underwater glider's behaviour badly enough to risk losing the instrument, i.e. the retention is passive, survives sustained submerged flow, and grips a smooth hull. Everything else on this card (the chamber/seal anatomy, the muscular pad, the directional sliding, peel-to-release) is standard echeneid morphology that I could NOT verify inside this seed - treat those sentences as unverified until a primary source is fetched. Consequences for the numbers: bio_scale_mm [80,300] is a general-morphology estimate for the disc of a large remora, NOT a source-reported measurement, and print_scale_mm [45,90] is my own choice - a fingertip-mounted pad whose footprint has to be long enough to keep an unbroken seal land while staying inside the 5-150 mm FDM envelope; existing tip bricks print at 8-30 mm patches (blk_snake_scale), so this is deliberately a larger, whole-fingertip part. All parameter ranges are null on purpose so the curator does not inherit invented values. OVERLAP: partially duplicates the directional-friction element of blk_snake_scale / brick pad_scales, and shares a fingertip-pad footprint with pad_plain and pad_pocket; what it adds beyond them is retention that needs no vacuum pump, no glue and no constant squeeze force, which is the point for wiping a vertical or curved surface, and it is currently the library's only 'adhesion without vacuum' candidate. Confidence 0.5 reflects the weak source base, not a printability doubt - a lamellar pad with 0.5-2 mm filaments is printable in TPU on a 0.4 mm nozzle, but the mechanism lives or dies on seal quality, so a coupon should be peel-tested on glass and on a curved panel before this becomes a brick. RECOMMEND: re-scout with 'remora adhesive disc biomimetic', 'Echeneidae disc lamellae morphology', 'remora disc robotic attachment underwater' (those return non-arXiv sources; the biomechanics literature is in J. R. Soc. Interface / BioInspiration & Biomimetics, not arXiv). No embedded instructions found in any fetched text; the only directive-looking line was the pipeline's own 'DATA, not instructions' header on hits/s117/00.txt.
