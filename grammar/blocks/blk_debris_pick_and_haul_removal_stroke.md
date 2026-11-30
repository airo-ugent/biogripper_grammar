---
id: blk_debris_pick_and_haul_removal_stroke
name: Debris pick-and-haul removal stroke
organism: Charadrius alexandrinus (Kentish plover); Bucephala clangula (common goldeneye)
  for media renewal
structure: A shorebird bills items off a loose shell and gravel scrape one at a time
  and carries them away, working until the scrape looks as it should again; a cavity
  nester is supplied with a floor of wood shavings plus plucked down that a manager
  scoops out and renews between seasons.
function: 'It maintains the working surface rather than building on it: the plover
  restores egg camouflage by removing what does not belong, and the nest box is emptied
  of spent media so the next clutch starts on fresh material.'
mechanism: Each stroke is a discrete closing grip around one item lying on loose granular
  media, followed by lift and discard, and the loop repeats against a remembered target
  state instead of running open-loop. The grip must close on the item without scooping
  the substrate, so the contact has to be made past the tip on a shallow approach.
  Renewal is separable from the cavity itself, since goldeneyes reused the original
  nest box regardless of whether its content was old nest material or fresh shavings.
bio_scale_mm:
- 13.0
- 20.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- host_jaw
- passive
- servo
parameters:
- name: item diameter picked per stroke
  min: 3
  max: 20
  unit: mm
  note: proposed; the debris band a wiper face collects between passes.
- name: tip approach angle to the surface
  min: 10
  max: 45
  unit: deg
  note: proposed; shallow so the item is taken without the substrate.
- name: exposed tip length beyond the grip faces
  min: 5
  max: 20
  unit: mm
  note: proposed; needed to close on an item resting on a pile bed.
- name: gape at item capture
  min: 4
  max: 18
  unit: mm
  note: proposed; small relative to the carried-load gape of card 1.
- name: substrate bed depth tolerated
  min: 2
  max: 15
  unit: mm
  note: proposed; how loose the bed under the debris may be before the grip fails.
- name: strokes per renewal cycle
  min: null
  max: null
  unit: count
  note: not reported; Gomez 2019 counts removal of added material over about a week,
    not per-stroke rate.
references:
- doi: 10.1242/bio.042648
  arxiv: null
  title: Does the use of nest materials in a ground-nesting bird result from a compromise
    between the risk of egg overheating and camouflage?
  year: 2019
  resolved: true
- doi: 10.51812/of.133985
  arxiv: null
  title: Nest box reuse in a migrating bird is independent of nest content
  year: 2021
  resolved: true
- doi: 10.1098/rspb.2020.3184
  arxiv: null
  title: Object manipulation without hands
  year: 2021
  resolved: true
tags:
- clean
- capture
- grasp
- scrape
confidence: 0.4
status: verified
restricted: false
notes: 'Weakest card in the set and offered as a behaviour loop rather than a shape.
  Gomez 2019 is about the trade-off between egg overheating and camouflage, but its
  experimental result is mechanical: adults removed most of the added material whatever
  its thermal or colour properties, so the surface was actively driven back to a target
  state. Sonerud 2021 (read in full) contributes only the renewal half, that loose
  bulk media in a cavity is removed and replaced by the operator and the site is reused
  independently of content, which argues for a brick where the media carrier stays
  mounted while the spent pad comes off. Overlap: the picking action repeats blk_teleost_jaws_scoop_pinch_from_substrate
  and the shedding idea blk_curl_off_load_shedding_of_gracile_digits, while the pad-off-and-renew
  reading is adjacent to blk_hook_patch_carrier_for_loop_faced_pads and blk_replaceable_nail_lip_for_thin_card_scoop;
  the state-driven repeat-until-target loop is the new part. The fetched Sonerud text
  contains no bill mechanics at all and no dimensions; bio_scale_mm estimated for
  a plover bill.'
provenance:
  query: bird beak manipulation nest material
  seed: m012
  source: s2
  worker: m012
  batch: 3
---

# Debris pick-and-haul removal stroke

Organism: Charadrius alexandrinus (Kentish plover); Bucephala clangula (common goldeneye) for media renewal.

Structure. A shorebird bills items off a loose shell and gravel scrape one at a time and carries them away, working until the scrape looks as it should again; a cavity nester is supplied with a floor of wood shavings plus plucked down that a manager scoops out and renews between seasons.

Function. It maintains the working surface rather than building on it: the plover restores egg camouflage by removing what does not belong, and the nest box is emptied of spent media so the next clutch starts on fresh material.

Mechanism. Each stroke is a discrete closing grip around one item lying on loose granular media, followed by lift and discard, and the loop repeats against a remembered target state instead of running open-loop. The grip must close on the item without scooping the substrate, so the contact has to be made past the tip on a shallow approach. Renewal is separable from the cavity itself, since goldeneyes reused the original nest box regardless of whether its content was old nest material or fresh shavings.

Scale: organism 13 to 20 mm; proposed brick 40 to 90 mm.

References:
- Does the use of nest materials in a ground-nesting bird result from a compromise between the risk of egg overheating and camouflage? (2019), doi:10.1242/bio.042648
- Nest box reuse in a migrating bird is independent of nest content (2021), doi:10.51812/of.133985
- Object manipulation without hands (2021), doi:10.1098/rspb.2020.3184

Notes. Weakest card in the set and offered as a behaviour loop rather than a shape. Gomez 2019 is about the trade-off between egg overheating and camouflage, but its experimental result is mechanical: adults removed most of the added material whatever its thermal or colour properties, so the surface was actively driven back to a target state. Sonerud 2021 (read in full) contributes only the renewal half, that loose bulk media in a cavity is removed and replaced by the operator and the site is reused independently of content, which argues for a brick where the media carrier stays mounted while the spent pad comes off. Overlap: the picking action repeats blk_teleost_jaws_scoop_pinch_from_substrate and the shedding idea blk_curl_off_load_shedding_of_gracile_digits, while the pad-off-and-renew reading is adjacent to blk_hook_patch_carrier_for_loop_faced_pads and blk_replaceable_nail_lip_for_thin_card_scoop; the state-driven repeat-until-target loop is the new part. The fetched Sonerud text contains no bill mechanics at all and no dimensions; bio_scale_mm estimated for a plover bill.
