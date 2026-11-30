---
id: blk_spoonbill_flattened_low_drag_sweep_blade
name: Spoonbill flattened low-drag sweep blade
organism: Platalea minor (Black-faced Spoonbill); same structure confirmed in Eurasian,
  Royal, Roseate and Yellow-billed Spoonbills
structure: Both jaws are dorso-ventrally extremely flattened blades, 2 mm thick at
  the widened distal 'spoon' and thickening to 7.6 mm (upper) and 5.5 mm (lower) nearer
  the nostrils, 47-55 mm wide and 163-207 mm long, bent downwards at the tip, with
  rounded lateral borders and no cutting edges. The inner faces carry dense parallel
  cuticular ridges about 0.5 mm high (crest spacing 0.3 mm where they converge near
  the tip, 1 mm where they diverge at the widest part), comb-like incisions across
  both borders, and two longitudinal rows of widely spaced tubercles under 1 mm high
  more proximally.
function: The bird walks in shallow water and sweeps the flattened bill sideways through
  it, so the thin section minimises drag, turbulence and disturbance that would warn
  prey, while the wide flat spoon maximises the chance of touching a moving prey item
  that then gets pinched immediately between the faces. The ridges and border incisions
  hold a slippery captured item and the proximal tubercle rows hold it during transport
  to the throat, replacing the cutting edges other fish-eaters use.
mechanism: 'Passive tactile capture between two flat faces: the jaw skeleton is rigid
  to lateral loads so the sweep keeps its plane, and only slightly flexible dorso-ventrally
  so the pinch direction gives. The same paper also gives a hard design rule as a
  negative result - the spoonbill upper mandible has no flexible area allowing active
  upward bending of the distal part (no rhynchokinesis), and the wide curved tip therefore
  cannot be opened or closed for grasping, so a wide flattened tip and a tip-actuated
  grip are mutually exclusive in one element.'
bio_scale_mm:
- 51.0
- 207.0
print_scale_mm:
- 50.0
- 140.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: distal blade thickness
  min: 2
  max: 7.6
  unit: mm
  note: 'source: 2 mm at the spoon, increasing proximally to 7.6 mm upper and 5.5
    mm lower jaw'
- name: blade width at distal end
  min: 47
  max: 55
  unit: mm
  note: source-reported spoon width; print narrower for a cobot fingertip
- name: blade length
  min: 163
  max: 207
  unit: mm
  note: source-reported bill length range; the printed brick would be a fraction of
    it
- name: central gape
  min: 2
  max: 4
  unit: mm
  note: 'source: a 2-4 mm gap in the central part in lateral view'
- name: inner ridge height
  min: 0.3
  max: 0.5
  unit: mm
  note: 'source: minute, seemingly parallel epidermal ridges about 0.5 mm high'
- name: inner ridge crest spacing
  min: 0.3
  max: 1.0
  unit: mm
  note: 'source: 0.3 mm where ridges converge near the tip, 1 mm where they diverge
    in the widest part'
- name: holding tubercle height
  min: 0.4
  max: 1.0
  unit: mm
  note: 'source: two widely spaced longitudinal rows, under 1 mm high, absent in fledglings'
- name: tip downturn
  min: 5
  max: 20
  unit: deg
  note: source says only 'downward curved tip' in lateral view; angle is my reading
    of the description
references:
- doi: 10.2326/osj.3.119
  arxiv: null
  title: Notes on feeding structures of the Black-faced Spoonbill Platalea minor
  year: 2004
  resolved: true
- doi: 10.1017/jpa.2023.49
  arxiv: null
  title: Waterbird foraging traces from the early Eocene Green River Formation, Utah
  year: 2024
  resolved: true
