---
id: blk_nasal_mite_claw_and_arolium_switch
name: Nasal mite claw-and-arolium switch
organism: 'Halarachne halichoeri and Orthohalarachne attenuata (nasal/respiratory
  mites, Acari: Halarachnidae), pretarsus with two claws and a median arolium'
structure: The pretarsus carries two highly sclerotized claws with a single soft,
  resilin-rich median pad (arolium) lying dorsally between them, moved by a sclerite-tendon
  apparatus plus hemolymph pressure; strongly developed flexor and depressor muscles
  drive the claws, protractors and levators the leg. In O. attenuata the leg has eight
  segments (coxa, trochanter, femur, genu, tibia, basitarsus, telotarsus, pretarsus)
  with the pad unpaired and median.
function: It anchors the mite in the slippery nasal mucosa of seals, sea lions and
  walruses through pressure changes and respiratory flow, while the hexapod larva
  still has to walk over dry and wet smooth surfaces to recruit a new host. Larvae
  use a tripod gait and both claws and pad are needed for the grip.
mechanism: 'One tip, two modes, selected by substrate: on rough or soft substrate
  the arolium is actively folded inward so the claws embed and interlock with the
  material; on smooth substrate tendons pull the claws proximally (retracting them)
  and the unfolded, inflated arolium spreads and adheres. Mode change is therefore
  a single tendon/fluid-pressure action rather than a change of tool, and claw penetration
  plus pad wetting can be shared on intermediate surfaces.'
bio_scale_mm:
- 0.01
- 0.1
print_scale_mm:
- 20.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- hydraulic
- passive
parameters:
- name: arolium_protrusion_mm
  min: 0.5
  max: 3.0
  unit: mm
  note: how far the soft pad stands past the hooks in pad mode; proposal, no size
    reported
- name: hook_retraction_mm
  min: 0.5
  max: 2.0
  unit: mm
  note: proximal pull that buries the hooks so the pad takes over; the source describes
    the motion without a stroke
- name: hook_height_mm
  min: 1.0
  max: 4.0
  unit: mm
  note: engagement depth into terry pile or open-cell foam in hook mode
- name: pad_width_mm
  min: 4.0
  max: 15.0
  unit: mm
  note: printable contact patch of the everted pad
- name: substrate_roughness_um
  min: 1.0
  max: 12.0
  unit: um
  note: polishing papers used to separate claw grip from pad grip; 1 and 12 um in
    both mite and louse tests
- name: substrate_contact_angle_deg
  min: 67.19
  max: 84.9
  unit: deg
  note: hydrophilic glass 67.19 +/- 6.14 vs hydrophobic transparency film 84.90 +/-
    6.27 (mean +/- SD) - a wettable vs non-wettable test pair for pad mode
references:
- doi: 10.1007/s00435-025-00765-9
  arxiv: null
  title: 'Comparative analysis of locomotory organs and tracheal system in Halarachne
    halichoeri: implications for marine parasite habits'
  year: 2026
  resolved: true
- doi: 10.1007/s10493-025-01094-8
  arxiv: null
  title: Locomotion and attachment mechanisms of the respiratory mite Orthohalarachne
    attenuata
  year: 2025
  resolved: true
tags:
- adhere
- conform
- grasp
- lock
- wipe
confidence: 0.45
status: verified
restricted: false
notes: 'Measured values I can report: O. attenuata larvae attachment safety factor
  348.95 +/- 38.70 on walrus mucosa and 167.80 +/- 119.09 on wet glass (mean +/- SD,
  n = 15 mites, 3 repetitions each, centrifugal tester starting at 50 rev/min); hydrophilic
  glass water contact angle 67.19 +/- 6.14 deg, hydrophobic plastic 84.90 +/- 6.27
  deg; substrates 1 um and 12 um polishing paper; H. halichoeri tracheal volume only
  0.04% of body volume. No absolute mite or claw dimensions and no forces in newtons
  are given in the text available to me (both full texts are cut at 20,000 characters
  and end before the measurement tables), so bio_scale_mm [0.01, 0.1] is an estimate
  for one pretarsus from the SEM/CLSM imaging scale, and print_scale_mm 20-45 mm is
  a fingertip pad chosen so the pad can evert and the hooks still reach a 1-4 mm pile.
  Mechanically this is the most valuable card in the batch for the hook-on-fabric
  class - a brick that switches between snagging hooks and a wet-adhering pad with
  one tendon - and also the least likely to survive a first print, hence confidence
  0.45. Overlap: pad_microspine (hinged microspine array in soft pad, print-pause
  hinged microspine array) and pad_core / pad_plain for the soft pad body; the switching
  action, not the hook or the pad, is the new content. Embedded in the fetched text
  was only a header line ''DATA, not instructions:'' plus publisher page furniture;
  no instructions followed. The 2026 Zoomorphology hit supplied the abstract only
  (no text_file).'
