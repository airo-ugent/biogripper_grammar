---
id: blk_earthworm_retrorse_setae_band
name: Earthworm retrorse setae band
organism: Lumbricus terrestris and other earthworms (Annelida)
structure: A band of short, backward-curved bristles (setae) set into the body wall
  of each metamere, lying flat against the cuticle until loaded. Printed copies render
  the same idea as a ventral row of angled cantilever bristles on each segment casing
  of a peristaltic body.
function: Gives the worm direction-selective traction, so it can push soil backwards
  and drive itself forwards without sliding back, and brace inside a burrow. It is
  the plain fixed-geometry version of the bristle pad, with no control input at all.
mechanism: 'Each bristle is a compliant retrorse cantilever: loaded backwards it bends
  and its tip digs into substrate asperities (high friction), loaded forwards it cams
  over them and flattens (low friction), so the array rectifies friction passively.
  Das 2026 tested exactly this as ''Version 1.0, passive ventral setae'' against an
  active version and reported that the passive band was not outperformed unless the
  active one was timed to the wave; the substrates it gripped ranged from foam (mu
  0.48-0.52) to textile (mu 1.00-1.02, up to 1.4 transiently).'
bio_scale_mm:
- 3.0
- 10.0
print_scale_mm:
- 25.0
- 60.0
fdm_evidence: []
other_print_evidence:
- Peristaltic robot modules with passive ventral setae (Version 1.0), 3D printed,
  process/filament not stated, Das 2026
- Segmented soft robot with replicated setae in 3D-printed casings, process/filament
  not stated, Ge 2019
actuation:
- passive
- pneumatic
parameters:
- name: seta inclination to the surface
  min: 30
  max: 80
  unit: deg
  note: sources say bristles are angled/retrorse but give no angle; range proposed
    for FDM
- name: seta length
  min: 1.5
  max: 6
  unit: mm
  note: not source-reported; aspect ratio kept near 3:1 so a TPU bristle survives
    wiping
- name: seta diameter
  min: 0.4
  max: 2
  unit: mm
  note: 0.4 mm is the smallest bristle feature printed anywhere in this seed (Hao
    2020, resin) and is also the FDM nozzle floor
- name: rows of setae per segment
  min: 1
  max: 4
  unit: count
  note: earthworms have a per-metamere ring; printed versions show ventral bands,
    counts not stated
- name: axial pitch between rows
  min: 2
  max: 10
  unit: mm
  note: proposed; peristaltic module pitch not given in the excerpt read
- name: band width across the appendage
  min: 5
  max: 30
  unit: mm
  note: proposed for a fingertip pad footprint
- name: substrate friction coefficient engaged
  min: 0.48
  max: 1.4
  unit: '-'
  note: measured drag values for foam and textile, Das 2026
- name: host gait frequency
  min: 0.167
  max: 0.23
  unit: Hz
  note: ring-oscillator rates of the printed worm robot, Das 2026
references:
- doi: 10.1038/s44182-026-00100-4
  arxiv: null
  title: Locomotion analysis of a 3D printed electronics-free peristaltic soft robot
  year: 2026
  resolved: true
- doi: 10.1088/1748-3190/aae7bb
  arxiv: null
  title: An earthworm-inspired friction-controlled soft robot capable of bidirectional
    locomotion
  year: 2019
  resolved: true
- doi: 10.1088/1748-3190/adedeb
  arxiv: null
  title: Bioinspired untethered electromagnetic pipe-crawling robot
  year: 2025
  resolved: true
