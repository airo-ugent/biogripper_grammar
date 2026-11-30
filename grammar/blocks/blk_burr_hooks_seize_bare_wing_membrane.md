---
id: blk_burr_hooks_seize_bare_wing_membrane
name: Burr hooks seize bare wing membrane
organism: Arctium sp. (burdock) hooked fruit; engaged host Chiroptera (bats), wing
  membrane
structure: Mature, dry and desiccated burdocks whose hooked bracts are reported holding
  directly on the thin skin membrane of a bat's wing, with no fur or feather pile
  between hook and tissue; the same record lists thorny (Prunus spinosa, Robinia pseudoacacia)
  and sticky-budded (Aesculus hippocastanum) plants catching bats by the same kind
  of accidental contact.
function: For the plant it is epizoochory on an unsuitable host; the paper is a case
  series of accidents in which bats clung to spines and hooks by their wing membranes
  and could not free themselves, and died. Its value for us is that it shows the hook
  field works on a smooth, hairless, thin flexible sheet, not only on a pile of fibres.
mechanism: The needle tip and the short span let a bract enter a thin membrane once
  the animal pulls itself against the plant; the hook then cannot back out without
  tearing the sheet or breaking its own shaft, and there is no loop for it to release
  from, so retention is pierce-and-trap rather than loop-and-hang. Holding force therefore
  scales with how many bracts are driven in and how stiff each one is, which is the
  burr-head and fixed-base-shaft mechanisms of the other cards applied to a substrate
  with no texture at all. For a gripper this is the argument for a stiff-tipped hook
  face over a soft backing when the target is a film, a foam skin or a smooth cloth
  that offers nothing to interlock with.
bio_scale_mm:
- 14.0
- 26.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: hook tip entry radius
  min: 0.1
  max: 0.4
  unit: mm
  note: proposed, to reproduce the needle-like point of a burdock bract; a TPU tip
    is too blunt to pierce a smooth film, so tip and body want different stiffness
- name: hook span
  min: 1.2
  max: 3.0
  unit: mm
  note: burdock ~0.25 mm; must stay small relative to the sheet thickness it is meant
    to trap
- name: shaft diameter
  min: 0.6
  max: 1.2
  unit: mm
  note: burdock ~0.20 mm
- name: target sheet thickness
  min: 0.1
  max: 2.0
  unit: mm
  note: membrane thickness is not given by the source; range is my guess for cloth,
    film and soft foam skins a wiping gripper would hold
- name: hooks engaged per cm^2 of pad
  min: 3
  max: 25
  unit: count/cm^2
  note: proposed; burdock field density is ~0.2-0.65 hooks/mm^2, i.e. 20-65 per cm^2
    of head
references:
- doi: 10.15407/ptt2017.15.136
  arxiv: null
  title: Cases of bat deaths associated with plants
  year: 2017
  resolved: true
- doi: 10.1186/s40638-015-0028-5
  arxiv: null
  title: A biomimetic study of natural attachment mechanisms—Arctium minus part 1
  year: 2015
  resolved: true
tags:
- capture
- adhere
- grasp
confidence: 0.45
status: verified
restricted: false
notes: 'Weakest card in the set and offered as a lead, not a mechanism with numbers:
  the bat source is an observational case report (no measurements, no bat species
  named, only abstract read in this session), and the hook geometry it implies comes
  from the burdock source. Overlap: conceptually next to blk_hook_puncture_anchor_in_foam
  (robot foot hooks in cork, plywood, brick) and blk_needle_array_carrier_for_foam_pads
  (needle gripper on PU foam and elastic fabric); those two are engineered and carry
  no organism, so the biological grounding of puncture-into-smooth-sheet is the addition.
  Ethical/physical caveat worth keeping: this action is damaging to the substrate
  by definition, so a printed version belongs on the coarse-face side of a hook pad,
  not on anything that has to release a thin sheet intact.'
provenance:
  query: Arctium burr hook
  seed: ro006
  source: openalex
  worker: ro006
  batch: 3
---

# Burr hooks seize bare wing membrane

Organism: Arctium sp. (burdock) hooked fruit; engaged host Chiroptera (bats), wing membrane.

Structure. Mature, dry and desiccated burdocks whose hooked bracts are reported holding directly on the thin skin membrane of a bat's wing, with no fur or feather pile between hook and tissue; the same record lists thorny (Prunus spinosa, Robinia pseudoacacia) and sticky-budded (Aesculus hippocastanum) plants catching bats by the same kind of accidental contact.

Function. For the plant it is epizoochory on an unsuitable host; the paper is a case series of accidents in which bats clung to spines and hooks by their wing membranes and could not free themselves, and died. Its value for us is that it shows the hook field works on a smooth, hairless, thin flexible sheet, not only on a pile of fibres.

Mechanism. The needle tip and the short span let a bract enter a thin membrane once the animal pulls itself against the plant; the hook then cannot back out without tearing the sheet or breaking its own shaft, and there is no loop for it to release from, so retention is pierce-and-trap rather than loop-and-hang. Holding force therefore scales with how many bracts are driven in and how stiff each one is, which is the burr-head and fixed-base-shaft mechanisms of the other cards applied to a substrate with no texture at all. For a gripper this is the argument for a stiff-tipped hook face over a soft backing when the target is a film, a foam skin or a smooth cloth that offers nothing to interlock with.

Scale: organism 14 to 26 mm; proposed brick 20 to 60 mm.

References:
- Cases of bat deaths associated with plants (2017), doi:10.15407/ptt2017.15.136
- A biomimetic study of natural attachment mechanisms—Arctium minus part 1 (2015), doi:10.1186/s40638-015-0028-5

Notes. Weakest card in the set and offered as a lead, not a mechanism with numbers: the bat source is an observational case report (no measurements, no bat species named, only abstract read in this session), and the hook geometry it implies comes from the burdock source. Overlap: conceptually next to blk_hook_puncture_anchor_in_foam (robot foot hooks in cork, plywood, brick) and blk_needle_array_carrier_for_foam_pads (needle gripper on PU foam and elastic fabric); those two are engineered and carry no organism, so the biological grounding of puncture-into-smooth-sheet is the addition. Ethical/physical caveat worth keeping: this action is damaging to the substrate by definition, so a printed version belongs on the coarse-face side of a hook pad, not on anything that has to release a thin sheet intact.