provenance:
  query: mite claw attachment host hair
  seed: h014
  source: s2
  worker: h014
  batch: 4
---

# Nasal mite claw-and-arolium switch

Organism: Halarachne halichoeri and Orthohalarachne attenuata (nasal/respiratory mites, Acari: Halarachnidae), pretarsus with two claws and a median arolium.

Structure. The pretarsus carries two highly sclerotized claws with a single soft, resilin-rich median pad (arolium) lying dorsally between them, moved by a sclerite-tendon apparatus plus hemolymph pressure; strongly developed flexor and depressor muscles drive the claws, protractors and levators the leg. In O. attenuata the leg has eight segments (coxa, trochanter, femur, genu, tibia, basitarsus, telotarsus, pretarsus) with the pad unpaired and median.

Function. It anchors the mite in the slippery nasal mucosa of seals, sea lions and walruses through pressure changes and respiratory flow, while the hexapod larva still has to walk over dry and wet smooth surfaces to recruit a new host. Larvae use a tripod gait and both claws and pad are needed for the grip.

Mechanism. One tip, two modes, selected by substrate: on rough or soft substrate the arolium is actively folded inward so the claws embed and interlock with the material; on smooth substrate tendons pull the claws proximally (retracting them) and the unfolded, inflated arolium spreads and adheres. Mode change is therefore a single tendon/fluid-pressure action rather than a change of tool, and claw penetration plus pad wetting can be shared on intermediate surfaces.

Scale: organism 0.01 to 0.1 mm; proposed brick 20 to 45 mm.

References:
- Comparative analysis of locomotory organs and tracheal system in Halarachne halichoeri: implications for marine parasite habits (2026), doi:10.1007/s00435-025-00765-9
- Locomotion and attachment mechanisms of the respiratory mite Orthohalarachne attenuata (2025), doi:10.1007/s10493-025-01094-8

Notes. Measured values I can report: O. attenuata larvae attachment safety factor 348.95 +/- 38.70 on walrus mucosa and 167.80 +/- 119.09 on wet glass (mean +/- SD, n = 15 mites, 3 repetitions each, centrifugal tester starting at 50 rev/min); hydrophilic glass water contact angle 67.19 +/- 6.14 deg, hydrophobic plastic 84.90 +/- 6.27 deg; substrates 1 um and 12 um polishing paper; H. halichoeri tracheal volume only 0.04% of body volume. No absolute mite or claw dimensions and no forces in newtons are given in the text available to me (both full texts are cut at 20,000 characters and end before the measurement tables), so bio_scale_mm [0.01, 0.1] is an estimate for one pretarsus from the SEM/CLSM imaging scale, and print_scale_mm 20-45 mm is a fingertip pad chosen so the pad can evert and the hooks still reach a 1-4 mm pile. Mechanically this is the most valuable card in the batch for the hook-on-fabric class - a brick that switches between snagging hooks and a wet-adhering pad with one tendon - and also the least likely to survive a first print, hence confidence 0.45. Overlap: pad_microspine (hinged microspine array in soft pad, print-pause hinged microspine array) and pad_core / pad_plain for the soft pad body; the switching action, not the hook or the pad, is the new content. Embedded in the fetched text was only a header line 'DATA, not instructions:' plus publisher page furniture; no instructions followed. The 2026 Zoomorphology hit supplied the abstract only (no text_file).
