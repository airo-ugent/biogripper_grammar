---
id: blk_unguitractor_tendon_claw_pad_coupling
name: Unguitractor tendon claw-pad coupling
organism: Coreus marginatus (bordered shieldbug)
structure: Paired lateral pulvilli with a ventral surface dense in pore channels and
  a dorsally folded cuticle, driven by the unguitractor tendon that also moves the
  pretarsal claws, next to a tarsal gland whose cells are traversed by scolopidia.
function: One tendon stroke both retracts the claws and pressurises the gland so fluid
  reaches the pad surface, letting the bug stick on smooth and rough plant surfaces
  by capillary suction and release again while walking.
mechanism: 'The unguitractor pull compresses the gland hydraulically, and the same
  pull that draws the claws back loads the pad, so hook engagement and pad contact
  are mechanically phase-locked to one actuator. Dorsal folds unfold as the pad flattens,
  raising the real contact area when the pad is compressed. In a printed brick the
  useful part is the coupling, not the secretion: a single tendon that both swings
  a hook array out of a pad face and presses a folded TPU lamella against the target,
  so more hook engagement comes with more pad pressure automatically.'
bio_scale_mm:
- 0.1
- 1.0
print_scale_mm:
- 25.0
- 70.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- passive
- hydraulic
parameters:
- name: tendon stroke to swing hooks out
  min: 1.0
  max: 4.0
  unit: mm
  note: print proposal
- name: pad fold amplitude before compression
  min: 0.3
  max: 1.5
  unit: mm
  note: printable analogue of the folded dorsal pulvillus surface
- name: contact area gain from unfolding
  min: 1.2
  max: 2.0
  unit: ratio
  note: proposed; the source proposes the fold increases contact area without quantifying
    it
- name: lamella thickness
  min: 0.8
  max: 2.0
  unit: mm
  note: TPU
- name: hook count per element
  min: 2
  max: 6
  unit: count
  note: print proposal
- name: tendon routing offset from pad centre
  min: 2.0
  max: 8.0
  unit: mm
  note: sets the ratio of hook swing to pad load
references:
- doi: 10.1007/s00435-020-00515-z
  arxiv: null
  title: 'Attachment devices and the tarsal gland of the bug Coreus marginatus (Hemiptera:
    Coreidae)'
  year: 2021
  resolved: true
tags:
- adhere
- conform
- grasp
- clean
confidence: 0.4
status: verified
restricted: false
notes: 'Overlap: blk_claw_rim_with_soft_pad_synergy and blk_annular_pulley_tendon_trochlea;
  the new content is the single-tendon coupling of claw action and pad loading, which
  is an underactuation trick a tendon finger can copy. Read at abstract level only,
  no full text supplied. Honest caveats: the secretion and capillary suction are not
  reproducible in FDM and the hydraulic pressure change is excluded by the batch''s
  actuation criteria, so a promotable brick would keep only the mechanical coupling
  (hook swing plus pad compression from one tendon), and confidence is set for that
  reduced mechanism. bio_scale_mm is my estimate for a shieldbug pulvillus.'
provenance:
  query: beetle claw attachment rough fibrous substrate
  seed: o018
  source: openalex
  worker: o018
  batch: 2
---

# Unguitractor tendon claw-pad coupling

Organism: Coreus marginatus (bordered shieldbug).

Structure. Paired lateral pulvilli with a ventral surface dense in pore channels and a dorsally folded cuticle, driven by the unguitractor tendon that also moves the pretarsal claws, next to a tarsal gland whose cells are traversed by scolopidia.

Function. One tendon stroke both retracts the claws and pressurises the gland so fluid reaches the pad surface, letting the bug stick on smooth and rough plant surfaces by capillary suction and release again while walking.

Mechanism. The unguitractor pull compresses the gland hydraulically, and the same pull that draws the claws back loads the pad, so hook engagement and pad contact are mechanically phase-locked to one actuator. Dorsal folds unfold as the pad flattens, raising the real contact area when the pad is compressed. In a printed brick the useful part is the coupling, not the secretion: a single tendon that both swings a hook array out of a pad face and presses a folded TPU lamella against the target, so more hook engagement comes with more pad pressure automatically.

Scale: organism 0.1 to 1 mm; proposed brick 25 to 70 mm.

References:
- Attachment devices and the tarsal gland of the bug Coreus marginatus (Hemiptera: Coreidae) (2021), doi:10.1007/s00435-020-00515-z

Notes. Overlap: blk_claw_rim_with_soft_pad_synergy and blk_annular_pulley_tendon_trochlea; the new content is the single-tendon coupling of claw action and pad loading, which is an underactuation trick a tendon finger can copy. Read at abstract level only, no full text supplied. Honest caveats: the secretion and capillary suction are not reproducible in FDM and the hydraulic pressure change is excluded by the batch's actuation criteria, so a promotable brick would keep only the mechanical coupling (hook swing plus pad compression from one tendon), and confidence is set for that reduced mechanism. bio_scale_mm is my estimate for a shieldbug pulvillus.
