---
id: blk_c_shaped_gap_latch_sucker_row
name: C-shaped gap-latch sucker row
organism: Blepharicera sp. larva (net-winged midge, Blephariceridae, Diptera) - six
  ventral sucker discs
structure: 'Six flattened suction discs on the ventral side of the fused cephalothorax,
  each about 0.39 mm across - a shallow container sitting on a cup-shaped sclerotised
  ring. From the centre out: a roughly 100 um hole, a wrinkled surface of radial stripes
  about 1 um wide and 1.5 um thick, a ring of hollow inward-pointing setae about 1
  um in radius, and an outer fringe of outward-pointing fibres about 0.05 um in diameter,
  with a nick on one side and six sensilla on the wrinkle rim. Internally the disc
  is a donut of hollow tunnel about 30 um across with triangular section, in a mat
  of interwoven 500 nm fibres.'
function: Holds the larva on stones in torrential flow and simultaneously lets it
  walk - one disc releases while the rest stay fixed, averaging 2.68 attached during
  forward creep and never fewer than two. The nick is the water inlet and outlet,
  giving a fast deliberate release.
mechanism: 'Load is carried by reduced inner pressure, but attachment survives roughness
  only because of the rim architecture: the inward setae bend into surface cavities
  and interlock with asperities so the seal sits below the peaks, the radial wrinkles
  both raise the friction coefficient and give drainage channels so trapped water
  can leave, and the outer fibre fringe blocks water from invading the sealed volume.
  Release is geometric rather than peel-based - the discs are aligned in C shapes
  that attach and detach by closing or opening the gap, with the nick acting as the
  valve. Centrifugal tests put the threshold at more than 1600 rpm on smooth glass
  and Teflon but about 400 rpm on P80 sandpaper and on its cast replica, and showed
  the controlling variable is roughness, not wettability, with the authors noting
  that adhesion here tracks friction.'
bio_scale_mm:
- 0.35
- 0.45
print_scale_mm:
- 15.0
- 40.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- tendon
parameters:
- name: printed C-ring outer diameter
  min: 15
  max: 40
  unit: mm
  note: bio disc 0.35-0.45 mm; scaled about 100x to a fingertip element
- name: gap opening angle of the C
  min: 10
  max: 45
  unit: deg
  note: the C gap is what opens and closes to attach and release; the source describes
    it, no angle given - proposal
- name: nick width
  min: 0.8
  max: 3
  unit: mm
  note: entrance and exit for water; proposal as the vent of a printed disc
- name: inward rake height
  min: 0.4
  max: 1.5
  unit: mm
  note: bio setae about 1 um radius; coarse stand-in that an FDM nozzle can actually
    raise
- name: inward rake lean angle
  min: 30
  max: 90
  unit: deg
  note: all setae point toward the disc centre, which is what lets them walk into
    cavities under load
- name: outer fringe fibre diameter
  min: 0.4
  max: 1
  unit: mm
  note: bio fibres 0.05 um, unreachable; the fringe is what keeps water out of the
    sealed volume
- name: radial wrinkle pitch
  min: 0.4
  max: 1.5
  unit: mm
  note: bio stripe width about 1 um; printed as drainage and friction ribs
- name: number of discs in the held row
  min: 2
  max: 6
  unit: count
  note: larva has six and keeps at least two attached during any gait
references:
- doi: 10.1038/s41598-020-66268-3
  arxiv: null
  title: 'Reversible Underwater Adhesion: The Unique C-shaped Suckers of Net-winged
    Midge Larvae (Blepharicera sp.)'
  year: 2020
  resolved: true
- doi: 10.3390/biomimetics8010085
  arxiv: null
  title: 'Advanced Bionic Attachment Equipment Inspired by the Attachment Performance
    of Aquatic Organisms: A Review'
  year: 2023
  resolved: true