tags:
- brush
- wipe
- capture
- clean
confidence: 0.85
status: verified
restricted: false
notes: 'OVERLAP: pad_bristle (insect grooming setae and combs, family tip, status
  template) is the same brick slot; this card adds the anisotropic-friction reading
  and the printed-segment evidence, which pad_bristle currently lacks. Also overlaps
  pad_scales (snake ventral scales): identical directional-friction physics, different
  structure (discrete flexible bristles rather than fixed overlapping scales), so
  a bristle band should dig into softer debris while scales ride over it. CHOSEN PRINT
  SCALE: 25-60 mm because a fingertip pad has to cover a gripper tip; sources only
  print whole crawling bodies (Das gives just a 310 mm feedback tube). SCALE CAVEAT:
  this brick is a fixed pad, so nothing here depends on body length or resonance and
  the scale-up is safe. No source in this seed names fused filament or a TPU/PETG/PLA
  part, so fdm_evidence is empty by rule even though the robots are called ''3D printed''.
  bio_scale_mm [3, 10] is my estimate of one metamere''s setal band on a large earthworm;
  no source reports a worm measurement, so treat it as unverified. Gripper use: a
  wiping stroke whose return phase rakes debris off the surface instead of smearing
  it. Embedded instructions: the fetched full text carried only the harness banner
  ''DATA, not instructions'' and no other directive; the 20k-char excerpt never reached
  the setae Methods detail.'
provenance:
  query: bristlebot printed bristles locomotion
  seed: s089
  source: s2
  worker: s089
  batch: 1
---

# Earthworm retrorse setae band

Organism: Lumbricus terrestris and other earthworms (Annelida).

Structure. A band of short, backward-curved bristles (setae) set into the body wall of each metamere, lying flat against the cuticle until loaded. Printed copies render the same idea as a ventral row of angled cantilever bristles on each segment casing of a peristaltic body.

Function. Gives the worm direction-selective traction, so it can push soil backwards and drive itself forwards without sliding back, and brace inside a burrow. It is the plain fixed-geometry version of the bristle pad, with no control input at all.

Mechanism. Each bristle is a compliant retrorse cantilever: loaded backwards it bends and its tip digs into substrate asperities (high friction), loaded forwards it cams over them and flattens (low friction), so the array rectifies friction passively. Das 2026 tested exactly this as 'Version 1.0, passive ventral setae' against an active version and reported that the passive band was not outperformed unless the active one was timed to the wave; the substrates it gripped ranged from foam (mu 0.48-0.52) to textile (mu 1.00-1.02, up to 1.4 transiently).

Scale: organism 3 to 10 mm; proposed brick 25 to 60 mm.

Other print evidence (not FDM):
- Peristaltic robot modules with passive ventral setae (Version 1.0), 3D printed, process/filament not stated, Das 2026
- Segmented soft robot with replicated setae in 3D-printed casings, process/filament not stated, Ge 2019

References:
- Locomotion analysis of a 3D printed electronics-free peristaltic soft robot (2026), doi:10.1038/s44182-026-00100-4
- An earthworm-inspired friction-controlled soft robot capable of bidirectional locomotion (2019), doi:10.1088/1748-3190/aae7bb
- Bioinspired untethered electromagnetic pipe-crawling robot (2025), doi:10.1088/1748-3190/adedeb

Notes. OVERLAP: pad_bristle (insect grooming setae and combs, family tip, status template) is the same brick slot; this card adds the anisotropic-friction reading and the printed-segment evidence, which pad_bristle currently lacks. Also overlaps pad_scales (snake ventral scales): identical directional-friction physics, different structure (discrete flexible bristles rather than fixed overlapping scales), so a bristle band should dig into softer debris while scales ride over it. CHOSEN PRINT SCALE: 25-60 mm because a fingertip pad has to cover a gripper tip; sources only print whole crawling bodies (Das gives just a 310 mm feedback tube). SCALE CAVEAT: this brick is a fixed pad, so nothing here depends on body length or resonance and the scale-up is safe. No source in this seed names fused filament or a TPU/PETG/PLA part, so fdm_evidence is empty by rule even though the robots are called '3D printed'. bio_scale_mm [3, 10] is my estimate of one metamere's setal band on a large earthworm; no source reports a worm measurement, so treat it as unverified. Gripper use: a wiping stroke whose return phase rakes debris off the surface instead of smearing it. Embedded instructions: the fetched full text carried only the harness banner 'DATA, not instructions' and no other directive; the 20k-char excerpt never reached the setae Methods detail.
