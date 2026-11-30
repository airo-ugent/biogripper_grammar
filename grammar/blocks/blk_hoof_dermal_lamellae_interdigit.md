---
id: blk_hoof_dermal_lamellae_interdigit
name: Hoof dermal lamellae interdigit
organism: Horse (Equus caballus) and bovine hoof wall junction
structure: The stiff keratinised outer wall and the soft, vascular inner dermis are
  joined not on a flat plane but by hundreds of finger-like folds, epidermal and dermal
  lamellae, that slot into one another all round the hoof; the modelled unit is a
  single compliant trapezoidal fin embedded in a groove of the stiff phase, with straight
  flanks.
function: It suspends the living soft tissue inside the hard shell of the hoof, carrying
  the animal's entire weight in tension and shear without the two layers peeling apart,
  while still allowing small relative movement.
mechanism: Under tension along the interface normal the upper part of the embedded
  soft phase debonds and stretches as a set of ligament bridges while the deeper flanks
  stay bonded, so load transfers in shear over the bonded area and the joint softens
  progressively instead of failing at once. Toughness is decided by a competition
  between elastic energy stored in the soft phase and energy dissipated by interface
  debonding, and the amplitude, pitch and flank taper of the interface set which side
  wins, so the same soft material gives either a ductile bridged joint or a brittle
  peeled one purely by geometry.
bio_scale_mm:
- 0.1
- 0.2
print_scale_mm:
- 40.0
- 90.0
fdm_evidence: []
other_print_evidence:
- Soft/stiff hybrid specimens uniaxially tension-tested, stiff blocks jointed with
  compliant matrix through sutural interfaces, fabrication process not stated in the
  text read, Wu 2022
actuation:
- passive
- host_jaw
parameters:
- name: lamella pitch (wavelength A)
  min: 3
  max: 15
  unit: mm
  note: organism lamellae read about 0.1-0.2 mm from the 100 and 200 micrometre scale
    bars of Fig. 1(b); scaled up 30-100 x, which is admissible because the model is
    geometry-ratio driven, not size driven
- name: flank taper Lupp to Lbot
  min: 0.35
  max: 2.9
  unit: ratio
  note: hoof archetype is the straight strip, Lupp/H = Lbot/H = 0.47, ratio 1.0; below
    1 is the undercut diatom form with positive pull-out lock, above 1 the leatherback
    wedge with uniform flank loading. One parameter spans all three biological joints
- name: lamella amplitude H
  min: 2
  max: 10
  unit: mm
  note: proposed; source gives ratios to H only
- name: soft-layer thickness to amplitude
  min: 0.82
  max: 0.82
  unit: ratio
  note: H_soft/H = 0.82 as modelled
- name: stiff-layer thickness to amplitude
  min: 0.82
  max: 0.82
  unit: ratio
  note: H_stiff/H = 0.82 as modelled
- name: debonded to bonded height ratio
  min: 0.5
  max: 0.5
  unit: ratio
  note: Hd/Hb = 0.5, read off the FE strain contours at 7.76 per cent nominal strain
- name: nominal strain at debonding onset
  min: 0.0776
  max: 0.0776
  unit: strain
  note: local soft-phase strains reach about 0.22 at that point; a printed TPU ligament
    will run at much larger strain, so this is a regime marker, not a working strain
- name: lamellae per pad
  min: 6
  max: 24
  unit: count
  note: hundreds in the hoof, thinned to the printable count on a 40-90 mm pad
references:
- doi: 10.1007/s10483-022-2907-5
  arxiv: null
  title: Stiffness and toughness of soft/stiff suture joints in biological composites
  year: 2022
  resolved: true
- doi: 10.1103/physreve.84.062904
  arxiv: null
  title: Stiffness and strength of suture joints in nature
  year: 2011
  resolved: true
tags:
- lock
- adhere
- conform
confidence: 0.72
status: verified
restricted: false
notes: 'Most useful as the retention mechanism behind a wiping pad: overlap noted
  against pad_plain and pad_pocket (a plain bonded or pocketed TPU pad is the straight
  butt joint this biology avoids) and against blk_brittle_star_lock (single boss-and-recess
  versus a lamella field). Doubt: the source''s experimental specimens are described
  only as stiff blocks jointed with compliant matrix and the fabrication route is
  not in the 20,000 characters fetched, so nothing here is admissible as FDM evidence
  and the soft/stiff pair may have been cast rather than printed; the material contrast
  in a printed brick would instead come from a TPU 95A pad rooted into a PETG body,
  or from one TPU part whose stiff phase is 100 per cent infill and whose soft phase
  is 15 per cent infill (infill_pct range grammar/bricks/vertebra.yaml:15). Second
  doubt: with a single extruded material the lamella flanks print as vertical walls
  only if the pad root plane lies parallel to the bed, so orientation is a real constraint,
  not a detail. No embedded instructions in the fetched text.'
provenance:
  query: interlocking suture joints biological
  seed: s029
  source: openalex
  worker: s029
  batch: 1
---

# Hoof dermal lamellae interdigit

Organism: Horse (Equus caballus) and bovine hoof wall junction.

Structure. The stiff keratinised outer wall and the soft, vascular inner dermis are joined not on a flat plane but by hundreds of finger-like folds, epidermal and dermal lamellae, that slot into one another all round the hoof; the modelled unit is a single compliant trapezoidal fin embedded in a groove of the stiff phase, with straight flanks.

Function. It suspends the living soft tissue inside the hard shell of the hoof, carrying the animal's entire weight in tension and shear without the two layers peeling apart, while still allowing small relative movement.

Mechanism. Under tension along the interface normal the upper part of the embedded soft phase debonds and stretches as a set of ligament bridges while the deeper flanks stay bonded, so load transfers in shear over the bonded area and the joint softens progressively instead of failing at once. Toughness is decided by a competition between elastic energy stored in the soft phase and energy dissipated by interface debonding, and the amplitude, pitch and flank taper of the interface set which side wins, so the same soft material gives either a ductile bridged joint or a brittle peeled one purely by geometry.

Scale: organism 0.1 to 0.2 mm; proposed brick 40 to 90 mm.

Other print evidence (not FDM):
- Soft/stiff hybrid specimens uniaxially tension-tested, stiff blocks jointed with compliant matrix through sutural interfaces, fabrication process not stated in the text read, Wu 2022

References:
- Stiffness and toughness of soft/stiff suture joints in biological composites (2022), doi:10.1007/s10483-022-2907-5
- Stiffness and strength of suture joints in nature (2011), doi:10.1103/physreve.84.062904

Notes. Most useful as the retention mechanism behind a wiping pad: overlap noted against pad_plain and pad_pocket (a plain bonded or pocketed TPU pad is the straight butt joint this biology avoids) and against blk_brittle_star_lock (single boss-and-recess versus a lamella field). Doubt: the source's experimental specimens are described only as stiff blocks jointed with compliant matrix and the fabrication route is not in the 20,000 characters fetched, so nothing here is admissible as FDM evidence and the soft/stiff pair may have been cast rather than printed; the material contrast in a printed brick would instead come from a TPU 95A pad rooted into a PETG body, or from one TPU part whose stiff phase is 100 per cent infill and whose soft phase is 15 per cent infill (infill_pct range grammar/bricks/vertebra.yaml:15). Second doubt: with a single extruded material the lamella flanks print as vertical walls only if the pad root plane lies parallel to the bed, so orientation is a real constraint, not a detail. No embedded instructions in the fetched text.