tags:
- adhere
- capture
- conform
- lock
- clean
confidence: 0.35
status: verified
restricted: false
notes: 'OVERLAP: the multi-disc anchor row overlaps blk_proleg_suction_cup_grip_array
  (caterpillar proleg cups) and blk_octopus_sucker_soft_wrinkle_wet_pad (wrinkles);
  the roughness-threshold result is the new quantitative content, plus the gap-close
  latch. NO FDM EVIDENCE: this is a microscopy and centrifuge study, nothing was built.
  The PDMS sandpaper replicas the authors test on are measurement substrates cast
  from abrasive paper, not a printed version of the mechanism, so they do NOT go in
  other_print_evidence. Confidence is the lowest of the batch: every functional microstructure
  here is 0.05 to 1.5 um, two to three orders below FDM resolution, so what could
  print is the C-ring latch, the nick vent and coarse drainage ribs - a scaled qualitative
  analogue, not the mechanism. The interesting transferable idea for a wiping gripper
  is the gait: hold with N-1 elements while one releases, which is how you slide a
  pad across a curved surface without losing the anchor.'
provenance:
  query: octopus sucker rim friction attachment rough
  seed: g034
  source: openalex
  worker: g034
  batch: 3
---

# C-shaped gap-latch sucker row

Organism: Blepharicera sp. larva (net-winged midge, Blephariceridae, Diptera) - six ventral sucker discs.

Structure. Six flattened suction discs on the ventral side of the fused cephalothorax, each about 0.39 mm across - a shallow container sitting on a cup-shaped sclerotised ring. From the centre out: a roughly 100 um hole, a wrinkled surface of radial stripes about 1 um wide and 1.5 um thick, a ring of hollow inward-pointing setae about 1 um in radius, and an outer fringe of outward-pointing fibres about 0.05 um in diameter, with a nick on one side and six sensilla on the wrinkle rim. Internally the disc is a donut of hollow tunnel about 30 um across with triangular section, in a mat of interwoven 500 nm fibres.

Function. Holds the larva on stones in torrential flow and simultaneously lets it walk - one disc releases while the rest stay fixed, averaging 2.68 attached during forward creep and never fewer than two. The nick is the water inlet and outlet, giving a fast deliberate release.

Mechanism. Load is carried by reduced inner pressure, but attachment survives roughness only because of the rim architecture: the inward setae bend into surface cavities and interlock with asperities so the seal sits below the peaks, the radial wrinkles both raise the friction coefficient and give drainage channels so trapped water can leave, and the outer fibre fringe blocks water from invading the sealed volume. Release is geometric rather than peel-based - the discs are aligned in C shapes that attach and detach by closing or opening the gap, with the nick acting as the valve. Centrifugal tests put the threshold at more than 1600 rpm on smooth glass and Teflon but about 400 rpm on P80 sandpaper and on its cast replica, and showed the controlling variable is roughness, not wettability, with the authors noting that adhesion here tracks friction.

Scale: organism 0.35 to 0.45 mm; proposed brick 15 to 40 mm.

References:
- Reversible Underwater Adhesion: The Unique C-shaped Suckers of Net-winged Midge Larvae (Blepharicera sp.) (2020), doi:10.1038/s41598-020-66268-3
- Advanced Bionic Attachment Equipment Inspired by the Attachment Performance of Aquatic Organisms: A Review (2023), doi:10.3390/biomimetics8010085

Notes. OVERLAP: the multi-disc anchor row overlaps blk_proleg_suction_cup_grip_array (caterpillar proleg cups) and blk_octopus_sucker_soft_wrinkle_wet_pad (wrinkles); the roughness-threshold result is the new quantitative content, plus the gap-close latch. NO FDM EVIDENCE: this is a microscopy and centrifuge study, nothing was built. The PDMS sandpaper replicas the authors test on are measurement substrates cast from abrasive paper, not a printed version of the mechanism, so they do NOT go in other_print_evidence. Confidence is the lowest of the batch: every functional microstructure here is 0.05 to 1.5 um, two to three orders below FDM resolution, so what could print is the C-ring latch, the nick vent and coarse drainage ribs - a scaled qualitative analogue, not the mechanism. The interesting transferable idea for a wiping gripper is the gait: hold with N-1 elements while one releases, which is how you slide a pad across a curved surface without losing the anchor.