tags:
- reach
- wipe
- scrape
- capture
- clean
confidence: 0.8
status: verified
restricted: false
notes: 'Best-measured card of this seed: it is the only source here that gives actual
  mm geometry, so most parameter ranges are source-reported. Overlaps blk_duck_bill_lamellae_sieve_comb
  - but this bird explicitly lacks lamellae and cannot sieve (Allen 1942, cited in
  the source), so the flat face here grips and senses rather than filters; overlaps
  blk_beak_pinch_and_draw_fibre_stripping, which relies on tomia (cutting edges) that
  the spoonbill jaw also explicitly lacks - rounded borders only, which is the safer
  geometry for wiping a curved surface without cutting it. New relative to blk_crevice_wedging_tapered_probe_tip:
  a FLAT blade enters slots a round probe cannot, and carries texture on the pinch
  faces. The sideways-sweep-then-pinch strategy is corroborated trace-fossil side
  by Zonneveld 2024 (pits joined by grooves, en-echelon arcuate grooves, and u-section
  dragged grooves, all read as tactile foraging by a swept bill), which is also the
  only other card-level evidence that a swept flat bill is an evolutionarily stable
  reach strategy. Carry the negative result into the grammar: wide flattened tip implies
  no tip actuation. No FDM or any other print reported; confidence is high because
  the geometry is trivially printable in PETG (stiff blade) or TPU (pinch face).'
provenance:
  query: rhynchokinesis bill tip opening probing
  seed: c024
  source: openalex
  worker: c024
  batch: 2
---

# Spoonbill flattened low-drag sweep blade

Organism: Platalea minor (Black-faced Spoonbill); same structure confirmed in Eurasian, Royal, Roseate and Yellow-billed Spoonbills.

Structure. Both jaws are dorso-ventrally extremely flattened blades, 2 mm thick at the widened distal 'spoon' and thickening to 7.6 mm (upper) and 5.5 mm (lower) nearer the nostrils, 47-55 mm wide and 163-207 mm long, bent downwards at the tip, with rounded lateral borders and no cutting edges. The inner faces carry dense parallel cuticular ridges about 0.5 mm high (crest spacing 0.3 mm where they converge near the tip, 1 mm where they diverge at the widest part), comb-like incisions across both borders, and two longitudinal rows of widely spaced tubercles under 1 mm high more proximally.

Function. The bird walks in shallow water and sweeps the flattened bill sideways through it, so the thin section minimises drag, turbulence and disturbance that would warn prey, while the wide flat spoon maximises the chance of touching a moving prey item that then gets pinched immediately between the faces. The ridges and border incisions hold a slippery captured item and the proximal tubercle rows hold it during transport to the throat, replacing the cutting edges other fish-eaters use.

Mechanism. Passive tactile capture between two flat faces: the jaw skeleton is rigid to lateral loads so the sweep keeps its plane, and only slightly flexible dorso-ventrally so the pinch direction gives. The same paper also gives a hard design rule as a negative result - the spoonbill upper mandible has no flexible area allowing active upward bending of the distal part (no rhynchokinesis), and the wide curved tip therefore cannot be opened or closed for grasping, so a wide flattened tip and a tip-actuated grip are mutually exclusive in one element.

Scale: organism 51 to 207 mm; proposed brick 50 to 140 mm.

References:
- Notes on feeding structures of the Black-faced Spoonbill Platalea minor (2004), doi:10.2326/osj.3.119
- Waterbird foraging traces from the early Eocene Green River Formation, Utah (2024), doi:10.1017/jpa.2023.49

Notes. Best-measured card of this seed: it is the only source here that gives actual mm geometry, so most parameter ranges are source-reported. Overlaps blk_duck_bill_lamellae_sieve_comb - but this bird explicitly lacks lamellae and cannot sieve (Allen 1942, cited in the source), so the flat face here grips and senses rather than filters; overlaps blk_beak_pinch_and_draw_fibre_stripping, which relies on tomia (cutting edges) that the spoonbill jaw also explicitly lacks - rounded borders only, which is the safer geometry for wiping a curved surface without cutting it. New relative to blk_crevice_wedging_tapered_probe_tip: a FLAT blade enters slots a round probe cannot, and carries texture on the pinch faces. The sideways-sweep-then-pinch strategy is corroborated trace-fossil side by Zonneveld 2024 (pits joined by grooves, en-echelon arcuate grooves, and u-section dragged grooves, all read as tactile foraging by a swept bill), which is also the only other card-level evidence that a swept flat bill is an evolutionarily stable reach strategy. Carry the negative result into the grammar: wide flattened tip implies no tip actuation. No FDM or any other print reported; confidence is high because the geometry is trivially printable in PETG (stiff blade) or TPU (pinch face).
